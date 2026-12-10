# API Report Card: Intuit QuickBooks Online Accounting API

**Published score: 90 / 100 (A−).** All three independent grading runs reached 90 (A−). They agreed on 27 of 28 checks and on all 18 checklist items. The one split (C2.7) was resolved against the frozen evidence, and its alternate mark doesn't change the score.

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`). All three runs were launched with effort set to high. Run 1 reported that it saw a low effort setting. Runs 2 and 3 said they could not confirm their own setting. The effort was set at launch and couldn't be checked independently afterward, so this is recorded here rather than assumed.
- Date run: evidence session 2026-11-30; grading runs 1–3 and reconciliation 2026-12-02
- Provisional evidence-packet version or ID: QBO-2026-11-30-P1
- Final evidence-packet version or ID: QBO-2026-11-30-F1 (frozen 2026-11-30)
- Evidence-discovery mode: tool-enabled discovery (evidence session); supplied final packet (grading runs)
- Evidence tier: baseline verified
- Credential: production OAuth 2.0 grant for the operator's own QuickBooks Online company (scope `com.intuit.quickbooks.accounting`, read and write), used by the tester for read calls only. It does not appear in the packet or this report.
- Minimum live-test battery: complete (steps 1–5)
- Live tests performed (tester, 2026-11-30 23:39 UTC, `minorversion=75`):
  - Authenticate (CompanyInfo read)
  - Account `COUNT(*)` plus three pages with `ORDERBY Id STARTPOSITION/MAXRESULTS`
  - Invoice typing sample
  - `Metadata.LastUpdatedTime` filtered query vs unfiltered count
  - CDC across Invoice, Customer and Account
  - Nonexistent ID, invalid query, deliberately invalid token
  - Header observation on all 12 HTTP calls
- Documentation-graded checks: C1.2, C1.3, C2.4, C2.8, C2.9, plus C3.1–C3.4 (no credential-settings screenshot was attached)
- Checks applicable: 28 of 28 (no N-A, no unverified)

## Final evidence packet manifest
All entries are **Documented** unless labeled otherwise, as recorded in the frozen packet.
- developer.intuit.com/llms.txt (166 KB API index) and /llms-full.txt (29.8 MB corpus), retrieved 2026-11-30. 52 QBO pages were extracted, including:
  - learn/: limits-and-throttles, premium-apis, scopes, rest-api-features, learn-basic-field-definitions
  - learn/explore-the-quickbooks-online-api/: data-queries, batch, change-data-capture, minor-versions
  - get-started/: partner-faq, get-client-id-and-client-secret, mcp-connector/*
  - develop/: authentication-and-authorization/oauth-2.0; webhooks/{configure-webhooks, data-objects, best-practices}; troubleshooting/{error-codes, handling-common-errors, api-status}; sandboxes/*; sdks-and-samples*
  - release-notes/{general-release-notes, platform-release-notes}; legal-agreements/intuit-terms-of-service-for-intuit-developer-services
- API Explorer entity pages (client-rendered, read in a browser 2026-11-30): invoice, account, journalentry, bill, billpayment, payment, customer, vendor, deposit, purchase, transfer, class, department, attachable, budget
- status.developer.intuit.com and /history (2026-11-30)
- github.com/intuit/quickbooks-online-mcp-server (README) and the Intuit Developer Blog post "Experiment with Intuit's local MCP Server (Early Preview)" (blogs.intuit.com/?p=35282)
- **Live-tested:** `packet/live-tests.json` (2026-11-30 23:39 UTC, 13 entries)
- Standard locations checked (2026-11-30):

| Location | quickbooks.intuit.com | www.intuit.com | developer.intuit.com |
|---|---|---|---|
| /llms.txt | no response to scripted client | 200 (corporate/marketing) | **200, 166 KB, API index** |
| /llms-full.txt | no response | 400 | **200, 29.8 MB corpus** |
| /openapi.json, /openapi.yaml, /swagger.json | no response | 400 | 404 |
| /sitemap.xml | no response | 200 | 404 |
| /changelog, /release-notes | no response | 403 / 404 | 404 (release notes are at /quickbooks-online/docs/release-notes) |
| /.well-known/api-catalog | no response | 403 | 404 |
| status page | — | status.intuit.com 200 | **status.developer.intuit.com 200** |
| MCP | Intuit Developer Plugin (onboarding and docs search); github.com/intuit/quickbooks-online-mcp-server (data, local stdio, Early Preview). MCP spec version not stated in either source. | | |

- Documentation-home sequence: step 1 (vendor pointers) succeeded: quickbooks.intuit.com → Partners → "For developers" → developer.intuit.com (2026-11-30). The step 3 searches were also run.

## Evidence-amendment log
- Controlled verification pass (2026-11-30) covered C2.2, C2.3, C2.5, C2.7, C2.10, C3.1, C3.2, C5.1, C5.2 and checklist items O5, L1, L2. No new sources were added and no marks changed.
- Nothing was added during grading. All three runs read only the methodology and the frozen packet file. They did no discovery, made no API calls, and did not open the packet's sub-files (`packet/sections/`, `live-tests.json`, and the others). They relied on the observations transcribed in the main packet file.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-30
- Runs 1–3 (PLM; this prompt and the frozen packet only; no vendor-specific guidance): 2026-12-02, run at the same time as three separate agents. Each was told only which run it was and to grade once.
- Run results: run 1 **90 (A−)**; run 2 **90 (A−)**; run 3 **90 (A−)**
- Check-level agreement: **27 of 28** checks unanimous. All 18 checklist-item scores were unanimous, so C1.1–C1.3 percentages and capability coverage also match.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| C2.7 Bulk or incremental export | partial | partial | yes | **partial** | The frozen packet documents CDC as the sync mechanism (change-data-capture), but CDC is limited to 30 days and 1,000 objects, so it can't pull a full dataset on its own. A full pull uses the standard paginated query endpoints, and the packet shows no dedicated bulk or export job. That matches the partial definition exactly: "incremental sync is possible on standard list endpoints but there is no dedicated bulk/export path." Run 3 relied on `LastUpdatedTime` filtering plus paging, but the packet supports that route by a live test only (3a); it doesn't cite documentation presenting it as a sync method. The yes clause requires *documented* incremental sync. |

- Score effect of the split: with C2.7 at yes, the placement share is 18.5 / 22 = 84.09%, giving 80 + round(7.57) = 88 (B+), then **90 (A−)** after the MCP step. The published score is the same either way.
- Unanimous marks that all three runs flagged as possible alternates (recorded for transparency, not disagreements):
  - C4.3 yes (alternate partial), C3.2 partial (alternate no), C2.3 partial (alternate no): none changes the score (still 87 → 90).
  - **C5.1 partial (alternate no):** this is the only alternate that would move the score. All three runs marked partial because production keys need questionnaire approval but are not hand-provisioned by Intuit. If it were no, gate 1 would allow C: 70 + round(9 × 0.818) = 77 (C+), then **80 (B−)** after the MCP step.
- Unresolved disagreements: none

## API eligibility
- Qualifying API: yes
- Interface label: none
- API operator: Intuit Inc. [Documented: developer.intuit.com/quickbooks-online/docs/learn/explore-the-quickbooks-online-api]
- Access or credential issuer: the Intuit OAuth 2.0 server. A developer creates an app on the Intuit Developer Portal, and a QBO admin authorizes it. [Documented: develop/authentication-and-authorization/oauth-2.0; get-started/get-client-id-and-client-secret]
- Eligibility basis: a REST API at `quickbooks.api.intuit.com/v3/company/{realmId}` exposes QBO accounting entities, and the live battery authenticated and read company data. [Documented: learn/rest-api-features; Live-tested: call 1]

## Context
- Product type: Corporate accounting
- What the API is for: reading and writing a QuickBooks Online company's books. Its core objects are the chart of accounts, journal entries, invoices, bills, bank transactions (Deposit, Purchase, Transfer), customers and vendors, payments and bill payments, reports, and classes and departments. Its core workflows are posting journal entries, creating invoices and bills, and recording payments.

## Provider and property-management fit
- What this product is: general small-business accounting software (general ledger, invoicing, bills, reports). [Documented: learn/learn-quickbooks-online-basics]
- Bank status: N-A. This is accounting software, not an account provider.
- Who provides any bank account or regulated banking service: N-A for the Accounting API. QuickBooks Payments is a separate API and was not graded.
- What the customer actually receives: a cloud general ledger and accounting records for the operator's own company.
- Property-management fit: **general-purpose**. No dedicated property-management offering or PM workflows were found. [Documented: industry-fit search of developer.intuit.com/llms.txt, 2026-11-30]
- Documented PM-specific workflows: none found
- Trust or fiduciary workflow support: **not documented**. Nothing in the reviewed materials connects the API to trust, client-fund, security-deposit or escrow accounting.
- Operational role and dependencies: the corporate general ledger for the management company itself. A PMS is still needed for property-level and trust accounting.

## Coverage classification (fixed before inspection)
- Checklist: Corporate accounting published list, no deviation
- Size (re-added from the item rows with code; matches the packet's stated totals): 18 items, weight 42 (objects 11 / 25 · workflows 3 / 9 · lifecycle actions 4 / 8)
- One missing critical item = 3 ÷ 42 = **7.14%** of capability coverage

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| Chart of accounts | object | critical | 3 | present (Account create/read/query/update; archive via `Active=false`) | 1.0 |
| Journal entries | object | critical | 3 | present (create/read/query/update/delete) | 1.0 |
| Invoices | object | critical | 3 | present (create/read/query/update/delete/void/send/PDF) | 1.0 |
| Bills | object | critical | 3 | present (create/read/query/update/delete) | 1.0 |
| Bank transactions and reconciliation | object | critical | 3 | partial: Deposit, Purchase and Transfer have full create/read/update/delete; the reference shows no reconciliation object or field | 0.5 |
| Contacts (customers and vendors) | object | important | 2 | present | 1.0 |
| Payments | object | important | 2 | present (Payment; BillPayment including void) | 1.0 |
| Financial reports | object | important | 2 | present (P&L, BalanceSheet, GL, TrialBalance, aging; read-only by nature) | 1.0 |
| Tracking categories or classes | object | important | 2 | present (Class, Department) | 1.0 |
| Attachments | object | optional | 1 | present (Attachable upload/download/delete) | 1.0 |
| Budgets | object | optional | 1 | present | 1.0 |
| Post a journal entry | workflow | critical | 3 | present | 1.0 |
| Create invoices and bills | workflow | critical | 3 | present | 1.0 |
| Record payments | workflow | critical | 3 | present | 1.0 |
| Void or reverse an invoice, bill, or journal entry | lifecycle | critical | 3 | partial: invoice void is documented; bill and journal entry offer delete only | 0.5 |
| Reconcile and unreconcile | lifecycle | important | 2 | absent from published docs | 0.0 |
| Archive a contact or account | lifecycle | important | 2 | present (`Active=false`) | 1.0 |
| Delete attachments | lifecycle | optional | 1 | present | 1.0 |

## Functional coverage map
- Core objects:
  - Present: chart of accounts, journal entries, invoices, bills (critical, 3 each); contacts, payments, financial reports, classes (important, 2 each); attachments, budgets (optional, 1 each).
  - Partial: bank transactions and reconciliation (critical, 3). Transactions are present; reconciliation is absent.
- Primary operational workflows: post a journal entry, create invoices and bills, record payments. All present.
- Lifecycle actions:
  - Void or reverse (critical, 3): partial (invoice only)
  - Reconcile and unreconcile (important, 2): absent
  - Archive a contact or account (important, 2): present
  - Delete attachments (optional, 1): present

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: **94.0%** (23.5 / 25) [Documented: API Explorer entity pages listed above]
- C1.2 Write coverage: **100%** (9 / 9) [Documented: journalentry, invoice, bill, payment, billpayment "Create a …" operations]
- C1.3 Lifecycle coverage: **56.25%** (4.5 / 8) [Documented: invoice "Void an invoice"; bill and journalentry operation lists show no void; account "set the Active attribute to false"; attachable "Delete an attachable"]
- C1.4 Change notification: **yes**. Webhooks cover Account, JournalEntry, Invoice (including Void), Bill, Deposit, Purchase, Transfer, Customer, Vendor, Payment, BillPayment, Class and Department. CDC and `LastUpdatedTime` polling back them up. [Documented: develop/webhooks/configure-webhooks, Step 3 table; Live-tested: calls 3a, 3c]
  - The runs weighted state changes slightly differently (the tester's 92.9%; runs 1–3 between 86.5% and 90.5%). Every variant clears the 0.85 threshold, and all three runs marked yes.

Gate 2 math: capability coverage = 37.0 ÷ 42 = **88.10%** over weight 42; write coverage 100%; C1.4 yes; critical item scored 0: none; unverified weight 0%; gate 2 allows **A**; verification coverage = 100%

What this means for you: everything your management company's own books run on can be read and written: invoices, bills, journal entries, payments, the chart of accounts, classes, budgets and attachments, plus read-only financial reports. The published documentation shows no way to reconcile a bank account, or to void a bill or reverse a journal entry other than by deleting it.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 yes.** REST with JSON: GET reads, POST creates and updates, `?operation=delete`. [Documented: learn/rest-api-features, URI table]
- **C2.2 partial.** IDs and SyncToken are consistently strings and booleans stay booleans (Live-tested 2b). Money is documented as `BigDecimal` but came back as bare JSON numbers, mixing int and float for `TotalAmt` and `Balance` (Live-tested 2d). That is not integer minor units or decimal strings with a documented scale, and floating-point money on core fields caps the check at partial. [Documented: invoice reference, `TotalAmt BigDecimal`]
- **C2.3 partial.** Errors carry a stable numeric `code`, `Message`, `Detail`, `type` and correct 4xx status (Live-tested 4a/4b/4c). Limitations: [Documented: develop/troubleshooting/error-codes]
  - The shape varies: `Fault.Error[].code` on a 400, but lowercase `fault.error[].code` in a different envelope on a 401.
  - A nonexistent ID returned 400 / code 610 with a misleading "made inactive" detail rather than 404.
  - The docs say an HTTP 200 "may contain a `<Fault>` element".
- **C2.4 yes.** The `requestid` query parameter "guarantees idempotence" for writes; error 600 flags a duplicate request ID. [Documented: learn/learn-basic-field-definitions §Request ID]
- **C2.5 partial.** 429 is documented with explicit backoff ("wait 60 seconds"), but no rate-limit header appeared on any ordinary read and no 429 was met. Evidence parity caps the mark at partial. [Documented: learn/limits-and-throttles; Live-tested: all 12 HTTP calls]
- **C2.6 yes.** `STARTPOSITION`/`MAXRESULTS` (max 1,000), `ORDERBY` and a `COUNT(*)` total. Three Id-ordered pages were contiguous and monotonic, with 0 duplicates against a total of 362. [Documented: data-queries §Pagination; Live-tested 2a–2c]
- **C2.7 partial** (runs split 2–1; resolved above). Incremental sync is possible through multi-entity CDC and a `LastUpdatedTime` filter plus pagination (Live-tested 3a, 3c). CDC is limited to 30 days and 1,000 objects, there is no dedicated bulk or export job, and Batch only groups up to 30 operations. [Documented: change-data-capture; batch]
- **C2.8 yes.** HMAC-SHA256 `intuit-signature` using a verifier token; a documented retry schedule (10s … 6h, then every 6h); a unique event `id`, with guidance to process linearly, avoid double-processing and backfill via CDC. [Documented: develop/webhooks/configure-webhooks Step 5; best-practices]
- **C2.9 yes.** `SyncToken` is required on update; "Attempts to modify an object specifying an older SyncToken fails"; stable error 5010 Stale Object. [Documented: invoice reference, SyncToken; error-codes 5010; handling-common-errors]
- **C2.10 partial.** There is a version identifier (`/v3` path plus a dated `minorversion` parameter). Missing: [Documented: minor-versions; intuit-terms-of-service-for-intuit-developer-services §1.2]
  - No written definition of breaking vs non-breaking changes.
  - No stated minimum deprecation period.
  - Developer Terms §1.2 reserve the right to modify the platform "at any time without notice".
- **C2.11 yes.** `intuit_tid` appeared on 12 of 12 HTTP responses, errors included, and is documented for support use. [Documented: rest-api-features, response headers; Live-tested]
- **C2.12 yes.** Public status page with 60-day uptime per component (QBO API 100%) and full incident history. [Documented: status.developer.intuit.com; /history]

Checks earned: 9.5 of 12 applicable; verification coverage = 100%

What this means for you: the API behaves predictably. Paging is stable, every request has a trace ID, retries can't double-post, and one writer can't silently overwrite another. You won't see rate-limit warnings before a throttle hits, error formats vary a little, and dollar amounts come back as plain numbers. There's no one-shot export, so a full sync means paging through records or using the 30-day change feed.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 no.** The only accounting scope, `com.intuit.quickbooks.accounting`, grants read and update. The docs show no read-only accounting scope. [Documented: learn/scopes]
- **C3.2 partial.** Scopes separate products (Accounting vs Payments vs OpenID, plus a read-only custom-field-definitions GraphQL scope), but there is no resource- or action-level scoping within accounting. [Documented: learn/scopes]
- **C3.3 yes.** Multiple apps per workspace, each with its own development and production credentials and its own OAuth grants. [Documented: get-client-id-and-client-secret; partner-faq "multiple production apps within one workspace"]
- **C3.4 yes.** Self-serve token revocation endpoint; users can disconnect apps; refresh tokens can be reissued programmatically. [Documented: oauth-2.0, Step 16 "Revoke access tokens"]
- **C3.5 yes.** A sandbox company is provisioned automatically, with separate development keys and isolated data. Sandbox calls aren't metered. [Documented: develop/sandboxes/manage-your-sandboxes; partner-faq]
- **C3.6 yes.** OAuth 2.0 authorization-code flow with scopes and operator-revocable grants, available to any developer account. [Documented: develop/authentication-and-authorization/oauth-2.0]

Checks earned: 4.5 of 6 applicable; verification coverage = 100%

What this means for you: you can test safely in a free sandbox and connect tools without sharing a password. But any app or AI agent you connect gets full read **and write** access to your books. The published documentation shows no read-only option.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 yes.** The per-entity API Explorer documents every attribute, required fields, request URL, request body and response for each operation, alongside guides for auth, queries and errors. It is client-rendered but publicly readable. [Documented: API Explorer entity pages; get-started/create-a-request]
- **C4.2 yes.** Official SDKs (Java, .NET, PHP) cover core operations, and Intuit's own MCP server performs core reads and writes (create/get/update/delete/search on about 29 entities). No official OpenAPI spec was found. [Documented: develop/sdks-and-samples*; github.com/intuit/quickbooks-online-mcp-server]
- **C4.3 yes.** The public `llms.txt` and `llms-full.txt` cover the QBO guides (auth, queries, CDC, webhooks, errors, limits) but not the per-entity reference. The official Intuit Developer Plugin, a docs-search MCP, documents `intuit_quickbooks_api_describe`, which returns "full schema, parameters, scopes, and example cURL for a specific endpoint". Together they represent the API comprehensively. [Documented: developer.intuit.com/llms.txt; get-started/mcp-connector/mcp-capabilities]
- **C4.4 yes.** Monthly general release notes run through November 2026 and include API changes (Sales Order API Sep 2026, delete Sales Order Oct 2026, GraphQL limits Sep 2026). The separate platform-release-notes page stops at December 2023. [Documented: release-notes/general-release-notes]
- AI agent path: official MCP (read-write; local stdio; "Early Preview") plus an official docs-search and onboarding MCP plugin; official SDKs; no OpenAPI specification. MCP standard version checked: not stated in either first-party source. [github.com/intuit/quickbooks-online-mcp-server; Intuit Developer Blog p=35282; get-started/mcp-connector/*]

Checks earned: 4 of 4 applicable; verification coverage = 100%

What this means for you: an AI coding tool can learn this API well. There's a full reference, an AI-readable documentation corpus, official code libraries, and Intuit's own MCP servers. The one gap is that there's no downloadable OpenAPI file.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 partial.** Development keys are self-serve. Production keys appear "only after completing the Production Key questionnaire and its approval". That is an approval step, but Intuit doesn't hand-provision the keys. [Documented: get-started/get-client-id-and-client-secret; partner-faq "Intuit-approved app assessment questionnaire"]
- **C5.2 partial.** The free Builder tier has unmetered writes ("Core") and 500,000 reads a month ("CorePlus"), after which calls are blocked. The Projects, Custom Fields, Sales Order, Sales Tax and Payroll Compensation APIs require paid Silver, Gold or Platinum tiers. [Documented: partner-faq §Fees; learn/premium-apis; learn/limits-and-throttles]

Gate 1 allows: **B** (both partial, neither no); verification coverage = 100%

What this means for you: you can build on your own books without paying Intuit, and 500,000 reads a month is plenty for one management company. To go live you fill out a production-access questionnaire and wait for approval, and a few newer APIs are paid-tier only.

## Grade
- Gate 1, open access: allows **B** (C5.1 partial, C5.2 partial)
- Gate 2, documented capability: allows **A** (capability coverage 88.10%, write coverage 100%, C1.4 yes, no critical item at 0)
- Letter from the gates: **B**; binding gate: **gate 1**
- Placement share: 18.0 of 22 Category 2–4 checks = 81.82% (Category 2: 9.5 / 12; Category 3: 4.5 / 6; Category 4: 4 / 4)
- Score math (computed with code): 80 + round(9 × 0.818182 = 7.364) = **87 (B+)**
- Official MCP server (one-step bump): yes. Intuit's vendor-maintained `quickbooks-online-mcp-server` reads and writes company data. [Documented: github.com/intuit/quickbooks-online-mcp-server; Intuit Developer Blog p=35282] After the step: B+ → **A−, 90**
- Published numeric score: **90 / 100**
- Letter grade: **A−**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (no group Unable to verify; unverified checklist weight 0%, limit 30%; overall ≥ 80%)
- Partial-result flag: no. Three grading runs are recorded and reconciled.
- Unresolved evaluator disagreements: none. See "Grading runs" for the resolved C2.7 split, and for C5.1, the one unanimous mark whose alternate would lower the score to 80 (B−).

## Good for / Not built for
- Good for: syncing a management company's own invoices, bills, payments, journal entries, chart of accounts and reports into dashboards, automations or AI agents, with change alerts and a free sandbox.
- Not built for: bank reconciliation, read-only or limited-access agents, voiding bills or reversing journal entries other than by deleting them, or property-level and trust accounting.

## Bottom line for a property manager
QuickBooks Online's API is one of the most complete general-ledger APIs available. A property manager can read and write nearly everything in the company's own books, get webhooks when things change, test in a free sandbox, and use Intuit's own MCP server to connect AI agents. Its biggest limitations are access control and reconciliation. Every connected app gets full read-and-write access, and the published documentation shows no read-only option. It also shows no way to reconcile bank accounts, void a bill, or reverse a journal entry other than by deleting it. QuickBooks is general-purpose accounting software, not a bank and not a property-management or trust-accounting system. The documentation describes no security-deposit or trust workflows, so a PMS is still needed for property and trust ledgers. The only real barriers for an operator building their own tools are a production-key questionnaire and the free tier's 500,000 monthly reads.
