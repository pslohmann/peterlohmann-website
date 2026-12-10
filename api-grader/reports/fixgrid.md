# API Report Card: FixGrid Multifamily Maintenance Software (API v1)

**Published result: 90 / 100, A−** (B+ 88 from the gates and placement, raised one step by FixGrid's official MCP server). All three independent grading runs reached the same result, with every one of the 28 checks and all 20 coverage items marked the same.

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) at high effort, for all three runs
- Date run: 2026-12-01
- Provisional evidence-packet version or ID: FG-EP-2026-12-01-P1
- Final evidence-packet version or ID: FG-EP-2026-12-01-F1 (frozen 2026-12-01 16:31 UTC)
- Evidence-discovery mode: supplied final packet. The three grading runs did no discovery, opened no links and made no API calls. Each graded only the methodology and the frozen packet.
- Evidence tier: baseline verified
- Credential: account API key, read scope (`/whoami`: `scope: "read"`, `actions: []`, packet T1.1), used for `GET` calls only by the tester. A second key labeled "Write" in the launch prompt was never used (packet header).
- Minimum live-test battery: complete, steps 1–5 (packet §8.1)
- Live tests performed: T1.1 authenticate; T2.1–T2.18 read and page every object list (tickets traversed three ways, at 2, 10 and 200 per page); T3.1–T3.8 `updated_since`, `status` and `property_id` filters; T4.1–T4.11 deliberate errors (400, 401, 404, 405, 422); T5.1–T5.2 request-id echo and rate-limit header check; D1–D6 host discovery
- Documentation-graded checks: C1.2, C1.3, C2.4, C2.8, C2.9 (write path), plus C1.4, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1–C5.2
- Checks applicable: 28 of 28 (no N-A, no unverified)

## Final evidence packet manifest
All entries are packet sources accessed 2026-12-01.
- S01 https://www.fixgrid.app/ [Documented]
- S02 https://developers.fixgrid.app/ ("Start here") [Documented]
- S03 https://developers.fixgrid.app/authentication.html [Documented]
- S04 https://developers.fixgrid.app/objects.html [Documented]
- S05 https://developers.fixgrid.app/errors.html [Documented]
- S06 https://developers.fixgrid.app/webhooks.html [Documented]
- S07 https://developers.fixgrid.app/mcp.html [Documented]
- S08 https://developers.fixgrid.app/limits.html [Documented]
- S09 https://developers.fixgrid.app/changelog.html [Documented]
- S10 https://developers.fixgrid.app/reference.html [Documented]
- S11 https://developers.fixgrid.app/openapi.json (byte-identical to https://app.fixgrid.app/api/v1/openapi.json, SHA-256 `07a2c390…16bd`) [Documented]
- S12 https://developers.fixgrid.app/llms.txt [Documented]
- S13 https://developers.fixgrid.app/llms-full.txt [Documented]
- S14 https://developers.fixgrid.app/sitemap.xml [Documented]
- S15 https://www.fixgrid.app/llms.txt [Documented]
- S16 https://www.fixgrid.app/llms-full.txt [Documented]
- S17 https://www.fixgrid.app/sitemap.xml [Documented]
- S18 https://www.fixgrid.app/pricing.html [Documented]
- S19 https://www.fixgrid.app/integrations.html [Documented]
- S20 https://www.fixgrid.app/terms.html [Documented]
- S21 https://www.fixgrid.app/security.html [Documented]
- S22 https://www.fixgrid.app/features.html [Documented]
- S23 https://www.fixgrid.app/modules.html [Documented]
- S24 https://www.fixgrid.app/demo.html [Documented]
- S25 https://status.fixgrid.app/ and /history [Documented, client-rendered, read in a browser]
- S26 https://app.fixgrid.app/.well-known/oauth-protected-resource [Documented, fetched as D3]
- S27 https://app.fixgrid.app/.well-known/oauth-authorization-server [Documented, fetched as D4]
- S28 https://www.fixgrid.app/grid-auriga.html [Documented, added in the controlled verification pass]
- L: `https://app.fixgrid.app/api/v1/...` tests T1–T5 and D1–D6 [Live-tested]
- Standard locations checked (packet §3): `/llms.txt` 200 on both domains (product index on www; API index on developers); `/llms-full.txt` 200 on both (API corpus of 194,387 bytes on developers); `/openapi.json` 404 on www, 200 on developers (OpenAPI 3.1.0); `/openapi.yaml` and `/swagger.json` 404 on both; `/sitemap.xml` 200 on both; changelog 404 on www, 200 at developers `/changelog.html`; `/release-notes` 404 on both; `/.well-known/api-catalog` 404 on www, developers and app hosts; status page `status.fixgrid.app` 200 (client-rendered); MCP page developers `/mcp.html` 200, MCP protocol versions 2025-11-25, 2025-06-18 and 2025-03-26.
- Documentation-home sequence (packet §2): vendor footer pointer → `developers.fixgrid.app` (found at step 1). Also recorded: API base root 404 JSON with no docs link (D5); MCP Registry search: no listing; `docs.`, `developer.`, `api.`, `api-docs.` and `dev.` subdomains do not resolve; searches turned up no first-party result; no GitHub organization; npm `fixgrid` package unrelated. The sequence was completed in full.

## Evidence-amendment log
Taken from packet §7. All entries are from the tester's controlled verification pass. No grading run added anything.
- A1 (O4, O12–O14, L3): added S28 (Grid Auriga). It shows RFP, bids and award in the app UI only. No API object or route exists for estimates, invoices or approvals.
- A2 (O5): no new source. There is no appointment or scheduled-visit object.
- A3 (O6): no new source. There is no resident object; residents appear only as write-only move-in `parties`.
- A4 (O8): no new source. The only photo data is the read-only `photo_url`; there is no upload route.
- A5 (O9): no new source. Notes are write-only and cannot be read back (S04).
- A6 (O10): no new source. `external_id` and `source` can be read; ticket create has no `external_id`; occupancy writes accept one.
- A7 (O11): no new source. `permission_to_enter` and `preferred_access_time` are read-only.
- A8 (C2.2): no new source. `parts_cost` and `UtilityReading.cost` are JSON numbers.
- A9 (C2.5): no new source. No rate-limit headers are documented on ordinary responses.
- A10 (C2.7): no new source. CSV/PDF exports exist in the app UI only.
- A11 (C2.9): no new source. ETag/`If-Match` covers ticket PATCH and reopen only, and is optional.
- A12 (C2.10): no new source. The notice period is 90 days, and there are no `Deprecation`/`Sunset` headers.
- A13 (C3.5): no new source. No sandbox or test mode is documented.
- A14 (C3.6): no new source. OAuth is documented only for the MCP server.
- A15 (C4.1): no new source. The reference has no response examples.
- A16 (C5.2): no new source. The API is on every plan; the five-minute ticket-event sweep is for "a paid plan".
- A17 (C1.4): no new source. The 19 events re-read.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-12-01
- Runs 1–3 (PLM; this prompt and the frozen packet only; no vendor-specific guidance): all 2026-12-01, run at the same time as three separate, independent subagents on Claude Opus 5.5 at high effort. Each was told which run it was and to grade the packet once. None could see the others' work.
- Check-level agreement: **28 of 28 checks unanimous**, and **20 of 20 coverage items unanimous**.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| (none: no check or coverage item differed) | | | | | |

- Each run's result:

| | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| Capability coverage (gate 2) | 70.45% | 70.45% | 70.45% |
| C1.1 / C1.2 / C1.3 | 60.71% / 100% / 71.43% | 60.71% / 100% / 71.43% | 60.71% / 100% / 71.43% |
| C1.4 | partial | partial | partial |
| Gate 1 / gate 2 / binding gate | A / B / gate 2 | A / B / gate 2 | A / B / gate 2 |
| Placement share | 19.5 / 22 | 19.5 / 22 | 19.5 / 22 |
| Score before MCP step | 88 (B+) | 88 (B+) | 88 (B+) |
| Published score | 90 (A−) | 90 (A−) | 90 (A−) |

- One difference below the level of a mark: inside C1.4, Run 2 gave the Vendors row half credit for push alerts (26 of 41 weighted, 63.4%), while Runs 1 and 3 gave it full credit (27 of 41, 65.9%). **Resolved at 27 of 41** against the frozen packet: the only vendor changes that can happen are its hold and insurance-compliance state, and both have documented events (`vendor.hold`, `vendor.compliance_changed`, S06). The API documents no vendor create or update route (S04), so no other vendor change needs an alert. Both figures fall in the 0.50–0.84 "partial" band, so C1.4 is partial in every run and nothing else changes.
- Unresolved disagreements: **none.**
- Closest calls, flagged independently by the runs (all three agreed on the mark shown; alternates are for transparency only):

| Check | Agreed mark | Plausible alternate | Effect on published score |
|---|---|---|---|
| O4 Vendors | 0.5 | 1.0 | Capability 70.5% → 72.7%; gate 2 stays B |
| O5 Scheduling | 0.0 | 0.5 (inspection `scheduled_date`, read-only) | Gate 2 stays B |
| O6 Residents | 0.5 | 0.0 (no resident object) | Gate 2 stays B |
| C2.7 | yes | partial | 88 → 88 |
| C2.9 | yes | partial | 88 → 88 |
| C3.5 | partial | no | 88 → 88 |
| C4.4 | yes | partial | 88 → 88 |
| C5.2 | yes | partial | Gate 1 drops to B; letter is still B (gate 2), so no score change |

- Sensitivity (computed): the pre-MCP score stays 88 (B+) with up to 1.0 fewer placement points and stays 87 (B+) with up to 3.5 fewer. The published A− (90) changes only if placement falls by 4.0 points or more (86 = B, which would step up to B+ 87).

## API eligibility
- Qualifying API: yes
- Interface label: none (a public REST API exists, so "MCP only" does not apply)
- API operator: FixGrid [Documented, S20 "Operator": the website and the application at app.fixgrid.app are operated by FixGrid; S11 server `https://app.fixgrid.app/api/v1`]
- Access or credential issuer: the customer's own Company Admin mints keys in the product at Integrations → Developers; FixGrid does not issue keys to partners [Documented, S02 "Who issues the key" and "How a key is created"; S19 "Keys"]
- Eligibility basis: S02/S03/S11 document a bearer-key REST API (30 operations, 27 paths) over the customer's FixGrid maintenance record, with reads, writes and webhooks. Live tests T1–T5 confirm it answers [Live-tested].

## Context
- Product type: Maintenance/operations
- What the API is for and its core objects and workflows: FixGrid's API exposes one property-management company's maintenance record: work orders (tickets), their status, staff/vendor assignment, plus properties, units, unit turns, assets, inspections, meters and vendors. Its central workflows are filing a ticket, assigning it, moving it through statuses to Completed or Cancelled, reopening, and feeding move-out notices and move-ins from the operator's PMS. Signed webhooks push ticket, turn, unit, vendor and inspection changes.

## Provider and property-management fit
- What this product is: residential, maintenance-first software (a CMMS) for multifamily operators [Documented, S01 title; S15; S20 §2]
- Bank status, when relevant: N-A (FixGrid holds no funds) [S20 §2; S22]
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: a hosted maintenance platform (work orders, make-ready/turns, preventive maintenance, inspections, compliance, resident portal, mobile technician app) with a public API, signed webhooks and a read-only Claude/MCP connector [Documented, S16 "Every plan includes"; S18; S19]
- Property-management fit: PM-specialized [Documented, S20 §2 "for property management companies"; S22 PMS FAQ; S15]
- Documented PM-specific workflows: work-order ticketing with resident filing and permission to enter (S04 ticket); unit turns and make-ready with move-out/move-in dates and readiness (S04 turn, unit); notice-to-vacate and move-in ingest from a PMS (S04 occupancy); vendor certificate-of-insurance compliance blocking assignment (S04 `vendor_blocked`; S28); compliance inspections (S04 inspection); resident portal (S20 §2)
- Trust or fiduciary workflow support, when relevant: N-A (not a funds-handling product)
- Operational role and dependencies: FixGrid is the maintenance and operations record. It runs alongside the operator's PMS for leasing and accounting (S22 FAQ), and resident and occupancy data comes from that PMS by rent-roll import or the occupancy endpoints.

## Coverage classification (fixed before inspection)
- Checklist: Maintenance/operations published list, used as written. No deviation (packet §1; frozen about 16:19 UTC, before the API documentation was read).
- Size (re-added by code from the item rows): 20 items, weight 44 (objects 14 items, weight 28; workflows 3, weight 9; lifecycle actions 3, weight 7). This matches the packet's stated totals.
- One missing critical item = 3 / 44 = 6.82% of capability coverage

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| O1 Work orders | object | critical | 3 | Present: list/fetch/create/update tickets (S04; S11 `listTickets`, `getTicket`, `createTicket`, `updateTicketStatus`; live T2.1–T2.6) | 1.0 |
| O2 Status transitions | object | critical | 3 | Present: `status` readable and filterable; PATCH to any of 5 statuses; reopen; `ticket.status_changed` (S04; S06; live T3.2) | 1.0 |
| O3 Vendor/technician assignment | object | critical | 3 | Present: `assignee`/`assigned_vendor` read; PATCH `assignee_id`/`assigned_vendor_id`; `GET /staff?property_id=` (S04; live T2.13–T2.14) | 1.0 |
| O4 Vendors | object | important | 2 | Partial: list/fetch only, with no create or update route (S04 vendor: "Listed and fetched only") | 0.5 |
| O5 Scheduling/appointments | object | important | 2 | Absent: no appointment or scheduled-visit object or field (packet §7 A2) | 0.0 |
| O6 Residents | object | important | 2 | Partial: no resident object to read; residents can be created only as move-in `parties` (write-only) (S04 unit/occupancy; A3) | 0.5 |
| O7 Units/properties | object | important | 2 | Present: list/fetch with `updated_since`; occupancy writes on units (S04; S11; live T2.4, T2.5, T2.16, T3.5) | 1.0 |
| O8 Photos/attachments on a work order | object | important | 2 | Partial: one read-only `photo_url`; no upload or list (S11 Ticket; A4) | 0.5 |
| O9 Messages/comments on a work order | object | important | 2 | Partial: notes can be added but "cannot be read back through the API yet" (S04; live T4.9 GET → 405) | 0.5 |
| O10 Links to PMS records | object | important | 2 | Partial: `external_id`/`source` readable; ticket create cannot set `external_id`; only occupancy writes accept it (S11 bodies; A6) | 0.5 |
| O11 Entry permission and access instructions | object | important | 2 | Partial: `permission_to_enter`/`preferred_access_time` are read-only, not in the create or PATCH body (S11; A7) | 0.5 |
| O12 Estimates | object | optional | 1 | Absent (A1; S28 app-only) | 0.0 |
| O13 Invoices | object | optional | 1 | Absent (A1) | 0.0 |
| O14 Owner approval | object | optional | 1 | Absent (A1) | 0.0 |
| W1 Create a work order | workflow | critical | 3 | Present: `POST /tickets` (S04; S11 `createTicket`) | 1.0 |
| W2 Assign it | workflow | critical | 3 | Present: PATCH `assignee_id`/`assigned_vendor_id` (S04) | 1.0 |
| W3 Transition status to completion | workflow | critical | 3 | Present: PATCH `status: Completed` with `note` (S04). Caveat: a company that requires a close-out photo refuses Completed with 422, and the API has no photo upload. | 1.0 |
| L1 Cancel a work order | lifecycle | critical | 3 | Present: PATCH `status: Cancelled` + `cancellation_reason_code` (S04; live T2.18.3 shows `source: "api"` tickets Cancelled with `duplicate_ticket`) | 1.0 |
| L2 Reassign vendor or technician | lifecycle | important | 2 | Present: PATCH `assignee_id`/`assigned_vendor_id` again, or null to unassign (S04) | 1.0 |
| L3 Approve/reject estimate or invoice | lifecycle | important | 2 | Absent (A1; S28 app-only) | 0.0 |

## Functional coverage map
- Core objects: work orders, status transitions and assignment present (critical, 3 each). Units/properties present (important, 2). Vendors read-only (important, 2). Residents write-only via move-in (important, 2). Photos read-only, a single URL (important, 2). Notes write-only (important, 2). PMS links read-only except on occupancy (important, 2). Entry permission read-only (important, 2). Scheduling/appointments absent (important, 2). Estimates, invoices and owner approval absent (optional, 1 each). Also present beyond the checklist: assets, inspections, turns, meters and readings, staff (S04).
- Primary operational workflows: file a ticket (W1), assign or reassign (W2/L2), set status through On Hold/In Progress/Completed (W3), cancel with a reason code (L1), reopen (S04), add a note (S04), record a notice to vacate or a move-in (S04 occupancy), manage webhook subscriptions (S06).
- Lifecycle actions: cancel a work order present (critical, 3); reassign present (important, 2); approve/reject an estimate or invoice absent (important, 2).

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: **60.71%** (17.0 / 28) [Documented S04, S11; Live-tested T2.1–T2.16]
- C1.2 Write coverage: **100.00%** (9 / 9; all three workflows write or act) [Documented S04 "Writing a ticket", S11 `createTicket`/`updateTicketStatus`]
- C1.3 Lifecycle coverage: **71.43%** (5 / 7) [Documented S04 PATCH `Cancelled`, `assignee_id`/`assigned_vendor_id`; A1]
- C1.4 Change notification: **partial** [Documented S06 event table]. Push covers every critical state change: `ticket.created`, `ticket.status_changed` (covers completion and cancellation) and `ticket.assigned` (covers assignment and reassignment). It also covers vendor compliance/hold, unit status and notice, turns and inspections. It does not cover notes ("A note sends no webhook", S04), photos, PMS links, entry permission, residents, scheduling or estimates. Weighted push coverage of the critical-plus-important rows (computed) = 27 / 41 = 65.9% (72.97% if absent rows are excluded; 68.3% if residents are half-credited through unit notice and status events). All variants fall in the 0.50–0.84 band. Delivery is batched hourly, or every five minutes for ticket events on a paid plan (S06), and `updated_since` polling on every list except staff is documented and live-honored (T3.1–T3.8).

Gate 2 math: capability coverage = **70.45%** (31.0 / 44); write coverage 100%; C1.4 partial; critical items scored 0: none; unverified weight: 0%; **gate 2 allows B** (0.60–0.84; the A threshold of 0.85 is not met). Verification coverage = 4/4 = 100%.

What this means for you: you can run the core maintenance loop through the API: open a work order, assign it to a technician or vendor, move it to completed or cancelled, and reopen it. You also hear about those changes by webhook. The gaps are around the work order. The published documentation shows no way to read notes back, upload photos, set permission-to-enter or your own PMS ID when filing, create or edit vendors, read resident records, or handle appointments, estimates, invoices or owner approvals.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes.** Resource-oriented REST with GET/POST/PATCH/DELETE, JSON and OpenAPI 3.1.0 [Documented S11 operations table; Live-tested T2.1–T2.16].
- **C2.2 Consistent typing: partial.** Schemas are type-consistent: ids are integers, booleans are booleans, timestamps are ISO 8601 [Documented S11 schemas]. The live type check of 115 objects found 0 mismatches [Live-tested, packet §8.2]. Limitation: money is sent as plain JSON numbers rather than integer minor units or decimal strings. `Ticket.parts_cost` is a "number\|null" described only as "two decimals", and `UtilityReading.cost` is a JSON number (live `701.4`, `682.5`, T2.12) [S11; A8]. The methodology requires one precise money representation, so this is partial. The inconsistency is confined to two non-core cost fields.
- **C2.3 Structured errors: yes.** The documented shape is `{"error":{"code","message"}}`, with 28 stable codes listed by HTTP status and a statement that `code` is "stable and safe to branch on" [Documented S05]. Live errors matched in shape, code and status: 404 `not_found` (T4.1, T4.10, D5), 400 `invalid_request` (T4.2, T4.6, T4.8, T4.11), 422 `invalid_request` (T4.3), 400 `invalid_cursor` (T4.4), 400 `invalid_limit` (T4.5), 401 `unauthorized` with `WWW-Authenticate: Bearer` (T4.7), and 405 `method_not_allowed` with `Allow: POST` (T4.9) [Live-tested].
- **C2.4 Duplicate prevention: yes.** `Idempotency-Key` is `required: true` on every write operation (ticket create, PATCH, reopen, notes, notice, move-in, webhook create). A retry with the same key and body replays the stored response, and a mismatch is 409 [Documented S11 "Write parameters"; S04 "Conflicts"; S05 `idempotency_in_progress`/`idempotency_mismatch`]. Graded from documentation; not live-tested.
- **C2.5 Graceful handling under load: partial.** Documented: 429 `rate_limited` with an integer `Retry-After`, 120 requests per minute per key, and a worked example with `Retry-After: 37` [Documented S08, S05, S11]. Evidence parity cap: no rate-limit header appeared on any of the 44 live `/api/v1` responses and no 429 was met (packet §8.1 step 5), so the documented behavior is not confirmed by an observed signal [Live-tested].
- **C2.6 Pagination: yes.** Documented keyset cursor, ascending by id (stable under inserts), with `next_cursor` null at the end and max 200 clamped [Documented S04 "Paging"]. Live: the full ticket set was traversed at 2, 10 and 200 per page with the same 24 unique ascending ids; `next_cursor` was null on the last page; `limit=500` was clamped to 200 (T2.1–T2.3, T2.18.1–3, T2.17.1, T2.4) [Live-tested]. There is no total count, but a next-page token satisfies the check.
- **C2.7 Bulk or incremental export: yes.** Documented incremental sync with `updated_since` (inclusive, on every list except staff) and cursor paging, including sync procedure guidance: re-send `updated_since` with each cursor and start the next sync from this sync's start time [Documented S04 "Filters"; S09 2026-10-30 "Every object list except staff now syncs incrementally"]. Live filters were honored against the full set (T3.1–T3.8) [Live-tested]. This is the methodology's named "documented incremental sync via updated_since plus pagination" path. There is no dedicated bulk/async export endpoint (A10).
- **C2.8 Webhook security and delivery reliability: yes.** HMAC-SHA256 over `<timestamp>.<raw body>` in `FixGrid-Signature`, with worked verification code and a 5-minute timestamp replay window. Retries at 1, 2, 4, 8 and 24 h on timeout, 5xx, 408 or 429, then parked. At-least-once delivery, with guidance to dedupe on `event_id` (constant across retries) [Documented S06 "Signature", "Delivery rules"]. Graded from documentation.
- **C2.9 Concurrency and conflict control: yes.** Tickets, the API's core mutable record, carry an `ETag` on GET and on every write's 200. `If-Match` on PATCH and reopen returns 412 `precondition_failed` with nothing written; the check runs under a row lock [Documented S04 "Overwrite protection"; S05 `precondition_failed`; S11 PATCH/reopen 412]. Live: `GET /tickets/5574` returned an ETag (T2.6). `If-Match` is optional, the usual convention. Occupancy writes are append-style POSTs without ETag. Enforcement not live-tested (writes forbidden).
- **C2.10 Versioning and backward compatibility: partial.** Present: a path version (`/api/v1`), written breaking and non-breaking lists, and dated changelog notices of breaking changes [Documented S08; S09 policy]. Missing: the notice period is **90 days**, below the 6-month minimum (S08, S09). No `Deprecation`/`Sunset` header is documented or seen (S11; §8.2). One breaking change (2026-10-30, closed tickets refuse PATCH) shipped without the 90-day notice (S09). The terms say "Features may change, be added, or be removed" (S20 §4).
- **C2.11 Request traceability: yes.** `X-Request-Id` on every response, client-supplied ids echoed, for quoting to support [Documented S05 "Request id"]. Observed on 44 of 44 `/api/v1` responses, with client ids echoed (T5.1, T5.2) and generated ids as 32-character hex [Live-tested].
- **C2.12 Service availability and status transparency: yes.** Public status page with monitors for the app (covering `app.fixgrid.app`), docs and website, showing 100.000% uptime over 24 h, 7, 30 and 90 days, an uptime calendar, and an incident-history page (`/history`, which exists and lists no incidents) [Documented S25].

Checks earned: **10.5 of 12** applicable; verification coverage = 12/12 = 100%. Evidence parity applied: C2.3, C2.6 and C2.11 are yes from observation; C2.5 is capped at partial.

What this means for you: this API is built to run unattended. Errors have stable codes, every request has a trace id, retries cannot double-file a ticket, webhooks are signed and retried, and two people cannot silently overwrite the same ticket. The weak spots are a short 90-day notice for breaking changes (with one change already shipped without notice), no visible "requests remaining" counter, and costs sent as plain decimal numbers.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: yes.** `read` scope fixed at mint [Documented S02 "What a key carries"; S03 "Scopes"]. The supplied key reported `scope: "read"`, `actions: []` (T1.1) [Live-tested].
- **C3.2 Scoped credentials: yes.** Three scopes (`read`, `write`, `webhook_only`). A write key can be limited per action (`tickets.create`, `tickets.update`, `tickets.reopen`, `tickets.notes`, `occupancy.record`, `webhooks.manage`) with one checkbox per action [Documented S03 "Write actions"; S11 `x-scope`/`x-action`].
- **C3.3 Multiple keys: yes.** Keys are minted one per integration and labeled with the integration's name. Rate limits and idempotency are scoped per key. To change a key's actions, "mint a new key" [Documented S02 "How a key is created"; S03; S08; S05 `idempotency_mismatch`; S19 "can be labeled"]. Not observed (the key-management screen is behind login, packet §9).
- **C3.4 Rotation and revocation: yes.** Self-serve revoke "on the same tab at any time"; to rotate, mint a new key and revoke the old one [Documented S02; S19]. 401 `key_revoked` is documented (S05).
- **C3.5 Test environment and isolation: partial.** No sandbox or test mode is documented for the API (A13; S16 search). A test environment does exist but is available only on request. The supplied key's company is "FixGrid API Sandbox" (slug `demo-api-sandbox`) with `source: "seed"` records, an isolated seeded company with its own key (T1.1, T2.1, packet §8.2) [Live-tested]. FixGrid also provides seeded demo companies through a request form (S24) [Documented]. Neither is documented as a self-serve API test path.
- **C3.6 Delegated access: yes.** The hosted official MCP server at `https://app.fixgrid.app/mcp` uses OAuth 2.1 with PKCE (S256) and dynamic client registration. The user signs in and approves an Allow screen with scope `mcp.read`. The user can remove the connection in Settings → Connected apps, and apps can revoke at `/oauth/revoke` [Documented S07; S26; S27]. The methodology credits a hosted official MCP server with this flow as delegated access. The REST API itself accepts bearer keys only (S03).

Checks earned: **5.5 of 6** applicable; verification coverage = 6/6 = 100%.

What this means for you: you can give each tool or AI agent its own key, limited to exactly what it needs (for example, "file tickets only"), and revoke it yourself at any time. Claude can connect read-only through your own FixGrid sign-in without any key. What is missing is a documented, self-serve way to get a sandbox for API testing.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial.** The public reference covers all 30 operations with authentication, parameters, request bodies with enums, every response code with its schema, field tables, and a worked curl request for every operation [Documented S10; S02; S03]. Limitation: **no worked response body examples** in the reference or the OpenAPI document (0 of 176 response entries). The only worked responses on the docs site are `whoami`, webhook create, error bodies and webhook payloads [Documented S10 "Response examples"; S11 "Responses"; A15].
- **C4.2 Reliable machine-consumable integration path: yes.** A public OpenAPI 3.1.0 document with `operationId` on all operations, served by the running API and byte-identical on the docs host, with a request example on every write [Documented S11; S10 "Generation"; S09 2026-10-26]. Also noted: an official read-only MCP server (S07), which would count only as partial here. No official SDK (packet §2).
- **C4.3 AI-readable documentation: yes.** `developers.fixgrid.app/llms-full.txt`: 194,387 bytes, every guide page plus the full generated reference with each endpoint's parameters, bodies, responses and fields. `llms.txt` indexes it [Documented S12; S13]. The product `llms.txt` (S15) is marketing and not credited.
- **C4.4 Kept current: yes.** A dated changelog with frequent entries through 2026-11-30, a written policy (additive changes recorded the day they ship; breaking changes posted 90 days ahead), and a reference generated from the running API's `openapi.json` that "cannot drift" [Documented S09; S10]. Noted weaknesses that do not change the mark: some September–October entries were documented 12–14 days after shipping, and there is no email list (S09).

AI agent path: official MCP (read-only), hosted at `https://app.fixgrid.app/mcp`, 15 read-only tools, OAuth `mcp.read`; plus a public OpenAPI 3.1.0 specification; no official SDKs. MCP standard versions: 2025-11-25, 2025-06-18, 2025-03-26 [Documented S07; S11].

Checks earned: **3.5 of 4** applicable; verification coverage = 4/4 = 100%.

What this means for you: a developer or an AI coding tool can build from FixGrid's own machine-readable files without guesswork: an OpenAPI spec and a single complete plain-text documentation file. The one gap is that the reference shows what to send but rarely shows a sample of what comes back.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** The Company Admin mints keys in the product at Integrations → Developers. "There is nothing for FixGrid to turn on"; partners do not apply [Documented S02; S19; S18].
- **C5.2 Not commercially gated: yes.** "Public API + signed webhooks" is included on every plan (Starter, Professional, Enterprise), with "No partner fee, no API add-on" [Documented S18 comparison table and FAQ; S19; S15; S16]. The MCP server is on every plan, including the Founding Customer Program (S07). Rate limits are the same for every key (S08). Note: the five-minute ticket-event sweep applies to "a company on a paid plan" (S06). All three published plans are paid, so no published tier loses it; only the no-charge Founding Customer period could. Enterprise-only written uptime terms (S18) are a support term, not an API capability.

Gate 1 allows: **A** (both yes); verification coverage = 2/2 = 100%.

What this means for you: any paying FixGrid customer can turn on the API today. Your own admin creates the key, with no sales call and no add-on fee.

## Grade
- Gate 1, open access: allows **A** (C5.1 yes, C5.2 yes)
- Gate 2, documented capability: allows **B** (capability coverage 70.45%; write coverage 100%; C1.4 partial; no critical item scored 0)
- Letter from the gates: **B**; binding gate: **gate 2**
- Placement share: 19.5 of 22 Category 2–4 checks = 88.64% (Category 2: 10.5/12; Category 3: 5.5/6; Category 4: 3.5/4)
- Score math (computed with code): 80 + round(9 × 0.886364 = 7.977) = 80 + 8 = **88 (B+)**
- Official MCP server (one-step bump): **yes**. Official, vendor-maintained, hosted at `https://app.fixgrid.app/mcp`, reads the customer's FixGrid data through 15 read-only tools [Documented S07; S01 footer "Works with Claude"; S09 2026-11-26 launch]. After the step: B+ → **A−, 90**.
- Published numeric score: **90 / 100**
- Letter grade: **A−**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28/28). Gate passed: no group Unable to verify, unverified checklist weight 0% (≤ 30%), overall ≥ 80%, battery complete.
- Partial-result flag: no
- Unresolved evaluator disagreements: none. All three runs gave the same mark on every check and coverage item and the same 90 / A− (see "Grading runs").

Calculation trace (code output):
```
Items: 20 total weight: 44
object: n=14 weight=28 earned=17.0 coverage=0.607143
workflow: n=3 weight=9 earned=9.0 coverage=1.000000
lifecycle: n=3 weight=7 earned=5.0 coverage=0.714286
Capability coverage: 31.0/44 = 0.704545
One missing critical item = 3/44 = 0.068182
Critical items scored 0: []
C1.2 write coverage: 9.0/9 = 1.000000
C1.4 push coverage (all crit+imp rows): 27/41 = 0.658537
C1.4 push coverage (excluding absent rows): 27/37 = 0.729730
C1.4 sensitivity (O6 half-covered by unit.notice/status events): 28.0/41 = 0.682927
C2: 10.5 of 12
C3: 5.5 of 6
C4: 3.5 of 4
Placement share: 19.5/22 = 0.886364
B score: 80 + round(9 x 0.886364 = 7.977273) = 88
Overall verification coverage: 28/28 = 1.0000
```

## Good for / Not built for
- Good for: syncing work orders, units, turns, vendors and inspections into your own reports or warehouse; letting a PMS, form or AI agent file, assign, complete, cancel and reopen work orders; feeding move-outs and move-ins from your PMS; getting signed alerts on ticket, turn and unit changes; read-only Q&A in Claude.
- Not built for: (per the published documentation) reading work-order notes or uploading photos, setting permission-to-enter or your own PMS ID when filing a ticket, creating or editing vendors, reading resident records, scheduling appointments, or handling estimates, invoices and owner approvals. Webhooks are batched (hourly, or about five minutes for ticket events), not real time.

## Bottom line for a property manager
FixGrid is maintenance software built for property management companies. It is not a PMS and not a bank, and it holds no funds, so it runs alongside your leasing and accounting system rather than replacing it. Its API is free on every plan, and your own admin creates a key limited to exactly what each tool needs. It is unusually well engineered: stable error codes, safe retries, overwrite protection, signed webhooks, an OpenAPI spec, a complete AI-readable docs file, and a read-only Claude connector that uses your own sign-in. You can automate the core work-order loop today: filing, assigning, completing, cancelling and reopening tickets, plus pushing move-outs and move-ins from your PMS. The biggest limitation is coverage around the ticket. The published documentation shows no way to read notes back, upload photos, set entry permission or a PMS ID when filing, manage vendors, read residents, or handle appointments, estimates and invoices. There is also only a 90-day notice period for breaking changes. That coverage gap holds it to a B before the one-step MCP bump to A−.
