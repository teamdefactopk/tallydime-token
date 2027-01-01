# TallyDime (`TLDIME`)

Sharia-conscious **utility and payment credit** token for Tauseef Ahmed's apps, ERP, subscriptions, vouchers, discounts, barter settlement, and in-app credits. Deployed on **BNB Smart Chain (BEP-20, chain ID 56)**.

> **Important disclaimers**
> - TallyDime is **not legal tender**, not a bank deposit, not a fiat currency, and not a security or investment product.
> - Fiat ↔ crypto conversion is performed **only** through a licensed, KYC/AML-compliant partner or licensed entity, **spot-settled** (sarf-conscious; no delay, no interest).
> - No interest, yield, staking rewards, leverage, gambling, or speculative/illegal use cases. No hidden minting, hidden admin keys, or undisclosed fees.
> - A Binance exchange listing is a **separate, non-guaranteed** step handled only through official channels. Deployment on BNB Smart Chain does not imply any exchange listing.

## Identity

| Field | Value |
|---|---|
| Brand | TallyDime |
| Ticker | `TLDIME` |
| Standard | BEP-20 (ERC-20 compatible) |
| Chain | BNB Smart Chain mainnet (56) / BSC Testnet (97) |
| Supply | Fixed at deployment; no mint function; no hidden admin control |
| Model | Two-layer utility/payment credit + regulated on/off-ramp |
| Governance | Multisig + timelock for treasury/operations; contract ownership renounced |
| Audit | Independent smart-contract audit and verified source before mainnet |

## Why the name

- **Easy to spell:** two common English words (`Tally` + `Dime`), phonetic, no unusual letters.
- **Purpose-clear:** *tally* = record/count/settle; *dime* = small divisible unit of value.
- **Global and neutral:** not Islamic-branded, open to everyone, compatible with Muslim-conscious use.
- **Conflict-screened:** exact name and ticker checked against CoinGecko, Binance spot/perps, Nasdaq/OTC + RWA symbols, GitHub, exact web phrase, and RDAP domains (`tallydime.com/.io/.org/.net/.xyz` all available at screening).

## Repository connections (`teamdefactopk`)

| Repository | Local path | Role |
|---|---|---|
| `teamdefactopk/tallydime-token` | `CC_PRJ_CRYPTO/tallydime-token` | This repo: token contract, compliance & launch documentation |
| `teamdefactopk/commons` | `CC_PRJ_CRYPTO/commons` | Shared building blocks; decimal-text money, no interest |
| `teamdefactopk/Switch` | `CC_PRJ_CRYPTO/Switch` | Payment/routing application to consume TallyDime credits |
| `teamdefactopk/master-standard-kit` | `CC_PRJ_CRYPTO/master-standard-kit` | Enforced development, cybersecurity & compliance standard |
| `teamdefactopk/qaasid` | `CC_PRJ_CRYPTO/qaasid` | Design-phase repo (G0–G12 gate; no production code before G12) |
| `teamdefactopk/switchnode` | `CC_PRJ_CRYPTO/switchnode` | Owned authenticated node appliance / local ecosystem runtime; digital-currency module candidate (design/pre-G12) |
| `teamdefactopk/switchos` | `CC_PRJ_CRYPTO/switchos` | Signed Linux appliance OS image hosting `switchnode`; released independently |

See [docs/repo-connections.md](docs/repo-connections.md) and [docs/integration.md](docs/integration.md).

## Exception record
[EXC-001 — Pre-mainnet blockers](docs/approvals/EXC-001-mainnet-blockers.md) logs the owner-requested exception recorded by **Tauseef Ahmed** (2027-01-01) so design/documentation work can proceed while legal, Sharia, trademark, audit, multisig/timelock, BscScan verification, and licensed fiat partner blockers remain open. It **does not** authorize mainnet deployment or waive any external approval.

## Documentation

- [Token specification & compliance controls](docs/token-spec.md)
- [Repository connections & integration](docs/repo-connections.md)
- [Competitor gap & lure-in analysis (top 10)](docs/competitor-gap-analysis.md)
- [SharePoint-ready documentation pack](docs/sharepoint-pack.md)
- [Security & audit checklist](docs/security-checklist.md)
- [Master standard files](AGENTS.md), [SECURITY.md](SECURITY.md), [CHANGELOG.md](CHANGELOG.md)

### Excel workbook (generated artifact)
`TallyDime_Launch_Compliance_Workbook.xlsx` (9 sheets: identity/decisions, repo connections, compliance & Sharia, tokenomics, security checklist, top-10 competitor gap, SharePoint "respond on each" tracker, launch readiness, exceptions) is a **generated binary**: per `master-standard-kit` REP-04 it is not committed to git. Download it from the repository's [Releases](https://github.com/teamdefactopk/tallydime-token/releases), or regenerate locally:

```powershell
python -m pip install openpyxl
python scripts/build_workbook.py
```


## Local setup (Python)

```powershell
Copy-Item .env.example .env   # fill GITHUB_TOKEN with a least-privilege fine-grained PAT
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pytest -q
```

The Solidity contract (`contracts/TallyDimeToken.sol`) compiles with `solc 0.8.24` via `py-solc-x` and is tested with `pytest` + `eth-tester` (PyEVM). OpenZeppelin ERC-20 sources are vendored under `contracts/openzeppelin/` (MIT, v5.1.0) for reproducible, node-free builds.

Deploy (real on-chain tx only when you run it explicitly):

```powershell
# set DEPLOYER_PRIVATE_KEY and TREASURY_ADDRESS in .env
python scripts/deploy.py --network bscTestnet
```

Never commit `.env`. Secrets are ignored by `.gitignore`.
