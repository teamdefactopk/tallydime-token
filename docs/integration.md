# Integration Wiring: TallyDime ↔ `commons`, `Switch`, `master-standard-kit`, `qaasid`

## Principles
1. **Money is decimal text** (from `commons`): represent all credit amounts as exact decimal strings in app/ERP databases; never use floating point. On-chain `TLDIME` uses 18 decimals with integer base units; conversion happens at the API boundary with explicit decimal parsing.
2. **No interest anywhere** (from `commons` and Sharia review): no accrual, no yield, no late fees, no interest-bearing balances.
3. **Standards enforced** (`master-standard-kit`): `AGENTS.md`, `SECURITY.md`, `CHANGELOG.md`, `THIRD-PARTY-NOTICES`, `docs/` structure are applied to this repo.
4. **Gates respected** (`qaasid`): design-phase only; no production code before G12.

## Integration map

```text
[Licensed KYC/AML fiat partner] --spot settle--> [TLDIME BEP-20 on BNB Smart Chain]
                                                        |
                                                        v
                                     [Switch: payment/routing app]
                                                        |
                                     decimal-text credit ledger (commons rules)
                                                        |
                                     [User apps + ERP: subscriptions,
                                      vouchers, discounts, barter, credits]
```

| Integration | Direction | Contract |
|---|---|---|
| `tallydime-token` → `commons` | Shared money/decimal-text rules, i18n (en/ur/ar/pt, RTL), no-interest policy | `docs/data-dictionary.yaml` defines `credit_amount` as decimal string, `token_units` as integer string |
| `tallydime-token` → `Switch` | `Switch` consumes `TLDIME` balance/settlement events and writes double-entry credit records | Signed webhook + on-chain tx hash reconciliation; idempotent per `txHash` + `logIndex` |
| `master-standard-kit` → all | Security, logging, dependency pinning, CI, documentation convention | Bootstrap applied; CI runs compile + tests on PR/push |
| `qaasid` → all | Discovery/design gate alignment only | No production code before G12 |

## Settlement & reconciliation rules
- Every credit movement has: `txHash`, `chainId=56`, `logIndex`, `amount_decimal`, `direction`, `counterparty`, `purpose` (subscription/voucher/discount/barter/ERP credit).
- Idempotency key = `chainId:txHash:logIndex`; duplicate events never double-credit.
- Fiat on/off-ramp entries must reference the licensed partner's settlement ID and spot rate timestamp; no deferred settlement.
- Prohibited-use screening on merchants/counterparties before enabling redemption.

## Status
Wiring documented and manifests created here; application code changes in `Switch`/`commons`/`qaasid` are deferred until their respective gate/owner approval to avoid modifying user work.
