"""Deploy TallyDime (TLDIME) to BSC testnet/mainnet.

Usage:
  copy .env.example .env  # fill DEPLOYER_PRIVATE_KEY and TREASURY_ADDRESS
  python scripts/deploy.py --network bscTestnet

This script performs a real on-chain transaction only when invoked with a
configured private key and RPC. It is not run automatically.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path

import solcx
from dotenv import load_dotenv
from web3 import Web3

ROOT = Path(__file__).resolve().parents[1]
CONTRACTS = ROOT / "contracts"
SOLC_VERSION = "0.8.24"

NETWORKS = {
    "bscTestnet": {"rpc": "https://data-seed-prebsc-1-s1.binance.org:8545/", "chain_id": 97},
    "bsc": {"rpc": "https://bsc-dataseed.binance.org/", "chain_id": 56},
}


def compile_contract():
    solcx.install_solc(SOLC_VERSION)
    solcx.set_solc_version(SOLC_VERSION)
    source = (CONTRACTS / "TallyDimeToken.sol").read_text()
    compiled = solcx.compile_source(
        source,
        output_values=["abi", "bin"],
        base_path=str(CONTRACTS),
        allow_paths=str(CONTRACTS),
    )
    _, iface = next(iter(compiled.items()))
    return iface["abi"], iface["bin"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--network", choices=NETWORKS.keys(), default="bscTestnet")
    parser.add_argument("--treasury", default=os.getenv("TREASURY_ADDRESS"))
    args = parser.parse_args()

    load_dotenv(ROOT / ".env")
    pk = os.getenv("DEPLOYER_PRIVATE_KEY")
    treasury = args.treasury or os.getenv("TREASURY_ADDRESS")
    if not pk or not treasury:
        raise SystemExit("DEPLOYER_PRIVATE_KEY and TREASURY_ADDRESS must be set (env or --treasury)")

    net = NETWORKS[args.network]
    w3 = Web3(Web3.HTTPProvider(net["rpc"]))
    if not w3.is_connected():
        raise SystemExit(f"Cannot connect to {args.network} RPC")

    account = w3.eth.account.from_key(pk)
    abi, bytecode = compile_contract()
    contract = w3.eth.contract(abi=abi, bytecode=bytecode)
    tx = contract.constructor(Web3.to_checksum_address(treasury)).build_transaction(
        {
            "from": account.address,
            "nonce": w3.eth.get_transaction_count(account.address),
            "chainId": net["chain_id"],
            "gasPrice": w3.eth.gas_price,
        }
    )
    signed = account.sign_transaction(tx)
    tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)
    print("tx:", tx_hash.hex())
    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    print("contract:", receipt.contractAddress)
    print("status:", receipt.status)


if __name__ == "__main__":
    main()
