# Connected `teamdefactopk` Repositories

All repositories are cloned under `D:\Opencode\CC_PRJ_CRYPTO` and authenticated with the project's fine-grained GitHub PAT (least-privilege, user-managed repository access).

| Repository | Remote | Local path | Status | Role |
|---|---|---|---|---|
| `tallydime-token` | `https://github.com/teamdefactopk/tallydime-token.git` | `CC_PRJ_CRYPTO\tallydime-token` | Public; created & bootstrapped with `master-standard-kit` | Token contract, compliance, Excel/SharePoint documentation pack |
| `commons` | `https://github.com/teamdefactopk/commons.git` | `CC_PRJ_CRYPTO\commons` | Connected (`main`) | Shared building blocks (PHP/Laravel, Python/Django, Flutter). Money as decimal text; interest excluded by design |
| `Switch` | `https://github.com/teamdefactopk/Switch.git` | `CC_PRJ_CRYPTO\Switch` | Connected (`main`) | Systems fabric / operator console and payment/routing integrations; consumer of TallyDime credits |
| `master-standard-kit` | `https://github.com/teamdefactopk/master-standard-kit.git` | `CC_PRJ_CRYPTO\master-standard-kit` | Connected (`main`) | Unified Tech Stack, Cybersecurity & Compliance Standard v2026.10 FINAL; `bootstrap.ps1` applied here |
| `qaasid` | `https://github.com/teamdefactopk/qaasid.git` | `CC_PRJ_CRYPTO\qaasid` | Connected (`main`) | Design phase (G0–G12); no production code before G12 (NN-15) |
| `switchnode` | `https://github.com/teamdefactopk/switchnode.git` | `CC_PRJ_CRYPTO\switchnode` | Connected (`main`) | Owned, authenticated base-node appliance ("box") and local ecosystem runtime; includes digital-currency module (design/pre-G12), offline-first LAN, signed node-to-node sync; runs on `switchos` |
| `switchos` | `https://github.com/teamdefactopk/switchos.git` | `CC_PRJ_CRYPTO\switchos` | Connected (`main`, repo empty at connection) | Lightweight Linux-kernel-based appliance OS image for signed A/B installs (secure boot, disk encryption, cloud-init, k3s-ready); hosts `switchnode`, versioned/released independently |

## Authentication note
- Project-specific `.env` holds the user-approved existing fine-grained PAT plus `GITHUB_REPO` and `GITHUB_REPOS`; `.env` is gitignored.
- The user controls repository access and permissions on the PAT. **Action needed:** add `teamdefactopk/switchnode` and `teamdefactopk/switchos` to the PAT's selected repositories with `Contents: Read and write` (and `Metadata: Read`) so PAT-based operations work there; current clone/remote wiring used `gh` authentication.
- No Gravity Projects are connected.

## Verify connections
```powershell
foreach ($r in @('tallydime-token','commons','Switch','master-standard-kit','qaasid','switchnode','switchos')) {
  git -C "D:\Opencode\CC_PRJ_CRYPTO\$r" remote -v
}
```
