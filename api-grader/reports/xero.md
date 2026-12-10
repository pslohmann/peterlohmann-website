# API Report Card: Xero Accounting API — Grade withheld

## Run metadata
- Methodology version: 1.2
- Evaluating model: Claude Opus 5.5 (`claude-opus-5-5`) at high effort, the fixed v1.2 grading model, for all three grading runs
- Date run: 2026-11-30
- Provisional evidence-packet version or ID: XERO-EP-2026-11-30-v0.1
- Final evidence-packet version or ID: XERO-EP-2026-11-30-v1.0 (frozen 2026-11-30 16:11 UTC)
- Evidence-discovery mode: supplied final packet. The grading runs did no discovery, added no sources and made no API calls.
- Assessment tier: **partially verified**
- Reason grade withheld: **battery incomplete.**
  - Missing steps: step 2 (read a core resource and page through it) and step 3 (incremental or filtered query) were not completed. Steps 1, 4 and 5 were only partly completed.
  - Why: the supplied client-credentials token authenticated the app (T01) but was not authorised against any Xero organisation. The token had no `xero_userid` claim (T11), and `/connections` returned 400 (T02). Every organisation-data read returned HTTP 403 with an empty body (T03–T09).
- Credential: one client ID and secret pair (OAuth 2.0 client-credentials grant), used for read calls only. It is not reproduced here.
- Live tests performed by the tester (recorded in the packet, §7):
  - T01 token (200)
  - T02 GET /connections (400)
  - T03 GET /Accounts (403)
  - T04 and T05 GET /Invoices pages 1 and 2 (403)
  - T06 If-Modified-Since (403)
  - T07 Statuses=PAID (403)
  - T08 nonexistent InvoiceID (403)
  - T09 invalid `where` (403)
  - T10 wrong token (401)
  - T11 token-claims check (200)
  - T00, the root check without a credential (401), was part of discovery only.
- Documentation-graded checks: the write-path checks C1.2, C1.3, C2.4, C2.8 and C2.9, plus C1.1, C1.4, C2.2, C2.7, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1 and C5.2. C2.6 also rests on documentation alone, so evidence parity caps it at partial.
- Checks applicable: 28 of 28. None is N-A and none is unverified.

## Final evidence packet manifest
Labels are the packet's own. All sources are dated 2026-11-30.
- **Marketing and developer home** [Documented]
  - S01 xero.com/us
  - S02 xero.com/llms.txt (marketing index)
  - S03 developer.xero.com
- **Accounting API core pages** [Documented]
  - S04 Accounting API overview
  - S05 Requests and responses
  - S06 Response codes
- **Limits, pricing, FAQs and terms** [Documented]
  - S07 OAuth2 limits
  - S08 Developer pricing
  - S09 Pricing and policy FAQ
  - S10 Custom integration FAQ
  - S11 Remote MCP FAQ
  - S12 Granular scopes FAQ
  - S13 Permissions FAQ
  - S14 API updates FAQ
  - S15 OAuth2 FAQ
  - S16 Limits FAQ
  - S17 AI Toolkit FAQ
  - S18 Custom development (Custom Connections pricing)
  - S19 AI toolkit page
  - S20 Developer Platform Terms (updated 4 Dec 2025)
- **Accounting API endpoint pages** [Documented]
  - S21 Types
  - S22 Invoices
  - S23 ManualJournals
  - S24 BankStatements
  - S25 BankTransactions
  - S26 Payments
  - S27 Contacts
  - S28 Accounts
  - S29 Attachments
  - S30 Budgets
  - S31 TrackingCategories
  - S32 Reports
  - S33 Journals
- **Guides** [Documented]
  - S34 Webhooks overview
  - S35 OAuth2 overview
  - S36 Custom Connections guide
  - S37 Development accounts
  - S38 Scopes
  - S39 Auth flow (revocation, connections)
  - S40 Remote MCP overview
  - S41 Idempotency
  - S42 Efficient data retrieval
  - S43 SDK libraries
- **Changelog, status and GitHub** [Documented]
  - S44 Changelog (last updated 5 Nov 2026)
  - S45 status.developer.xero.com (history, RSS, uptime)
  - S46 github.com/XeroAPI
  - S47 Error-handling best practices
  - S48 Xero-OpenAPI `xero_accounting.yaml` v20.1.0
- **Industry pages and local MCP server** [Documented]
  - S49 Real Estate page
  - S50 Landlords page
  - S51 UK property-management accounting guide
  - S52 xero-mcp-server (the local server)
- **Later additions** [Documented]
  - S53 Rounding guide
  - S54 api.xero.com root response
  - S55 developer sitemap
  - S56 Files API (Files and Associations)
  - S57 XeroAPI/Api.Documentation repository
- **Live tests:** T01–T11 [Live-tested]
- **Supplied material:** none was supplied [Discovered (supplied)].
- **Standard locations checked** (packet §3, 2026-11-30):

  | Location | Result |
  |---|---|
  | xero.com/llms.txt | 200, marketing only |
  | xero.com/llms-full.txt | 404 |
  | xero.com /openapi.json, /openapi.yaml, /swagger.json | 404 |
  | xero.com/sitemap.xml | 200 (marketing) |
  | xero.com /changelog, /release-notes | 404 |
  | developer.xero.com /llms.txt, /llms-full.txt | 404 |
  | developer.xero.com/documentation/ llms.txt, llms-full.txt, sitemap.xml | 200, but the body is only "Not Authorized." |
  | developer.xero.com /openapi.json, /openapi.yaml | 404 |
  | developer.xero.com/swagger.json | 403 |
  | developer.xero.com/sitemap.xml | 200 |
  | developer.xero.com/changelog | 200 |
  | developer.xero.com/release-notes | 404; an Accounting API release-notes page exists under /documentation |
  | status.developer.xero.com | 200; Statuspage with history and uptime |
  | status.xero.com | 200 |
  | OpenAPI specification | on GitHub (S48) |
  | MCP pages | S40 (Remote MCP) and S52 (local server); MCP protocol version not stated |

- **"Find the documentation home first"** (packet §2, 2026-11-30): step 1 found https://developer.xero.com/ through the xero.com footer link "App developers", so the sequence stopped there. The api.xero.com root returned a 401 JSON body with no documentation link, and `/.well-known/api-catalog` returned 404. The sequence is complete, so documentation-dependent `no` marks are allowed.

## Evidence-amendment log
Carried over from the frozen packet (§6A). The grading runs added nothing.

| Entry | Affects | Result |
|---|---|---|
| A1 | Rows 10 and 18 | Added S56 (Files API DELETE). The Accounting API Attachments page still documents only GET, PUT and POST. |
| A2 | Row 15 | Added the S23 overview text ("add or update draft or posted manual journals") and the S48 ManualJournal.Status enum, which includes VOIDED. |
| A3 | Row 11 (Budgets) | No new source. |
| A4 | Rows 5 and 16 (reconciliation) | No new source. |
| A5 | C2.10 | No new source. |
| A6 | C2.12 | No new source. |
| A7 | C2.7 | No new source. |
| A8 | C4.3 | Added S57 (docs repository last pushed 2021-05-14). |
| A9 | C1.4 | No new source. |
| A10 | C2.2 | Added S53 (Rounding guide). |
| A11 | C2.9 | Covered by discovery query Q3. No mechanism found. |
| A12 | C3.3, C3.4 | Existing sources only. |
| A13 | C5.2 | Existing sources only. |

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-30.
- Runs 1–3 (PLM): 2026-11-30, run in parallel as three separate agents. Each received only the v1.2 methodology and the frozen packet, with no vendor-specific guidance, and graded the packet once.
- **Check-level agreement: 27 of 28 checks unanimous.** C1.3 differed only because of checklist row 16. Agreement on checklist rows was 17 of 18.
- All three runs independently reached the same outcome:
  - Partially verified, grade withheld.
  - Gate 1 allows B; gate 2 allows A.
  - Placement share 17.5 of 22.
  - 100% verification coverage.

| Check / item | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| Row 16: Reconcile and unreconcile (important, 2) | 0.5 | 0.0 | 0.0 | **0.0** | S24 says Xero "does not support reconciling bank statement lines via the Accounting API" and does "not plan to add this capability". The IsReconciled flag can be set only by conversion apps when no statement line exists (S25, S26), which is not reconciliation. No unreconcile operation is documented (A4). The item is absent. |
| C1.3 Lifecycle coverage | 81.25% | 68.75% | 68.75% | **68.75%** | Follows from row 16. |
| Capability coverage (gate 2) | 91.67% | 89.29% | 89.29% | **89.29%** | Follows from row 16. Gate 2 allows A either way. |

- **Other differences, in the working only (same marks):**
  - For C1.4, run 1 measured push coverage over critical and important rows excluding computed reports (18.5 / 37 = 50.0%). Runs 2 and 3 also reported it over all critical and important rows (18.5 / 39 = 47.4%).
  - All three marked C1.4 partial: push covers about half the weight, and documented If-Modified-Since polling can detect the remaining critical changes.
- **Close calls each run flagged** (no run's mark differed):
  - C2.5 yes vs partial: the only observed rate-limit header came on 403 and 400 responses.
  - C4.3 no vs partial or unverified.
  - Row 18 at 0.5 vs 1.0.
  - Row 15 at 1.0 vs 0.5: there is no worked example of voiding a manual journal.
  - C2.2 partial vs no.
  - Any one of these would move the placement share by 0.5 / 22 or capability coverage by a few points. None would change gate 1, gate 2 or the withheld outcome.
- **Unresolved disagreements:** none. Row 16 was resolved against the evidence above. The alternate value (0.5) does not change either gate, and no score is published.

## API eligibility
- **Qualifying API: yes.**
  - The Accounting API "exposes accounting and related functions of the main Xero application" (S04).
  - Base address: `https://api.xero.com/api.xro/2.0` (S05, S48).
  - Access is authorised through OAuth 2.0 apps created at developer.xero.com (S35, S36). [Documented]
  - The token endpoint and API responses were observed live (T01, T10). [Live-tested]
- Interface label: none. A public API exists, alongside an official MCP server.
- API operator: Xero Limited (developer.xero.com; Developer Platform Terms, S20) [Documented]
- Access or credential issuer: Xero Identity (`identity.xero.com`), through apps the developer creates in My Apps and an organisation user authorises (S35, S36, S39) [Documented]
- Eligibility basis: a public, documented REST API with a published OpenAPI specification (S48) and official SDKs (S43) covering Xero's own accounting functions.

## Provider and property-management fit
- **What this product is:** cloud accounting software for small businesses: invoicing, bills, payments, bank reconciliation and reporting (S01, S02) [Documented]
- **Bank status:** N-A. Xero is accounting software, and nothing in the packet shows it holds deposits or provides bank accounts (S01, S02, S24).
- **Who provides any bank account or regulated banking service:** N-A. Bank data comes from the operator's own banks through bank feeds. Unreconciled bank-statement data is not exposed through the public APIs (S24).
- **What the customer actually receives:** an accounting ledger (chart of accounts, manual journals, invoices, bills, payments, bank transactions and reports) for one or more Xero organisations (S04, S21–S32)
- **Property-management fit: general-purpose.**
  - The Real Estate and Landlords pages apply generic features to rentals: tracking categories per property, bank feeds, Schedule E records and invoicing tenants (S49, S50).
  - Property-management work is handed to App Store partners such as Landlord Studio and Re-Leased (S49). [Documented]
- **Documented PM-specific workflows:** none specific to the API. The marketing pages describe tagging income and expenses by property with tracking categories and filtering the Profit and Loss report (S49, S50).
- **Trust or fiduciary workflow support: not documented.**
  - S51 is an educational UK guide to client money, deposits and three-way trust reconciliation. It does not describe a Xero product feature or API workflow.
  - S49 and S50 describe no trust-account, security-deposit or owner-distribution workflow.
- **Operational role and dependencies:** Xero would serve as the management company's own general ledger. An operator still needs a PMS for leases, tenant ledgers and trust accounting, plus a bank. Bank reconciliation must be done inside the Xero app (S24).

## Coverage classification and map (fixed before inspection)
- **Checklist:** the Corporate accounting published list, with **no deviation**. It was recorded in packet §1 at 2026-11-30 15:56 UTC, before any API reference page was opened. Basis: S01, S02.
- **Size**, re-added from the item rows with code: **18 items, total weight 42**.
  - Objects: 11 items, weight 25.
  - Workflows: 3 items, weight 9.
  - Lifecycle actions: 4 items, weight 8.
  - These match the packet's stated totals.
- **One missing critical item** = 3 / 42 = **7.14%** of capability coverage.

| # | Item | Kind | Class | Weight | State | Score | Basis |
|---|---|---|---|---|---|---|---|
| 1 | Chart of accounts | object | critical | 3 | present (GET/PUT/POST/DELETE; archive) | 1.0 | S28, S21 |
| 2 | Journal entries | object | critical | 3 | present. ManualJournals GET/PUT/POST work in all tiers. The full system Journals feed is Advanced-tier only, which is recorded under C5.2. | 1.0 | S23, S09 Q7, S33 |
| 3 | Invoices | object | critical | 3 | present (GET/PUT/POST; status changes) | 1.0 | S22 |
| 4 | Bills | object | critical | 3 | present (Invoices endpoint, type ACCPAY) | 1.0 | S22 |
| 5 | Bank transactions and reconciliation | object | critical | 3 | partial. Bank transactions have full create, read, update and delete. Reconciliation is not available through the API. | 0.5 | S25, S24 |
| 6 | Contacts | object | important | 2 | present (GET/PUT/POST; archive) | 1.0 | S27 |
| 7 | Payments | object | important | 2 | present (create, read, delete or reverse; payments are immutable by design) | 1.0 | S26 |
| 8 | Financial reports | object | important | 2 | present (GET; computed, so no writes are required) | 1.0 | S32 |
| 9 | Tracking categories | object | important | 2 | present (GET/PUT/POST/DELETE) | 1.0 | S31 |
| 10 | Attachments | object | optional | 1 | present (upload, list, download) | 1.0 | S29, S56 |
| 11 | Budgets | object | optional | 1 | read-only (GET only) where writes are expected | 0.5 | S30 |
| 12 | Post a journal entry | workflow | critical | 3 | present (PUT/POST ManualJournals) | 1.0 | S23 |
| 13 | Create invoices and bills | workflow | critical | 3 | present (PUT/POST Invoices, ACCREC and ACCPAY) | 1.0 | S22 |
| 14 | Record payments | workflow | critical | 3 | present (PUT Payments) | 1.0 | S26 |
| 15 | Void or reverse an invoice, bill, or journal entry | lifecycle | critical | 3 | present. Invoices and bills are voided by POSTing Status VOIDED, with a worked example. Posted manual journals can be updated, and VOIDED ("A Voided Posted ManualJournal") is a documented status. | 1.0 | S22, S23, S21, S48 |
| 16 | Reconcile and unreconcile | lifecycle | important | 2 | absent. Not supported, with no plan to add it. The IsReconciled flag is for conversion apps only, and there is no unreconcile operation. | 0.0 | S24, S25, S26 |
| 17 | Archive a contact or account | lifecycle | important | 2 | present (ContactStatus ARCHIVED; Account ACTIVE→ARCHIVED) | 1.0 | S27, S28 |
| 18 | Delete attachments | lifecycle | optional | 1 | partial. The Accounting API documents no delete. The Files API documents DELETE /Files/{FileId} and disassociation, but does not say these are the same objects as attachments. | 0.5 | S29, S56 |

**Functional coverage map**
- Core objects: all 11 are present. Bank transactions and reconciliation is partial (critical, 3). Budgets is read-only (optional, 1).
- Primary operational workflows: posting a journal entry, creating invoices and bills, and recording payments are all documented as writable.
- Lifecycle actions:
  - Void or reverse: present (critical, 3).
  - Reconcile and unreconcile: absent (important, 2).
  - Archive a contact or account: present (important, 2).
  - Delete attachments: partial (optional, 1).

## Provisional per-category findings (not a published score)

### Category 1: Functional Coverage and Usefulness (gate 2)
- **C1.1 Object coverage: 92.0%** (23 / 25) [Documented] S21–S32, S56
- **C1.2 Write coverage: 100.0%** (9 / 9). All three workflow rows are documented as writable (S22, S23, S26). [Documented]
- **C1.3 Lifecycle coverage: 68.75%** (5.5 / 8) [Documented] S21–S24, S27–S29, S48, S56
- **C1.4 Change notification: partial** [Documented]
  - Signed webhooks cover create and update events for Contact, Credit Note, Invoice (which includes bills), Overpayment, Payment and Prepayment (S34).
  - There are no events for manual journals, bank transactions, accounts or tracking categories (S34, A9).
  - Push covers about half of the critical and important weight: 18.5 / 39 = 47.4%, or 50.0% if computed reports are excluded.
  - The remaining critical changes can be detected by efficient incremental polling: the If-Modified-Since header plus paging and filters on Invoices, ManualJournals, BankTransactions and others (S05, S23, S42, S48).
  - Caveat: Xero documents that some changes do not update UpdatedDateUTC (S05). Polling could not be confirmed live (T06 returned 403).
- **Gate 2 math** (computed with code):
  - Capability coverage = **37.5 / 42 = 89.29%**.
  - Write coverage is 100%, and C1.4 is partial.
  - Critical item scored 0: none. Unverified checklist weight: 0%.
  - **Gate 2 allows A.**
  - Verification coverage = 4 / 4 = 100%.
- **What this means for you:**
  - The published documentation shows you can read and write nearly all of the core books: accounts, manual journals, invoices, bills, payments, contacts and tracking categories. You can also void invoices, bills and journals, and archive contacts and accounts.
  - The big gap is bank reconciliation. Xero says it will not offer reconciliation through the API, so that step stays manual inside Xero.
  - Instant change alerts cover invoices, bills, payments, credit notes and contacts. For journals and bank transactions, your automation has to check for changes on a schedule.

### Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes.**
  - Resource-oriented REST with GET, PUT (create) and POST (create or update), and JSON on request (S05; S48 OpenAPI 3.0). [Documented]
  - JSON bodies with standard HTTP statuses were observed (T02, T10). [Live-tested]
- **C2.2 Consistent typing: partial.**
  - Core money fields use binary floating point (`number/double` on Amount, AmountDue, AmountPaid, LineAmount, SubTotal, TotalTax and UnitAmount), which caps this check at partial (S48).
  - `Total` is `integer/int32` in one schema and `number/double` in ten (S48).
  - Rendered examples show `"IsReconciled": "true"` and `"ShowOnCashBasisReports": "false"` as strings, although the schema declares both boolean (S25, S23, S48).
  - JSON dates use the .NET `/Date(ms)/` format (S05).
  - Identifiers are consistently GUIDs. [Documented]
- **C2.3 Structured errors: partial.**
  - Documented 400 validation errors carry an integer `ErrorNumber`, a `Type` and a `Message` (S06, S48). [Documented]
  - The observed shapes vary, though. 401 and 400 returned a problem-style JSON body with `"Type": null` and a text `Detail` (T10, T02). 403 returned an **empty body** (T03–T09). 503 bodies are documented as plain text (S06). [Live-tested]
  - HTTP status semantics are correct, but there is no consistent, populated machine code across error types.
- **C2.4 Duplicate prevention: yes.**
  - The `Idempotency-Key` header on POST, PUT and PATCH caches and replays the response. Reusing a key with a different request returns 400 (S41).
  - The OpenAPI spec references `idempotencyKey` on all 99 PUT/POST operations (S48).
  - Keys are kept for 6 minutes. [Documented]
- **C2.5 Graceful handling under load: yes.**
  - Documented: 429 with an `X-Rate-Limit-Problem` header, `Retry-After` in seconds for the minute and daily limits, and remaining-count headers (S07, S16). [Documented]
  - Observed: `X-AppMinLimit-Remaining` appeared on every api.xero.com response made with the valid token, counting down from 9999 to 9992 (T02–T09). [Live-tested]
  - The tenant-level headers were not observed, and no 429 was provoked.
- **C2.6 Pagination for large collections: partial (capped by evidence parity).**
  - Documented: `page` and `pageSize` (maximum 1000), a `pagination` object {page, pageSize, pageCount, itemCount}, and default ordering by UpdatedDateUTC ascending, then ID, "for consistency across pages" (S05). [Documented]
  - Paging could not be observed live (T04 and T05 returned 403), so this check cannot reach yes.
- **C2.7 Bulk or incremental export: partial.** Incremental sync works through If-Modified-Since plus paging on the standard list endpoints (S05, S42). There is no dedicated bulk or async export (S42, A7). [Documented]
- **C2.8 Webhook security and delivery reliability: yes.**
  - Payloads are signed with an HMAC-SHA256 `x-xero-signature`.
  - Failed deliveries are retried immediately, then every 15 minutes for up to 24 hours, and missed events are replayed for up to 31 days.
  - Consumers are told to "implement idempotency logic and support message replayability" (S34). [Documented]
- **C2.9 Concurrency and conflict control: no.** The spec has no ETag, If-Match, version token or 409 conflict semantics (S48), and Q3 and A11 found no mechanism. The 412 response covers header conditions and TLS 1.0, not stale writes (S06). [Documented]
- **C2.10 Versioning and backward compatibility: partial.**
  - Present: a path version (`/api.xro/2.0`) (S05) and dated deprecation and breaking-change notices (S44).
  - Missing: a definition of breaking versus non-breaking changes, and a minimum 6-month notice period (A5). The FAQ admits changes are occasionally not backwards compatible (S14), and the terms say Xero will "typically notify" developers at the same time it changes or discontinues features (S20). [Documented]
- **C2.11 Request traceability: yes.**
  - Documented: a correlation ID "unique to every request" for support tickets (S47). [Documented]
  - Observed: `Xero-Correlation-Id` on every response (T01–T10). [Live-tested]
- **C2.12 Service availability and status transparency: yes.**
  - status.developer.xero.com has API components, 90-day uptime, an incident-history page, an RSS feed with 25 items, and historical uptime (S45). [Documented]
  - No SLA is published.
- **Checks earned: 8.5 of 12 applicable.** Verification coverage = 12 / 12 = 100%.
- **What this means for you:**
  - Xero behaves predictably for automations. It has retry-safe writes, visible rate-limit counters, signed and retried webhooks, a request ID on every response, and a public status page.
  - The weak spots:
    - Money comes back as floating-point numbers, so round carefully.
    - Error formats vary.
    - The published documentation shows no protection against two tools silently overwriting each other's edits.
    - There is no bulk-export job.

### Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: yes.** Every Accounting API resource has a `.read` scope alongside its read-write scope (S38, S36). [Documented]
- **C3.2 Scoped credentials: yes.** Granular per-resource scopes split read from write. Calling without the required scope returns 401 `insufficent_scope` (S12, S38). Scopes are declared per operation (S48). [Documented]
- **C3.3 Multiple keys: yes.** A developer can create multiple apps, an organisation can buy a Custom Connection for each app, and up to five uncertified apps can connect per organisation (S07, S10, S36). [Documented]
- **C3.4 Rotation and revocation: yes.**
  - Client secrets are generated self-serve in the portal (S36, S47).
  - There is a token revocation endpoint and `DELETE /connections/{id}`, plus disconnection from Connected Apps or Connection Management (S39, S11). [Documented]
- **C3.5 Test environment and isolation: yes.** A free, resettable Demo Company holds dummy data separate from live organisations (S37). Xero recommends a separate test app for it (S12), and Custom Connections connect to the Demo Company free (S18, S36). [Documented]
- **C3.6 Delegated access: yes.**
  - OAuth 2.0 code and PKCE flows request scopes the user approves, and either the user or the developer can revoke the grant. The flows are "Free (Starter Tier)" (S35, S38, S39).
  - The hosted Remote MCP server also signs in through OAuth with PKCE (S11, S40). [Documented]
- **Checks earned: 6 of 6 applicable.** Verification coverage = 6 / 6 = 100%.
- **What this means for you:** you can give each tool or AI agent its own read-only or narrowly scoped connection, test on a free demo company, and cut off access yourself at any time. You never need to share a master password.

### Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: yes.**
  - The public reference covers every Accounting endpoint (S04), with authentication guides (S35, S36), parameters, paging and filters (S05), response codes (S06), and worked request and response examples (S22, S23, S26).
  - Gaps: there is no worked example of voiding a manual journal, and some example values are mistyped. Neither requires reverse-engineering. [Documented]
- **C4.2 Reliable machine-consumable integration path: yes.** Three mechanisms are maintained:
  - The OpenAPI 3.0 spec `xero_accounting.yaml` v20.1.0 (released 2026-11-12; 235 operations) (S48).
  - Six official SDKs generated from it (S43, S46).
  - An official hosted read-write Remote MCP server (S40). [Documented]
- **C4.3 AI-readable documentation: no.**
  - xero.com/llms.txt is a marketing index with no endpoint, authentication or error content (S02).
  - developer.xero.com has no readable llms.txt or llms-full.txt (packet §3).
  - The Api.Documentation repository was last pushed 2021-05-14 (S57).
  - xero-prompt-library contains prompts, not API documentation (S46, A8).
  - The OpenAPI spec is credited under C4.2 only. [Documented]
- **C4.4 Kept current: yes.** The changelog was updated 5 Nov 2026 with dated upcoming breaking changes and deprecations (S44). There is an Accounting API release-notes page, OpenAPI releases in November 2026 (S48), and SDKs pushed 2026-11-30 (S46). [Documented]
- **AI agent path: official MCP (read-write).**
  - The hosted Remote MCP server at `https://api.xero.com/mcp/v1` signs in through OAuth with PKCE and has 39 tools, including creating, updating and voiding invoices, payments, manual journals and bank transactions (S11, S40, S44).
  - There is also an official local server, `@xeroapi/xero-mcp-server` v0.0.18 (S52), plus the OpenAPI 3.0 spec (S48) and six SDKs (S43).
  - MCP standard version checked: **not stated** (S40, S52). The local server's `@modelcontextprotocol/sdk` ^1.23.4 dependency is an SDK version, not the protocol version.
- **Checks earned: 3 of 4 applicable.** Verification coverage = 4 / 4 = 100%.
- **What this means for you:** a developer or AI coding tool can build reliably from Xero's reference, OpenAPI file and SDKs, and Xero runs its own MCP server so an AI assistant can work in your books directly. What's missing is an AI-friendly text version of the API docs.

### Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.**
  - Apps are created self-serve in My Apps, and client secrets are generated in the portal (S35, S36). The organisation's user approves the connection, with no vendor sales or approval step. [Documented]
  - From 1 December 2026, new Custom Connection apps cannot be created. OAuth code and PKCE apps remain self-serve (S10, S35).
- **C5.2 Not commercially gated: partial.**
  - Included free on the Starter tier: the API, webhooks, and the code and PKCE flows ("No charge"; "Open APIs" and "Webhooks" on all tiers) (S08, S35).
  - Paid or tier-gated:
    - Higher rate limits: 1,000 calls a day per organisation on Starter, versus 5,000 on Core at $35 AUD a month (S07, S08).
    - The Remote MCP server on real organisations: Core or above (S08, S11, S40).
    - The full Journals endpoint: Advanced, at $1,445 AUD a month, plus a security assessment (S08, S33).
    - The machine-to-machine Custom Connection: a paid add-on at $5 USD a month (S18, S35, S36).
    - More than 5 connections: Core (S08, S09).
  - Accountant and bookkeeper integrations are exempt (S09, S11). [Documented]
- **Gate 1 allows B** (C5.1 yes, C5.2 partial). Verification coverage = 2 / 2 = 100%.
- **What this means for you:** you can sign up and start building for free. More than 1,000 calls a day per company, Xero's MCP server on your real books, or a server-to-server key will cost a monthly fee.

### Provisional gate and verification results
- Gate 1, open access: allows **B**. C5.2 is partial.
- Gate 2, documented capability: allows **A**.
  - Capability coverage: 89.29%.
  - Write coverage: 100%.
  - C1.4: partial.
  - No critical item scored 0.
- The binding gate would be **gate 1**.
- Placement share (Categories 2–4), computed with code and kept unrounded: 17.5 / 22 = 0.79545.
  - Category 2: 8.5 / 12.
  - Category 3: 6 / 6.
  - Category 4: 3 / 4.
- MCP step: an official MCP server that reads and writes Xero data exists (S40, S52), so the one-step MCP bump would apply once if a grade were published.
- Verification coverage is 100% in all five groups and 28 / 28 overall. No group is Unable to verify, gate 1 is verified, and unverified checklist weight is 0%.
- **The verification-coverage gate passes, but the minimum live-test battery is incomplete. No numeric score or letter grade is published.**

## What would resolve it
- **What's needed:** a credential that is **authorised against a Xero organisation.** There are two ways to get one:
  - The organisation's user completes the Custom Connection authorisation step (S36 step 3).
  - Or the tester supplies an OAuth app connected to the free Xero Demo Company (S37).
  - New Custom Connection apps can't be created after 1 December 2026 (S10), so for a new credential the Demo Company route is the reliable option.
- **Then rerun the read-only battery:**
  - Step 2: GET /Accounts and /Invoices pages 1 and 2, confirming the `pagination` object and ordering. This would let C2.6 reach yes.
  - Step 3: If-Modified-Since and the Statuses filter.
  - Step 4: a nonexistent ID (expect 404) and an invalid `where` (expect a 400 with an error body).
  - Step 5: confirm `X-DayLimit-Remaining` and `X-MinLimit-Remaining` on organisation-level calls.
- **After that:** with the battery complete, this packet would otherwise be publishable, since verification coverage is already 100%.

## Bottom line for a property manager
- **What you can build:** Xero has a real, well-documented accounting API. The published documentation shows you can do the following, with retry-safe writes, read-only and scoped access, a free demo company for testing, and Xero's own MCP server for AI assistants:
  - create and update invoices, bills, payments, manual journals, contacts and accounts;
  - void invoices and journals;
  - archive records.
- **Biggest limitation:** the published documentation shows no way to reconcile bank transactions through the API, and Xero says it does not plan to add one.
  - Instant change alerts cover only invoices, bills, payments, credit notes and contacts.
  - Higher call limits, the MCP server on your real books, the full journals feed and server-to-server keys cost extra.
- **What it is:** Xero is general-purpose accounting software, not a bank and not a property-management system. No trust-account, security-deposit or owner-distribution workflow is documented, so it fits as the management company's own books, alongside a PMS and your bank.
- **Why there's no grade:** a comparable grade is withheld because the test credential was never connected to a Xero company, so the live reads could not be checked. That is a gap in the test, not evidence that the API is missing.
