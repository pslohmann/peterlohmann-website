# API Report Card: Rentvine Manager API (with the Rentvine MCP server)

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date run: 2026-11-18
- Provisional evidence-packet version or ID: RV-EVP-2026-11-18-P1
- Final evidence-packet version or ID: RV-EVP-2026-11-18-F1 (frozen 2026-11-18T18:22:15Z)
- Evidence-discovery mode: supplied final packet (three independent grading runs; no discovery, no sources added, no API calls)
- Evidence tier: baseline verified
- Credential: account API key + secret (HTTP Basic). Its role was not stated, so it is unknown whether the key is read-only. Used for read calls only.
- Minimum live-test battery: complete (steps 1–5, packet §9.1). T4d, a call sent with no credential, is a recorded protocol deviation and was disregarded by all three runs. T4c covers the same error case.
- Live tests performed: T1 (authenticate, read properties); T2a–T2b (paging, pages 2 and 6 of 6); T2c (lease export); T2d (tenants list); T3a–T3g (modified-since filters on property, transaction and work-order search, plus `orderBy`); T4a–T4c and T4e–T4g (deliberate errors); response-header inventory on all 19 REST responses (§9.3); MCP M1–M4 (`initialize`, `tools/list`, one read-only tool call)
- Documentation-graded checks: C1.2, C1.3, C2.4, C2.8, C2.9 (write path), plus C1.4 push coverage, C2.7, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1–C5.2
- Checks applicable: 28 of 28 (no N-A, no unverified)

## Final evidence packet manifest
All sources are from packet RV-EVP-2026-11-18-F1 and were accessed 2026-11-18. No source is Discovered (supplied).
- S01 rentvine.com navigation and sitemap [Documented]
- S02 rentvine.com/llms.txt (product summary, not API) [Documented]
- S03 rentvine.com/open-api [Documented]
- S04 docs.rentvine.com reference: Authentication, Rate Limits, Changelog [Documented]
- S05 docs.rentvine.com/openapi.json and .yaml (OpenAPI 3.1.0, v2026.11.16, 167 paths, 245 operations) [Documented]
- S06 docs.rentvine.com/llms.txt [Documented]
- S07 docs.rentvine.com/llms-full.txt (1.73 MB full reference in Markdown) [Documented]
- S08 error responses in the spec [Documented]
- S09 pagination, ordering and modified-date filters in the spec [Documented]
- S10 webhook-event text in the spec [Documented]
- S11 targeted spec searches for idempotency, concurrency, request IDs and versioning (negative findings) [Documented]
- S12 per-operation permission statements [Documented]
- S13 / S29 "Tip of the Week 30 – Guide to Rentvine's Open API" (blog and help center) [Documented]
- S14 /features/mcp · S15 /features/mcp/setup and /cookbook · S16 MCP blog posts · S17 MCP general-availability press release [Documented]
- S18 trust-accounting feature page [Documented]
- S19 status.rentvine.com [Documented]
- S20 Master Subscription Terms · S21 Terms of Service MCP Addendum [Documented]
- S22 pricing and FAQ · S23 open-API guide blog · S24 Zapier blog · S25 integrations page [Documented]
- S26 help "How To Add Webhooks" (with screenshot transcription) · S27 help "User Roles" · S28 help "The Rentvine MCP" · S30 help release notes [Documented]
- S31 MCP server public OAuth metadata [Documented, served by the vendor's MCP host]
- S32 GitHub, npm, PyPI, MCP Registry (negative findings) [Documented]
- L: REST live tests T1–T4g and MCP live tests M1–M4 [Live-tested]
- Standard locations checked (packet §5): root `/llms.txt` 200 (product only); docs `/llms.txt` 200 (API index); docs `/llms-full.txt` 200 (full reference); docs `/openapi.json` and `/openapi.yaml` 200; `/swagger.json` absent on both domains; `/sitemap.xml` 200 on both; no `/changelog` file (the changelog lives at `docs.rentvine.com/#tag/Changelog`); `/release-notes` redirects to help-center product notes; status.rentvine.com 200; MCP pages `/features/mcp`, `/setup` and `/cookbook`; MCP server `https://mcp.rentvine.ai/mcp`, protocol `2025-06-18`; `/.well-known/api-catalog` absent on both.
- Documentation-home sequence (packet §4): completed and dated 2026-11-18. Vendor pointers led to docs.rentvine.com. Common hosts, both searches, GitHub, npm, PyPI and the MCP Registry were all checked.

## Evidence-amendment log
- As recorded by the tester (packet §8, A1–A12): one targeted search was run for each below-full provisional mark. No new source was added. The facts found were written into the existing sources. The grading runs added nothing.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-18
- Runs 1–3 (PLM; this prompt and the frozen packet only; no vendor-specific guidance): 2026-11-18. The three ran at the same time as separate, independent subagents on the fixed grading model.
- Check-level agreement: **28 of 28 checks unanimous.** Coverage checklist rows: 31 of 32 unanimous.

| Item / check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| Checklist row 22, Inventory (optional, weight 1) | 0.5 | 0.5 | 1.0 | **0.5** | The REST reference has no inventory object. Unit `appliances` are only a read-only include on property and unit reads (packet §7.1 row 22). The MCP appliance create, update and delete tools are evidenced only by tool names in `tools/list` (M3), with no documented operations or schema. The maintenance `materials` catalogue is a parts list, not unit inventory. That makes the row present but materially limited (0.5). |

- Effect of the one disagreement: capability coverage is 96.38% at 0.5 and 97.10% at 1.0. C1.1 is 94.57% at 0.5 and 95.65% at 1.0. Gate 2 allows an A either way, and the placement share is unchanged, so the published score is **97 (A+) under either value**.
- Unresolved disagreements: none.
- Sensitivity noted by the runs (no run actually marked these lower): if C5.2 were partial, gate 1 would cap the grade at B, giving 85 (B) and then 87 (B+) after the MCP step. If C1.4 were no, gate 2 would cap at B with the same result. Every run marked C5.2 yes and C1.4 partial for the reasons given below.

## API eligibility
- Qualifying API: yes
- Interface label: none (a public REST API exists alongside the MCP server)
- API operator: Rentvine, LLC [S20 Master Subscription Terms, parties and §8.a; Documented]
- Access or credential issuer: Rentvine, LLC. The customer creates keys self-serve in the Rentvine app under Settings › Users, Roles and API › API [S04 Authentication; S13; Documented]
- Eligibility basis: the "Manager API" is a documented REST interface at `https://{account}.rentvine.com/api/manager`, with HTTP Basic auth and 245 operations on Rentvine's own data [S04, S05; Documented]. It was confirmed live with an authenticated 200 read [T1; Live-tested]. §8.a of the Terms grants a license to use the APIs to integrate with the client's internal systems [S20].

## Context
- Product type: Accounting/PMS
- What the API is for and its core objects and workflows: Rentvine is a property management platform built around trust accounting. Its API lets an operator read and change the records the business runs on: properties, units, leases, tenants, owners, vendors, the general ledger, bank accounts, lease charges and payments, bills, deposits, reconciliations, work orders, screening applications, files and messages. The central workflows are reading those records, posting lease charges and payments, and creating and updating leases, along with move-out, voids, returns, bank reconciliation and deactivation.

## Provider and property-management fit
- What this product is: cloud property management software for professional property managers, covering accounting, leasing, maintenance and reporting [S02; S18; Documented]
- Bank status: not a bank. Rentvine provides a hosted software platform only and states that it is not a fiduciary [S20, Client acknowledgements; Documented]
- Who provides any bank account or regulated banking service: not Rentvine. Rent and other payments run through third-party payment processors and cash-pay providers, and Plaid powers bank sync [S20 §2.g–2.h; S18; Documented]
- What the customer actually receives: software (the hosted platform, API and MCP server) that keeps the trust ledgers, property ledgers and books for accounts the operator holds at its own bank [S18; S20]
- Property-management fit: PM-specialized [S02; S18; S05 tag list]
- Documented PM-specific workflows: property- and portfolio-based trust accounting, bank reconciliation, and owner distributions and statements in the product [S18]. Through the API: security-deposit release credits and move-out payouts (`POST /accounting/leases/{leaseID}/deposit-release-credits`, `/payouts`), returned/NSF payments (`POST /accounting/leases/payments/{id}/return`), lease move-out status changes (`POST /leases/{leaseID}/status`), work orders and tenant screening [S05; packet §7.1 rows 16, 26, 28]
- Trust or fiduciary workflow support: limited. Trust accounting, triple-tie reconciliation and escrow-mismatch diagnostics are documented in the product [S18]. Through the API, reconciliations, deposits and trust diagnostics are documented, but creating or sending owner distributions is not [packet §7.1 rows 13, 16, 17]. The Terms leave trust-accounting compliance with the client [S20].
- Operational role and dependencies: Rentvine is the operator's system of record and trust ledger. The operator still needs its own bank (trust and operating accounts), the payment processors Rentvine connects to, and its own polling job or webhook receiver to detect changes.

## Coverage classification (fixed before inspection)
- Checklist: Accounting/PMS published list. No deviation (packet §3, recorded 2026-11-18T18:04:38Z, before any endpoint was inspected).
- Size (re-added by code from the rows): 32 items, total weight 69 (objects 22 items, weight 46 · workflows 3 items, weight 9 · lifecycle actions 7 items, weight 14). This matches the packet's stated totals.
- One missing critical item = 3 / 69 = 4.35% of capability coverage

| # | Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|---|
| 1 | Properties | object | critical | 3 | present (list, search, get, create, update, delete, activate, deactivate, export) | 1.0 |
| 2 | Units | object | critical | 3 | present (full CRUD, activate/deactivate, export) | 1.0 |
| 3 | Leases | object | critical | 3 | present (get, create, update, delete, status, tenants, pets, export) | 1.0 |
| 4 | Tenants | object | critical | 3 | present (CRUD, activate/deactivate, lease tenants) | 1.0 |
| 5 | Lease ledgers / transactions | object | critical | 3 | present (post charges, payments and credits; void; return; search) | 1.0 |
| 6 | General ledger | object | critical | 3 | present (chart-of-accounts CRUD, journal entries post and void, ledgers, diagnostics) | 1.0 |
| 7 | Bank accounts | object | critical | 3 | present (read; create and update as accounts; deposits) | 1.0 |
| 8 | Owners | object | important | 2 | present (CRUD, activate/deactivate, portfolio owners) | 1.0 |
| 9 | Bills | object | important | 2 | present (create, update, approve, void, read) | 1.0 |
| 10 | Payments | object | important | 2 | partial: incoming lease and other payments only; no documented operation to pay vendors or owners | 0.5 |
| 11 | Applicants | object | important | 2 | present (create application, read, status, order reports, export) | 1.0 |
| 12 | Work orders / tasks | object | important | 2 | present (CRUD, statuses, inspections) | 1.0 |
| 13 | Reconciliation | object | important | 2 | present (complete, void, reconcile/unreconcile) | 1.0 |
| 14 | Vendors | object | important | 2 | present (CRUD, activate/deactivate) | 1.0 |
| 15 | Recurring charges | object | important | 2 | present (CRUD per lease) | 1.0 |
| 16 | Security deposits (hold, apply, refund) | object | important | 2 | present (move-in charge, release credit, payout, void) | 1.0 |
| 17 | Owner distributions or statements | object | important | 2 | partial: statements read-only; no documented way to create or send distributions | 0.5 |
| 18 | Files | object | optional | 1 | present (CRUD) | 1.0 |
| 19 | Communications | object | optional | 1 | present (email, chat and SMS send and read) | 1.0 |
| 20 | Custom fields | object | optional | 1 | present (categories, values read and write, delete) | 1.0 |
| 21 | Associations | object | optional | 1 | present (CRUD, activate/deactivate) | 1.0 |
| 22 | Inventory | object | optional | 1 | partial: no inventory object in REST; appliances are a read-only include; MCP appliance tools are evidenced by name only | 0.5 |
| 23 | Read core records | workflow | critical | 3 | present (live T1–T3g) | 1.0 |
| 24 | Post ledger charges and payments | workflow | critical | 3 | present | 1.0 |
| 25 | Create and update leases | workflow | critical | 3 | present | 1.0 |
| 26 | Change lease status through move-out | lifecycle | critical | 3 | present | 1.0 |
| 27 | Void or reverse a posted lease-ledger transaction | lifecycle | important | 2 | present | 1.0 |
| 28 | Record a returned or refunded payment | lifecycle | important | 2 | present | 1.0 |
| 29 | Void a bill | lifecycle | important | 2 | present | 1.0 |
| 30 | Finalize or undo a bank reconciliation | lifecycle | important | 2 | present | 1.0 |
| 31 | Deactivate or archive a property, unit, tenant, or owner | lifecycle | important | 2 | present | 1.0 |
| 32 | Delete or archive optional records | lifecycle | optional | 1 | present | 1.0 |

## Functional coverage map
- Core objects: all 7 critical objects are present with reads and writes (1.0). Of the important objects, 8 are present and 2 are partial (Payments: incoming only; Owner distributions/statements: read-only statements). Of the optional objects, 4 are present and 1 is partial (Inventory). No object is absent. [packet §7.1 rows 1–22; S05; Documented; live reads T1–T3g]
- Primary operational workflows: read core records (T1–T3g); post lease charges and payments (`POST /accounting/leases/{leaseID}/charges`, `/payments`, `POST /accounting/other-payments`); create and update leases (`POST /leases`, `POST /leases/{leaseID}`) [S05; Documented]
- Lifecycle actions: all seven are present. Lease status through move-out (`POST /leases/{leaseID}/status` with `moveOutDate` and `closedDate`); void lease transactions (`DELETE /accounting/leases/charges|credits|payments/{id}`); returned payment (`POST /accounting/leases/payments/{id}/return`) and refunded-returns; void a bill (`DELETE /accounting/bills/{billID}`); complete or void a reconciliation (`POST` / `DELETE /accounting/reconciliations`); deactivate a property, unit, tenant or owner; delete files and custom fields [S05; packet §7.1 rows 26–32; Documented]

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: **94.57%** (43.5 of 46) [Documented S05; Live-tested T1–T3g]. The shortfalls are outbound payments (row 10), owner distributions (row 17) and inventory (row 22).
- C1.2 Write coverage: **100%** (rows 24 and 25, weight 6; row 23 is read-only and left out) [Documented S05: `POST /accounting/leases/{leaseID}/charges`, `/payments`, `POST /accounting/other-payments`, `POST /leases`, `POST /leases/{leaseID}`]
- C1.3 Lifecycle coverage: **100%** (14 of 14) [Documented S05; packet §7.1 rows 26–32]
- C1.4 Change notification: **partial** [Documented S10, S26, S09; Live-tested T3a, T3b, T3e, T3f, T3g]. Push events are evidenced only for property, unit, lease and work-order created/updated, plus property/unit deleted. That is well under 0.50 of the weighted critical-plus-important changes. No events are documented for ledger transactions, payments, tenants, bills or reconciliations, and the full event list is behind the login (packet §11). Partial is earned instead through efficient incremental polling: `dateTimeModifiedMin/Max` on `accounting/transactions/search`, the lease, property, unit and application exports, and the tenant, owner, vendor, property and work-order searches. It was honored live (T3e and T3f split the data set correctly). Documented caveat: a value the server can't read is silently ignored, and the list comes back unfiltered (S04, 2026-11-13 changelog).

Gate 2 math: capability coverage = 66.5 / 69 = **96.38%** over 69 weight; write coverage 100%; C1.4 partial; critical item scored 0: none; unverified weight: 0%; gate 2 allows: **A**; verification coverage = 4/4 = 100%

What this means for you: nearly everything your business runs on can be read and changed through the API. That includes posting charges and payments, voiding them, handling bounced payments, moving a lease to move-out, releasing deposits, refunding tenants and reconciling the bank. The published documentation shows no way to pay vendors or send owner distributions through the API, so month-end payouts stay in the app. To find out what changed, you'll mostly check on a schedule ("what changed since my last sync") rather than receive push alerts. The exceptions are property, unit, lease and work-order events.

## Category 2: API Design, Reliability, and Operability (placement)
- C2.1 Modern API conventions: **yes** [Documented S05: REST resources under `/api/manager`, GET/POST/DELETE (PUT on a few paths), JSON, OpenAPI 3.1; Live-tested T1]. Using POST to update and DELETE to void is an accepted convention.
- C2.2 Consistent typing: **no** [Documented S04 2026-11-13 changelog, S08; Live-tested T2c, T2d, T4b, T4c]. Core fields are stringly typed by design: IDs and counts are digit strings, and yes/no flags are `"0"`/`"1"` strings. The same field also changes type across operations. In the lease export, `tenants[].contactID` is the integer `40` and `isActive` is the integer `1` (T2c), while the tenants list returns `"contactID": "48"` and `"isActive": "1"` as strings (T2d). Money is mostly decimal strings, but a lease's `rentAmount` and a predicted invoice line's `amount` are numbers. Invoice `lineItems` come in two shapes. The error `code` is an integer on 401 and a string on 404/429 (T4b, T4c).
- C2.3 Structured errors: **partial** [Documented S08; Live-tested T4a–T4c, T4e–T4g]. Errors return JSON with a usable message, but there is no populated, stable, machine-readable error code; `code` only echoes the HTTP status. Shapes vary: `{"error":…}`, a field map, `{"code","error","message"}`, and a bare JSON string `"Search Failed"` (T4e). A nonexistent numeric ID returns 400 rather than 404 (T4a, T4f, T4g).
- C2.4 Duplicate prevention: **no** [Documented S11, S04; amendment A2]. No idempotency key or equivalent is documented for consequential writes such as `POST /accounting/leases/{leaseID}/payments` or `/charges`. The only retry-safety statement covers requests refused with 429, which were never run.
- C2.5 Graceful handling under load: **yes** [Documented S04 Rate Limits, S08 `error_429`; Live-tested T1–T4g]. 429 behavior is documented with `Retry-After` and explicit backoff guidance. It was confirmed by `RateLimit-Policy` and `RateLimit` headers on all 19 live responses (§9.3), including the export `endpoint` limit (T2c). No 429 was triggered or attempted.
- C2.6 Pagination for large collections: **partial** [Documented S09; Live-tested T1, T2a, T2b, T3a, T3c, T3d]. Offset pagination (`page`, `pageSize`) with total-items, total-pages and next-page headers is documented on 48 operations. It worked live: pages 1, 2 and 6 returned different items in the documented name order. Limitations: a stable sort order is documented only for some endpoints, with no general ordering guarantee. `pagination-page-size` misreported the page size on search endpoints (T3a, T3c, T3d). The plain `GET /leases` list documents no pagination. Work-order `pageSize` is currently uncapped.
- C2.7 Bulk or incremental export: **yes** [Documented S09, S04; Live-tested T2c, T3c, T3e, T3f]. There are dedicated, paged export endpoints for leases, properties, units and applications with modified-date filters. Incremental sync is also documented on transaction search and work-order search, which has a written sync recipe.
- C2.8 Webhook security and delivery reliability: **partial** [Documented S26, S10; amendment A1]. Payloads are signed with a per-account signing key that can be viewed and reset. No signature algorithm or header, no retry policy, and no replay or idempotency guidance is documented.
- C2.9 Concurrency and conflict control: **no** [Documented S11; amendment A3]. No ETag, If-Match, version field or stale-write rejection is documented. The reconciliation lock (a 400 "being updated, please try again") is a business-state lock, which doesn't qualify.
- C2.10 Versioning and backward compatibility: **no** [Documented S05, S11, S20 §8.c]. There is no version in the path (`/api/manager`) or in any header. The only "version" is the reference document's date `info.version` 2026.11.16, which a client cannot pin to. There is no breaking-change definition, no deprecation notice period and no Deprecation/Sunset header. The Terms let Rentvine change APIs "with or without notice".
- C2.11 Request traceability: **partial** [Documented S11; Live-tested §9.3]. Rentvine documents no request or correlation ID. The only unique identifier on each response is CloudFront's `x-amz-cf-id` (19 of 19 responses), which is present but undocumented, with nothing saying Rentvine support can use it.
- C2.12 Service availability and status transparency: **yes** [Documented S19]. status.rentvine.com has an API component, a 90-day uptime display (100%), incident history at `/history`, and Atom/RSS feeds. The Terms give no SLA outside a separate contract (S20 §1), but this check is met by public uptime data plus incident history.

Checks earned: 6.0 of 12 applicable; verification coverage = 12/12 = 100%. Evidence parity: C2.3, C2.5, C2.6 and C2.11 were all observed live; none was capped by parity alone.

What this means for you: the basics are solid. It's a normal REST API, it tells you how close you are to the rate limit on every response, you can page and sync incrementally, and there's a public status page. The weak spots matter most for money-moving automations. The published documentation shows no way to keep a retried payment post from duplicating, and nothing stops two tools from overwriting each other's edits. Errors don't carry stable codes your automation can branch on. Numbers often come back as text, and the same ID can be a number in one response and text in another. There's no version to pin your integration to, and the terms allow changes without notice.

## Category 3: Access Control and Safe Automation (placement)
- C3.1 Read-only credentials: **no** [Documented S04, S12, S13, S27, S31]. Each key takes a role, but no first-party source says a key can be made read-only. 29 of 124 write operations document no permission requirement a role could withhold, including bill create/update/void, tenant create/delete, owner create and file upload (S12). The MCP OAuth metadata names an `mcp:read` scope (S31), but nothing documents issuing a read-only credential with it.
- C3.2 Scoped credentials: **yes** [Documented S04, S13, S27, S08 `error_403`]. Each key is assigned its own role built from 100+ action-level permission toggles (for example Add Charge, Void Lease Transactions, Modify Reconciliations). Keys can also be restricted to portfolio groups or a pod.
- C3.3 Multiple keys: **yes** [Documented S04, S13]. New API Key creates separately named keys, and each key counts as its own user for rate limits.
- C3.4 Rotation and revocation: **yes** [Documented S13, S29]. In the app you can regenerate the secret, change the role or delete the key yourself.
- C3.5 Test environment and isolation: **no** [Documented S01, S11, S24, S32; amendment A7]. No sandbox, test mode or test-account offer is documented. The only advice is to test on a staging property inside live data (S24). The GitHub `practice-sandbox` repo is a hello-world, not a test environment.
- C3.6 Delegated access: **partial** [Documented S15, S28, S31, S05]. The hosted official MCP server uses OAuth 2.0 authorization code with PKCE at account.rentvine.com, with `mcp:read`/`mcp:write` scopes, and the operator signs in instead of pasting a key. It falls short of yes because no grant-revocation mechanism is documented (no revocation endpoint is advertised) and the REST API itself offers only HTTP Basic.

Checks earned: 3.5 of 6 applicable; verification coverage = 6/6 = 100%

What this means for you: you can give each tool or AI agent its own named key, limit it to a role and to certain portfolios, and kill or rotate it yourself. But the published documentation doesn't show that a truly read-only key is possible, and there's no sandbox, so any testing touches your real books. Test on a dummy property and keep keys narrow. Connecting Claude or ChatGPT through Rentvine's MCP uses a proper Rentvine sign-in rather than a shared key, although the documentation doesn't explain how to revoke that connection.

## Category 4: Documentation and AI-Agent Readiness (placement)
- C4.1 Complete self-serve reference: **partial** [Documented S04, S05, Appendix B]. The public reference covers authentication, 245 operations with parameters and schemas, and curl samples. But 46 operations have no response example, including the core `GET /leases`, `GET /leases/{leaseID}` and all four export endpoints. 11 write operations have no request example, and `GET /leases` documents no parameters.
- C4.2 Reliable machine-consumable integration path: **yes** [Documented S05]. There is a complete OpenAPI 3.1.0 specification in JSON and YAML, with all 245 operations carrying an `operationId`; the changelog says it validates as 3.1. Also noted: the official hosted MCP server, with 114 tools, 28 of them write tools for work orders, inspections, notes, appliances and prospects (S14, S15; M3). There is no official SDK (S32).
- C4.3 AI-readable documentation: **yes** [Documented S06, S07]. docs.rentvine.com/llms.txt indexes the API, and llms-full.txt is the full reference in Markdown, generated from the spec. The root-domain llms.txt is product-only and was not relied on. The OpenAPI spec is credited in C4.2 only.
- C4.4 Kept current: **partial** [Documented S04 Changelog, S30]. A dated, specific API changelog exists and is current (spec version 2026.11.16). But it is thin: three entries, 2026-11-12 to 2026-11-16, with nothing earlier. The help-center release notes cover product changes only.
- AI agent path: **official MCP (read-write)** at `https://mcp.rentvine.ai/mcp`; financial ledger and transaction data are read-only by design [S14, S15, S28; Live-tested M2–M4]. Plus an OpenAPI 3.1 specification [S05]. No SDKs. MCP standard version checked: **2025-06-18** (negotiated live, M2).

Checks earned: 3.0 of 4 applicable; verification coverage = 4/4 = 100%

What this means for you: this is one of the easier APIs to point an AI coding tool at. There's a downloadable spec and a full Markdown copy of the docs made for AI tools. Some core lease endpoints lack sample responses, so a developer may need to make a test read to see the real shape. The changelog is brand new, so there's little track record yet of how changes get announced.

## Category 5: Accessibility and Cost (gate 1)
- C5.1 Self-serve API key: **yes** [Documented S04 Authentication, S13, S23]. The customer creates keys in Settings with no request or approval step, and Rentvine says any developer can get access "without special approval".
- C5.2 Not commercially gated: **yes** [Documented S13, S22, S23, S14, S15, S28; S04]. The API is included in the subscription with no usage restrictions or extra charges. Pricing lists "Fully Open API & Integrations" and "Native MCP" as platform features, with no tier that excludes the API. The MCP is included in every plan, and rate limits are the same for every key. Two contrary signals were weighed and don't establish gating. The MCP Addendum lets the MCP be an Add-On "where the Order Form identifies" it (S21), but that is a contractual possibility, not a documented charge. The Zapier blog hedges that access "may depend" on plan (S24), but it names no tier.

Gate 1 allows: **A** (both yes); verification coverage = 2/2 = 100%

What this means for you: if you're a Rentvine customer, you can create an API key yourself today at no extra charge, and the AI connector (MCP) is included too.

## Grade
- Gate 1, open access: allows **A** (C5.1 yes, C5.2 yes)
- Gate 2, documented capability: allows **A** (capability coverage 96.38%, write coverage 100%, C1.4 partial, no critical item at 0, 0% unverified weight)
- Letter from the gates: **A**; binding gate: **none** (both allow an A)
- Placement share: 12.5 of 22 Category 2–4 checks = **56.82%** (Category 2: 6.0/12 · Category 3: 3.5/6 · Category 4: 3.0/4)
- Score math: 90 + round(6 × 0.568182 = 3.409) = 90 + 3 = **93 (A)**
- Official MCP server (one-step bump): **yes**. The vendor-hosted `https://mcp.rentvine.ai/mcp` reads live account data (M4 returned the account's 12 properties) and acts on it (28 write tools, M3) [S14, S15, S17, S28; Live-tested M2–M4]. After the step: **97 (A+)**
- **Published numeric score: 97 / 100**
- **Letter grade: A+**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28 of 28 applicable checks scored; no group Unable to verify; unverified checklist weight 0% ≤ 30%; overall ≥ 80%)
- Partial-result flag: no
- Unresolved evaluator disagreements: none (see "Grading runs")
- All arithmetic was computed by script: each run used its own, and a separate reconciliation script re-added the weights and recomputed all three runs and the resolved result.

## Good for / Not built for
- Good for: syncing properties, leases, tenants, owners, vendors, transactions and work orders into your own dashboards or warehouse; posting and voiding lease charges and payments; NSF returns, deposit releases and move-out refunds; lease status changes through move-out; bank reconciliation; and AI-assistant work through the official MCP server.
- Not built for: paying vendors or sending owner distributions (the published documentation shows no way to do either); safely retrying payment posts automatically (no duplicate protection documented); testing without touching live data (no sandbox documented); real-time push alerts for ledger and payment changes.

## Bottom line for a property manager
Rentvine's API reaches almost everything a property manager's books and operations run on. You can read and change properties, leases, tenants, the ledger, deposits and reconciliations, and move a lease through move-out, all with a key you create yourself at no extra cost. The biggest strengths are that breadth, a downloadable spec plus AI-ready documentation, and an official MCP server that lets Claude or ChatGPT work with your live data through a proper Rentvine sign-in. The biggest limitation is the plumbing that keeps automations safe: the published documentation shows no way to prevent duplicate payment posts on retry, no overwrite protection, no guaranteed read-only key, no sandbox and no versioning promise, and field types and error formats are inconsistent. It also shows no way to pay bills or send owner distributions, so month-end payouts stay in the app. Rentvine is software, not a bank: money moves through third-party processors and your own bank accounts, and the terms leave trust-accounting compliance with you. The A+ measures how buildable the API is, not whether Rentvine is the right PMS for you.

---

### Note before publishing (not part of the score)
The evidence packet records that Rentvine's Master Subscription Terms §4, restriction (xvii), forbid publishing performance data, benchmarks or results of testing or evaluating the services without Rentvine's prior written consent (S20). This doesn't affect the grade, but it may matter before this card is published.
