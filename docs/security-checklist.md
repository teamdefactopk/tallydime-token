# Security & Audit Checklist — `TLDIME`

| ID | Control | Status | Evidence |
|---|---|---|---|
| SEC-01 | OpenZeppelin ERC20 base, pinned compiler and dependency versions | Draft contract included | `contracts/TallyDimeToken.sol`, `package-lock.json` |
| SEC-02 | Fixed total supply; no `mint`, `burn`, `blacklist`, `pause`, or arbitrary fee setters | Draft contract included | `contracts/TallyDimeToken.sol` |
| SEC-03 | Ownership renounced at deployment (no hidden admin/upgrade key) | Planned | Deploy script + BscScan read check |
| SEC-04 | Multisig (3/5) + timelock for treasury operations | Planned | Gnosis Safe + Timelock deployment record |
| SEC-05 | Independent smart-contract audit before mainnet | Blocked | Audit report PDF in `docs/approvals/` |
| SEC-06 | Verified contract source on BscScan | Blocked | BscScan verification link |
| SEC-07 | Automated test suite: supply cap, transfers, decimals, no admin surface | Draft tests included | `test/TallyDimeToken.test.js` |
| SEC-08 | CI compile + test on push/PR | Included | `.github/workflows/ci.yml` |
| SEC-09 | Static analysis (Slither) and dependency audit in CI | Planned | CI job output |
| SEC-10 | Deployment key management: hardware wallet, no secrets in repo | Enforced | `.gitignore`, `.env.example` |
| SEC-11 | Bug bounty / disclosure process | Planned | `SECURITY.md` |
| SEC-12 | Incident response runbook, pause-free containment (treasury multisig + partner off-ramp controls) | Planned | `docs/runbook.md` |
| SEC-13 | Licensed on/off-ramp KYC/AML + sanctions screening + spot settlement | Blocked | Partner agreement + compliance doc |
| SEC-14 | Sharia review of contract, fees, and use policy | Blocked | Sharia board approval in `docs/approvals/` |
| SEC-15 | Prohibited-use screening for merchants/counterparties | Planned | App/ERP policy doc |
