# API Report Card: Property Meld — Property Meld maintenance platform, REST API v2

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date run: 2026-11-30
- Provisional evidence-packet version or ID: PMELD-EP-2026-11-30-P1
- Final evidence-packet version or ID: PMELD-EP-2026-11-30-F1 (frozen 2026-11-30)
- Evidence-discovery mode: supplied final packet. Three independent grading runs, then reconciliation. There was no new discovery, no sources were added, and no API calls were made.
- Evidence tier: baseline verified
- Credential: an account OAuth client-credentials pair the tester labeled "Read Only". It was used for read calls only (packet header; L01).
- Minimum live-test battery: complete (packet Part 7, steps 1–5). L24 was the one request sent without an Authorization header. All three runs disregarded it and relied on L23 (a deliberately wrong key), which returns the same 401.
- Live tests performed:
  - L01 token; L02/L05 check_token; L04 management; L06 ping
  - L07–L10 meld paging, deep offset and limit cap
  - L11–L19 updated-since, window, status and ordering filters
  - L20–L27 deliberate errors
  - L28–L47 resource reads
  - L48 OpenAPI retrieval
- Documentation-graded checks:
  - Write-path checks: C1.2, C1.3, C2.4 and C2.9. C2.8 is N-A.
  - C1.4: no events exist, so it was graded from documentation; the polling filter was live-tested.
  - C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1–C5.2
- Checks applicable: 27 of 28. N-A: C2.8 (no webhooks or events). Unverified: none.

## Final evidence packet manifest
- S01 https://propertymeld.com/ [Documented]
- S02 https://docs.propertymeld.com/ (ReadMe hub, v2.0) [Documented]
- S03 https://docs.propertymeld.com/llms.txt [Documented]
- S04 Making your first API request (.md, updatedAt 2026-04-13) [Documented]
- S05 OpenAPI Schema guide (.md, 2026-04-13) [Documented]
- S06 Idempotent requests (.md, 2025-09-15) [Documented]
- S07 Rate Limiting/Throttling (.md, 2026-11-03) [Documented]
- S08 Permissions (.md, 2026-08-20) [Documented]
- S09 Managing API Keys (.md, 2026-11-05, with an embedded screenshot of the API Keys page) [Documented]
- S10–S18 Recipes (2025-09-15) [Documented]
- S19 Changelog https://docs.propertymeld.com/changelog [Documented]
- S20 API reference, 94 per-operation .md pages (packet Appendix A–C) [Documented]
- S21 OpenAPI 3.0.3 at https://api.propertymeld.com/api/v2/schema/ [location Documented (S05); retrieval Live-tested, L48]
- S22 https://propertymeld.com/pricing/ [Documented]
- S23 https://propertymeld.com/terms-of-use/ [Documented]
- S24 https://status.propertymeld.com/ [Documented]
- S25 Integration Partners page [Documented]
- S26 Nexus pages [Documented]
- S27 Who We Help [Documented]
- S28 Help Center searches [Documented]
- S29 github.com/Property-Meld [Documented]
- S30 Verification-pass searches (docs site and corpus) [Documented]
- L01–L48 live-test log, 2026-11-30 [Live-tested]
- Standard locations checked (packet Part 4, 2026-11-30):
  - llms.txt: 404 at the root, 200 on the docs host
  - llms-full.txt: 404 on both
  - openapi.json, openapi.yaml, swagger.json: 404 on both
  - sitemap.xml: root 301 to an index with no developer pages; docs host 404
  - /changelog: root 404; docs host 200, with one entry from "over 3 years ago"
  - /release-notes: 404 on both
  - status.propertymeld.com: 200 (Atlassian Statuspage)
  - MCP server page: none (/.well-known/mcp.json 404; no MCP Registry listing)
  - OpenAPI at its documented location: 200 with the credential
- Documentation-home sequence (packet Part 3), completed before any documentation-dependent mark:
  1. Vendor pointers: no API link in the header, footer or help center; the API root redirects to login; /.well-known/api-catalog 404; no MCP Registry listing.
  2. Common hosts: docs.propertymeld.com found.
  3. Searches: no first-party results beyond the docs; the GitHub org has no SDK or MCP server; npm has nothing.

## Evidence-amendment log
- A1–A11 (packet Part 8): S30 searches were added during the tester's controlled verification pass for:
  - C1.4 and C2.8 (webhooks)
  - C3.5 (sandbox)
  - Items 3, 16 and 19 (assignment) and item 18 (cancel)
  - C2.9 (concurrency)
  - C2.10 and C4.4 (versioning and changelog)
  - C2.11 and C2.5 (traceability and backoff)
  - C3.2, C3.4 and C3.6 (OAuth and keys)
  - C4.2, C4.3 and the MCP step (MCP and SDK)
- A10 was a web search, which found no first-party pages. A11 checked that the docs navigation was complete (C4.1). Nothing was removed.
- Nothing was added during the three grading runs or the reconciliation.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-30
- Runs 1–3 (PLM; this prompt and the frozen packet only; no vendor-specific guidance): all 2026-11-30, run at the same time as three separate, independent subagents. Each got only methodology v1.2 and packet PMELD-EP-2026-11-30-F1, was told which run it was, and graded once.
- Run results: Run 1 **86 (B)** · Run 2 **86 (B)** · Run 3 **86 (B)**. The letter, score, binding gate (gate 2) and placement share (13.5/21) were the same in all three.
- Check-level agreement: **24 of 27 applicable checks unanimous**. The three that differ are the computed percentages C1.1–C1.3, which move only because of the checklist-item differences below. C1.4 and all 24 marks in Categories 2–5 were identical, and every run marked C2.8 N-A. Checklist items: 16 of 20 unanimous.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| Item 10 Links to PMS records (important, 2) | 0.5 | 0.5 | 1.0 | **0.5** | `integration_partner_id` is **read-only** on melds, properties, units, vendors, residents and owners, including on meld/unit/property create (App. C). Only invoice `external_invoice_id` is writable. An operator who creates melds or units from their own system cannot stamp the PMS ID on them, so the object is "materially read-only where writes are operationally expected." |
| Item 16 Assign it (critical workflow, 3) | 0.0 | 0.5 | 0.5 | **0.5** | Meld create and update (App. C) accept a write-only `maintenance` field (array<object>). The same reference defines the `maint` filter as the "assigned maintenance id (1=vendor/external, 2=internal)" (App. B). So a documented write path exists, but its item structure is not documented and there is no guide or endpoint for assigning (S30). That fits the methodology's definition of partial: "present but … only partly documented." Run 1's 0.0 treated the undocumented structure as absence. |
| Item 19 Reassign vendor/technician (important lifecycle, 2) | 0.0 | 0.5 | 0.5 | **0.5** | The same `maintenance` field is accepted on PUT/PATCH `/meld/{id}/` (App. C), with the same partial documentation. Resolved together with item 16 for consistency. |
| Item 20 Approve/reject estimate or invoice (important lifecycle, 2) | 0.5 | 0.0 | 0.5 | **0.5** | `PATCH /estimates/{id}/accept/` and `/reject/` are documented operations (App. A, C), but S08 grants accept/reject only to the Vendor access level, and there is no invoice approve/reject operation. The action exists in the API but is only partly available to an operator. That is the same treatment all three runs gave items 5, 12 and 13, where the endpoints exist but S08 limits writes to other access levels. |
| C1.1 Object coverage | 78.57% | 78.57% | 82.14% | **78.57%** | Follows item 10 |
| C1.2 Write coverage | 66.67% | 83.33% | 83.33% | **83.33%** | Follows item 16 |
| C1.3 Lifecycle coverage | 14.29% | 14.29% | 28.57% | **28.57%** | Follows items 19 and 20 |

- Unresolved disagreements: **none that affect the result.** The judgment call with the most room is items 16 and 19, if the undocumented `maintenance` field were given no credit (run 1's view). Taking the lowest disputed mark on every item (10 = 0.5, 16 = 0, 19 = 0, 20 = 0) gives the worst case:
  - Capability coverage: 63.64%
  - Write coverage: 66.67%
  - Gate 2: still B
  - Placement share: still 13.5/21
  - Score: still **86 (B)**

  Taking the highest disputed marks gives 73.86% coverage and also 86 (B). The published score is the same under every combination the runs produced.

## API eligibility
- Qualifying API: yes
- Interface label: none
- API operator: Property Meld Inc. [S21 OpenAPI info: "Property Meld API", version "2", server api.propertymeld.com "Property Meld Production Application"; S20] [Documented]
- Access or credential issuer: Property Meld, through the self-serve API Keys page in the customer's Nexus hub [S09; OAuth token endpoint S04] [Documented]
- Eligibility basis: a documented REST API v2 with 94 operations exposes Property Meld's own work-order, property, resident, vendor, estimate and invoice functions. Access is OAuth client-credentials issued by Property Meld [S04, S09, S20; live L01–L48].

## Context
- Product type: Maintenance/operations
- What the API is for and its core objects and workflows: the API reads and writes Property Meld's maintenance system of record. Its core objects are "Melds" (work orders) and their status, vendor and technician assignment, scheduling, residents, units and properties, files, chat, estimates and invoices. Its core workflows are creating a work order, assigning it, and moving it to completion.

## Provider and property-management fit
- What this product is: property maintenance software that runs each repair from request to resolution for property-management operators [S01, S27] [Documented]
- Bank status, when relevant: N-A (no banking product described) [packet Part 1; S22]
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: a maintenance work-order platform with resident, vendor, technician and owner portals. Invoices and bills sync to the operator's accounting system [S25, S28] [Documented]
- Property-management fit: PM-specialized [S01, S27, S22] [Documented]
- Documented PM-specific workflows [S22, S25, S27, S28]:
  - Resident repair intake and triage (MAX)
  - Vendor dispatch and scheduling
  - Owner/investor approval of repairs and estimates
  - Technician scheduling and work logs
  - Turns and projects
  - Invoice and bill sync to AppFolio, Buildium, Rent Manager, Propertyware, Yardi and Rentvine
- Trust or fiduciary workflow support, when relevant: N-A (the product does not hold or move client funds)
- Operational role and dependencies: Property Meld is the maintenance system of record. Portfolio and contact data come from the operator's PMS, and approved invoices and bills flow back to it [S25, S28].

## Coverage classification (fixed before inspection)
- Checklist: Maintenance/operations published list, no deviation (packet Part 2, frozen 2026-11-30 before inspection; all three runs used it unchanged)
- Size (re-added by code from the item rows): 20 items, total weight 44. Objects: 14 items, weight 28. Workflows: 3 items, weight 9. Lifecycle actions: 3 items, weight 7. These match the packet's stated totals.
- One missing critical item = 3/44 = **6.82%** of capability coverage

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| 1 Work orders | object | critical | 3 | present (GET/POST meld, GET/PUT/PATCH meld/{id}; Property Manager meld write per S08; L07–L19, L28) | 1.0 |
| 2 Status transitions | object | critical | 3 | partial: `status` is read-only on create/update; only completion (`/complete/`) and vendor accept/reject change status; no cancel or free transition (App. C; L15) | 0.5 |
| 3 Vendor/technician assignment | object | critical | 3 | partial: assignment can be read (`vendor_assignment_requests`, `in_house_servicer_ids`, `assigned_technicians`; L07, L28); the only write path is the write-only `maintenance` array, whose item structure is undocumented (App. C; S30) | 0.5 |
| 4 Vendors | object | important | 2 | present: vendor list/detail/PUT/PATCH/DELETE; new vendors are added via `POST /vendor_invite/` (App. A; S10; L35, L46) | 1.0 |
| 5 Scheduling/appointments | object | important | 2 | partial: appointments can be read on melds (L28, L31); schedule/reschedule/cancel endpoints exist, but S08 grants them only to the Vendor access level, not Property Manager | 0.5 |
| 6 Residents | object | important | 2 | present: full create, read, update and delete (App. A; L36) | 1.0 |
| 7 Units/properties | object | important | 2 | present: full create, read, update and delete on property and unit (App. A; S11; L33, L34) | 1.0 |
| 8 Photos or attachments | object | important | 2 | present: signed upload URL plus add-media; file lists (App. A; S15; L32, L47) | 1.0 |
| 9 Messages or comments | object | important | 2 | present: GET/POST meld chat with visibility flags (App. A, C; S16; L29) | 1.0 |
| 10 Links to PMS records | object | important | 2 | partial: `integration_partner_id` can be read on meld, property, unit, vendor, resident and owner but cannot be written, even on create; only invoice `external_invoice_id` is writable (App. C; L33–L35, L39) | 0.5 |
| 11 Entry permission and access instructions | object | important | 2 | present: writable `permission_to_enter`, `tenant_presence_required`, `maintenance_notes`, pets; filters `pte`, `tpr` (App. B, C; L28) | 1.0 |
| 12 Estimates | object | optional | 1 | partial: can be read (L38); create/accept/reject documented, but S08 lists estimates as read-only for Property Manager | 0.5 |
| 13 Invoices | object | optional | 1 | partial: can be read (L39, L40); create/update documented, but S08 lists invoices as read-only for Property Manager | 0.5 |
| 14 Owner approval | object | optional | 1 | present: writable `owner_approval_status` enum; filters `owner_approval`, `ack_approval` (App. B, C; L07) | 1.0 |
| 15 Create a work order | workflow | critical | 3 | present: `POST /api/v2/meld/` (App. A, C; S08) | 1.0 |
| 16 Assign it | workflow | critical | 3 | partial: no documented assign endpoint or guide; the write-only `maintenance` field on meld create/update, read with the `maint` filter definition, is the assignment path, but its structure is undocumented (App. B, C; S30) | 0.5 |
| 17 Transition its status to completion | workflow | critical | 3 | present: `PATCH /meld/{id}/complete/` (is_complete, date, reason); Property Manager write per S08 | 1.0 |
| 18 Cancel a work order | lifecycle | critical | 3 | absent: `status` is read-only; no meld-cancel endpoint; the S30 "cancel" search finds only appointment cancel and the Vendor-level `/meld/canceled/` list (L30 returned 400 for this key) | 0.0 |
| 19 Reassign the vendor or technician | lifecycle | important | 2 | partial: the same undocumented `maintenance` write field via PUT/PATCH; vendor-side `/reject/` only (App. C; S30) | 0.5 |
| 20 Approve or reject an estimate or invoice | lifecycle | important | 2 | partial: `PATCH /estimates/{id}/accept/` and `/reject/` are documented, but S08 grants them only to the Vendor level; no invoice approve/reject endpoint (App. A, C; S08) | 0.5 |

## Functional coverage map
- Core objects:
  - Present: work orders (3), vendors (2), residents (2), units/properties (2), photos/attachments (2), messages (2), entry permission (2), owner approval (1)
  - Partial: status transitions (3), vendor/technician assignment (3), scheduling (2), PMS links (2), estimates (1), invoices (1)
- Primary operational workflows:
  - Present: create a work order, transition to completion
  - Partial: assign it
- Lifecycle actions:
  - Absent: cancel a work order (critical, 3)
  - Partial: reassign vendor/technician (2), approve/reject estimate or invoice (2)

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: **78.57%** (22.0 / 28) [Documented + Live-tested] [App. A–C; S08; L07–L47]
- C1.2 Write coverage: **83.33%** (7.5 / 9; all three workflow rows write or act) [Documented] [POST /meld/; PATCH /meld/{id}/complete/; `maintenance` field, App. C]
- C1.3 Lifecycle coverage: **28.57%** (2.0 / 7) [Documented] [S30 cancel search; estimates accept/reject, S08]
- C1.4 Change notification: **partial** [Documented + Live-tested]
  - There are no webhooks or events anywhere: S20 and S21 have no `webhooks` member, and the S30 search for "webhook" found 0 results.
  - The meld list documents `updated__gte/lte`, `status`, `completed__*` and `last_closed_date__*` filters (App. B).
  - Live tests confirmed that the updated-since filter is honored (L11, L17, L19) and that status filtering works (L15). Efficient incremental polling can detect the critical changes.

Gate 2 math:
- Capability coverage: **71.59%** (31.5 / 44)
- Write coverage: 83.33%
- C1.4: partial
- Critical item scored 0: Cancel a work order
- Unverified weight: 0%
- Gate 2 allows: **B** (coverage is at least 0.60 but below 0.85, and the zero-scored critical item also caps it at B)
- Verification coverage: 100% (4/4)

What this means for you: you can create work orders, add entry instructions, post chat messages, upload photos, mark jobs complete, and keep properties, units and residents in sync. The published documentation shows no way to cancel a work order. Assigning or reassigning a vendor depends on a field whose format is not explained. You can read your PMS's IDs on Property Meld records but can't set them yourself. There are no push alerts, so your tool has to check for changes on a schedule.

## Category 2: API Design, Reliability, and Operability (placement)
- C2.1 Modern API conventions: **yes** [Documented + Live-tested]. Resource-oriented REST with GET/POST/PUT/PATCH/DELETE, JSON, and OpenAPI 3.0.3 (App. A; S21; L07–L47).
- C2.2 Consistent typing: **partial** [Documented + Live-tested]. Core meld fields are type-consistent. The exceptions:
  - Management `multitenant_id` is documented as `string` but returned as an integer (L04), and the header is typed integer (packet Part 6 item 5).
  - Estimate line-item `amount` comes back as a JSON number (`420.0`) next to a string `unit_cost`, and estimate `total` is returned as a number (L38). That is binary floating-point money on estimates.
  - Property `maintenance_limit` is number:double on create and string on read (App. C).
  - Core invoice and expenditure money uses decimal strings (L39, L40), so the inconsistencies are confined to non-core fields.
- C2.3 Structured errors: **partial** [Live-tested + Documented]. HTTP statuses are correct and the messages are readable (L20, L22, L23, L25, L26). However, there is no machine-readable error code, the error shapes vary (`detail`, field-keyed, `error`), one 404 comes back as an HTML page (L27), and the reference documents no error schema (S20).
- C2.4 Duplicate prevention: **yes** [Documented]. Per S06, all POST requests accept an idempotency key, and the stored result is returned for 24 h; PUT/PATCH/DELETE are naturally idempotent. Limitation noted: the header is spelled `X-IdempotencyKey` in S06 and `X-Idempotency-Key` in S16 (packet Part 6 item 1).
- C2.5 Graceful handling under load: **partial** [Documented]. S07 documents 50 req/s for reads, 10 req/s for writes, and a 429 with exponential-backoff advice. No `Retry-After` or rate-limit headers are documented, and none appeared on the 48 responses (packet Part 6 item 10). Evidence parity caps this at partial.
- C2.6 Pagination: **partial** [Live-tested + Documented]. limit/offset with `count`, `next` and `previous` works (S14; L07–L09). However, `limit=1000` was silently capped at 500, an undocumented cap (L10); an invalid limit was silently ignored (L21); and no stable ordering is documented.
- C2.7 Bulk or incremental export: **partial** [Documented + Live-tested]. Updated-since filters plus pagination exist on meld, property and unit, and `last_updated_gte` on several other resources (App. B; L11, L17, L19). There is no dedicated bulk or export path, and work_log, tag, file and vendor_invite have no updated-since filter.
- C2.8 Webhook security and delivery: **N-A**. There are no webhooks or events (S20, S21, S30); their absence is already counted in C1.4.
- C2.9 Concurrency and conflict control: **no** [Documented]. The reference has no ETag, If-Match or version field and no 409/412 semantics (S20, S30).
- C2.10 Versioning and backward compatibility: **partial** [Documented]. There is a `/api/v2/` path version and info.version "2" (S20, S21). However, there is no definition of breaking changes and no deprecation notice period, and the two deprecated operations carry no dates (S20). The terms allow changes "often without prior notice" (S23).
- C2.11 Request traceability: **partial** [Live-tested]. Every response carried a unique `CF-RAY` header (48/48), but it is not documented or described as usable with support (packet Part 6 item 10; S30).
- C2.12 Service availability and status transparency: **yes** [Documented]. The public Statuspage has a Past Incidents history, an incident feed with 50 incidents, and 90-day uptime figures (System 100%, integrations 99.99%) (S24). There is no SLA and no separate API component.

Checks earned: 6.5 of 11 applicable; verification coverage = 100% (11/11)

What this means for you: this is a normal, modern REST API with safe retries on create calls and a public status page. Expect rough edges:
- Errors don't carry codes your automation can branch on.
- Nothing stops two tools from overwriting each other's changes.
- Requests for more than 500 records per page are silently cut to 500.
- The vendor's terms allow changes without prior notice.

## Category 3: Access Control and Safe Automation (placement)
- C3.1 Read-only credentials: **yes** [Documented]. S09 documents creating read-only keys ("Create Read-Only API Key" in the screenshot). Note: the token for the tester's read-only key reported `"scope": "read write"` (L01). Writes were not attempted, so enforcement was neither confirmed nor contradicted.
- C3.2 Scoped credentials: **partial** [Documented]. Each key is either read-only or full access (S09), and there are broad access levels (Property Manager / Vendor / Inspection Partner) set through support (S08). There is no scoping by resource or action, and the screenshot shows no scope picker.
- C3.3 Multiple keys: **yes** [Documented]. The S09 screenshot lists two keys ("Showing 1-2 of 2 API Keys").
- C3.4 Rotation and revocation: **yes** [Documented]. Each key has a self-serve Revoke action (S09 text and screenshot).
- C3.5 Test environment and isolation: **no** [Documented]. The docs, help center and web search show no sandbox or test mode (S28, S30, A2, A10), and the OpenAPI server list is production only (S20).
- C3.6 Delegated access: **partial** [Documented]. Operators get only client-credentials keys (S04; S30 found no authorization_code). S08 describes Inspection Partner access "scoped to the management company that authorized the integration". Delegated access therefore exists for partners only and is not documented for operators.

Checks earned: 4.0 of 6 applicable; verification coverage = 100% (6/6)

What this means for you: you can create a separate read-only key for each tool and revoke any of them yourself, which is good practice for AI agents. You can't limit a key to particular properties or actions, and there's no sandbox, so testing touches live data. There's also no "Sign in with Property Meld" flow for connecting third-party apps.

## Category 4: Documentation and AI-Agent Readiness (placement)
- C4.1 Complete self-serve reference: **partial** [Documented]. The public ReadMe reference covers all 94 operations, with an auth guide and schemas (S02, S04, S20). However, only the token operation has a response example, no error responses are documented, the recipe examples are placeholders, and assignment is not explained (S20; packet Part 6 item 13).
- C4.2 Machine-consumable integration path: **yes** [Documented]. There is an OpenAPI 3.0.3 document at the documented location (S05/S21; 94 operations), and the public reference pages carry complete per-operation OpenAPI definitions (S20). There is no SDK and no MCP server.
- C4.3 AI-readable documentation: **yes** [Documented]. The docs `llms.txt` (S03) indexes every guide, every recipe and all 94 operations as per-endpoint Markdown pages, each holding that operation's full definition. This check credits llms.txt and the per-endpoint Markdown only; the OpenAPI document is credited in C4.2.
- C4.4 Kept current: **partial** [Documented]. Page `updatedAt` stamps run up to 2026-11-05 (S04–S09, App. A), but the changelog has one substantive entry dated "over 3 years ago" and no release or deprecation notes (S19).
- AI agent path: none found (no official MCP server). There is an OpenAPI 3.0.3 specification and no official SDKs. MCP standard version checked: N-A [packet Parts 3–4; S29; A9].

Checks earned: 3.0 of 4 applicable; verification coverage = 100% (4/4)

What this means for you: an AI coding tool can read Property Meld's docs well, because there is an llms.txt file and a full machine-readable spec. Human developers will miss worked examples and error documentation, and the changelog won't tell you what changed.

## Category 5: Accessibility and Cost (gate 1)
- C5.1 Self-serve API key: **yes** [Documented]. Per S09 (2026-11-05), customers create read-only or full-access keys themselves on the API Keys page of the Nexus hub. An older recipe (S17, 2025-09-15) says credentials come from support; the current, dated guide with a screenshot governs. Learning the account's access level goes through support (S08), but that does not block key creation.
- C5.2 Not commercially gated: **yes** [Documented]. The single Ops plan ($2.00/unit/month) lists "API access for customer-built agent interactions". There is no separate API price, tier or add-on (S22).

Gate 1 allows: A (both yes); verification coverage = 100% (2/2)

What this means for you: if you're a Property Meld customer, API access is included in the standard plan and you can make your own keys.

## Grade
- Gate 1, open access: allows A (C5.1 yes, C5.2 yes)
- Gate 2, documented capability: allows B (capability coverage 71.59%; the critical item "Cancel a work order" scored 0)
- Letter from the gates: B; binding gate: **gate 2**
- Placement share: 13.5 of 21 Category 2–4 checks = 64.29% (Cat 2: 6.5/11, Cat 3: 4.0/6, Cat 4: 3.0/4)
- Score math: 80 + round(9 × 0.642857) = 80 + round(5.786) = 80 + 6 = **86 (B)**
- Official MCP server (one-step bump): no. None was found in the MCP Registry, docs, help center, GitHub or npm (packet Parts 3–4, A9). Not applied.
- Published numeric score: **86 / 100**
- Letter grade: **B**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (27/27 applicable checks scored). No group is Unable to verify, unverified checklist weight is 0% (limit 30%), and overall coverage is above 80%.
- Partial-result flag: no
- Unresolved evaluator disagreements: none with any score effect (see "Grading runs")

Calculation (python3, at reconciliation):

| Measure | Value |
|---|---|
| Objects | 22.0 / 28 = 0.785714 |
| Workflows | 7.5 / 9 = 0.833333 |
| Lifecycle | 2.0 / 7 = 0.285714 |
| Capability coverage | 31.5 / 44 = 0.715909 |
| One critical item | 3 / 44 = 0.068182 |
| Placement share | 13.5 / 21 = 0.642857 |
| 9 × share | 5.785714, rounds to 6 |
| Score | 86 |

Coverage for each run's own marks: run 1 0.659091, run 2 0.693182, run 3 0.738636. All give B and 86.

## Good for / Not built for
- Good for: syncing work orders, properties, units, residents and invoices into your own reports or PMS; creating work orders from your own intake tools; posting chat updates, uploading photos and marking jobs complete.
- Not built for: canceling work orders, clearly documented vendor dispatch or reassignment, instant push alerts, or safe testing in a sandbox.

## Bottom line for a property manager
Property Meld is a maintenance platform built for property managers. It is not a PMS or a bank. Its API is included in the standard plan, and you can create keys yourself.

Through the API you can:
- Create and update work orders
- Add entry notes, photos and chat messages
- Mark jobs complete
- Pull nearly all maintenance data for reporting or syncing

The biggest strength is open, well-indexed documentation that AI tools can read, backed by a full OpenAPI spec and safe retries on create calls.

The biggest limitation is the work-order lifecycle:
- The published documentation shows no way to cancel a work order.
- Vendor assignment depends on a field whose format is undocumented.
- There are no webhooks and no sandbox.

You will still need your PMS for leases, accounting and bank activity. You will also need a scheduled job that checks for changes, since the API sends no alerts.
