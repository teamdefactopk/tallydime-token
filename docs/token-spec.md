# TallyDime (`TLDIME`) — Token Specification & Compliance Controls

## 1. Legal and regulatory posture

| Control | Requirement |
|---|---|
| Legal status | Utility/payment credit for defined goods, services, subscriptions, vouchers, discounts, barter, and ERP credits. **Not legal tender**, not a deposit, not fiat. |
| Fiat on/off-ramp | Licensed/KYC-AML partner or licensed entity only. **Spot settlement** (sarf-conscious: immediate delivery, no deferral, no interest, no forward/leverage). |
| Promotion | No claims of guaranteed value, profit, yield, or exchange listing. Binance listing is separate, official-channel only, never guaranteed. |
| Jurisdictions | Obtain legal opinion before offering in each target jurisdiction; apply KYC/AML, sanctions screening, and travel-rule controls where applicable. |
| Consumer protection | Public fee schedule, public supply/allocations, plain-language terms, dispute and refund policy, no hidden admin powers. |

## 2. Islamic-law (Sharia) review controls

| Prohibited element | How the design avoids it |
|---|---|
| **Riba** (interest/usury) | No interest-bearing balances, no lending/borrowing, no staking yield, no interest on vouchers or credits; fiat conversion is spot-settled. |
| **Maysir** (gambling/speculation) | No gambling, lotteries, prediction markets, leverage, or speculative yield products in the token's defined use cases. |
| **Gharar** (deception/uncertainty) | Fixed, publicly verifiable supply; verified source code; no hidden mint, blacklist, fee-change, or pause-backdoor; published terms, fee schedule, and allocation table. |
| **Permitted object** | Used only for halal goods and services; explicit prohibited-use policy (alcohol, gambling, interest-based finance, narcotics, adult content, etc.). |
| **Review process** | Qualified Sharia advisor / board review of whitepaper, contract code, fee mechanics, and on/off-ramp flow before launch; documented fatwa/approval retained in `docs/approvals/`. |

## 3. Two-layer model (approved)

1. **Layer 1 — Utility/payment credit (`TLDIME`, BEP-20 on BNB Smart Chain)**
   - Fixed supply minted at deployment; transferable on-chain; used to settle subscriptions, vouchers, discounts, barter, and in-app/ERP credits.
   - Contract has **no `mint`, `burn`, `blacklist`, `pause`, or arbitrary fee-change** functions; ownership renounced at deployment.
2. **Layer 2 — Regulated fiat interface**
   - Licensed partner handles KYC/AML, fiat collection/payout, and **spot** conversion to/from `TLDIME` or supported crypto.
   - No custody of user fiat by an unlicensed entity; reconciliation logs retained per applicable law.

## 4. Tokenomics (draft — finalize with legal/Sharia review)

| Parameter | Proposed value | Rationale |
|---|---|---|
| Name / Symbol | TallyDime / `TLDIME` | Screened clean |
| Chain / Standard | BNB Smart Chain / BEP-20 | Low fees, broad wallet/DEX support |
| Decimals | 18 | ERC-20/BEP-20 convention; UI shows 2 decimals for credit display |
| Total supply | Fixed, published before deployment (e.g. 100,000,000 `TLDIME`) | No inflation, no hidden minting |
| Mint authority | None after deployment | Eliminates hidden supply expansion (gharar) |
| Fees | 0% transfer fee (no hidden tax) | Predictable settlement amount |
| Treasury | Multisig (e.g. 3/5) + timelock | Transparent operational spending only |
| Allocation | Published table: ecosystem/credits, liquidity, operations, reserves, advisors | Full disclosure, vesting where applicable |
| Yield / staking | **None** | Riba-free by construction |

## 5. Security & custody baseline

- OpenZeppelin ERC20 base, compiler pinned, dependency versions pinned in `package-lock.json`.
- Independent audit + bug bounty before mainnet; verified source on BscScan.
- Multisig + timelock for any treasury movement; no single-admin upgrade key.
- Deploy script prints and verifies total supply, decimals, and renounced ownership.
- Incident response, key rotation, and runbook in `docs/runbook.md` / `docs/security-checklist.md`.

## 6. Name conflict screening record (performed 2026-12-31 / 2027-01-01)

| Source | Result |
|---|---|
| CoinGecko `/api/v3/coins/list` (name + symbol) | `TALLYDIME` / `TLDIME`: no match |
| Binance spot + futures `exchangeInfo` | No match |
| Nasdaq + OTC symbol directory, `R`-prefixed RWA/tokenized-stock symbols | No match |
| GitHub repository + user search (`TallyDime`) | 0 repos, 0 users |
| RDAP domains | `tallydime.com`, `.io`, `.org`, `.net`, `.xyz` available (404) |
| Exact web phrase `"TallyDime"` / `"Tally Dime"` | No company, token, brand, or product using the exact name |
| Ticker `TLDIME` exact web | No crypto/company collision (near-misses `TDIME`, `TLYDM`, `TALY`, `TALLYD`, `Mizen` rejected) |

*Screening is a pre-launch snapshot; complete trademark clearance in target jurisdictions before public launch.*
