# API Report Card: Propertyware Open API ("Open API, powered by Propertyware" v1.0)

**Published score: 75 / 100 — Grade: C**

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) at high effort, all three runs
- Date run: 2026-12-01
- Provisional evidence-packet version or ID: PW-EP-20261201-P1
- Final evidence-packet version or ID: PW-EP-20261201-F1 (frozen 2026-12-01 09:37 ET)
- Evidence-discovery mode: supplied final packet. The grading runs did no discovery, no browsing and no API calls.
- Evidence tier: baseline verified
- Credential: account API key with Read permission (client ID, secret and organization ID). The tester used it for read calls only. The Write and Delete keys the operator supplied were not used.
- Minimum live-test battery: complete, steps 1–5 (packet §7, L-T1 to L-T5)
- Live tests performed:
  - L-T1: authentication and `/health`
  - L-T2 and L-T2b: limit/offset/orderby paging on buildings and units, plus reads of 15 more resources
  - L-T3: `lastModifiedDateTimeStart/End` filters on buildings, units and lease charges
  - L-T4: 11 deliberate-error reads and GL date-window probes
  - L-T5: rate-limit and request-ID headers inspected across 63 responses
- Documentation-graded checks:
  - Write-path: C1.2, C1.3, C2.4, C2.9 (C2.8 is N-A)
  - Credential controls: C3.1–C3.4
  - Also from documentation: C2.1, C2.7, C2.10, C2.12, C3.5, C3.6, C4.1–C4.4, C5.1, C5.2
  - C2.2 and the push side of C1.4 come from documentation, with live corroboration.
- Checks applicable: 27 of 28. N-A: C2.8 (no webhooks or events). Unverified: none.
- Evidence-session deviations disclosed in the packet. Neither affects a mark.
  - The live battery ran before the controlled verification pass, not after it.
  - One `GET /buildings?limit=1` went out with no credential headers. Its result was not recorded and nothing relies on it.

## Final evidence packet manifest
- S1: `https://app.propertyware.com/pw/apidocs/`, the Redoc API reference with an embedded changelog dated 2022-09-21 to 2026-05-10 [Documented]
- S2: the OpenAPI 3.0.0 specification embedded in S1 and downloadable as `swagger.json`, with 124 paths, 177 operations and 141 schemas (packet Appendices A and B) [Documented]
- S3: `https://www.propertyware.com/` homepage [Documented]
- S4: `https://www.propertyware.com/open-api/` marketing page [Documented]
- S5: `https://www.propertyware.com/pricing/` [Documented]
- S6: `https://status.propertyware.com/`, `/history` and `/uptime` [Documented]
- S7: `https://www.propertyware.com/terms-of-use/` [Documented]
- S8: API-key UI images embedded in S1 (`APIKey_Page.JPG`, `APIKey_New.JPG`, `APIKey_Generate.JPG`) [Documented]
- S9 and S10: Propertyware blog posts on the Open API, from 2018 and 2023 [Documented]
- S11: `https://www.propertyware.com/property-management-accounting/` [Documented]
- S12: `https://www.propertyware.com/support/` [Documented]
- S13: `https://support.propertyware.com/s/article/Who-do-I-contact-to-request-a-sandbox-testing-account-for-API` [Documented]
- L-T1 to L-T5: read-only live tests on 2026-12-01 with the Read key [Live-tested]
- Operator statement that separate Read, Write and Delete keys exist [corroboration only, not evidence]
- Standard locations checked (2026-12-01):
  - These returned 404 on www.propertyware.com, app.propertyware.com and the doc home: `/llms.txt`, `/llms-full.txt`, `/openapi.json`, `/openapi.yaml`, `/swagger.json`, `/changelog`, `/release-notes`, `/.well-known/api-catalog`.
  - `/sitemap.xml` is present on www (758 URLs, none of them API reference).
  - The status page is at `status.propertyware.com` (Atlassian Statuspage).
  - There is no first-party MCP page: `mcp.propertyware.com`, `/mcp` and `/.well-known/mcp.json` returned 404. MCP version: N-A.
  - The `docs.`, `developer.`, `developers.`, `api-docs.` and `dev.` subdomains returned a generic Apache 404.
  - The "find the documentation home first" sequence was completed and recorded with dates (packet §2).
- Gated or inaccessible first-party sources, not credited:
  - the customer Help Center (behind a Salesforce SSO login)
  - the legacy "PWService" docs at `app.propertyware.com/apidocs/index.html` (HTTP 500)
- Excluded as third-party: apis.io, API Evangelist, supergood.ai, usecarly, switchlabs, the `@rashidazarang/*` npm packages, the `io.usefulapi/propertyware` MCP Registry entry, and the LeadSimple Ruby gem.

## Evidence-amendment log
From the evidence session's controlled verification pass (packet §5). The grading runs added nothing.
- **A1 (C3.5, C5.2):** S13 added. A sandbox is requested by emailing Sales Ops.
- **A2 (Step 0 context, C2.1):** legacy PWService docs found but returned HTTP 500. Not credited.
- **A3 (C1.4, C2.8):** no webhook or event mechanism found. Nothing added.
- **A4 (C3.6):** no OAuth or delegated authorization found. Nothing added.
- **A5 (C2.5, C5.2):** the S5 pricing footnote was re-confirmed. Nothing new.
- **A6 (C3.1–C3.4, C5.1):** no further API-key articles found.
- **A7 (C2.4, C2.9–C2.11; items O11, O13, O17, O21, O22, L2–L7):** the spec's full text was searched and the findings were recorded in S2 and §6. No new mechanisms were found.
- **A8 (C4.3):** the llms files return 404 on every host.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-12-01
- Runs 1–3 (PLM; methodology v1.2 and the frozen packet only; no vendor-specific guidance; run in parallel as separate subagents): 2026-12-01
- Check-level agreement:
  - **27 of 27 applicable checks were unanimous.** All three runs also marked C2.8 N-A.
  - **All 32 of 32 checklist items were unanimous.**
  - All three runs computed capability coverage of 78.26%, a placement share of 12.0/21 and a score of 75.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| None. No check or checklist item differed. | | | | | |

- Unresolved disagreements: none.
- Borderline marks that two or more runs flagged independently. Each run held the mark shown, and none would change the letter, because gate 1 binds at C.
  - C2.2: partial, could be no
  - C2.11: partial, could be no
  - C4.2: yes, could be partial
  - C4.4: partial, could be yes
  - Items O6, O11, O15, O16, L3 and L6
- Score sensitivity, recomputed with code. Each half-point change in Categories 2–4 moves the raw placement by 0.214.
  - From 3 half-points lower through 1 half-point higher, the score stays 75.
  - 2 or more half-points higher gives 76.
  - 4 or more half-points lower gives 74.
  - All of these are still a C.
- Packet note found during grading: the packet's live-test text (L-T2b) says lease `terminatedDate` is "not in `LeaseDTO` per spec", but Appendix B lists `LeaseDTO.terminatedDate: string<date>`. I confirmed this against the packet. No mark depends on it.

## API eligibility
- Qualifying API: **yes**
- Interface label: none
- API operator: Propertyware ("Propertyware, A RealPage Company"). Sources: the S1 page title "Open API, powered by Propertyware (1.0)" and contact support@propertyware.com, and the S3 footer. [Documented]
- Access or credential issuer: Propertyware. The customer's own admin issues keys under Administration Setup > API Keys. [Documented: S1 §4.1.2–4.1.4; S8]
- Eligibility basis:
  - A public REST reference and OpenAPI spec cover 177 operations on Propertyware's own data at `https://api.propertyware.com/pw/api/rest/v1`. [Documented: S1, S2]
  - The supplied key authenticated and read 16 resources. [Live-tested: L-T1, L-T2, L-T2b]

## Context
- Product type: Accounting/PMS
- What the API is for: Propertyware is property management software for single-family rentals, and its Open API reads and writes that system's own records:
  - portfolios and owners
  - buildings and units
  - leases and tenants
  - the lease ledger (charges, payments, refunds, adjustments, lease journal entries)
  - GL and bank accounts, and the general ledger
  - bills and bill payments, vendors, and owner draws
  - work orders, prospects, documents and conversations
- The core workflows are reading records, posting charges and payments, and creating and updating leases.

## Provider and property-management fit
- What this product is: residential rental property management software built for single-family property management companies. [Documented: S3]
- Bank status: N-A. It is software, and the reviewed materials identify no bank or regulated banking service. [S3, S5, S7]
- Who provides any bank account or regulated banking service: N-A. In the API, "bank accounts" are GL account records the operator maintains (`accountType` Bank, `BankDTO`). [Documented: S2 Appendix B]
- What the customer actually receives: a hosted PMS subscription (Basic, Plus or Premium, priced per unit) covering leasing, management, maintenance, accounting and reporting. The API costs extra. [Documented: S3, S5]
- Property-management fit: **PM-specialized** [Documented: S3, S11]
- Documented PM-specific workflows [Documented: S2 Appendices A and B]:
  - lease create, update and status through Active - Notice Given and Terminated, with move-out fields
  - lease charges, payments, refunds and auto charges
  - owner draws and contributions
  - bills, vendor checks and bill payments
  - work orders and tasks
  - prospects
  - security-deposit amount on lease creation
- Trust or fiduciary workflow support: **limited**.
  - The API carries security-deposit and escrow GL account flags, default security-deposit bank accounts on buildings and portfolios, `secDepAmount` on lease creation, generic lease refunds, and owner draws and contributions.
  - The published documentation shows no deposit hold, apply or disposition workflow and no bank-reconciliation endpoint.
- Operational role and dependencies: Propertyware is the system of record and accounting ledger. The operator still needs a bank, and does bank reconciliation, owner statements and applicant screening in the Propertyware app rather than through the API.

## Coverage classification (fixed before inspection)
- Checklist: Accounting/PMS published list, used unchanged. No deviation was recorded (packet §1).
- Size, re-added from the rows with code:
  - 32 items, total weight 69
  - Objects: 22 items, weight 46
  - Workflows: 3 items, weight 9
  - Lifecycle actions: 7 items, weight 14
  - These match the packet's stated totals.
- One missing critical item = 3 / 69 = **4.35%** of capability coverage.
- Convention all three runs applied independently: an operation labeled "(BETA)" has write access only for customers who opt in through support (S2). An item whose only route is a BETA operation scores 0.5.

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| O1 Properties | object | critical | 3 | Present: buildings GET/POST/PUT/PATCH/bulk; live 200 | 1.0 |
| O2 Units | object | critical | 3 | Present: units GET/POST/PUT/PATCH/bulk; live 200 | 1.0 |
| O3 Leases | object | critical | 3 | Present: leases GET/POST/PUT/PATCH; live 200 | 1.0 |
| O4 Tenants | object | critical | 3 | Present: contacts with type TENANT (full read/write), lease contacts, `tenantIDs` on lease writes | 1.0 |
| O5 Lease ledgers/transactions | object | critical | 3 | Present: charges, payments, refunds, adjustments, discounts, lease journal entries, credit memos (read) | 1.0 |
| O6 General ledger | object | critical | 3 | Partial: GL accounts have full CRUD, but GL transactions are read-only in date windows of 30 days or less, and there is no general (non-lease) journal-entry create | 0.5 |
| O7 Bank accounts | object | critical | 3 | Present: Bank-type GL accounts (create, read, update); bank deposits POST | 1.0 |
| O8 Owners | object | important | 2 | Present: contacts with type OWNER; portfolio owner writes | 1.0 |
| O9 Bills | object | important | 2 | Present: bills GET/POST/PUT/PATCH/bulk; credits; vendor checks | 1.0 |
| O10 Payments | object | important | 2 | Present: lease payments GET/POST; bill payments GET/POST/PUT/PATCH/bulk | 1.0 |
| O11 Applicants | object | important | 2 | Absent: no applicant or application object; prospects only carry `applicationFeePaid` | 0.0 |
| O12 Work orders/tasks | object | important | 2 | Present: work orders GET/POST/PATCH/bulk; tasks; task comments | 1.0 |
| O13 Reconciliation | object | important | 2 | Absent: appears only as a document entity type | 0.0 |
| O14 Vendors | object | important | 2 | Present: GET/POST/PATCH/bulk | 1.0 |
| O15 Recurring charges | object | important | 2 | Partial: auto charges can be read and updated, and a rent auto charge can be set at lease creation, but standalone create (`POST /leases/autocharges`, `POST /bills/autobills`) is BETA | 0.5 |
| O16 Security deposits (hold, apply, refund) | object | important | 2 | Partial: deposit amount on lease create, deposit GL and bank flags, and generic refunds; no hold or apply operation | 0.5 |
| O17 Owner distributions or statements | object | important | 2 | Present: owner draws GET/POST/PUT and contributions GET/POST (statements exist only as preference fields) | 1.0 |
| O18 Files | object | optional | 1 | Present: docs GET/POST upload/PUT/download | 1.0 |
| O19 Communications | object | optional | 1 | Present: conversations read on 7 entity types, created on leases and prospects | 1.0 |
| O20 Custom fields | object | optional | 1 | Present: definitions GET, per-entity PUT | 1.0 |
| O21 Associations | object | optional | 1 | Absent | 0.0 |
| O22 Inventory | object | optional | 1 | Absent | 0.0 |
| W1 Read core records | workflow | critical | 3 | Present: 16 resources read live | 1.0 |
| W2 Post ledger charges and payments | workflow | critical | 3 | Present: `POST /leases/charges`, `/leases/charges/bulk`, `/leases/payments` | 1.0 |
| W3 Create and update leases | workflow | critical | 3 | Present: `POST /leases`, `PUT`/`PATCH /leases/{id}` | 1.0 |
| L1 Change lease status through move-out | lifecycle | critical | 3 | Present: lease `status` accepts Terminated; `noticeGivenDate`, `moveOutDate`, `scheduleMoveOutDate`, `reasonForLeaving` | 1.0 |
| L2 Void or reverse a posted lease-ledger transaction | lifecycle | important | 2 | Partial: no void or reverse endpoint; negative adjustments only, and DELETE charge and PUT payment are BETA | 0.5 |
| L3 Record a returned or refunded payment | lifecycle | important | 2 | Present: `POST /leases/refunds` (no NSF operation) | 1.0 |
| L4 Void a bill | lifecycle | important | 2 | Partial: DELETE bill is BETA; REJECTED `approvalStatus` applies only to companies using bill approval | 0.5 |
| L5 Finalize or undo a bank reconciliation | lifecycle | important | 2 | Absent | 0.0 |
| L6 Deactivate or archive a property, unit, tenant, or owner | lifecycle | important | 2 | Partial: write schemas have no `active` field; the only route is a BETA hard DELETE | 0.5 |
| L7 Delete or archive optional records | lifecycle | optional | 1 | Partial: document and conversation DELETEs are all BETA | 0.5 |

## Functional coverage map
- Core objects:
  - Present: properties, units, leases, tenants, lease ledgers and bank accounts (critical, weight 3); owners, bills, payments, work orders, vendors and owner distributions (important, 2); files, communications and custom fields (optional, 1).
  - Partial: general ledger (critical, 3); recurring charges and security deposits (important, 2).
  - Absent: applicants and reconciliation (important, 2); associations and inventory (optional, 1).
- Primary operational workflows: read core records, post ledger charges and payments, create and update leases. All three are present.
- Lifecycle actions:
  - Present: lease status through move-out (critical, 3); record a refunded payment (important, 2).
  - Partial: void or reverse a ledger transaction, void a bill, and deactivate or archive (important, 2); delete optional records (optional, 1).
  - Absent: bank reconciliation (important, 2).

## Category 1: Functional Coverage and Usefulness (gate 2)
- **C1.1 Object coverage: 79.35%** (36.5 / 46) [Documented: S2 Appendices A and B; Live-tested: L-T1, L-T2b]
- **C1.2 Write coverage: 100%** (6 / 6; rows W2 and W3) [Documented: `POST /leases/charges`, `POST /leases/charges/bulk`, `POST /leases/payments`, `POST /leases`, `PUT`/`PATCH /leases/{leaseId}`]
- **C1.3 Lifecycle coverage: 60.71%** (8.5 / 14) [Documented: `PatchLeaseDTO.status`, `POST /leases/refunds`, BETA DELETE operations, `SaveAdjustmentDTO`]
- **C1.4 Change notification: partial** [Documented: S2 full-text search and A3 find no webhooks or events. `lastModifiedDateTimeStart/End` filters exist on the list endpoints (Appendix A). Live-tested: L-T3 confirmed the filters are honored on buildings, units and lease charges.] Efficient incremental polling is the only mechanism, and it can detect the critical changes. Limits: GL reads are capped at 30-day windows, and hard deletes cannot be detected.

Gate 2 math:
- Capability coverage = **78.26%** (54.0 / 69)
- Write coverage 100%; C1.4 partial
- Critical items scored 0: none
- Unverified weight: 0%
- **Gate 2 allows: B** (coverage is at least 60% but under the 85% an A needs)
- Verification coverage = 100%

What this means for you: the published documentation lets you read, create and update nearly all your everyday records: properties, units, leases, tenants, owners, charges, payments, bills, vendors and work orders. You can also move a lease through notice to terminated.

The gaps:
- The published documentation shows no way to reconcile a bank account, work with applicants, or post a general journal entry.
- Most void, delete and archive actions require joining a beta program through support.
- There are no push alerts. You find changes by asking for "everything modified since" on a schedule.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes.** [Documented: S1 §4.1.7 describes standard REST conventions with resource-oriented URLs, JSON, and standard status codes and verbs; Appendix A uses GET/POST/PUT/PATCH (JSON Merge Patch)/DELETE. Live-tested: L-T1, L-T2]
- **C2.2 Consistent typing: partial.** [Documented: S2 Appendix B; Live-tested: L-T1, L-T2b] IDs are consistently int64, and live reads matched the spec types. Limitations:
  - Money is `number<double>` on all core financial fields (for example `ChargeTxDTO.amount`, `PaymentDTO.amount`). Binary floating-point money caps this check at partial.
  - `targetDeposit` is a string on building and unit reads but a number on unit writes. The changelog for 2024-06-09 records a change from double to String.
  - `publishedForRent` is a boolean on reads but a "Yes"/"No" string on building writes.
  - GL `accountType` is a string label on read but an integer code on write.
  - `/health` returns a non-JSON `Success` with a JSON content type.
- **C2.3 Structured errors: partial.** [Documented: S2 `ErrorResponse {errorCode, errors[], userMessage}`; Live-tested: L-T4 a–k] Status codes are mostly correct and the messages are usable. The problems:
  - `errorCode` was `"1001"` on every error: not-found, validation, missing header and authentication.
  - The `errors` array was always empty.
  - Two 400 responses had empty bodies.
  - A wrong-case path returned an HTML 404.
  - A missing header returned 400, though S1 documents 401.
- **C2.4 Duplicate prevention: no.** [Documented: the S2 full-text search (A7) found no idempotency mechanism] `uniquePaymentId` (changelog 2026-04-22) is assigned by the server, not supplied by the client, so it cannot stop a retried create from duplicating.
- **C2.5 Graceful handling under load: partial.** [Documented: S1 §4.1.7, 429 "We recommend an exponential backoff of your requests."; Live-tested: L-T5] 429 behavior is documented, but there is no `Retry-After` or numeric guidance. No rate-limit headers appeared on 63 responses and no 429 was met, so the documentation is unconfirmed by any signal.
- **C2.6 Pagination for large collections: partial.** [Documented: S1 §4.1.7; Live-tested: L-T2] limit/offset paging works (default 100, max 500), and pages ordered by `id` were disjoint and contiguous. Limits:
  - No stable-ordering guarantee is documented.
  - On a final partial page or a page past the end, `X-Total-Count` equaled the number of items returned, not the collection total. That contradicts the docs and was scored as observed.
- **C2.7 Bulk or incremental export: partial.** [Documented: S1 §4.1.7 "Bulk request options", Appendix A; Live-tested: L-T3, L-T4] Incremental sync works on the standard list endpoints. There is no dedicated bulk or async export path, and the general ledger can be pulled only in windows of 30 days or less.
- **C2.8 Webhook security and delivery reliability: N-A.** No webhooks or events are offered (S2, A3). Their absence is already counted in C1.4.
- **C2.9 Concurrency and conflict control: no.** [Documented: S2 search (A7)] There is no ETag, If-Match or version field, and no 409 or 412 is documented on any operation. The last write wins.
- **C2.10 Versioning and backward compatibility: partial.** [Documented: S1 §4.1.7 "API Versioning" and "Releasing changes"; S1 changelog; S7]
  - Present: `/v1` in the path, a written definition of backwards-compatible versus incompatible changes, and dated field deprecations.
  - Missing: any minimum notice period. S1 promises only "advance notice", and the 2024-01-09 entry says old URLs will be discontinued "in future" with no date.
- **C2.11 Request traceability: partial.** [Live-tested: L-T5] No request or correlation ID appeared on any response. The only per-response identifier is an undocumented Akamai `server-timing` `ak_p` token that is not tied to support.
- **C2.12 Service availability and status transparency: yes.** [Documented: S6] The public status page has a dedicated "Open API" component with 60-day uptime, `/uptime`, and incident history at `/history`. There is no public SLA.

Checks earned: **5.5 of 11 applicable**; verification coverage = 100% (C2.8 is N-A). Evidence parity was applied to C2.3, C2.5, C2.6 and C2.11.

What this means for you: it behaves like a normal modern web API, and Propertyware publishes uptime for it. For production automations:
- Every error carries the same code, so your tools have to read the message text.
- The published documentation shows no protection against double-posting a charge or payment if a request is retried, and none against two tools overwriting each other's changes.
- The page count is wrong on the last page.
- You can't see rate limits coming.
- General-ledger pulls must be chunked into windows of 30 days or less.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: yes.** [Documented: S1 §4.1.5, "You can restrict a key to particular Propertyware entities or to read-only access (GET resources only)"; S8 READ column. Live-tested: the Read key performed GETs.]
- **C3.2 Scoped credentials: yes.** [Documented: S8 `APIKey_New.JPG` per-entity NONE/READ/WRITE/DELETE grid; S2 per-operation `<ENTITY> - Read | Write | Delete` permissions] Fine-grained scoping by record type and by action.
- **C3.3 Multiple keys: yes.** [Documented: S8 "Manage API Keys" list with CREATE API KEY; S1 §4.1.4 key name and description "to locate the right key"] The operator's three keys corroborate this.
- **C3.4 Rotation and revocation: yes.** [Documented: S1 §4.1.3 (a deleted key returns 401), §4.1.4 (delete the key and start again), §4.1.5 (regularly recreate IDs and secrets)] Self-serve revocation by deleting a key. No rotate button is pictured.
- **C3.5 Test environment and isolation: partial.** [Documented: S13] A sandbox or testing account exists but is available only on request, by emailing Sales Ops Support.
- **C3.6 Delegated access: no.** [Documented: S2 has no `securitySchemes`, OAuth or scope (A4); S1 §4.1.6 uses three static headers] There are only shared static credentials and no official MCP server.

Checks earned: **4.5 of 6 applicable**; verification coverage = 100%

What this means for you: key controls are strong. An admin can make several named keys, each limited to specific record types and to read, write or delete, and can delete a key to cut off access. You could, for example, hand an AI tool a read-only key that sees only leases. A sandbox has to be requested by email. The published documentation shows no "sign in and approve" (OAuth) connection for outside apps, so you would give them a static key.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial.** [Documented: S1; S2] The reference is public and covers authentication (in prose), every endpoint, parameters and schemas. Gaps:
  - There are no worked request or response examples on any operation; only generated placeholders like `"string"` and `0` appear.
  - Authentication is not modeled in the spec.
  - Some documented behavior is wrong: the GL window is documented as 7 days but observed at 30, and a missing header is documented as 401 but returns 400.
- **C4.2 Reliable machine-consumable integration path: yes.** [Documented: S2] The downloadable OpenAPI 3.0.0 spec covers all 177 operations and is maintained alongside the changelog. Modest fixes are needed: no `securitySchemes`, a scheme-relative server URL, and stale BETA labels. There is no official SDK and no official MCP server.
- **C4.3 AI-readable documentation: no.** [Documented: §3 and A8, `/llms.txt` and `/llms-full.txt` return 404 on all hosts] There is no Markdown corpus and no documentation-search MCP. The OpenAPI spec is credited in C4.2, not here.
- **C4.4 Kept current: partial.** [Documented: the S1 changelog, 2022-09-21 to 2026-05-10] The changelog is detailed and was roughly biweekly into May 2026, but has no entry in the 6½ months before grading. It is also out of step with the reference:
  - `closeworkorder` and lease-refund PUT are still labeled BETA after "beta removed" entries.
  - The 7-day GL note disagrees with the observed 30 days.
- AI agent path: none found (no official MCP server). There is a downloadable OpenAPI 3.0.0 specification and no official SDKs. MCP standard version checked: N-A. [Packet §2, §3]

Checks earned: **2 of 4 applicable**; verification coverage = 100%

What this means for you: a developer or AI coding tool can load Propertyware's OpenAPI file and generate most of a working client after adding the three login headers by hand. The docs lack real examples and an AI-ready text version, and some pages have drifted from the changelog, so test any documented limit before relying on it.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** [Documented: S1 §4.1.2–4.1.4 (Administration Setup > API Keys > Create API Key > GENERATE KEY); S8 screenshots] An admin creates keys with no approval step. Support is mentioned only as a fallback.
- **C5.2 Not commercially gated: no.** [Documented: S5 pricing footnote, verbatim: "For Enterprise/API: Add $1 per unit/per month to any package."] No plan includes API access. Beta write access by support opt-in (S2) and the sandbox on request (S13) are also noted, but the paid add-on alone sets this mark.

Gate 1 allows: **C** (C5.2 is no: the API is a paid add-on); verification coverage = 100%

What this means for you: once you pay for API access, an admin can create keys in minutes without talking to anyone. But the API costs $1 per unit per month on top of any plan, which is about $745 a month at list price for a 745-unit portfolio.

## Grade
- Gate 1, open access: allows **C** (paid API add-on, S5)
- Gate 2, documented capability: allows **B**
  - capability coverage 78.26%
  - write coverage 100%
  - C1.4 partial
  - no critical item at 0
- Letter from the gates: **C**. Binding gate: **gate 1**.
- Placement share: 12.0 of 21 Category 2–4 checks = **57.14%**. The parts are Category 2 at 5.5/11, Category 3 at 4.5/6 and Category 4 at 2.0/4.
- Score math: 70 + round(9 × 0.571429) = 70 + round(5.142857) = **75 (C)**
- Official MCP server (one-step bump): **no**. The only MCP entries found are third-party: `io.usefulapi/propertyware` and `@rashidazarang/*` (packet §2). Not applied.
- **Published numeric score: 75 / 100**
- **Letter grade: C**
- Evidence tier: baseline verified
- Overall verification coverage: **100%** (27/27). No group is Unable to verify, unverified checklist weight is 0% (the limit is 30%), and overall coverage is at least 80%.
- Partial-result flag: no
- Unresolved evaluator disagreements: none. All three runs agreed on every check and every checklist item.

### Scoring calculation (python3, recomputed from the unanimous marks)
```
o 22 items 36.5 / 46 0.793478
w 3 items 9 / 9 1.0
l 7 items 8.5 / 14 0.607143
items 32 capability 54.0 / 69 0.782609 one critical 4.3478 %
C1.2 1.0
critical at 0: []
C2 5.5 / 11 C3 4.5 /6 C4 2.0 /4
share 12.0 / 21 = 0.571429 raw 5.142857 score 75
```

## Good for / Not built for
- **Good for:**
  - syncing properties, units, leases, tenants, owners, vendors, bills and work orders into your own dashboards and tools
  - creating leases and moving them through notice to terminated
  - posting rent charges and payments
  - entering bills and owner draws
  - all of this with tightly scoped, read-only-capable keys
- **Not built for:**
  - real-time alerts (no webhooks)
  - bank reconciliation
  - applicant and screening data
  - general journal entries
  - safe retries of money-moving writes
  - voiding, archiving or deleting records without joining a beta program

## Bottom line for a property manager
Propertyware is property management software built for single-family rentals. Its Open API reaches most of what runs the business. The published documentation shows you can read nearly everything and create or update leases, tenants, charges, payments, bills, owner draws and work orders, and each tool can get its own narrowly scoped key, including read-only keys for AI agents.

The biggest strength is that breadth plus fine-grained key permissions. The biggest limitation is cost: API access is a paid add-on at $1 per unit per month, and that alone holds the grade at C, even though its capability coverage would allow a B.

Beyond cost, the published documentation shows no webhooks, no protection against duplicate posts or overwrites, no bank-reconciliation or applicant endpoints, and the same generic code on every error. Most void, archive and delete actions are beta-only.

Propertyware is a PMS, not a bank, and no banking provider is identified in these materials. The API records bank and deposit accounts but documents no trust reconciliation, so your bank and the Propertyware app still handle that.
