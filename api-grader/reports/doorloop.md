# API Report Card: DoorLoop property management software (DoorLoop API v1 + DoorLoop MCP connector)

**Published score: 87 / 100 — B+** (86 / B from the checklist, lifted one step by DoorLoop's official MCP server)

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`), high effort. All three runs were launched at high effort. Run 3 said it seemed to be running at low effort, and Run 1 said its effort was not confirmed. All three runs reached the same score, so effort did not change the result.
- Date run: 2026-12-08
- Provisional evidence-packet version: DL-EVP-2026-12-08-P1
- Final evidence-packet version: DL-EVP-2026-12-08-F1 (frozen 2026-12-08)
- Evidence-discovery mode: supplied final packet. The grading runs did no discovery, opened no links and made no API calls.
- Evidence tier: baseline verified
- Credential: an account API key, used for read calls only by the tester during the evidence session. The key is not in the packet or in this report.
- Minimum live-test battery: complete, steps 1–5 (packet §6.1).
- Live tests performed (packet §6.3):
  - T1: authenticate.
  - T2a–h: read and page through properties, leases, units and tenants. A full page-by-page read of properties matched a single 1,000-row read exactly.
  - T3a–j: filters and sorts: date range on lease payments, status on leases, active on units, created-from on notes, and sort by `updatedAt` descending on tasks.
  - T4a–d and T4f: deliberate errors (404, 400, 401).
  - T5a–c: request-id echo, conditional GET (304), and the accounts list.
  - T6a–d: field types on live financial records.
  - T7a–c: the MCP endpoint with the API key (401) and its public OAuth metadata.
  - T4e, a call sent with no key, is a procedural deviation the packet discloses. All three runs disregarded it; it duplicates T4d.
- Documentation-graded checks:
  - The write-path checks: C1.2, C1.3, C2.4 and C2.9.
  - Also C1.4, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1 and C5.2.
  - C2.8 is N-A.
- Checks applicable: 27 of 28. N-A: C2.8 (no webhooks or events). Unverified: none.

## Final evidence packet manifest
- **Documented sources:**
  - S01–S12: the api.doorloop.com reference.
    - llms.txt, Introduction, Authentication, Pagination, Sorting, Rate Limiting, and the Open API / SDKs page.
    - The OpenAPI 3.1 definition embedded in each endpoint page.
    - The 99-operation inventory, endpoint behaviors, keyword scans, and the rendered reference page.
  - S13–S17 and S19–S21: help-center articles on the API, keys, Zapier, MCP, security, user roles and settings.
  - S18: the MCP launch blog post.
  - S22–S26: www.doorloop.com Integrations, Partner, Pricing, Terms of Service and API Terms.
  - S27: the status page.
  - S28: help-center search results.
  - S29: product release notes.
  - S31: MCP OAuth authorization-server metadata.
  - S32: www.doorloop.com/llms.txt.
  - S33–S34: registries and code hosts.
- **Live-tested:** T1–T7c.
- **Discovered (supplied):** none.
- **Standard locations checked** (packet §3):
  - **www.doorloop.com:**
    - `/llms.txt` returns 200, but it is a marketing index only.
    - `/sitemap.xml` returns 200.
    - These all return 404: `/llms-full.txt`, `/openapi.json`, `/openapi.yaml`, `/swagger.json`, `/changelog`, `/release-notes`, `/.well-known/api-catalog`.
  - **api.doorloop.com:**
    - `/llms.txt` returns 200, but it indexes only 5 pages.
    - Per-endpoint `.md` returns 200 for 127 of 129 pages.
    - The documented spec URL `/openapi/62bf5e83c9f2a70074e93684` returns 404.
    - These also return 404: `/llms-full.txt`, `/openapi.*`, `/swagger.json`, `/sitemap.xml`, `/changelog`, `/release-notes`.
    - ReadMe's Changelog section is disabled.
  - **support.doorloop.com:** `/llms.txt` returns 200 and lists one article. The sitemap has two URLs. Changelog and release notes return 404.
  - **Status page:** status.doorloop.com returns 200.
  - **MCP server:** `https://app.doorloop.com/mcp` requires its own OAuth sign-in. Its protected-resource metadata returns 200 (T7b). The MCP protocol version could not be determined.

## Evidence-amendment log
Sources added in the evidence session's controlled verification pass (packet §5):
- S19, S20, S21: affect C3.1–C3.4 and C3.6.
- S29: affects C2.10 and C4.4.
- S28: records the help-center searches.

All other targeted searches added nothing. They covered webhooks, sandbox, idempotency, concurrency, journal entries, reconciliation, applicants, owner statements, custom fields, recurring charges, deposits, merchant accounts, associations and inventory. Nothing was added at the grading stage.

## Grading runs
- **Evidence session:** 2026-12-08. The tester did discovery, verification and the live battery, then froze the packet.
- **Runs 1–3:** all on 2026-12-08, run at the same time as three separate subagents. Each received only the methodology and the frozen packet, with no notes or hints, and graded once.
- **Run results:** Runs 1, 2 and 3 each scored **87 (B+)**. Each had a pre-step score of 86 (B), a binding gate of gate 2, and a placement share of 13.0, 13.0 and 13.5 of 21 respectively.
- **Check-level agreement:** 23 of 27 applicable checks were unanimous. The 4 that differed were C1.1, C1.3, C4.2 and C4.3. C1.1 and C1.3 are percentages that moved because of two coverage-map rows.

| Check / item | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| Coverage row 10, Payments | 0.5 | 1.0 | 1.0 | **1.0** | Lease payments have full create, read, update and delete (S09), and outgoing payments are covered by `/expenses` (S10). Bill payment has no endpoint, but that is a missing operation on bills, not a reason the Payments object lacks the operations its role needs. |
| Coverage row 29, Void a bill | 0.5 | 1.0 | 1.0 | **1.0** | `DELETE /vendor-bills/{id}` exists (S09). The methodology (C2.1) treats DELETE to void a financial record as an acceptable convention. |
| C1.1 Object coverage | 60.9% | 63.0% | 63.0% | **63.0%** | Follows from row 10. |
| C1.3 Lifecycle coverage | 78.6% | 85.7% | 85.7% | **85.7%** | Follows from row 29. |
| C4.2 Machine-consumable path | yes | partial | yes | **partial** | The single OpenAPI spec URL returns 404 (S07, §3), and OpenAPI exists only as per-page fragments. There is no official SDK (§2). The MCP server's documented writes (S17, S18) cover tasks, work orders, tenants, vendors, notes, draft leases, files and emails. They do not cover posting ledger charges or payments, or creating active leases, which are core Accounting/PMS writes. The `lease-transactions:write` and `accounting:write` scopes in S31/T7b show what the server can authorize, not which tools it offers, so they do not establish those writes. That fits "covers a limited subset" → partial. |
| C4.3 AI-readable documentation | partial | yes | yes | **yes** | Per-endpoint Markdown is listed in the rule as a qualifying resource. It is served for 127 of 129 reference pages (the 2 that are missing are internal ReadMe pages), and each page embeds that operation's full OpenAPI definition (§3, S08). Together that represents the whole API. llms.txt being index-only (S01) does not reduce the mark, because one comprehensive resource is enough. |

- **Unresolved disagreements:** none. Every alternate mark leaves the published score at 87 (B+), as shown by code:
  - C4.2 = yes would raise the share to 13.5 of 21; the score stays 86, which becomes 87 after the MCP step.
  - C4.3 = partial would make the pre-step score 85 (B); the MCP step still gives 87 (B+).
  - Run 1's coverage map (67.39%) still allows a B at gate 2.
- **Note on the packet:** Run 1 spotted an internal inconsistency, and I confirmed it. Packet §6.2 says error responses carried no RateLimit headers, but records T4a, T4b, T4c, T4d and T4f do show `RateLimit-Limit/Remaining/Reset`. This affects no mark, because C2.5 is already yes from ordinary reads.
- **Sensitivity flagged by Run 3 (all runs agreed, so not a disagreement):**
  - C5.2 was marked yes by all three runs.
  - S16 says API access needs "an active merchant account".
  - S25 says API access may be granted "as part of certain subscription plans, or by separate written approval".
  - The pricing page (S24) shows API access on all three plans, and the API Terms (S26 §11) say the API carries no added charge. Neither condition is evidenced as a premium tier or paid add-on.
  - If a future packet showed the merchant account is a paid requirement, C5.2 could become no. Gate 1 would then allow only a C, and the score would fall to C+ 77.

## API eligibility
- Qualifying API: **yes**
- Interface label: none (a public REST API exists)
- API operator: DoorLoop, Inc. [S25 Terms "DoorLoop's API" section; S08 `info`, which points to DoorLoop's terms and support contact] — Documented
- Access or credential issuer: DoorLoop. Customers generate keys themselves inside their DoorLoop account under Settings → Company → Zapier & API Keys. [S03, S15, S16; S26 §6.B] — Documented
- Eligibility basis: a documented REST API at `https://app.doorloop.com/api` with 99 operations over the customer's own DoorLoop data [S02, S09], authenticated with keys the customer creates [S03, S15], and confirmed working live [T1]. DoorLoop also runs an official OAuth-based MCP connector [S17, S18, S31, T7b].

## Context
- Product type: Accounting/PMS
- **What the API is for:** reading and changing a property manager's DoorLoop records.
- **Core objects:**
  - Properties, units, leases and tenants.
  - The lease ledger: charges, credits, payments and returned payments.
  - The chart of accounts (including bank accounts).
  - Owners, vendors, bills, vendor credits and expenses.
  - Tasks and work orders, files, notes and communication logs.
  - Four read-only reports: balance sheet, profit and loss, cash flow, and rent roll.
- **Core workflows:** syncing records, posting charges and payments, creating full leases, and moving tenants in and out.

## Provider and property-management fit
- **What this product is:** all-in-one property management software (accounting, leasing, rent collection, maintenance, tenant management) for residential managers and owner-operators. [S32; S24] — Documented
- **Bank status:** not a bank. DoorLoop states it does not provide payment processing, money transmission or banking services. [S25, payment-processing clause]
- **Who provides any bank account or regulated banking service:** unnamed third-party financial institutions and service providers, under the RapidRent Agreement and Financial Services Addendum. [S25]
- **What the customer actually receives:** a software subscription with accounting ledgers. Payment settlement runs through "DoorLoop Merchant Accounts" provided by third parties. [S24, S25]
- **Property-management fit:** PM-specialized. [S32, S24, S09]
- **Documented PM-specific workflows:**
  - Create a full lease, with deposits and recurring charges, in one call. [S10 `POST /leases/full`]
  - Move tenants in and out. [S10]
  - Post lease charges, credits and payments, and record returned payments. [S09, S10]
  - Vendor bills. [S09]
  - Work-order tasks. [S10]
  - Rent roll, and profit and loss, balance sheet and cash flow filterable by owner. [S09]
- **Trust or fiduciary workflow support: limited.**
  - Accounts can be labeled TRUST_ACCOUNT, SECURITY_DEPOSIT or OWNER_DISTRIBUTION. [S10]
  - Leases expose `totalDepositsHeld`. [S10, T6c]
  - The published documentation shows no API for trust reconciliation, applying or refunding deposits, or owner distributions and statements. [S10, S11, §5]
- **Operational role and dependencies:** DoorLoop is the operator's system of record. Money movement depends on third-party payment providers.

## Coverage classification (fixed before inspection)
- Checklist: Accounting/PMS published list. No deviation was recorded. The table was frozen at 2026-12-08T15:54:54Z (packet §1).
- Size, re-added by code: **32 items, total weight 69**. This matches the packet.
  - Objects: 22 items, weight 46
  - Workflows: 3 items, weight 9
  - Lifecycle actions: 7 items, weight 14
- One missing critical item = 3 / 69 = **4.35%** of capability coverage.

| # | Item | Kind | Class | Weight | State | Score | Basis |
|---|---|---|---|---|---|---|---|
| 1 | Properties | object | critical | 3 | partial (read-only) | 0.5 | GET only; `active` is read-only [S09, S10] |
| 2 | Units | object | critical | 3 | partial | 0.5 | GET and PUT, including deactivation; no create [S09, S10] |
| 3 | Leases | object | critical | 3 | partial | 0.5 | Read, create (`/leases/full`), move-in and move-out; no update or delete [S09, S10] |
| 4 | Tenants | object | critical | 3 | present | 1.0 | GET, POST, PUT, DELETE [S09, S10] |
| 5 | Lease ledgers/transactions | object | critical | 3 | present | 1.0 | Charges, credits and payments: full create/read/update/delete; plus returned payments [S09; T6a, T6b] |
| 6 | General ledger | object | critical | 3 | partial | 0.5 | Chart-of-accounts CRUD and GL reports; no journal-entry or GL-transaction endpoint [S09, S10, S11] |
| 7 | Bank accounts | object | critical | 3 | present | 1.0 | `/accounts` CRUD with bank types (`ASSET_BANK`) [S10; T5c] |
| 8 | Owners | object | important | 2 | present | 1.0 | CRUD and PATCH [S09] |
| 9 | Bills | object | important | 2 | present | 1.0 | `/vendor-bills` CRUD [S09] |
| 10 | Payments | object | important | 2 | present | 1.0 | Lease-payments CRUD; expenses for outgoing payments; no bill-payment endpoint [S09, S10] (resolved; Run 1: 0.5) |
| 11 | Applicants | object | important | 2 | absent | 0.0 | No applicant or rental-application endpoint [S10, §5] |
| 12 | Work orders/tasks | object | important | 2 | present | 1.0 | Tasks CRUD, PATCH, task updates, `workOrder` [S09, S10] |
| 13 | Reconciliation | object | important | 2 | absent | 0.0 | [S11, §5] |
| 14 | Vendors | object | important | 2 | present | 1.0 | CRUD and PATCH [S09] |
| 15 | Recurring charges | object | important | 2 | partial | 0.5 | Set only inside `POST /leases/full`; readable only as lease totals [S10] |
| 16 | Security deposits (hold, apply, refund) | object | important | 2 | partial | 0.5 | Held at lease creation; `totalDepositsHeld` readable; no apply or refund [S10, §5] |
| 17 | Owner distributions or statements | object | important | 2 | absent | 0.0 | No endpoint [S10, S11] |
| 18 | Files | object | optional | 1 | present | 1.0 | Upload, list, get, replace, delete, download [S09] |
| 19 | Communications | object | optional | 1 | present | 1.0 | Communication-log CRUD [S09] |
| 20 | Custom fields | object | optional | 1 | absent | 0.0 | [S11, §5] |
| 21 | Associations | object | optional | 1 | absent | 0.0 | [S11] |
| 22 | Inventory | object | optional | 1 | absent | 0.0 | [S11] |
| 23 | Read core records | workflow | critical | 3 | present | 1.0 | [S09; T2, T3] |
| 24 | Post ledger charges and payments | workflow | critical | 3 | present | 1.0 | POST `/lease-charges`, `/lease-credits`, `/lease-payments` [S09] |
| 25 | Create and update leases | workflow | critical | 3 | partial | 0.5 | Create only; no lease update [S09, S10] |
| 26 | Change lease status through move-out | lifecycle | critical | 3 | present | 1.0 | `POST /leases/move-out` [S10] |
| 27 | Void or reverse a posted lease-ledger transaction | lifecycle | important | 2 | present | 1.0 | DELETE on charges, credits and payments; returned payments [S09, S10] |
| 28 | Record a returned or refunded payment | lifecycle | important | 2 | present | 1.0 | `POST /lease-reversed-payments` [S10] |
| 29 | Void a bill | lifecycle | important | 2 | present | 1.0 | `DELETE /vendor-bills/{id}` [S09] (resolved; Run 1: 0.5) |
| 30 | Finalize or undo a bank reconciliation | lifecycle | important | 2 | absent | 0.0 | [S11] |
| 31 | Deactivate or archive a property, unit, tenant or owner | lifecycle | important | 2 | present | 1.0 | Unit `active=false` via PUT; owner `active` via PATCH; tenant DELETE [S10] |
| 32 | Delete or archive optional records | lifecycle | optional | 1 | present | 1.0 | DELETE on files, notes and communications [S09] |

## Functional coverage map
- **Core objects:**
  - Present: tenants, lease ledgers, bank accounts, owners, bills, payments, work orders/tasks, vendors, files, communications.
  - Partial: properties (read-only), units, leases, general ledger, recurring charges, security deposits.
  - Absent: applicants, reconciliation, owner distributions or statements, custom fields, associations, inventory.
- **Primary workflows:**
  - Present: read core records; post charges and payments.
  - Partial: create and update leases (create only).
- **Lifecycle actions:**
  - Present: move-out, void or reverse ledger transactions, returned payments, void a bill, deactivate records, delete optional records.
  - Absent: bank reconciliation.

## Category 1: Functional Coverage and Usefulness (gate 2)
- **C1.1 Object coverage: 63.0%** (29.0 / 46) [Documented S09, S10, S11; Live-tested T2, T5c, T6]
- **C1.2 Write coverage: 75.0%** (4.5 / 6, rows 24–25) [Documented S09, S10]
- **C1.3 Lifecycle coverage: 85.7%** (12.0 / 14) [Documented S09, S10]
- **C1.4 Change notification: partial** [Documented S05, S09, S11, §5; Live-tested T3d, T3f, T3g]
  - There are no webhooks or events.
  - Efficient polling is possible:
    - Every list can be sorted by any field, and sorting by `updatedAt` descending was observed working.
    - Date, created-at, move-in/move-out and status filters are documented and were observed being honored.
  - There is no updated-since filter, and deletions can't be detected this way.

Gate 2 math:
- Capability coverage = 48.5 / 69 = **70.29%**
- Write coverage = 75.0%
- C1.4 = partial
- Critical item scored 0: none
- Unverified weight: 0%
- **Gate 2 allows: B**
- Verification coverage = 4/4 = 100%

**What this means for you:** you can read nearly everything and run the core money and leasing jobs. That includes posting charges, credits and payments, recording returned payments, creating a full lease, and moving tenants in and out.

The published documentation shows no API way to:
- create properties or units, or edit an existing lease
- post journal entries or reconcile a bank account
- handle rental applicants
- apply or refund deposits
- produce owner statements or distributions

There are no instant change alerts, so your tools have to check for changes on a schedule.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern conventions: yes.** Resource-oriented REST with JSON, standard verbs and standard status codes. [Documented S02, S08, S09; Live-tested T1–T4]
- **C2.2 Consistent typing: partial.**
  - Identifiers, booleans and dates keep one type everywhere. [Documented S08; Live-tested T6a–d]
  - Money fields are plain JSON `number`, with no documented unit, scale or precision. [S08 "Money and types"]
  - Live samples were all whole numbers, but the check requires one precise, documented money format.
- **C2.3 Structured errors: partial.** Evidence parity applied.
  - Correct HTTP statuses and a usable message were seen on every error. [Live-tested T4a–d, T4f]
  - The machine-readable code is documented as "set on some errors only" [S08 `Error` schema], and none of the observed errors carried one.
  - Error shapes vary: 404 and 401 bodies carry `name`, `statusCode` and `httpErrorCode`; 400 bodies carry only `errors` and `message`.
- **C2.4 Duplicate prevention: no.** No idempotency key or equivalent is documented for any write. [Documented S08, S11, §5] A retried payment or charge POST could create a duplicate.
- **C2.5 Graceful handling under load: yes.**
  - Documented: a 429 with `Retry-After`, 50 requests a minute and 500 an hour, and backoff guidance. [S06, S08]
  - Observed: `RateLimit-Limit/Remaining/Reset` headers on ordinary reads. [Live-tested T1–T3]
  - No 429 was provoked.
- **C2.6 Pagination: yes.**
  - Documented: `page_number`/`page_size` with `total`, and a stable order with an id tie-break. Leases need `sort_by`, which is documented. [S04, S08]
  - Live: a full page-by-page read matched a single-page read exactly [T2g/T2h], and `page_size` over 1,000 was rejected [T4c].
- **C2.7 Bulk or incremental export: partial.** Lists return up to 1,000 rows a page, with sort-by-`updatedAt` and date filters. [S04, S05, S09; Live-tested T2h, T3] There is no dedicated bulk or export job and no updated-since filter.
- **C2.8 Webhook security: N-A.** No webhooks or events are offered [S11, §5]. This absence already counts against C1.4.
- **C2.9 Concurrency control: no.**
  - PUT replaces the whole record. [S08 "Updates"]
  - There is no If-Match, ETag-on-write or version field, and no 409/412 handling. [S08, S11, §5]
  - The weak ETags seen on GET are read caching only. [T5b]
- **C2.10 Versioning: partial.**
  - Present: the version is in the path (`/api` = v1, `/api/v2` = v2), and breaking versus non-breaking changes are defined. [S08]
  - Missing:
    - The notice period is only 90 days, under the 6-month minimum.
    - The changelog that is supposed to announce changes does not exist. [§3, S29]
    - The API Terms allow changes "without notice of any kind". [S26 §4.C, §12(j)]
- **C2.11 Request traceability: yes.** `X-Global-Id` is documented for support use [S08]. It was seen on every observed response, including errors, and a client-sent id was echoed back. [Live-tested T4, T5a, T5b]
- **C2.12 Status transparency: yes.** A public status page with a "DoorLoop API" component, 90-day uptime of 99.99%, incident history and feeds. [Documented S27] There is no SLA, but the uptime data meets the check.

Checks earned: **7.0 of 11** applicable. Verification coverage = 11/11 = 100%.

**What this means for you:** reading and paging through data is predictable, and limits and request ids are visible. The risks are on the write side. The published documentation shows:
- nothing to stop a retried payment from posting twice
- nothing to stop two tools from silently overwriting each other's changes
- error codes that aren't reliably machine-readable

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: no.** Only the account owner and Full Access users can create keys, and key creation asks only for a name. [Documented S15, S16, S20] No read-only key option is documented. The MCP server's read scopes are credited under C3.6, where the MCP rule assigns them.
- **C3.2 Scoped credentials: partial.** Each token "is assigned an access role" that limits it to some endpoints. [Documented S03] This is role-based only, and the help center shows no way to choose a narrower role for a key. [S15, S20]
- **C3.3 Multiple keys: yes.** Multiple named keys, one per tool. [Documented S15, S16]
- **C3.4 Rotation and revocation: yes.** Self-serve "Revoke key" takes effect immediately, and you can create replacement keys. [Documented S15, S19]
- **C3.5 Test environment: no.** No sandbox, test mode or test account. Only a Production server is listed. [Documented S08, S11, §5]
- **C3.6 Delegated access: yes.**
  - The hosted official MCP server uses OAuth 2.0 (authorization code with PKCE) with 22 read/write scopes. The operator signs in and approves permissions instead of pasting a key. [Documented S17, S31; Live-tested T7a, T7b]
  - The grant lasts 30 days and can be disconnected. [S17]
  - Caveat: no DoorLoop-side revocation endpoint is advertised. [S31]

Checks earned: **3.5 of 6**. Verification coverage = 6/6 = 100%.

**What this means for you:** you can give each tool its own key and kill it instantly. You can also connect Claude or ChatGPT through DoorLoop's own sign-in without sharing a key.

The published documentation shows no way to make a read-only key, and there's no sandbox. Every key effectively carries a Full Access user's power over live data, and you test against live data.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial.** [Documented S03–S09, S12]
  - Present: all 99 operations are documented with authentication and parameters, plus auto-generated code snippets and a "Try It!" console.
  - Missing:
    - Only 9 of 52 write operations have a request example, and 6 have a success-response example.
    - One page is mislabeled ("Delete a Lease Credit" on the lease-charge delete). [S10]
    - The help center suggests using browser developer tools to find unlisted endpoints. [S14]
- **C4.2 Machine-consumable path: partial.** (Resolved; see Grading runs.)
  - The single OpenAPI spec URL returns 404 [S07, §3], and OpenAPI exists only as per-page fragments [S08].
  - There is no official SDK. [§2]
  - The official MCP server can write, but its documented writes do not include posting ledger charges and payments or creating active leases. [S17, S18]
- **C4.3 AI-readable documentation: yes.** Per-endpoint Markdown, with each operation's full definition, is served for 127 of 129 reference pages, with a "Copy Page" button and an AI-agent index pointer. [Documented §3, S08, S12] Limitation: `llms.txt` lists only 5 pages. [S01]
- **C4.4 Kept current: partial.** There is no API changelog, and ReadMe's Changelog section is disabled. [§3] The only currency signals:
  - Reference page dates (2025-09 through 2026-12-01). [S09]
  - Help articles on the key-expiry change. [S14, S15]
  - Product release notes, which contain no API entries. [S29]
- **AI agent path:**
  - Official MCP (read-write), hosted at `https://app.doorloop.com/mcp` with OAuth. [S17, S18, S31, T7b]
  - Per-page OpenAPI 3.1 fragments; the single spec URL returns 404.
  - No SDK.
  - MCP standard version checked: not determinable, because the server requires an OAuth sign-in and no first-party page states it. [§3]

Checks earned: **2.5 of 4**. Verification coverage = 4/4 = 100%.

**What this means for you:** an AI coding tool can read every endpoint as Markdown, and an AI assistant can work in DoorLoop through the official connector. The weak spots:
- the one-file spec download is broken
- there are no SDKs
- write examples are thin
- API changes aren't announced anywhere

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.**
  - The owner or a Full Access user creates keys under Settings → Company → Zapier & API Keys, after a 6-digit phone code and accepting the API Terms. There is no ticket, sales call or approval step. [Documented S15, S16]
  - The partner page's "apply" process [S23] is for software partners, not operators.
- **C5.2 Not commercially gated: yes.**
  - "API access and Zapier" is checked on all three plans, and DoorLoop One includes "full API access". [Documented S24]
  - The API is provided at no additional charge. [S26 §11]
  - The MCP article states no plan restriction. [S17]
  - Not counted as gating:
    - S16's "active merchant account" condition, because no cost or tier is evidenced.
    - Business verification for AI connections, which is identity verification.
  - See the sensitivity note under Grading runs.

Gate 1 allows: **A** (both checks yes). Verification coverage = 2/2 = 100%.

**What this means for you:** on any current DoorLoop plan, with an active merchant account, you can create a key yourself today at no extra charge. Keys expire every 90 days, so plan to replace them.

## Grade
- **Gate 1, open access:** allows A (C5.1 yes, C5.2 yes)
- **Gate 2, documented capability:** allows B
  - Capability coverage 70.29%: at least 60% but under 85%.
  - Write coverage 75.0%; C1.4 partial; no critical item at 0.
- **Letter from the gates:** B. Binding gate: **gate 2**.
- **Placement share:** 13.0 of 21 Category 2–4 checks = **61.90%** (Category 2: 7.0/11; Category 3: 3.5/6; Category 4: 2.5/4)
- **Score math** (computed in code): 80 + round(9 × 0.619048) = 80 + round(5.571) = **86 (B)**
- **Official MCP server (one-step bump):** yes. A DoorLoop-hosted connector at `https://app.doorloop.com/mcp` that reads and writes account data. [S17, S18, S31, T7b] After the step: **87 (B+)**.
- **Published numeric score: 87 / 100**
- **Letter grade: B+**
- **Evidence tier:** baseline verified
- **Overall verification coverage:** 27/27 = 100%. The gate passes: no group is Unable to verify, unverified checklist weight is 0%, and overall coverage is at least 80%.
- **Partial-result flag:** no
- **Unresolved evaluator disagreements:** none. All three runs scored 87 (B+). The four check-level differences were resolved against the evidence, and no alternate mark changes the published score.

## Good for / Not built for
- **Good for:**
  - syncing properties, units, leases, tenants, owners, vendors and rent ledgers into your own tools
  - posting charges, credits and payments, and recording returned payments
  - creating full leases and running move-ins and move-outs
  - managing bills, work orders, files and notes
  - letting an AI assistant work in DoorLoop under your own sign-in through the official connector
- **Not built for**, per the published documentation:
  - creating properties or units, or editing leases
  - journal entries or bank reconciliation
  - rental applicants
  - deposit refunds and owner statements or distributions
  - webhooks
  - a sandbox
  - read-only keys

## Bottom line for a property manager
DoorLoop's API comes free with every plan, you set it up yourself, and it covers the daily core of running rentals: leases, tenants, rent ledgers, bills, owners, vendors and work orders. Its biggest strength is the leasing ledger. You can create a full lease, post and reverse charges and payments, record bounced payments, and move tenants out, all with predictable paging and visible limits.

Its biggest limitation is the accounting back office. The published documentation shows no way to:
- post journal entries or reconcile bank accounts
- refund deposits or produce owner statements or distributions
- get webhooks
- prevent duplicate posts when a request is retried
- make a read-only key or test in a sandbox

DoorLoop is property management software, not a bank. Payment processing comes from third-party institutions under its RapidRent and merchant-account terms. Trust-accounting work like reconciliation and owner distributions still happens inside the DoorLoop app, not through the API. The official MCP connector, which lets an AI assistant work in your account under your own login and permissions, is what lifts the grade from B to B+.
