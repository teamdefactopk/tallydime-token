# Web development and content administration

This companion applies to public content sites under the Unified Tech Stack standard. Keep the selected edition, hosting limits and security rules. API-only and static projects record applicability. Document exceptions with an owner and review date. These controls do not authorize a deployment.

## WEB-01 · Define ownership before building

Inventory routes, languages, redirects, files, search surfaces and integrations. Map every visible page section to its editing screen, validation, preview and authorized publisher. Identify fixed functional controls and explain exclusions. Agree on layouts, responsive states and approval gates. Use real representative content and keep a reversible migration manifest.

## WEB-02 · Editorial independence

Provide constrained templates and typed blocks for ordinary changes. Editors can create, preview at phone, tablet and desktop widths, duplicate, reorder, hide, schedule, archive and restore. Draft edits must preserve live content. Handle stale writes. Cover navigation, nested menus, mobile, header, footer, calls to action, banners, media and legal pages. Include keyboard alternatives to drag, reduced motion, descriptive alternatives, empty states and validation feedback. Aim for WCAG 2.2 AA. Never execute stored templates or scripts.

## WEB-03 · Domain content and assets

Support relevant collections including articles, projects, people, testimonials, references, FAQs and service or product families. Separate models, units, specifications, galleries and local documents from presentation. Preserve stable identifiers. Track provenance, verification date, publication rights and file checksums. Validate uploads by content, size and type, isolate storage, re-encode images, scan files and enforce download policy. Inventory references before removal. Validate bulk changes before transactional import. Offer export and recovery.

## WEB-04 · Staff controls

Use authenticated, least-privilege author, publisher, inbox and administrative responsibilities. Enforce access on every request, including previews and files. Record actor, time, target and outcome without secrets. Prevent final administrator lockout. Show role-appropriate metrics, recent changes, enquiries, pending reviews and actionable issues. Minimize personal information and set retention. Test CSRF, access denial, session revocation and rollback.

## WEB-05 · Search and answer engines

Provide editable titles, descriptions, stable paths, redirects, canonical URLs, indexing controls, social previews, image alternatives, crawl rules and automatically updated sitemaps. Detect duplicate metadata and broken internal links. Validate structured data against visible facts. Use accurate organization, local business, product, breadcrumb and article data as applicable. Supply concise factual answers, comparison tables, sources and review dates. Keep private content out of indexes and optional machine-readable summaries. Distinguish observed referrals from attribution. Never guarantee rankings or AI citations.

## WEB-06 · Integrations

Make analytics, search reporting and AI opt-in. Keep tokens server-side and limit scopes, spend, inputs and retention. Respect consent. Treat model output as untrusted draft content. Require human verification of claims, prohibit invented specifications and isolate unpublished or personal data. Test unavailable providers, timeouts and redaction. Document setup, disconnection and fallback behavior.

## WEB-07 · Release evidence

Provide an acceptance matrix with route, role, action, expected result, actual evidence and gaps. Test create through publish and rollback, schedule boundaries, staff permissions, unsafe input rejection, media integrity, SEO output, performance, accessibility, responsive navigation and representative database queries. Run the existing CI gates and verify restore on staging. Record unresolved approvals, secrets and external service checks separately. Passing CI alone never grants release approval.

## WEB-08 · Host separation and abuse prevention

Define the canonical HTTPS host, enforce trusted hosts and proxy boundaries, and handle redirects without leaking credentials or private paths. Expose only public assets and the application entry point. Isolate hosting control panels, deployment credentials, writable directories and databases from application processes. Protect privileged access with MFA and restricted networks where supported. Use secure cookies, output escaping, CSRF protection, least-privilege roles and encrypted sensitive records. Document key custody, rotation, recovery and backup tests.

Use layered controls for automated and AI-assisted abuse. Validate bot challenges server-side, including hostname and action. Limit volume across sources and recipients, monitor false positives, reject replay and prevent mail relay. Confirm a fixed recipient, authenticated mail transport, SPF, DKIM and DMARC. Test with simulated delivery. Keep AI tools separate from publishing, credentials and the inbox. Validate generated output as untrusted data. A crawler directive never replaces access control.

Audit locked production dependencies against current advisories in CI. Inventory third-party browser bundles, runtime and hosting software separately. Record the scope, date, evidence, affected versions, approved remediation and retest. Do not infer server safety from application CI.

## WEB-09 · Delivery and performance

Set measurable route budgets for the homepage, long listing, largest detail page, enquiry form and editor. Use compressed images, thumbnails, appropriate dimensions, local assets, below-fold lazy loading, compression and cache validation. Exclude authenticated, preview and form responses from shared caches. Check every published route, canonical URL, internal destination and downloadable file. Measure actual transferred bytes and mobile layout. After launch track field p75 LCP ≤2.5 s, INP ≤200 ms and CLS ≤0.1 where representative data exists. Label local measurements separately. Keep site-specific domains, secrets and customer content out of reusable templates.
