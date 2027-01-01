# EXC-001 — Exception Record: Pre-Mainnet Blockers

| Field | Value |
|---|---|
| Exception ID | `EXC-001` |
| Date recorded | 2027-01-01 |
| Recorded / requested by | **Tauseef Ahmed** (Project Owner) |
| Project / Token | TallyDime (`TLDIME`), BEP-20 on BNB Smart Chain |
| Status | **Logged — Open (not an approval or waiver of external requirements)** |
| Review date | Before any mainnet deployment; revisit at gate G12 |
| Standard reference | `master-standard-kit` v2026.10 FINAL — design-first (NN-15), no unverified compliance claims (NN-13), document exceptions with owner and review date (`docs/web-cms.md`) |

## Exception requested

Tauseef Ahmed has recorded an exception against the following **pre-mainnet blockers** so that reversible design, documentation, integration specification, and repository work can continue while external reviews are pending:

| ID | Blocker | Owner | Gate |
|---|---|---|---|
| BLK-01 | Jurisdictional legal opinion | Legal | G3 |
| BLK-02 | Qualified Sharia board review | Sharia | G3 |
| BLK-03 | Trademark clearance in target jurisdictions | Legal | G3 |
| BLK-04 | Independent smart-contract audit | Tech | G9 |
| BLK-05 | Treasury multisig (3/5) + timelock deployment | Tech | G9 |
| BLK-06 | Verified BscScan contract source | Tech | G9 |
| BLK-07 | Licensed KYC/AML fiat on/off-ramp partner with spot settlement | Legal | G6 |

## Scope of what this exception does and does NOT authorize

**Authorizes (reversible, non-production):**
- Continued design and documentation work in `tallydime-token` and connected repositories.
- Local/testnet contract development, tests, and code review.
- SharePoint/Excel tracker preparation and reviewer responses.

**Does NOT authorize:**
- Mainnet deployment of `TLDIME` or any production token/treasury operation.
- Moving fiat or value, onboarding real users/merchants, or opening a fiat on/off-ramp.
- Claiming or implying legal approval, Sharia certification, audit completion, "compliant", or "certified" status (NN-13).
- Waiving any Non-Negotiable Rule (NN-01..NN-15), especially NN-15 (design first) and NN-07 (release approvals).
- Any claim of a Binance or other exchange listing; listing remains **separate and non-guaranteed** through official channels only.

## Risk statement and closure criteria

- **Risk:** Proceeding to mainnet or public promotion before these blockers are closed exposes the project to legal, regulatory, Sharia-nonconformance, smart-contract, and brand/trademark risk. Issuer and users could suffer loss or enforcement action.
- **Mitigation:** All items remain marked `Blocked` / `Open` in `TallyDime_Launch_Compliance_Workbook.xlsx` (`Compliance_and_Sharia`, `Security_Checklist`, `Launch_Readiness`, `SharePoint_Tracker`). Gate G12 cannot pass while any blocker is open.
- **Closure evidence required:** signed legal memo(s), qualified Sharia approval, trademark search report, independent audit PDF, Safe + Timelock deployment record, BscScan verification link, and executed licensed-partner agreement with spot-settlement terms — each filed in `docs/approvals/`.

## Sign-off

| Role | Name | Decision | Date |
|---|---|---|---|
| Owner (exception recorded by) | Tauseef Ahmed | Exception logged for continued design work only | 2027-01-01 |
| Legal reviewer | — | Pending | — |
| Sharia reviewer | — | Pending | — |
| AppSec / Audit lead | — | Pending | — |
| Release Manager (G12) | — | Pending | — |

*This record documents an owner-requested exception; it is not an external approval and does not authorize deployment.*
