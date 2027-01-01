# SharePoint-Ready Documentation Pack

Structure to create in SharePoint (document library + metadata columns), with a response template so each item can be "responded on" individually.

## Folder structure

```text
/TallyDime-Token/
  00-Governance/
     00-Name-and-Identity-Approval.docx
     01-Decision-Log.xlsx
     02-Repository-Connections.md
     EXC-001-mainnet-blockers.md
  01-Legal-and-Sharia/
     01-Legal-Review-Memo.docx
     02-Sharia-Review-Checklist.docx
     03-Prohibited-Use-Policy.docx
     04-Fiat-OnOffRamp-Licensing.docx
  02-Token-Design/
     01-Token-Specification.docx
     02-Tokenomics-and-Allocation.xlsx
     03-Smart-Contract-Architecture.docx
  03-Security/
     01-Security-and-Audit-Checklist.xlsx
     02-Treasury-Multisig-Timelock-Policy.docx
     03-Incident-Response-Runbook.docx
  04-Market/
     01-Top-10-Competitor-Gap-Analysis.xlsx
     02-Lure-in-and-Positioning.docx
  05-Launch/
     01-Launch-Readiness-Checklist.xlsx
     02-Exchange-Listing-Factsheet.docx   (states listing is separate/non-guaranteed)
     03-Communications-and-Disclaimers.docx
```

## Recommended metadata columns

| Column | Type | Values / notes |
|---|---|---|
| `Workstream` | Choice | Governance, Legal & Sharia, Token Design, Security, Market, Launch |
| `DocumentOwner` | Person | Assigned reviewer |
| `Status` | Choice | Draft, In Review, Approved, Blocked, Superseded |
| `ReviewGate` | Choice | G0–G12 (from master standard kit) |
| `ShariaReviewed` | Yes/No | Required before launch for legal/token/security docs |
| `LegalReviewed` | Yes/No | Required before launch |
| `DueDate` | Date | |
| `ResponseRequired` | Yes/No | Drives "respond on each" |
| `ResponseStatus` | Choice | Open, Responded, Accepted, Rejected, Needs Info |
| `ResponseNotes` | Multiple lines of text | Reviewer's response |
| `SourceRepo` | Hyperlink | `teamdefactopk/tallydime-token` path |

## "Respond on each" template

For every document row in the Excel tracker, the reviewer fills:

| Field | Instruction |
|---|---|
| `Item ID` | Stable ID (e.g. `LEG-01`, `SEC-04`) |
| `Document` | Link to SharePoint file |
| `Question / Decision required` | One concrete ask |
| `Owner` | Assigned person |
| `Response` | Approve / Reject / Needs change + reason |
| `Evidence` | Link to legal opinion, fatwa, audit report, or config |
| `Gate` | G0–G12 |
| `Target date` | Date |
| `Status` | Open → Responded → Closed |

## Excel workbook companion
The generated workbook `TallyDime_Launch_Compliance_Workbook.xlsx` (attached to Release `v0.1.0`; regenerated with `scripts/build_workbook.py`) mirrors the above sheets:
1. `Identity_and_Decisions`
2. `Repo_Connections`
3. `Compliance_and_Sharia`
4. `Tokenomics`
5. `Security_Checklist`
6. `Competitor_Gap_Top10`
7. `SharePoint_Tracker`
8. `Launch_Readiness`
9. `Exceptions` — `EXC-001`, recorded by **Tauseef Ahmed** (2027-01-01)

Each sheet includes a `Response / Status` column so reviewers can respond on each row.
