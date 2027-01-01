# Operations Runbook (OPS-DOC-01, DEP-01)

## 1. Install & Deploy
- See `README.md` for prerequisites and one-command setup.
- Production deploys require Release Manager pool approval (`NN-07`).

## 2. Rollback
- One-command rollback to previous signed artifact/digest (`OPS-DEP-06`).

## 3. Backup & Restore
- Managed by Platform/SysAdmin (`NN-14`, `OPS-BAK-01..02`).

## 4. Alerts & Escalation
- SEV1 paging: Primary On-Call (0 min) -> Secondary (5 min) -> Duty IC (10 min) -> CTO (<= 30 min) (`SEC-LOG-05`).
