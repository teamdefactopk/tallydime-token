from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter

OUT = r"D:\Opencode\CC_PRJ_CRYPTO\tallydime-token\docs\TallyDime_Launch_Compliance_Workbook.xlsx"

wb = Workbook()
FONT = "Arial"
HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_FONT = Font(name=FONT, size=11, bold=True, color="FFFFFF")
TITLE_FONT = Font(name=FONT, size=14, bold=True, color="1F4E78")
BODY_FONT = Font(name=FONT, size=10)
INPUT_FONT = Font(name=FONT, size=10, color="0000FF")
KEY_FILL = PatternFill("solid", fgColor="FFFF00")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def setup(ws, title, headers, widths, freeze="A4"):
    ws["A1"] = title
    ws["A1"].font = TITLE_FONT
    ws["A2"] = "Legend: blue text = editable input / assumption; yellow fill = key assumption or reviewer action; black = formula. Fill 'Response / Status' on each row."
    ws["A2"].font = Font(name=FONT, size=9, italic=True, color="595959")
    for i, h in enumerate(headers, 1):
        c = ws.cell(row=3, column=i, value=h)
        c.fill = HEADER_FILL
        c.font = HEADER_FONT
        c.alignment = Alignment(vertical="center", wrap_text=True)
        c.border = BORDER
        ws.column_dimensions[get_column_letter(i)].width = widths[i - 1]
    ws.row_dimensions[3].height = 30
    ws.freeze_panes = freeze


def body(ws, row, values, input_cols=(), wrap=True):
    for i, v in enumerate(values, 1):
        c = ws.cell(row=row, column=i, value=v)
        c.font = INPUT_FONT if i in input_cols else BODY_FONT
        c.alignment = Alignment(vertical="top", wrap_text=wrap)
        c.border = BORDER
        if i in input_cols:
            c.fill = KEY_FILL


# 1. Identity_and_Decisions
ws = wb.active
ws.title = "Identity_and_Decisions"
setup(ws, "TallyDime (TLDIME) - Identity & Approvals",
      ["ID", "Item", "Decision / Value", "Basis or Source", "Owner", "Response / Status"],
      [10, 34, 46, 50, 18, 22])
rows = [
    ("ID-01", "Brand name", "TallyDime", "User approved 2027-01-01; two common English words, easy spelling", "Owner", "Approved"),
    ("ID-02", "Ticker", "TLDIME", "Screened clean vs CoinGecko/Binance/Nasdaq+OTC+RWA/web", "Owner", "Approved"),
    ("ID-03", "Chain / standard", "BNB Smart Chain (chainId 56) / BEP-20", "Approved model: low fees, broad wallet support", "Tech", "Approved"),
    ("ID-04", "Model", "Two-layer utility/payment credit + regulated spot on/off-ramp", "User approved 'use what you recommended'", "Owner", "Approved"),
    ("ID-05", "Legal status", "NOT legal tender, NOT deposit, NOT fiat, NOT investment", "Compliance control; displayed in all materials", "Legal", "Open"),
    ("ID-06", "Repo visibility", "Public (teamdefactopk/tallydime-token)", "User approved 2027-01-01", "Owner", "Approved"),
    ("ID-07", "GitHub auth", "Existing user-managed fine-grained PAT in gitignored .env", "User approved; user adds repos/permissions on PAT", "Owner", "Approved"),
    ("ID-08", "Connected repos", "commons, Switch, master-standard-kit, qaasid, switchnode, switchos", "Wired integration documented in docs/integration.md and repos.json", "Tech", "Approved"),
    ("ID-09", "Name rejected: Mizen", "Hard conflict: EU halal neobank (mizen.eu) + MIZEN Ethereum token", "Same-sector brand/token collision; do not use", "Owner", "Rejected"),
    ("ID-10", "Exchange listing", "Separate, non-guaranteed; official channels only", "BNB Chain deployment does not imply Binance listing", "Owner", "Not started"),
    ("ID-11", "Exception EXC-001", "Pre-mainnet blockers exception recorded by Tauseef Ahmed (2027-01-01)", "docs/approvals/EXC-001-mainnet-blockers.md; design/documentation only, NOT mainnet approval", "Tauseef Ahmed", "Logged"),
]
for r, row in enumerate(rows, 4):
    body(ws, r, row, input_cols=(6,))

# 2. Repo_Connections
ws = wb.create_sheet("Repo_Connections")
setup(ws, "Connected teamdefactopk Repositories",
      ["Repo", "Visibility", "Local Path", "Role", "Integration", "Response / Status"],
      [34, 12, 36, 52, 36, 22])
repos = [
    ("teamdefactopk/tallydime-token", "Public", "CC_PRJ_CRYPTO\\tallydime-token", "Token contract, compliance and launch documentation", "Primary", "Connected"),
    ("teamdefactopk/commons", "Private", "CC_PRJ_CRYPTO\\commons", "Shared building blocks; decimal-text money, no interest", "Wired (rules/manifest)", "Connected"),
    ("teamdefactopk/Switch", "Private", "CC_PRJ_CRYPTO\\Switch", "Payment/routing app consuming TallyDime credits", "Wired (settlement spec)", "Connected"),
    ("teamdefactopk/master-standard-kit", "Private", "CC_PRJ_CRYPTO\\master-standard-kit", "Standard v2026.10 FINAL; bootstrap applied", "Wired (enforced)", "Connected"),
    ("teamdefactopk/qaasid", "Private", "CC_PRJ_CRYPTO\\qaasid", "Design phase G0-G12; no production code before G12", "Cloned / gate-aligned", "Connected"),
    ("teamdefactopk/switchnode", "Private", "CC_PRJ_CRYPTO\\switchnode", "Owned authenticated node appliance / local ecosystem runtime; digital-currency module candidate (pre-G12)", "Wired (module spec)", "Connected"),
    ("teamdefactopk/switchos", "Private", "CC_PRJ_CRYPTO\\switchos", "Signed Linux appliance OS image hosting switchnode; released independently (empty at connection)", "Wired (host target)", "Connected"),
]
for r, row in enumerate(repos, 4):
    body(ws, r, row, input_cols=(6,))

# 3. Compliance_and_Sharia
ws = wb.create_sheet("Compliance_and_Sharia")
setup(ws, "Legal & Sharia-conscious Compliance Controls",
      ["ID", "Control", "Requirement", "Category", "Evidence Needed", "Response / Status"],
      [10, 30, 60, 20, 40, 22])
comp = [
    ("CMP-01", "Non-legal-tender", "State clearly that TallyDime is a utility/payment credit, not money or legal tender", "Legal", "Terms, whitepaper, UI copy", "Open"),
    ("CMP-02", "Licensed fiat interface", "Fiat conversion only via licensed KYC/AML partner or licensed entity", "Legal", "Partner agreement, licence number", "Blocked"),
    ("CMP-03", "Spot settlement (sarf)", "Immediate spot delivery on fiat/crypto conversion; no deferral, forwards, or leverage", "Sharia + Legal", "Partner settlement spec", "Blocked"),
    ("CMP-04", "No riba", "No interest, yield, staking rewards, lending, or interest-bearing balances", "Sharia", "Contract + product review", "Draft"),
    ("CMP-05", "No maysir", "No gambling, lotteries, prediction markets, or speculative products", "Sharia", "Prohibited-use policy", "Draft"),
    ("CMP-06", "No gharar", "Fixed verifiable supply, verified source, no hidden mint/admin/fee powers, published terms", "Sharia + Security", "Audit + BscScan verification", "Draft"),
    ("CMP-07", "Halal-only use scope", "Merchant/counterparty screening for prohibited goods/services", "Sharia", "Merchant policy", "Open"),
    ("CMP-08", "Sharia board review", "Qualified review of contract, fees, and on/off-ramp before launch", "Sharia", "Fatwa / approval PDF", "Blocked"),
    ("CMP-09", "Jurisdictional legal opinion", "Legal review in each target market before offering", "Legal", "Legal memo", "Blocked"),
    ("CMP-10", "Name conflict clearance", "Trademark clearance in target classes/jurisdictions before public launch", "Legal", "Trademark search report", "Open"),
    ("CMP-11", "No listing claims", "Never claim or imply a guaranteed Binance/exchange listing", "Comms", "Approved communications", "Approved"),
    ("CMP-12", "Privacy & AML", "KYC/AML, sanctions screening, record retention per applicable law", "Legal", "Compliance manual", "Open"),
]
for r, row in enumerate(comp, 4):
    body(ws, r, row, input_cols=(6,))

# 4. Tokenomics
ws = wb.create_sheet("Tokenomics")
setup(ws, "TLDIME Tokenomics (draft - finalize with legal/Sharia review)",
      ["Parameter / Allocation", "Value", "Unit", "Notes / Assumption", "Status", "Response / Status"],
      [34, 20, 16, 56, 18, 22])
ws["B4"] = 100000000
ws["B4"].font = INPUT_FONT
ws["B4"].fill = KEY_FILL
ws["B4"].number_format = "#,##0"
ws["B4"].comment = Comment("Proposed fixed total supply assumption; confirm before deployment.", "TallyDime")
body(ws, 4, ("Total fixed supply", None, "TLDIME", "Minted once at deployment; no mint function in contract", "Assumption", "Open"))
ws["B4"].number_format = "#,##0"

alloc = [
    ("Ecosystem credits & vouchers", 0.35, "Reserve for in-app credits, discounts, vouchers and subscriptions", "Assumption"),
    ("Liquidity & market making", 0.20, "Initial DEX/CEX liquidity; no guaranteed exchange listing", "Assumption"),
    ("Operations & development", 0.20, "Team, audits, legal, Sharia review, infrastructure", "Assumption"),
    ("Treasury reserve (multisig+timelock)", 0.15, "Long-term ecosystem and partner reserve", "Assumption"),
    ("Advisors & early contributors", 0.10, "Subject to published vesting schedule", "Assumption"),
]
for r, (name, pct, note, status) in enumerate(alloc, 5):
    body(ws, r, (name, pct, "%", note, status, "Open"), input_cols=(2, 6))
    ws.cell(row=r, column=2).number_format = "0.0%"
body(ws, 10, ("Total allocation", "=SUM(B5:B9)", "%", "Must equal 100.0%", "Formula", "Auto"))
ws["B10"].number_format = "0.0%"
body(ws, 11, ("Allocation check", '=IF(ROUND(B10,4)=1,"OK","CHECK")', "", "Validates percentages sum to 100%", "Formula", "Auto"))
body(ws, 12, ("Decimals", 18, "digits", "BEP-20 convention; UI displays 2 decimals", "Spec", "Approved"))
body(ws, 13, ("Transfer fee", 0, "%", "No hidden tax; predictable settlement", "Spec", "Approved"))
body(ws, 14, ("Yield / staking", 0, "%", "Riba-free by construction", "Spec", "Approved"))
for r in (12, 13, 14):
    ws.cell(row=r, column=2).font = INPUT_FONT

# 5. Security_Checklist
ws = wb.create_sheet("Security_Checklist")
setup(ws, "Security & Audit Checklist",
      ["ID", "Control", "Status", "Evidence", "Owner", "Response / Status"],
      [10, 64, 18, 44, 18, 22])
sec = [
    ("SEC-01", "OpenZeppelin ERC20 base; pinned compiler 0.8.24 and dependencies", "Draft", "contracts/TallyDimeToken.sol", "Tech", "Open"),
    ("SEC-02", "Fixed supply; no mint/burn/blacklist/pause/fee setters", "Draft", "contracts/TallyDimeToken.sol", "Tech", "Open"),
    ("SEC-03", "No Ownable / no upgradeable proxy / no hidden admin key", "Draft", "Contract ABI review", "Tech", "Open"),
    ("SEC-04", "Treasury multisig (3/5) + timelock", "Planned", "Deployment record", "Tech", "Open"),
    ("SEC-05", "Independent smart-contract audit before mainnet", "Blocked", "Audit report PDF", "Tech", "Open"),
    ("SEC-06", "Verified source on BscScan", "Blocked", "BscScan link", "Tech", "Open"),
    ("SEC-07", "Automated tests pass (name, symbol, supply, no admin surface)", "Draft", "test/TallyDimeToken.test.js", "Tech", "Open"),
    ("SEC-08", "CI compile + test on push/PR", "Included", ".github/workflows/ci.yml", "Tech", "Open"),
    ("SEC-09", "Static analysis (Slither) + npm audit in CI", "Planned", "CI output", "Tech", "Open"),
    ("SEC-10", "Secrets in gitignored .env only; hardware wallet for deploys", "Enforced", ".gitignore, .env.example", "Tech", "Open"),
    ("SEC-11", "Bug bounty / vulnerability disclosure", "Planned", "SECURITY.md", "Tech", "Open"),
    ("SEC-12", "Incident response runbook", "Planned", "docs/runbook.md", "Tech", "Open"),
    ("SEC-13", "Licensed on/off-ramp KYC/AML + spot settlement", "Blocked", "Partner agreement", "Legal", "Open"),
    ("SEC-14", "Sharia approval of contract, fees, and use policy", "Blocked", "docs/approvals/", "Sharia", "Open"),
    ("SEC-15", "Merchant/counterparty prohibited-use screening", "Planned", "App/ERP policy", "Legal", "Open"),
]
for r, row in enumerate(sec, 4):
    body(ws, r, row, input_cols=(6,))
ws["D21"] = "Open items:"
ws["D21"].font = BODY_FONT
ws["E21"] = '=COUNTIF(F4:F18,"Open")'
ws["E21"].font = Font(name=FONT, size=10, bold=True)
ws["F21"] = '=COUNTIF(F4:F18,"Approved")&" approved / "&COUNTIF(F4:F18,"Open")&" open"'
ws["F21"].font = Font(name=FONT, size=10, bold=True)

# 6. Competitor_Gap_Top10
ws = wb.create_sheet("Competitor_Gap_Top10")
setup(ws, "Top 10 Competitors - Gap & Lure-in Analysis",
      ["#", "Brand", "Category", "Strengths", "Gap (unmet need)", "TallyDime Lure-in", "Response / Status"],
      [6, 24, 24, 40, 46, 50, 20])
comp10 = [
    (1, "Tether (USDT)", "Fiat-pegged stablecoin", "Deep liquidity, global acceptance", "Fiat-backed perception; no app/ERP credit, voucher, discount or halal-use scope", "Non-fiat-pegged, fixed-supply utility credit with halal-only use scope"),
    (2, "USD Coin (USDC)", "Regulated stablecoin", "Compliance posture, transparent reserves", "USD-centric fiat peg; no subscription/voucher/ERP credit layer", "App-native credit unit with vouchers, discounts, ERP reconciliation, spot ramp"),
    (3, "Binance Pay / BNB", "Exchange ecosystem", "Large merchant base, low fees", "Exchange-tied, not neutral; no independent credit ledger", "Neutral brand-independent credit across user's own apps/ERP"),
    (4, "PayPal USD (PYUSD)", "Big-tech stablecoin", "Familiar brand, fiat rails", "USD-pegged; closed ecosystem; no Sharia-conscious framing", "Open BEP-20 credit with explicit halal-use policy and barter support"),
    (5, "Stellar (XLM)", "Cross-border payment network", "Fast, cheap settlement", "Network token, not a consumer credit/voucher product", "Packaged credit product for subscriptions, vouchers, in-app balances"),
    (6, "Ripple (XRP)", "Institutional payment rail", "Fast settlement, bank relationships", "Institutional focus; regulatory overhang; not consumer credits", "Real app/ERP utility and compliance clarity vs bank-rail speculation"),
    (7, "Celo (cUSD / CELO)", "Mobile-first payments", "Mobile-friendly, low fees", "Fiat-pegged stable assets; no dedicated halal/voucher credit", "Mobile-first Riba-free credit with decimal-text ledger"),
    (8, "Alchemy Pay (ACH)", "Fiat-crypto gateway", "Broad fiat on/off-ramp coverage", "Gateway/aggregator; not a branded in-app credit unit", "Licensed partner as Layer 2 while owning customer-facing credit + ERP"),
    (9, "Islamic Coin (ISLM)", "Sharia-branded crypto", "Explicit Islamic identity, Muslim audience", "Islamic-only branding limits 'open to all'; speculative token perception", "Neutral global brand, Muslim-friendly, credit-first with no yield"),
    (10, "Mizen", "French/EU halal neobank", "Certified halal account, EU trust", "Region-limited bank account; name conflict (same-sector EU fintech)", "Differentiated global utility credit; name deliberately avoided"),
]
for r, row in enumerate(comp10, 4):
    body(ws, r, (*row, "Open"), input_cols=(7,))

# 7. SharePoint_Tracker
ws = wb.create_sheet("SharePoint_Tracker")
setup(ws, "SharePoint-Ready Deliverables & 'Respond on Each' Tracker",
      ["Item ID", "Workstream", "Document", "Question / Decision Required", "Owner", "Due Date", "Gate", "Response", "Status"],
      [12, 20, 42, 54, 16, 14, 10, 40, 20])
sp = [
    ("GOV-01", "Governance", "00-Name-and-Identity-Approval.docx", "Confirm TallyDime / TLDIME as final public brand", "Owner", "2027-01-01", "G0", "Approved", "Closed"),
    ("GOV-02", "Governance", "01-Decision-Log.xlsx", "Record all naming and architecture decisions", "Owner", "2027-01-01", "G0", "Recorded in Identity_and_Decisions", "Closed"),
    ("LEG-01", "Legal & Sharia", "01-Legal-Review-Memo.docx", "Approve non-legal-tender positioning and target jurisdictions", "Legal", "", "G3", "", "Open"),
    ("LEG-02", "Legal & Sharia", "02-Sharia-Review-Checklist.docx", "Confirm Riba/Maysir/Gharar controls and halal use scope", "Sharia", "", "G3", "", "Open"),
    ("LEG-03", "Legal & Sharia", "03-Prohibited-Use-Policy.docx", "Approve prohibited merchant/category list", "Sharia", "", "G3", "", "Open"),
    ("LEG-04", "Legal & Sharia", "04-Fiat-OnOffRamp-Licensing.docx", "Select licensed KYC/AML partner and confirm spot settlement", "Legal", "", "G6", "", "Open"),
    ("TOK-01", "Token Design", "01-Token-Specification.docx", "Approve BEP-20 fixed-supply contract spec", "Tech", "", "G6", "Draft in docs/token-spec.md", "In Review"),
    ("TOK-02", "Token Design", "02-Tokenomics-and-Allocation.xlsx", "Approve fixed supply and allocation percentages", "Owner", "", "G6", "Draft in Tokenomics sheet", "In Review"),
    ("SEC-01", "Security", "01-Security-and-Audit-Checklist.xlsx", "Assign audit firm and confirm multisig/timelock signers", "Tech", "", "G9", "", "Open"),
    ("SEC-02", "Security", "02-Treasury-Multisig-Timelock-Policy.docx", "Approve 3/5 signer set and timelock delay", "Tech", "", "G9", "", "Open"),
    ("MKT-01", "Market", "01-Top-10-Competitor-Gap-Analysis.xlsx", "Confirm positioning and lure-in messaging", "Owner", "", "G10", "Draft in Competitor_Gap_Top10", "In Review"),
    ("LNC-01", "Launch", "01-Launch-Readiness-Checklist.xlsx", "Sign off launch gate after legal, Sharia, and audit approvals", "Owner", "", "G12", "", "Blocked"),
    ("LNC-02", "Launch", "02-Exchange-Listing-Factsheet.docx", "Confirm no listing claims in communications", "Owner", "", "G12", "Non-guaranteed disclaimer included", "Closed"),
    ("GOV-03", "Governance", "EXC-001-mainnet-blockers.md", "Record exception by Tauseef Ahmed for pre-mainnet blockers (design work only)", "Tauseef Ahmed", "2027-01-01", "G0", "Logged in Exceptions sheet; does not authorize mainnet", "Logged"),
]
for r, row in enumerate(sp, 4):
    body(ws, r, row, input_cols=(8, 9))
ws["I19"] = '=COUNTIF(I4:I17,"Open")&" open / "&COUNTIF(I4:I17,"Closed")&" closed / "&COUNTIF(I4:I17,"In Review")&" in review / "&COUNTIF(I4:I17,"Logged")&" logged"'
ws["I19"].font = Font(name=FONT, size=10, bold=True)

# 8. Launch_Readiness
ws = wb.create_sheet("Launch_Readiness")
setup(ws, "Launch Readiness Gate (G0-G12)",
      ["Gate", "Milestone", "Owner", "Required Evidence", "Status", "Response / Status"],
      [10, 44, 16, 50, 18, 22])
gates = [
    ("G0", "Name, model and scope approved", "Owner", "Identity_and_Decisions", "Done", "Approved"),
    ("G1", "Repositories connected and standard bootstrapped", "Tech", "Repo_Connections, AGENTS.md", "Done", "Approved"),
    ("G3", "Legal & Sharia review completed", "Legal/Sharia", "Legal memo, Sharia approval", "Pending", "Open"),
    ("G6", "Contract frozen, audited scope defined, tokenomics approved", "Tech/Owner", "Tokenomics, contract spec", "In Progress", "Open"),
    ("G9", "Security audit, multisig + timelock, verified source", "Tech", "Audit PDF, Safe config, BscScan", "Pending", "Open"),
    ("G10", "Apps/ERP integration and prohibited-use controls ready", "Tech/Legal", "Integration spec, merchant policy", "Pending", "Open"),
    ("G12", "Launch decision; no exchange-listing claims", "Owner", "All gates approved", "Blocked", "Open"),
]
for r, row in enumerate(gates, 4):
    body(ws, r, row, input_cols=(6,))
ws["C12"] = "Gates passed:"
ws["C12"].font = Font(name=FONT, size=10, bold=True)
ws["D12"] = '=COUNTIF(E4:E10,"Done")&" / "&COUNTA(E4:E10)'
ws["D12"].font = Font(name=FONT, size=10, bold=True)

# 9. Exceptions
ws = wb.create_sheet("Exceptions")
setup(ws, "Exception Register - EXC-001 (recorded by Tauseef Ahmed)",
      ["Exception ID", "Date", "Recorded By", "Blocker", "Owner", "Gate", "Authorized Scope", "Not Authorized", "Review Date", "Response / Status"],
      [14, 14, 20, 46, 16, 10, 44, 48, 24, 22])
exceptions = [
    ("EXC-001", "2027-01-01", "Tauseef Ahmed", "BLK-01 Jurisdictional legal opinion", "Legal", "G3", "Design/documentation only", "Mainnet deploy, user onboarding, compliance claims", "Before G12", "Logged"),
    ("EXC-001", "2027-01-01", "Tauseef Ahmed", "BLK-02 Qualified Sharia board review", "Sharia", "G3", "Design/documentation only", "Mainnet deploy, Sharia/certified claims", "Before G12", "Logged"),
    ("EXC-001", "2027-01-01", "Tauseef Ahmed", "BLK-03 Trademark clearance", "Legal", "G3", "Design/documentation only", "Public launch / brand claims of clearance", "Before G12", "Logged"),
    ("EXC-001", "2027-01-01", "Tauseef Ahmed", "BLK-04 Independent smart-contract audit", "Tech", "G9", "Local/testnet development and tests", "Mainnet deployment", "Before G12", "Logged"),
    ("EXC-001", "2027-01-01", "Tauseef Ahmed", "BLK-05 Treasury multisig (3/5) + timelock", "Tech", "G9", "Design/documentation only", "Treasury funding or production operations", "Before G12", "Logged"),
    ("EXC-001", "2027-01-01", "Tauseef Ahmed", "BLK-06 Verified BscScan source", "Tech", "G9", "Local/testnet verification", "Mainnet launch claims", "Before G12", "Logged"),
    ("EXC-001", "2027-01-01", "Tauseef Ahmed", "BLK-07 Licensed KYC/AML fiat partner (spot)", "Legal", "G6", "Partner discovery / spec only", "Moving fiat or value, onboarding users/merchants", "Before G12", "Logged"),
]
for r, row in enumerate(exceptions, 4):
    body(ws, r, row, input_cols=(10,))
ws["B13"] = "Scope note:"
ws["B13"].font = Font(name=FONT, size=10, bold=True)
ws["C13"] = "EXC-001 is an owner-requested exception, NOT an approval or waiver of NN rules or external legal/Sharia/audit requirements. See docs/approvals/EXC-001-mainnet-blockers.md."
ws["C13"].font = BODY_FONT

for sheet in wb.worksheets:
    sheet.sheet_view.showGridLines = True

wb.save(OUT)

# Inject cached values for formula cells (LibreOffice unavailable on this host).
# Formulas remain intact; cached values let previewers/pandas read results immediately.
import re, shutil, zipfile
cache = {
    "xl/worksheets/sheet4.xml": {"B10": ("n", "1"), "B11": ("str", "OK")},
    "xl/worksheets/sheet5.xml": {"E21": ("n", "15"), "F21": ("str", "0 approved / 15 open")},
    "xl/worksheets/sheet7.xml": {"I19": ("str", "7 open / 3 closed / 3 in review / 1 logged")},
    "xl/worksheets/sheet8.xml": {"D12": ("str", "2 / 7")},
}
tmp = OUT + ".tmp"
with zipfile.ZipFile(OUT, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename in cache:
            txt = data.decode("utf-8")
            for ref, (typ, val) in cache[item.filename].items():
                pat = r'(<c r="%s"[^>]*>)(<f>.*?</f>)(?:<v\s*/>|<v>.*?</v>)?(</c>)' % ref
                def repl(m):
                    open_tag = m.group(1)
                    if typ == "str":
                        open_tag = re.sub(r'\s*t="[^"]*"', "", open_tag)[:-1] + ' t="str">'
                    return open_tag + m.group(2) + "<v>" + val + "</v>" + m.group(3)
                txt, n = re.subn(pat, repl, txt, count=1)
                assert n == 1, f"Formula cell not found: {item.filename} {ref}"
            data = txt.encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, OUT)
print("Saved (with cached formula values):", OUT)
