from pathlib import Path

import pytest
import solcx
from eth_tester import EthereumTester, PyEVMBackend
from web3 import Web3
from web3.providers.eth_tester import EthereumTesterProvider

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "contracts"
SOLC_VERSION = "0.8.24"
INITIAL_SUPPLY = 100_000_000 * 10**18


def _compile():
    solcx.install_solc(SOLC_VERSION)
    solcx.set_solc_version(SOLC_VERSION)
    source = (CONTRACTS / "TallyDimeToken.sol").read_text()
    compiled = solcx.compile_source(
        source,
        output_values=["abi", "bin"],
        base_path=str(CONTRACTS),
        allow_paths=str(CONTRACTS),
        import_remappings=[f"@openzeppelin/contracts={CONTRACTS / 'openzeppelin'}"],
    )
    _, iface = next(iter(compiled.items()))
    return iface["abi"], iface["bin"]


@pytest.fixture(scope="module")
def compiled():
    return _compile()


@pytest.fixture()
def deployed(compiled):
    abi, bytecode = compiled
    tester = EthereumTester(PyEVMBackend())
    w3 = Web3(EthereumTesterProvider(tester))
    treasury = w3.eth.accounts[0]
    recipient = w3.eth.accounts[1]
    contract = w3.eth.contract(abi=abi, bytecode=bytecode)
    tx_hash = contract.constructor(treasury).transact({"from": treasury})
    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    token = w3.eth.contract(address=receipt.contractAddress, abi=abi)
    return w3, token, treasury, recipient


def test_name_symbol_decimals_and_fixed_supply(deployed):
    w3, token, treasury, _ = deployed
    assert token.functions.name().call() == "TallyDime"
    assert token.functions.symbol().call() == "TLDIME"
    assert token.functions.decimals().call() == 18
    assert token.functions.INITIAL_SUPPLY().call() == INITIAL_SUPPLY
    assert token.functions.totalSupply().call() == INITIAL_SUPPLY
    assert token.functions.balanceOf(treasury).call() == INITIAL_SUPPLY


def test_rejects_zero_treasury(compiled):
    abi, bytecode = compiled
    tester = EthereumTester(PyEVMBackend())
    w3 = Web3(EthereumTesterProvider(tester))
    deployer = w3.eth.accounts[0]
    contract = w3.eth.contract(abi=abi, bytecode=bytecode)
    with pytest.raises(Exception) as exc:
        contract.constructor("0x0000000000000000000000000000000000000000").transact(
            {"from": deployer}
        )
    assert "TallyDime: treasury is zero address" in str(exc.value)


def test_transfer_no_fee_and_no_admin_mint_surface(deployed, compiled):
    w3, token, treasury, recipient = deployed
    amount = 250 * 10**18

    tx_hash = token.functions.transfer(recipient, amount).transact({"from": treasury})
    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    assert receipt.status == 1

    transfer_logs = token.events.Transfer().process_receipt(receipt)
    assert len(transfer_logs) == 1
    assert transfer_logs[0]["args"]["from"] == treasury
    assert transfer_logs[0]["args"]["to"] == recipient
    assert transfer_logs[0]["args"]["value"] == amount

    assert token.functions.balanceOf(recipient).call() == amount
    assert token.functions.totalSupply().call() == INITIAL_SUPPLY

    abi, _ = compiled
    fn_names = {item["name"] for item in abi if item.get("type") == "function"}
    forbidden = {"mint", "burn", "blacklist", "pause", "setFee", "owner", "upgradeTo"}
    assert forbidden.isdisjoint(fn_names), f"Unexpected admin surface: {forbidden & fn_names}"
