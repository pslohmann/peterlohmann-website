# API Report Card: Enduring Labs Mason (Mason External API v3)

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) at high effort, three independent grading runs, reconciled below
- Date run: 2026-12-01
- Report basis: the final reconciled card. Run 3's report text is the base, because its marks match the resolved marks on every check and coverage row.
- Provisional evidence-packet version or ID: MASON-EP-2026-11-30-v0.1
- Final evidence-packet version or ID: MASON-EP-2026-11-30-v1.0 (frozen 2026-11-30 23:01:53 UTC)
- Evidence-discovery mode: supplied final packet (tool-enabled discovery was performed in the evidence session)
- Evidence tier: baseline verified
- Credential: vendor-provided read-only demo key for a sample account with fictional data (published in S5/S6), used for GET calls only. Accepted under methodology step 10 ("a sandbox or vendor-provided test-account key is also acceptable").
- Minimum live-test battery: complete (step 1: L1, L10; step 2: L1–L4; step 3: L5–L7; step 4: L8–L10; step 5: headers on L1–L13 and L11)
- Live tests performed: 13 GET requests, L1–L13 (packet section 9)
- Documentation-graded checks: C1.2, C1.3, C1.4, C2.4, C2.9 (write path; ETag existence observed on L4 only), C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1, C5.2
- Checks applicable: 27 of 28 (N-A: C2.8, no webhooks or events offered; unverified: none)

## Final evidence packet manifest
- S1 `https://www.thisismason.com/` [Documented]
- S2 `https://www.thisismason.com/llms.txt` [Documented]
- S3 `https://www.thisismason.com/sitemap.xml` [Documented]
- S4 `https://www.thisismason.com/robots.txt` [Documented]
- S5 `https://www.thisismason.com/docs/api-reference` [Documented]
- S6 `https://www.thisismason.com/docs/api-reference/api.md` [Documented]
- S7 `https://mason.enduring-labs.com/api/external/v3/openapi.json` (info.version `3-87c097f5db484d58`) [Documented]
- S8 `https://mason.enduring-labs.com/api/external/v3/changelog` [Documented]
- S9 `https://www.thisismason.com/legal/terms` [Documented]
- S10 `https://statuspage.incident.io/mason` [Documented]
- S11 product pages `/emergency`, `/intake`, `/vendor-dispatch`, `/in-house-maintenance`, `/invoicing` [Documented]
- S12 `https://github.com/enduring-labs` [Documented]
- S13 `https://github.com/enduring-labs/mason-plugins` [Documented]
- S14 `https://mason.enduring-labs.com/docs/mcp` [Documented]
- S15 `https://mason.enduring-labs.com/docs/mcp/privacy` [Documented]
- S16 `/.well-known/oauth-protected-resource` and `/.well-known/oauth-authorization-server` on `mason.enduring-labs.com` [Documented]
- S17 `mason-plugins/skills/mason-work-orders/SKILL.md` and `mason-dispatch/SKILL.md` [Documented]
- L1–L13 live GET calls, 2026-11-30 22:53–22:54 UTC [Live-tested]
- Standard locations checked (2026-11-30, packet section 5): `llms.txt` 200; `llms-full.txt` 404; `/openapi.json` 200 (resolves to S7); `/openapi.yaml` 404; `/swagger.json` 404; `/sitemap.xml` 200; `/robots.txt` 200; `/changelog` 404; `/release-notes` 404; API changelog 200 (S8); status page 200 (S10); `mason.enduring-labs.com/llms.txt` 404; `/docs` 404; `/docs/mcp` 200 (S14); MCP standard version not stated.
- Documentation-home sequence (packet section 4): vendor pointers found ("Developer API" and "Status Page" links in S1 header/footer; llms.txt links); API root 404; `/.well-known/api-catalog` 404 on both hosts; MCP Registry no Mason entry on first page; common doc subdomains do not resolve; web searches no new first-party results; GitHub org found (S12); npm no official package. Sequence completed.

## Evidence-amendment log
- A1 (items 8, 9): code search of S7 for photo/attachment/comment fields on WorkOrder and Visit; none found (S7-H).
- A2 (items 8, 9; C4.2): two plugin skill files read (S17); MCP create/update/dispatch tool names found.
- A3 (C1.4, C2.8): "webhook" 0 matches in S7; domain search returned nothing.
- A4 (C2.5): 429 and 200 headers read in S7; `Retry-After` on 429 only (S7-C).
- A5 (C2.7, C3.5, C5.2, C2.12): domain search returned nothing; "sandbox", "per minute", "requests per" 0 matches.
- A6 (C3.3): only rotation wording in S7-A para 2.
- A7 (C3.6; MCP version): OAuth metadata documents read (S16).
- A8 (C2.12): no incident-history list or feed on the status page; `/history` resolves to main page.
- A9 (C2.2): nested money and hours fields extracted (S7-G).
- A10 (industry fit): domain search returned nothing.
- No grading run added sources, repeated discovery, or made API calls.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-30
- Runs 1–3 (PLM; methodology v1.2 and the frozen packet only; no vendor-specific guidance; run simultaneously as three separate agents on Claude Opus 5.5 at high effort): 2026-12-01
- Final result of each run before reconciliation: Run 1 97 (A+), Run 2 97 (A+), Run 3 97 (A+). All three marked the run baseline verified and publishable.
- Check-level agreement: **25 of 27 applicable checks unanimous** (C2.8 was N-A in all three runs). The two non-unanimous checks are C1.1, which follows from three coverage-map rows, and C2.10. At the coverage-map level, 17 of 20 rows were unanimous.

| Check or row | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| Row 8: photos or attachments on a work order (important, 2) | 0.5 | 0.0 | 0.0 | **0.0** | `WorkOrder` and `Visit` have no photo, image, file, or attachment field, and no operation uploads a file (S7-H). Run 1 credited `TextMessage.mediaUrls`. That field is media on a text message, not an attachment on a work order, and the checklist item is scored as written. |
| Row 9: messages or comments on a work order (important, 2) | 1.0 | 0.5 | 0.5 | **0.5** | Through the REST API, messages are read-only via `/emails`, `/text-messages`, and `/calls` filtered by `masonWorkOrderId`. The API has no note, comment, or message write (S6 communications; S7-H). Run 1 credited note-writing through the MCP server (S14). The methodology assigns MCP credit to C3.6, C4.2, C4.3, and the MCP step only (How scoring works; Final integrity check), and S14 gives one example task without a tool definition. So the REST API's read-only access sets the row: 0.5. |
| Row 14: owner approval (optional, 1) | 1.0 | 0.5 | 0.5 | **0.5** | An owner's decision made outside Mason can be recorded (`approvedByRole`/`rejectedByRole: owner`) and read (S6 estimates; S7-E), but no API operation sends an estimate to the owner for approval. That is a missing non-critical operation, which scores 0.5. |
| C1.1 Object coverage | 89.29% | 80.36% | 80.36% | **80.36%** | Follows from rows 8, 9, and 14 above (22.5 of 28 object weight). |
| C2.10 Versioning and backward compatibility | yes | partial | yes | **yes** | All five elements the check lists are documented: path versions; a written breaking vs non-breaking definition; at least 6 months' deprecation notice; `Deprecation`/`Sunset` headers; and no "with or without notice" clause in the terms (S7-A ¶6; S9). C2.10 grades the written contract, and no check may impose requirements beyond its definition. Run 2 lowered the mark because the changelog shows breaking changes shipped inside v3 (2026-09-23, the day after the policy was published, and 2026-11-03), each with a stated reason (S8). That record is disclosed in the C2.10 note as a caveat. |

- Resolution method: each disagreement was settled against the frozen packet and the methodology text, not by averaging. The majority mark also matched the evidence in every case.
- Unresolved disagreements: none affect the outcome. The C2.10 judgment is the closest call. Scored partial (run 2's view), the placement share falls from 18/21 to 17.5/21, but 90 + round(6 × 0.8333) is still 95, so the published score stays 97 (A+). Run 1's coverage-map scoring gives capability coverage of 93.18% instead of 87.50%. That changes neither gate 2 (A) nor the score (97). **Every combination of the three runs' marks yields 97 / 100, A+** (computed in code; see the reconciliation transcript at the end).

## API eligibility
- Qualifying API: yes
- Interface label: none
- API operator: Enduring Labs, Inc. [S1 footer; S9 section 1; S13 plugin manifest]
- Access or credential issuer: Enduring Labs (keys created in the Mason app, Settings → API access) [S7-A para 2]
- Eligibility basis: a documented REST API "Mason External API", OpenAPI 3.1.0, 39 operations on 29 paths, base `https://mason.enduring-labs.com/api/external/v3`, bearer-key access, plus an official remote MCP server [S5, S6, S7, S13, S14]; authentication confirmed live [L1].

## Context
- Product type: Maintenance/operations tool
- What the API is for: it lets an operator read and act on Mason's maintenance records: work orders, their status and vendor/technician assignment, estimates and invoices, in-house technician appointments, and the communications Mason handles. Core objects are work orders, status transitions, and vendor/technician assignment; core workflows are creating, assigning, and completing a work order.

## Provider and property-management fit
- What this product is: an AI maintenance coordinator that takes resident maintenance calls, texts, and emails, dispatches vendors, and follows work orders to closure for residential property managers. [S1; S2]
- Bank status, when relevant: N-A (not presented as a bank or as holding funds) [S1; S9; S14]
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: maintenance orchestration software that sits on top of the operator's property management system. [S1 FAQ; S9 section 1]
- Property-management fit: PM-specialized [S1; S2; S11]
- Documented PM-specific workflows: maintenance intake, after-hours emergency line, vendor dispatch, estimates and approvals, in-house technician scheduling and routing, inspections, invoicing and bill coding. [S1; S2; S11]
- Trust or fiduciary workflow support, when relevant: not documented. Invoice approval does not create a bill or payment in the PMS. [S6 invoices]
- Operational role and dependencies: Mason runs the maintenance workflow, while properties, units, residents, owners, and vendors stay in the operator's connected PMS (AppFolio, RentVine, PropertyWare, Buildium, or Property Meld), which remains the system of record. [S7-A para 4]

## Coverage classification (fixed before inspection)
- Checklist: Maintenance/operations published list, used as written. No deviation. Frozen 2026-11-30T21:49:53Z (packet section 2).
- Size (re-added by code): 20 items, total weight 44 (objects 14, weight 28 · workflows 3, weight 9 · lifecycle actions 3, weight 7). Matches the packet's stated totals.
- One missing critical item = 3 ÷ 44 = 6.82% of capability coverage

| # | Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|---|
| 1 | work orders | object | critical | 3 | present: list/get/create/update [S6; S7-B; L1–L4] | 1.0 |
| 2 | status transitions | object | critical | 3 | present: PATCH `status` all 8 values; `status` filter; `status_changed` activity [S6; S7-F; L7] | 1.0 |
| 3 | vendor/technician assignment | object | critical | 3 | present: PATCH `assignment` `{vendorContactId}` or `{technicianContactId}`; `vendorContactId` filter [S6] | 1.0 |
| 4 | vendors | object | important | 2 | present: read; `POST /contacts` creates vendors (409 on PropertyWare/Buildium/Property Meld, where vendors are created in the PMS); PATCH of Mason-maintained fields. PMS is the vendor system of record. [S6 contacts; S7-A para 4] | 1.0 |
| 5 | scheduling/appointments | object | important | 2 | partial: in-house technician appointments can be booked, moved, reassigned, cancelled; no endpoint books or moves a third-party vendor appointment; visits read-only [S6 scheduling blocks, visits] | 0.5 |
| 6 | residents | object | important | 2 | present: tenant contacts read (mirrored from PMS, the system of record); PATCH of Mason-maintained fields [S6 contacts; S7-A para 4] | 1.0 |
| 7 | units/properties | object | important | 2 | present: read; PATCH `access`, `pauseOwnerOutreach`; records owned by PMS [S6 properties and units] | 1.0 |
| 8 | photos or attachments on a work order | object | important | 2 | absent from the API: no photo/attachment field on WorkOrder or Visit, no upload operation [S7-H] | 0.0 |
| 9 | messages or comments on a work order | object | important | 2 | partial: read-only via `/emails`, `/text-messages`, `/calls` filtered by `masonWorkOrderId`; no note/comment/message write; only `statusNote` alongside a status change [S6 communications; S7-H] | 0.5 |
| 10 | links to PMS records | object | important | 2 | present: `WorkOrder.pms` (system, workOrderId, workOrderNumber), `pmsUniqueId` on units and contacts; created WOs are created in PMS [S7-H; L1] | 1.0 |
| 11 | entry permission and access instructions | object | important | 2 | partial: access codes/notes writable on units and properties; `hasEntryPermission` and `entryPermissionConditions` read-only and not settable on create or update [S7-H] | 0.5 |
| 12 | estimates | object | optional | 1 | present: read; approve/reject [S6 estimates; L13] | 1.0 |
| 13 | invoices | object | optional | 1 | present: read (24 filters); approve/reject [S6 invoices; L12] | 1.0 |
| 14 | owner approval | object | optional | 1 | partial: an owner's approval or rejection given outside Mason can be recorded (`approvedByRole`/`rejectedByRole: owner`) and read; no API operation sends an estimate for owner approval [S6 estimates; S7-E] | 0.5 |
| 15 | create a work order | workflow | critical | 3 | present: `POST /work-orders` (live accounts) [S6] | 1.0 |
| 16 | assign it | workflow | critical | 3 | present: PATCH `assignment` runs the same dispatch path as the app [S6] | 1.0 |
| 17 | transition its status to completion | workflow | critical | 3 | present: PATCH `status` `work_done`/`closed`, synced to PMS [S6] | 1.0 |
| 18 | cancel a work order | lifecycle | critical | 3 | present: PATCH `status: "cancelled"` [S6] | 1.0 |
| 19 | reassign the vendor or technician | lifecycle | important | 2 | present: PATCH `assignment` replaces assignee and sends the old vendor a cancellation; scheduling-block technician reassign [S6] | 1.0 |
| 20 | approve or reject an estimate or invoice | lifecycle | important | 2 | present: `PATCH /estimates/{id}`, `PATCH /invoices/{id}` [S6] | 1.0 |

## Functional coverage map
- Core objects: work orders (critical, 3) present; status transitions (critical, 3) present; vendor/technician assignment (critical, 3) present; vendors (important, 2) present; scheduling/appointments (important, 2) partial; residents (important, 2) present (read, PMS-owned); units/properties (important, 2) present (read plus access writes); photos/attachments (important, 2) absent; messages/comments (important, 2) read-only; links to PMS records (important, 2) present; entry permission and access instructions (important, 2) partial; estimates (optional, 1) present; invoices (optional, 1) present; owner approval (optional, 1) partial.
- Primary operational workflows: create a work order; assign/dispatch it; move it to `work_done`/`closed`. All three documented.
- Lifecycle actions: cancel a work order (critical, 3) present; reassign vendor or technician (important, 2) present; approve or reject an estimate or invoice (important, 2) present.

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: 80.36% (22.5 of 28) [Documented; Live-tested] [coverage table rows 1–14; S6; S7-B/F/H; L1–L4, L12, L13]
- C1.2 Write coverage: 100% (9 of 9) [Documented] [S6 `POST /work-orders`, `PATCH /work-orders/{id}` `assignment` and `status`]
- C1.3 Lifecycle coverage: 100% (7 of 7) [Documented] [S6 `PATCH /work-orders/{id}` `cancelled` and `assignment`; `PATCH /estimates/{id}`; `PATCH /invoices/{id}`]
- C1.4 Change notification: partial [Documented; Live-tested] No webhooks or events (S7 has no `webhooks` key; "webhook" 0 matches, S7-H). Efficient incremental polling can detect the critical changes: `updatedAfter` plus `status`/`vendorContactId` filters on `/work-orders`, `updatedAfter` on eight resources, the activity log's `after` filter with 34 event types, and a documented sync recipe [S7-A para 5; S7-E]; `updatedAfter` and `status` filters honored live [L5–L7].

Gate 2 math (code): capability coverage = 38.5 ÷ 44 = 87.50%; write coverage 100%; C1.4 partial; critical item scored 0: none; unverified weight: 0%; gate 2 allows: A; verification coverage = 4/4 = 100%.

What this means for you: you can create, dispatch, reassign, complete, and cancel work orders and approve or reject estimates and invoices through the API. The published documentation shows no way to attach photos, post a note or message on a work order, book a third-party vendor's appointment, or set entry permission. There are no webhooks, so you have to poll for changes, though the polling filters are good.

## Category 2: API Design, Reliability, and Operability (placement)
- C2.1 Modern API conventions: yes [Documented; Live-tested] Resource paths with GET/POST/PATCH, JSON, bearer auth [S7-B]; observed L1–L4.
- C2.2 Consistent typing: partial [Documented; Live-tested] IDs are UUID strings and booleans stay booleans (S7-F; L4, L12, L13), and top-level money is integer cents (`totalAmount`, `subtotal`, `tax`, `estimateAmount`, `approvedAmount`, `Unit.rent`). Limitation: money is not one consistent representation. `Invoice.items[]` and `Estimate.lineItems[]` amounts are JSON numbers in the document's own units, not cents (observed `unitPrice: 200` against `totalAmount: 28500`, L12). `Invoice.tenantChargeSignal.amount` is a number in dollars, `Visit.estimate.totalAmount` is a number "in whatever form it was stored", and `Visit.techHours[].hours` is a string (S7-G typing notes).
- C2.3 Structured errors: yes [Documented; Live-tested] `Error` = `error`, stable `code` enum (20 values), `requestId` [S7-A para 3; S7-D]; observed 404 `not_found`, 400 `invalid_parameter`, 401 `unauthorized` with correct statuses [L8–L10].
- C2.4 Duplicate prevention: yes [Documented] Required `Idempotency-Key` on all three POSTs (work orders, vendor contacts, scheduling blocks), with replay (`Idempotent-Replayed: true`), 422 on key reuse, and 409 in progress. Estimate and invoice decisions are naturally idempotent. Vendor dispatches are serialized, and re-assigning the same assignee returns 409. A repeated scheduling-block move returns 409 and a repeated cancel returns 200. [S6 work orders, estimates, invoices, contacts, scheduling blocks]
- C2.5 Graceful handling under load: partial [Documented] 429 with an integer `Retry-After` (seconds) and `rate_limited` code documented on all 37 business operations [S7-C]. Evidence parity cap: no rate-limit header appeared on any of 13 live responses and no 429 was met [packet section 9 header summary]. Documented behavior is not confirmed by an observed signal.
- C2.6 Pagination: yes [Documented; Live-tested] Cursor pagination, `limit` 1–100, stable keyset order (`createdAt` desc, then ID), `hasMore`/`nextCursor` [S6 list behavior]. Observed: three pages, six distinct IDs, strictly descending order, `nextCursor` absent when `hasMore` false [L1–L3, L6]. (`/on-call-coverage` is a bounded date-range query with no cursor, which is not a large-collection traversal.)
- C2.7 Bulk or incremental export: yes [Documented; Live-tested] Documented incremental sync recipe: `updatedAfter` (or `createdAfter`) plus cursor traversal, with an overlap window and first load as an unbounded traversal [S7-A para 5]. `updatedAfter` honored live [L5, L6]. No dedicated bulk-export job ("there is no separate bulk-export job"), which the check's yes definition does not require when documented incremental sync exists. Weakness noted: scheduling-block changes after creation are tracked only through a best-effort activity-log signal.
- C2.8 Webhook security and delivery: N-A. No webhooks or events are offered [S7; S7-H]. The absence is already penalized in C1.4.
- C2.9 Concurrency and conflict control: partial [Documented; Live-tested] ETag/If-Match/412 on work orders, estimates, invoices, contacts, properties, and units [S6; S7-C]. Limitations: (a) scheduling blocks, a mutable write resource, have no ETag and do not evaluate `If-Match` [S6 scheduling blocks]; (b) `If-Match` is optional and the guide says the check does not lock the record, so a change made while a request is applied is not detected [S6]; (c) the live ETag arrived as a weak validator (`W/"…"`, L4) while the specification calls it strong [S7-C], so how `If-Match` is enforced is unclear and was not tested.
- C2.10 Versioning and backward compatibility: yes [Documented] Path versions `/v1`, `/v2`, `/v3`; written breaking vs non-breaking definition; at least 6 months' deprecation notice in the changelog; `Deprecation` and `Sunset` headers on deprecated versions [S7-A para 6]; terms contain no "with or without notice" clause [S9]. Caveat: the changelog records breaking changes shipped inside v3 after the compatibility policy was published, each disclosed with a stated reason: 2026-09-23 (non-numeric line-item text now returns `null`) and 2026-11-03 (removed `not_handled_by_mason` status) [S8]. Every element the check lists is present, so the mark is yes. One of three runs scored this partial (see "Grading runs"), and the alternate does not change the score.
- C2.11 Request traceability: yes [Documented; Live-tested] `X-Mason-Request-Id` on every business response, client `X-Request-Id` honored, and support asks for it [S7-A para 3; S7-C]. Observed on all 13 responses, the client ID was echoed (L11), and error bodies repeat it (L8–L10).
- C2.12 Service availability and status transparency: partial [Documented] A public status page is linked from the vendor's header and footer, with a calendar and subscription [S10]. Limitation: components (Website, App; no API component) show "no data available", no uptime figure is shown, and no incident-history list or feed exists (`/history` resolves to the main page) [S10]. The only uptime statement is a 99.9% target in the terms, with no SLA remedy [S9 section 5].

Checks earned: 9 of 11 applicable; verification coverage = 11/11 = 100%

What this means for you: the API is predictable to build on, with clear error codes, request IDs, stable paging, idempotent creates, and a written versioning policy. The weak spots are mixed money formats inside line items, overwrite protection that is optional and missing on appointments, rate-limit behavior that was documented but not observed, and a status page without uptime history.

## Category 3: Access Control and Safe Automation (placement)
- C3.1 Read-only credentials: yes [Documented] Read-only scope at key creation; writes return 403 `insufficient_scope` [S7-A para 2; S6]
- C3.2 Scoped credentials: partial [Documented] Only two scopes, read-only and read & write, each bound to one PM account. No per-resource or per-action scoping [S7-A para 2]. MCP scopes are likewise read/write [S14; S16].
- C3.3 Multiple keys: yes [Documented] Any user on the account can create a key, and the documented rotation creates a new key, switches the integration, then revokes the old one, which requires concurrent distinct keys [S7-A para 2].
- C3.4 Rotation and revocation: yes [Documented] Self-serve Revoke action on the API access card, effective immediately (next request 401); self-serve rotation procedure [S7-A para 2; S8 closing note]
- C3.5 Test environment and isolation: partial [Documented] Test accounts exist with their own keys, shown as Production or Test on the API access card [S7-A para 2], and a public read-only demo account exists [S5]. Limitations: the reviewed sources do not say how an operator obtains a Test account, and isolation is incomplete, since a test-account key resolves assignment contacts in its parent account [S7-A para 2]. The vendor-create path protects live PMS data with a 409 [S6].
- C3.6 Delegated access: yes [Documented] The official hosted MCP server uses OAuth authorization code with PKCE S256, `mason.read`/`mason.write` scopes, and grants revocable in Settings → Connected apps [S13; S14; S15; S16]. This qualifies under the MCP rule. No OAuth is documented for the REST API itself.

Checks earned: 5 of 6 applicable; verification coverage = 6/6 = 100%

What this means for you: you can give a tool a read-only key, run several keys, and revoke one yourself. You can connect an AI assistant through a sign-in flow instead of pasting a key. You cannot narrow a key to particular records or actions, and the documentation does not explain how you get a test account.

## Category 4: Documentation and AI-Agent Readiness (placement)
- C4.1 Complete self-serve reference: yes [Documented] Public interactive reference and full Markdown guide covering every operation with parameters, bodies, response codes, curl requests, and JSON examples; every business operation has a success-response example and every body a request example [S5; S6; S7-I]
- C4.2 Machine-consumable path: yes [Documented] Public OpenAPI 3.1.0 document, 39 operations, 27 schemas [S7]. Also an official read-write remote MCP server [S13; S14; S17]. No official SDK was found (packet section 4).
- C4.3 AI-readable documentation: yes [Documented] A full-API Markdown guide in plain text (187,481 characters) with endpoint, parameter, auth, error, and model detail plus agent guidance [S6], indexed by `llms.txt` [S2]. `llms-full.txt` returns 404. The OpenAPI document is not credited here.
- C4.4 Kept current: yes [Documented] A dated API changelog with 27 entries from 2026-09-22 to 2026-11-29; the newest entry is one day before access and its revision matches `info.version` [S8; S7]. It does not itemize changes before September 2026.
- AI agent path: official MCP (read-write), remote at `https://mason.enduring-labs.com/api/mcp`, OAuth [S13; S14; S16; S17]; plus OpenAPI 3.1.0 specification [S7]; no official SDKs. MCP standard version checked: not stated (S13–S16); server not called.

Checks earned: 4 of 4 applicable; verification coverage = 4/4 = 100%

What this means for you: a developer or an AI coding tool can build from the published docs without guessing. The OpenAPI file and the Markdown guide are complete and current.

## Category 5: Accessibility and Cost (gate 1)
- C5.1 Self-serve API key: yes [Documented] Any user on the account creates keys in Settings → API access, with no admin permission or approval step [S7-A para 2; S8 closing note "self-serve keys"]
- C5.2 Not commercially gated: yes [Documented] "Work-order creation is part of every Mason plan at no separate charge"; the only gate is the account going live (`account_not_live`) [S6 `POST /work-orders` 403]. No first-party source ties API access, keys, rate limits, test accounts, or the MCP server to a plan or add-on [S1; S6; S7; S13; S14]. Caveat: Mason publishes no prices, and no source states that every API capability is in every plan.

Gate 1 allows: A (both yes); verification coverage = 2/2 = 100%

What this means for you: once your company is a live Mason customer, any user can make an API key, and the documentation shows no extra API fee or plan upgrade.

## Grade
- Gate 1, open access: allows A (C5.1 yes, C5.2 yes)
- Gate 2, documented capability: allows A (capability coverage 87.50% ≥ 85%; write coverage 100% ≥ 70%; C1.4 partial; no critical item at 0; unverified weight 0%)
- Letter from the gates: A; binding gate: none
- Placement share: 18 of 21 Category 2–4 checks = 85.71% (Cat 2: 9/11; Cat 3: 5/6; Cat 4: 4/4)
- Score math (code): 90 + round(6 × 0.857143) = 90 + round(5.142857) = 90 + 5 = 95 (A)
- Official MCP server (one-step bump): yes. It is vendor-maintained (Enduring Labs `mason-plugins`; vendor-domain server and docs), reads and acts on account data with `mason.read`/`mason.write` [S12; S13; S14; S16; S17]. After the step: A → A+, 97.
- Published numeric score: 97 / 100
- Letter grade: A+
- Evidence tier: baseline verified
- Overall verification coverage: 100% (27 of 27 applicable checks verified; no group Unable to verify; unverified checklist weight 0% ≤ 30%; overall ≥ 80%)
- Partial-result flag: no
- Unresolved evaluator disagreements: none that affect the outcome. All three runs scored 97 (A+). 25 of 27 applicable checks were unanimous, and the two differences (C1.1 via coverage rows 8, 9, and 14; C2.10) were resolved against the evidence. No alternate mark changes the published score (see "Grading runs").
- Sensitivity: the A+ depends on gate 1 (C5.2 yes) and gate 2 (capability coverage ≥ 85%). All three runs agreed on C5.2. Capability coverage is 87.50%, so it would fall below 85% only if more than 1.1 weight-points of item credit were removed, for example two important objects cut to 0.5. That would give B-range placement and then the MCP step: B+ 88 → A− 90. C5.2 rests on one inclusion statement (S6), because Mason publishes no prices.

## Good for / Not built for
- Good for: syncing work orders, estimates, invoices, and communications into your own tools, and creating, dispatching, reassigning, completing, or cancelling work orders and approving estimates and invoices from your own automations or an AI assistant.
- Not built for: attaching photos, posting notes or messages on a work order, booking third-party vendor appointments, real-time push alerts (no webhooks), or editing core property, unit, resident, or owner records, which stay in your PMS.

## Bottom line for a property manager
Mason's API lets you build real maintenance automations today. You can pull every work order and its communications, open new work orders, dispatch or swap vendors and technicians, close or cancel jobs, and approve or reject estimates and invoices, all with clear error messages, safe retries, and a current changelog. The biggest strength is a complete public reference (OpenAPI and Markdown) plus an official AI-assistant connector that signs in through OAuth. The biggest limitation is the lack of webhooks, so your tools have to poll for changes. The published documentation also shows no way to add photos or notes to a work order or to schedule a third-party vendor's visit. Mason is not a bank and is not your system of record: properties, units, residents, owners, and vendors still live in your PMS (AppFolio, RentVine, PropertyWare, Buildium, or Property Meld), and invoice approval does not create a bill or payment there.

## Calculation transcript (python3)
```
items 20 total weight 44
object 14 weight 28 earned 22.5 cov 0.8035714285714286
workflow 3 weight 9 earned 9.0 cov 1.0
lifecycle 3 weight 7 earned 7.0 cov 1.0
capability 38.5 44 0.875
C1.2 write (9.0, 9, 1.0)
one critical item = 0.06818181818181818
critical zero: []
cat2 earned 9.0 of 11 vercov 1.0
cat3 earned 5.0 of 6 vercov 1.0
cat4 earned 4 of 4 vercov 1.0
share 18.0 21 0.8571428571428571
6*share 5.142857142857142 rounded 5 score 95
overall vercov 1.0
```

## Reconciliation transcript (python3, after comparing the three runs)
```
Resolved (= run 3)                     weight=44 C1.1=80.3571% cap=87.5000% share=0.857143 gate2=A pre-MCP=95 final=97
Run 1 coverage, C2.10 yes              weight=44 C1.1=89.2857% cap=93.1818% share=0.857143 gate2=A pre-MCP=95 final=97
Run 2 (resolved cov, C2.10 partial)    weight=44 C1.1=80.3571% cap=87.5000% share=0.833333 gate2=A pre-MCP=95 final=97
Worst combo: run2 cov + C2.10 partial  weight=44 C1.1=80.3571% cap=87.5000% share=0.833333 gate2=A pre-MCP=95 final=97
one critical item = 0.06818181818181818
weight by kind: {'o': (14, 28), 'w': (3, 9), 'l': (3, 7)}
```
