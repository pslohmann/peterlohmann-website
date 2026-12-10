# API Report Card: Leasey.AI Leasey API (REST v1, docs release 3.19)

> **Final report card (methodology step 12).** It reconciles three independent grading runs on the same frozen packet. All three runs scored Leasey **97 / 100 (A+)**. They disagreed on one checklist item (L2), which was resolved against the packet. No disagreement remains, and the resolution does not change the score. The check-level marks below are the resolved marks.

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date run: 2026-11-25
- Provisional evidence-packet version or ID: `LEASEY-EVP-2026-11-25-v0.1`
- Final evidence-packet version or ID: `LEASEY-EVP-2026-11-25-v1.0` (frozen 2026-11-25 17:10 UTC)
- Evidence-discovery mode: supplied final packet (the tester did tool-enabled discovery; none of the three grading runs did discovery, live testing or API calls)
- Evidence tier: baseline verified
- Credential: sandbox key (`lsy_test_` prefix; observed in T01 as a full-access company key with no resource limit), used for read (GET) calls only
- Minimum live-test battery: complete (steps 1–5; 32 GET requests, 2026-11-25 17:00:57–17:01:43 UTC; packet §9.1)
- Live tests performed: T01 key list (auth); T02–T09 core reads and pagination (`/reports/properties`, `/reports/leads`, `/reports/showings`, `/showings/lookup`, `/properties/leads`, `/applications`); T10–T14 `updated_since` incremental queries; T15–T23 supplementary reads (billing, syndication, webhooks config, marketplace catalog, leases, screening, documents, templates, health); T24–T32 deliberate errors (wrong key, nonexistent ids, invalid filters/pagination); headers of all 32 responses for rate-limit and request-id signals
- Documentation-graded checks: C1.2, C1.3, C2.4, C2.8, C2.9 (write-path), plus C1.4 push events, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1–C5.2
- Checks applicable: 28 of 28 (no N-A, no unverified)

## Final evidence packet manifest
- S01 https://www.leasey.ai/ [Documented]
- S02 https://www.leasey.ai/a-price/ [Documented]
- S03 https://www.leasey.ai/a-integrations/ [Documented]
- S04 https://www.leasey.ai/a-features/ [Documented]
- S05 https://www.leasey.ai/leasey-api-documentation/ (HTML API docs, release 3.19) [Documented]
- S06 https://www.leasey.ai/api/leasey-api.md (Markdown guide, 4,585 lines) [Documented]
- S07 https://www.leasey.ai/api/openapi.yaml (OpenAPI 3.0.3, 55 paths / 68 operations) [Documented]
- S08 https://www.leasey.ai/llms.txt [Documented]
- S09 https://www.leasey.ai/llms-full.txt (byte-identical to S06) [Documented]
- S10 https://www.leasey.ai/mcp/ (Leasey MCP Connector) [Documented]
- S11 https://mcp.leasey.ai/.well-known/oauth-authorization-server [Documented]
- S12 https://status.leasey.ai/ [Documented]
- S13 https://github.com/silverhomes/status (README, .upptimerc.yml, Issues) [Documented]
- S14 https://www.leasey.ai/terms/ [Documented]
- S15 https://www.leasey.ai/rental-syndication-api/ [Documented]
- S16 https://github.com/silverhomes [Documented]
- S17 https://docs.leasey.ai/ (Documenso sign-in, not API docs) [observation]
- S18 https://api.leasey.ai/ (bare 403) [observation]
- S19, S20, S21 www.leasey.ai/resources/… articles (added in verification) [Documented]
- T01–T32 https://sandbox.api.leasey.ai/v1/… [Live-tested]
- Standard locations checked (packet §4, 2026-11-25): `/llms.txt` 200 (API-specific); `/llms-full.txt` 200 (full guide); `/openapi.json` 404; `/openapi.yaml` 404 at root, spec found at `/api/openapi.yaml` 200; `/swagger.json` 404; `/sitemap.xml` 200 (index incl. `/mcp/`, API docs); `/changelog` 404 and `/release-notes` 404 (changelog lives in docs, S06 §8.6); status page `status.leasey.ai` 200; MCP page `/mcp/` 200 (MCP spec version not stated); `/.well-known/mcp.json` 404; `/developers` 404; `/api` redirects to docs. Documentation-home sequence (packet §3) completed in full: vendor pointers (status page navbar links docs), common doc hosts (`docs.` is a Documenso login; `developer(s).`, `api-docs.` no DNS; `dev.` timeout; `api.` 403), searches, GitHub (`silverhomes` org, no SDK), npm/PyPI (none), MCP Registry (no listing).

## Evidence-amendment log
- O9 (access devices): S19 and S20 added during the verification pass; general advice articles, no Leasey API surface for lockboxes or access codes.
- Context only: S21 added (general API-integration explainer; no endpoints).
- Sandbox access and rate limiting: further extracts from existing sources S05 §3, S05 §13 and S07 `RateLimited` component recorded (no new URL).

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-25
- Runs 1–3 (PLM; methodology prompt and frozen packet only; no vendor-specific guidance; run at the same time as three separate, independent subagents on Claude Opus 5.5 at high effort, none able to see the others): 2026-11-25
- Check-level agreement: **27 of 28 applicable checks unanimous.** Checklist items: 17 of 18 unanimous. The one split item (L2) made C1.3 differ between runs, and capability coverage differed with it. Gate letters, placement share (19.0 / 22), score before the MCP step (95) and published score (97, A+) were identical in all three runs.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| L2 Activate or deactivate a listing (important, 2) | 1.0 | 0.5 | 1.0 | **1.0** | Leasey's own documentation defines activating and deactivating a listing as turning it on or off per marketplace. A paid marketplace is billed in full "on activation", and "deactivation prorates" (S06 §3.2). `PUT /properties/{id}` with `marketplaces[{name,enabled}]` publishes or unpublishes each marketplace, with the same notifications as the dashboard (S06 §3.6). The official MCP page also calls this toggle "activate/deactivate" (S10). Run 2 held back half credit because the unit's own Active/Archived status has no documented API write (S06 §5.5; packet §2.1). That is closer to archiving the record than to activating the listing, and the checklist item names the listing. |
| C1.3 Lifecycle coverage (follows L2) | 100% | 87.5% | 100% | **100%** | Follows from L2 |
| Capability coverage (follows L2) | 89.74% | 87.18% | 89.74% | **89.74%** | Follows from L2. Both values are ≥ 85%, so gate 2 allows an A either way |

- Unresolved disagreements: **none.** If L2 were scored 0.5, capability coverage would be 87.18% and C1.3 87.5%. Gate 2 would still allow an A, and the published score would still be 97 (A+). Recalculated with code.
- Close calls (all three runs agreed, but the runs flagged them as sensitive):
  - **C5.2.** All three runs scored yes. Every plan includes the full API, webhooks and sandbox with no usage quota (S02). The Custom plan's white-label Organizations API and contractual SLA serve platforms that resell syndication; they are not an operator capability held back by plan. If C5.2 were partial, gate 1 would allow only a B. That gives 80 + round(9 × 0.8636) = 88 (B+), and the MCP step lifts it to 90 (A−).
  - **C1.4.** All three runs scored partial. Push events reach only about 42–52% of the weighted state changes, and there are no showing events. Polling with `updated_since` can catch every critical change. A `no` would cap gate 2 at a B, with the same 90 (A−) result.
  - **C2.2.** All three runs scored no. A partial would not change the score.
  - **O5, O6 and O7.** All three runs scored 0.5. Coverage would fall below 85% only if two more important items dropped to 0.5.

## API eligibility
- Qualifying API: yes
- Interface label: none (a public REST API exists; the MCP server is in addition)
- API operator: Silver Homes Technology Inc., operating as Leasey.AI [S14 Terms preamble: "Services" include "any Application Programming Interface (API)"; S16 GitHub org `silverhomes` displayed as "Leasey.AI"] [Documented]
- Access or credential issuer: Leasey.AI; company administrators create and revoke their own keys in dashboard Profile → Developers or via `POST /api-keys` [S06 §1.1–1.2] [Documented]; confirmed by T01 key list [Live-tested]
- Eligibility basis: documented REST/JSON API at `https://api.leasey.ai/v1` and sandbox `https://sandbox.api.leasey.ai/v1` exposing Leasey's own units, syndication, showings, leads, applications, leases and reports [S05, S06 Part 0, S07 operation list]; 32 live reads succeeded against the sandbox [T01–T23]

## Context
- Product type: Listings and showings
- What the API is for and its core objects and workflows: The API lets an operator push units (listings) into Leasey, publish or unpublish them on rental marketplaces, pull back the leads those marketplaces generate, and let software or an AI agent look up availability and book, reschedule, confirm or cancel showings. Core objects are units/listings, marketplace activations, leads/applications and showing slots; it also exposes a leasing pipeline (applications, screening orders, leases, e-sign documents) and five reports.

## Provider and property-management fit
- What this product is: a leasing-automation platform for residential property managers covering listing syndication, AI lead response, showing scheduling, screening and lease e-signature [S01 positioning line and product menu; S04] [Documented]
- Bank status, when relevant: not a bank. No first-party material presents Leasey as a bank or as providing bank accounts [packet §7; S01, S02, S14] [Documented]
- Who provides any bank account or regulated banking service: none; Leasey charges the operator's card through Stripe for paid marketplaces and screening orders [S06 §3.2, §5.2, §10.8] [Documented]
- What the customer actually receives: leasing software (syndication, showing scheduler, lead pipeline, screening and e-sign modules) plus API, webhook and sandbox access [S01, S02] [Documented]
- Property-management fit: PM-specialized [S01: platform for property managers with 100+ doors; "Built for" menu lists multifamily, single-family, third-party PMs] [Documented]
- Documented PM-specific workflows: marketplace syndication of rental units with per-marketplace billing [S06 Part 3]; showing booking with prequalification questions, waitlists and building-level booking [S06 Part 4]; lead attribution by marketplace [S06 §3.7]; rental applications with households, screening orders, leases and e-signature [S06 Part 10] [Documented]
- Trust or fiduciary workflow support, when relevant: not documented. The home page says the e-sign module collects deposits digitally [S01], but the API documentation returns `security_deposit`/`pet_deposit` only as lease-term amounts and shows no deposit collection, trust, client-fund or escrow workflow [packet §7; S06 §10.4]
- Operational role and dependencies: Leasey runs the marketing-to-lease front end of leasing; the operator still needs a PMS or accounting system of record for leases, ledgers and money (Leasey lists PMS partners on S03, but those connections are not part of this API's documentation).

## Coverage classification (fixed before inspection)
- Checklist: Listings and showings published list, no deviation (frozen 2026-11-25 16:57:56 UTC, before any endpoint content or live response was read; packet §2). Note carried from the tester: Leasey also sells screening and lease e-sign modules that the Listings and showings list has no rows for; per the rules no items were added. Flagged for the next methodology version; it does not change this table.
- Size (re-added from the rows by code; matches the packet's stated totals): 18 items, 39 total weight (objects 11 items, 22 weight · workflows 3 items, 9 weight · lifecycle actions 4 items, 8 weight)
- One missing critical item = 3 / 39 = 7.69% of capability coverage

| Item | Kind | Class | Weight | Present / partial / alert-only / absent | Score |
|---|---|---|---|---|---|
| O1 Listings | object | critical | 3 | Present: create `POST /properties`, update/publish `PUT /properties/{property_id}`, read `/reports/properties` [S06 §3.3–3.4, §5.3; S07; T02–T04] | 1.0 |
| O2 Showings or tours | object | critical | 3 | Present: lookup, read, book, reschedule, cancel, confirm [S06 §4.2–4.11; S07; T06, T07, T31] | 1.0 |
| O3 Prospects or leads | object | critical | 3 | Present: `GET /properties/leads`, `/reports/leads`, `GET/POST/PATCH /applications` [S06 §3.7, §5.3, §10.2, §10.7; T05, T08, T09, T14] | 1.0 |
| O4 Units/properties | object | important | 2 | Present: same object as listings (unit = listing = property), building fields in Part 7 [S06 §3.1, Part 7] | 1.0 |
| O5 Showing availability or schedules | object | important | 2 | Partial: `GET /showings/availability` and `/showings/questions` are readable, but availability windows, team assignment and waitlist mode are configured only in the Leasey dashboard; no API write [S06 §4.1, §4.3, §4.4] | 0.5 |
| O6 Prospect activity (messages, feedback, prescreening answers) | object | important | 2 | Partial: prescreening results and answers (`include_answers=true`), `Showing_Feedback` and `Lead_Note` available only as report columns; no messages/conversation endpoint [S06 §5.3, §5.5; packet §8] | 0.5 |
| O7 Agents or users | object | important | 2 | Partial: `team_members` assign/create inside the property object, `team_member_id` on bookings, `TeamMember` in reports; no user list or management endpoint; role changes and removals done in the dashboard [S06 Part 7, §4.5, §5.5; packet §8] | 0.5 |
| O8 Syndication to rental sites | object | important | 2 | Present: publish/unpublish per marketplace via `PUT /properties/{id}`, catalog with prices, syndication report, `unit.published`/`unit.unpublished` webhooks [S06 §3.5, §3.6, §5.1, §6.1; T16, T18] | 1.0 |
| O9 Access devices (lockboxes, access codes) | object | optional | 1 | Absent: no endpoint, field or event in S05–S07 or S10; S19/S20 are advice articles only [packet §8] | 0.0 |
| O10 Reporting | object | optional | 1 | Present: five reports (properties, leads, showings, billing, syndication) [S06 Part 5; T02–T06, T15, T16] | 1.0 |
| O11 Application hand-off links | object | optional | 1 | Present: `rental_application_url` + `use_custom_application_link` on the unit; `POST /applications/{id}/send` [S06 Part 7, §10.7] | 1.0 |
| W1 Create or update a listing | workflow | critical | 3 | Present: `POST /properties`, `PUT /properties/{property_id}` [S06 §3.3, §3.4] | 1.0 |
| W2 Schedule a showing | workflow | critical | 3 | Present: `POST /showings` (incl. waitlist) [S06 §4.5, §4.6] | 1.0 |
| W3 Create or update a prospect | workflow | critical | 3 | Present: `POST /applications`, `PATCH /applications/{id}` (contact fields); a booking also creates a lead [S06 §10.7, §4.5] | 1.0 |
| L1 Cancel or reschedule a showing | lifecycle | important | 2 | Present: `PUT /showings/{slot_id}/reschedule`, `POST /showings/{slot_id}/cancel` [S06 §4.9, §4.10] | 1.0 |
| L2 Activate or deactivate a listing | lifecycle | important | 2 | Present: publish/unpublish per marketplace with `PUT /properties/{id}` `marketplaces[{name,enabled}]`, which Leasey's documentation calls activation and deactivation [S06 §3.2, §3.6; S10]. Archiving the unit record itself is not an API write. This item split the runs 2–1 and was resolved at 1.0; see "Grading runs" | 1.0 |
| L3 Update a prospect's status | lifecycle | important | 2 | Present: `PATCH /applications/{id}` `stage`, `decision`, `archived` [S06 §10.7] | 1.0 |
| L4 Confirm or complete a showing | lifecycle | important | 2 | Present: `POST /showings/{slot_id}/confirm` [S06 §4.11] (marking attended/feedback is report-only) | 1.0 |

## Functional coverage map
- Core objects: listings (critical 3) present; showings (critical 3) present; prospects/leads (critical 3) present; units/properties (important 2) present; showing availability (important 2) read-only; prospect activity (important 2) read-only via reports, no messages; agents/users (important 2) partial, no list endpoint; syndication (important 2) present; access devices (optional 1) absent; reporting (optional 1) present; application hand-off links (optional 1) present
- Primary operational workflows: create/update a unit and publish it to marketplaces with price shown first; pull marketplace leads; look up availability and book/waitlist a showing (built for voice and chat agents); create and advance leads/applications; order screening and send leases for e-signature (outside this checklist)
- Lifecycle actions: cancel/reschedule a showing (important 2) present; activate/deactivate a listing (important 2) present; update a prospect's status (important 2) present; confirm a showing (important 2) present

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: 81.8% (18.0 / 22) [Documented + Live-tested] [S06 §3.1–3.7, Part 4, Part 5, Part 7; S07; T02–T09, T15–T18]
- C1.2 Write coverage: 100% (9 / 9; W1, W2, W3 all write) [Documented] [S06 §3.3, §3.4, §4.5, §4.6, §10.7; S07 `POST /properties`, `PUT /properties/{property_id}`, `POST /showings`, `POST /applications`, `PATCH /applications/{application_id}`]
- C1.3 Lifecycle coverage: 100% (8 / 8) [Documented] [S06 §3.6, §4.9–4.11, §10.7]
- C1.4 Change notification: partial [Documented + Live-tested]. Push events cover listing publish/unpublish (`unit.published`, `unit.unpublished`), new leads (`lead.received`) and lead/application stage and decision changes, but no showing or slot event exists [S06 §6.1; packet §8]. The three runs estimated weighted push coverage of the critical-plus-important state changes at about 42–52%, below the 0.85 needed for yes. Showing changes (a critical object) can be caught by efficient incremental polling: `updated_since` on `/reports/showings`, `/reports/leads` and `/reports/properties` returns only changed rows, including status, time, confirmation and feedback changes [S06 §5.3]; `updated_since` was honored at four cut-offs on `/reports/properties` [T10–T13]. Either route lands on partial.

Gate 2 math: capability coverage = 35.0 / 39 = 89.74% over 39 weight; write coverage 100%; C1.4 partial; critical item scored 0: none; unverified weight: 0%; gate 2 allows: A; verification coverage = 4 / 4 = 100%

What this means for you: Everything a leasing team does day to day around listings, leads and showings can be done through the API, including writes, so you could build your own booking bot or sync leads into your CRM. The gaps are around the edges: the documentation shows no way to set showing availability windows, read prospect text conversations, list your team members or manage lockboxes through the API. There are no webhooks for showing changes, so a tool that reacts to cancellations has to poll the showings report every few minutes.

## Category 2: API Design, Reliability, and Operability (placement)
- C2.1 Modern API conventions: yes [Documented + Live-tested] REST/JSON with GET/POST/PUT/PATCH/DELETE on resource paths [S07 operation list]; state transitions as `POST /showings/{slot_id}/cancel|confirm` (acceptable convention); 23 successful GET reads [T01–T23].
- C2.2 Consistent typing: no [Documented + Live-tested]. The rule requires identifiers to keep one type for the same field across all operations and money in a precise representation. Inconsistencies: (1) `application_id` and `person_id` are text in `/properties/leads` and `lead.received` but integers in `/applications`; numeric twins `_number` were added in 3.18, but the text fields remain (deprecated) [S06 §1.4, §3.7; S07 9 fields `deprecated: true`]; (2) `slot_id` is a string in the reschedule response but an integer elsewhere [S06 §1.4, §4.9]; (3) `Property_ID` is the unit UUID in `/reports/properties` but the building's integer id in `/reports/showings` [S06 §5.5]; (4) `rent_amount` is a string with a thousands separator in `/properties/leads` [S06 §3.7]; (5) money is a JSON binary floating-point number (e.g. `12.0`, `0.4`, `2000.0`) on billing and rent fields, not integer minor units or decimal strings [S06 §1.4; T02, T15, T16, T18]. Because the inconsistencies reach core identifiers, partial (limited to non-core fields) is not available. Mitigation noted: the data-types table and numeric twins are documented and the vendor is moving to one type per value.
- C2.3 Structured errors: yes [Documented + Live-tested] `Error` schema with stable machine `code`, `message`, `error`, `request_id` [S06 §1.5; S07 `Error`]; all 9 deliberate errors returned JSON with a populated code and matching status: `invalid_api_key` 401 (T24), `application_not_found` 404 (T25), `bad_request` 400 (T26, T29), `invalid_updated_since` 400 (T27), `invalid_pagination` 400 (T28), `updated_since_not_supported` 400 (T30), `not_found` 404 (T31), `lease_not_found` 404 (T32). Minor documentation difference: T26 returned `bad_request` where S06 §1.5 lists `invalid_parameter`; the code is still populated and machine-readable.
- C2.4 Duplicate prevention: yes [Documented] `Idempotency-Key` on every core write (`POST /properties`, `PUT /properties/{id}`, `POST /showings`, reschedule/cancel/confirm, every leasing write; required on screening orders), 24-hour stored response, `Idempotent-Replayed: true`, reuse rules; plus natural protections (duplicate unit name 409, marketplace `no_change` never re-billed, `POST /showings` keyed to person + event) [S06 §1.7, §4.12, §10.7–10.8; S07 `Idempotency-Key` component].
- C2.5 Graceful handling under load: partial [Documented + Live-tested] 429 `rate_limited` with `Retry-After` and explicit exponential backoff guidance (1, 2, 4 … 60 s), 50 req/s sustained and bursts of 100 [S06 §1.4; S07 `RateLimited`]. Not confirmed by any observed signal: no `RateLimit`, `X-RateLimit-*` or `Retry-After` header on any of 32 live responses and no 429 met [packet §9.3 item 4]. Evidence parity caps this at partial.
- C2.6 Pagination for large collections: yes [Documented + Live-tested] `page`/`page_size` with `total_rows`, `total_pages`, `has_more` and documented fixed sort orders per report and leasing list [S06 §1.4, Part 10]; live traversal of `/reports/properties` in two pages matched the unpaginated set with no overlap and the documented order [T02–T04]; envelopes present on leads, showings, applications, leases, screening, documents [T05–T07, T09, T19–T21]. Note: `/properties/leads` takes only `limit` (max 500) with no page parameter, but leads are fully pageable through `/reports/leads` and `/applications`.
- C2.7 Bulk or incremental export: yes [Documented + Live-tested] reports return the full dataset in one call (up to 6 MB) or paginated with `page_size` up to 5,000, and support `updated_since` incremental sync on properties, leads, showings and billing; leasing lists also take `updated_since` [S06 §1.4, §5.3, §10.6]; `updated_since` honored live [T10–T13]. This is documented incremental sync via updated-since plus pagination. Syndication is a full snapshot without `updated_since` [S06 §5.1; T30].
- C2.8 Webhook security and delivery reliability: yes [Documented] Standard Webhooks signatures (`webhook-id`, `webhook-timestamp`, `webhook-signature` HMAC-SHA256) with verification code; 5 attempts with backoff (+2 min, +10 min, +30 min, +2 h) and delivery log in `GET /webhooks`; at-least-once delivery with de-dup guidance on event `id` [S06 §6.1–6.4].
- C2.9 Concurrency and conflict control: no [Documented] exact-term searches of S05, S06 and S07 found no ETag, If-Match, If-Unmodified-Since, 412, version field or other stale-write protection [S06 search note; S07 search note; packet §8]. The published documentation shows last-write-wins on updates.
- C2.10 Versioning and backward compatibility: partial [Documented] Present: version `v1` in the base path; written definition of additive vs breaking changes; breaking changes ship as `v2` with v1 kept at least 12 months after announcement; dated changelog and `deprecated: true` markers [S05 §4; S06 §1.3, §8.6; S07]. Missing: the Terms, which cover the API, say Leasey "may stop, suspend or change our Services at any time without prior notice" [S14 §1.5]; that is a first-party term permitting changes without notice, so the full contract is not met. No `Deprecation`/`Sunset` headers (dated notices satisfy the signal element on their own).
- C2.11 Request traceability: yes [Documented + Live-tested] `request_id` unique per request and in `X-Request-Id` on every response, to be quoted to support [S06 §1.5; S05 §13]; observed on all 32 responses, with body `request_id` equal to the header on all 9 errors [packet §9.3 item 2; T24–T32].
- C2.12 Service availability and status transparency: yes [Documented] public status page for production and sandbox API, checked every 5 minutes, with uptime figures (100.00% for 24 h through 1 y) and an incident history kept as GitHub Issues (0 recorded incidents counts) [S12; S13]. A contractual uptime SLA exists only on the Custom plan [S02].

Checks earned: 9.0 of 12 applicable; verification coverage = 12 / 12 = 100%

What this means for you: This API is built for production use. Errors tell your code exactly what went wrong, every request has a trace ID for support, retries are safe because writes accept an idempotency key, webhooks are signed and retried, and you can pull full datasets or just what changed. Weak spots: two people (or two tools) editing the same unit can silently overwrite each other; a few ID and money fields change type between endpoints, so a developer has to read the type notes carefully; and the Terms let Leasey change the service without notice, even though the API docs promise a 12-month runway for breaking changes.

## Category 3: Access Control and Safe Automation (placement)
- C3.1 Read-only credentials: yes [Documented + Live-tested] access level Full or Read only (any write → 403 `api_key_read_only`) [S06 §1.2, §1.5]; keys with `scope: "read"` visible in the company's key list [T01].
- C3.2 Scoped credentials: yes [Documented] optional per-key resource limits (`properties`, `leads`, `showings`, `reports`, `webhooks`, `applications`, `screening`, `leases`, `documents`, `api_keys`), combined with read/full level; other routes → 403 `api_key_resource_not_allowed` [S06 §1.2]. MCP connections are also limited by eight data kinds and read vs act [S10].
- C3.3 Multiple keys: yes [Documented + Live-tested] keys created per integration with labels [S06 §1.2]; 20 keys listed for one company [T01].
- C3.4 Rotation and revocation: yes [Documented + Live-tested] self-serve create/revoke in dashboard Developers and via `POST /api-keys` / `DELETE /api-keys/{key_id}`, documented rotation recipe, optional expiry, immediate revocation [S06 §1.2]; revoked and expired keys with `revoked_at`/`revoked_by` visible [T01].
- C3.5 Test environment and isolation: yes [Documented + Live-tested] separate sandbox base URL with separate `lsy_test_` credentials, own data, Stripe test mode, billing job off, same code as production [S05 §3; S06 §1.3, §8.1]; sandbox reads worked with a `lsy_test_` key [T01–T23]. Sandbox credentials and a sandbox dashboard user arrive with the onboarding email, and sandbox keys are then created self-serve in the sandbox dashboard [S05 §3]. Caveat: Craigslist is pushed live even from the sandbox; the docs say to keep it off [S05 §3, O11].
- C3.6 Delegated access: yes [Documented] official hosted MCP server using OAuth 2.1 with PKCE, scopes `leasey.read`/`leasey.write`, dynamic client registration and a revocation endpoint [S10; S11]; the admin chooses read vs act and which data kinds to share, and can disconnect any app in Developers → Connected apps, effective immediately [S10]. Caveat: Gemini Enterprise client credentials are issued on request, and a troubleshooting case says to contact Leasey if the connector is not enabled for a company [S10].

Checks earned: 6 of 6 applicable; verification coverage = 6 / 6 = 100%

What this means for you: You can give a reporting dashboard a read-only key, give a showing bot a key that can only touch showings, revoke either one yourself in seconds, and test everything in a separate sandbox. To connect an AI assistant such as Claude or ChatGPT you sign in and approve access instead of pasting a master key.

## Category 4: Documentation and AI-Agent Readiness (placement)
- C4.1 Complete self-serve reference: yes [Documented] public HTML docs and a 4,585-line Markdown guide stating full requests and real (anonymized) responses for every endpoint, with authentication, conventions, error reference, tutorials and column reference [S05; S06 §1.1–1.7, Parts 2–10]; OpenAPI with 82 example keys [S07]. Minor: a marketing page illustration shows `POST /v1/listings`, which is not a documented route [S15]; the reference itself is consistent.
- C4.2 Reliable machine-consumable integration path: yes [Documented] OpenAPI 3.0.3 spec covering 55 paths / 68 operations with typed schemas, security schemes and examples, release 3.19, last modified 2026-11-09 [S07]. Also present: official read-and-act MCP server (37 tools) [S10]. No official SDK [S16; packet §3].
- C4.3 AI-readable documentation: yes [Documented] API-specific `llms.txt` index [S08] and `llms-full.txt`, the complete API guide as one plain-text file [S09].
- C4.4 Kept current: yes [Documented] dated changelog with frequent releases (3.19 on 2026-11-09 back to 1.0 on 2026-08-26), matching release number in the OpenAPI `info.version` and docs header [S05 header; S06 §8.6; S07]. Note: the changelog only goes back to August 2026, so the track record is short.
- AI agent path: official MCP (read-write) — 37 tools (21 read, 16 actions), Streamable HTTP, OAuth 2.1 [S10, S11]; plus OpenAPI 3.0.3 spec [S07]; no SDKs; MCP standard version checked: not stated on S10 and not determinable read-only (packet §4)

Checks earned: 4 of 4 applicable; verification coverage = 4 / 4 = 100%

What this means for you: The documentation is complete enough that you, a contractor, or an AI coding tool can build from it without guessing. You can import the OpenAPI file into Postman or Zapier-style tools, point an AI coding tool at `llms-full.txt`, or connect Claude or ChatGPT directly through Leasey's MCP connector.

## Category 5: Accessibility and Cost (gate 1)
- C5.1 Self-serve API key: yes [Documented + Live-tested] company administrators create keys themselves in Profile → Developers or via `POST /api-keys`; no approval step [S06 §1.1–1.2]; keys created by users and by other keys visible [T01]. (Organization keys and legacy tokens are issued by Leasey [S06 §1.1, Part 9], but the standard company key is self-serve.)
- C5.2 Not commercially gated: yes [Documented] every plan, including the $299 Starter plan, includes the REST API, webhooks and sandbox at no extra cost and with no usage quota [S02 plan features and footnote; S05 §13; S06 §8.5; S15]. The Custom plan adds the white-label Organizations API for platforms reselling syndication and a contractual uptime SLA [S02; S06 Part 9]; All three runs treated that as a separate reseller product, not a gated operator capability. The MCP page states no plan restriction [S10].

Gate 1 allows: A (both yes); verification coverage = 2 / 2 = 100%

What this means for you: If you pay for any Leasey plan, the API comes with it and you can make your own keys the same day. There is no separate API fee or usage cap. Getting the account itself still goes through a demo call; the score does not count that against the API.

## Grade
- Gate 1, open access: allows A (C5.1 yes, C5.2 yes)
- Gate 2, documented capability: allows A (capability coverage 89.74% ≥ 85%; write coverage 100% ≥ 70%; C1.4 partial; no critical item at 0; 0% unverified weight)
- Letter from the gates: A; binding gate: none
- Placement share: 19.0 of 22 Category 2–4 checks = 86.36% (Cat 2: 9.0/12; Cat 3: 6/6; Cat 4: 4/4)
- Score math: 90 + round(6 × 0.863636) = 90 + round(5.18) = 90 + 5 = 95 (A)
- Official MCP server (one-step bump): yes — Leasey MCP Connector, vendor-hosted, reads and acts on company data (37 tools) [S10, S11]; grade before the step A (95), after the step: 97 (A+)
- Published numeric score: 97 / 100 (identical in all three runs)
- Letter grade: A+
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28 / 28) (gate: no group Unable to verify; unverified checklist weight 0% ≤ 30%; overall ≥ 80%)
- Partial-result flag: no
- Unresolved evaluator disagreements: none. L2 was resolved at 1.0 (see "Grading runs"). Run 2's alternative mark of 0.5 would give the same published score, 97 (A+).

Arithmetic (recalculated with Python on the resolved marks, 2026-11-25):
```
object    11 items  weight 22  earned 18.0  coverage 0.8182
workflow   3 items  weight  9  earned  9.0  coverage 1.0000
lifecycle  4 items  weight  8  earned  8.0  coverage 1.0000
ALL       18 items  weight 39  earned 35.0  capability 0.8974
one missing critical item = 3/39 = 0.0769
C1.4 push estimate: generous 14/27 = 0.519; strict 11.5/27 = 0.426
placement: Cat2 9.0/12 + Cat3 6/6 + Cat4 4/4 = 19.0/22 = 0.863636
6 × 0.863636 = 5.1818 → round half up = 5 → 95 → MCP step → 97
alternate (Run 2, L2 = 0.5): capability 34/39 = 0.8718, C1.3 0.875 → gate 2 still A → 97
```

## Good for / Not built for
- Good for: syndicating units to rental marketplaces, pulling leads into your own CRM, building voice or chat agents that book, reschedule, confirm and cancel showings, advancing leads through the pipeline, and leasing dashboards from the reports.
- Not built for: setting showing availability or agent schedules, reading prospect text conversations, managing team members or lockboxes/access codes, or receiving push alerts when showings change (the published documentation shows no API path for these).

## Bottom line for a property manager
Leasey's API lets you build most of your leasing front end yourself: you can push units, publish them to marketplaces, pull leads back, and have an AI agent book and manage showings, all with safe retries, clear errors and a separate sandbox. Its biggest strength is how complete and AI-ready it is, with a full OpenAPI file, a plain-text copy of the docs for AI tools, and an official MCP connector that Claude or ChatGPT can sign into with scoped, revocable access. Its biggest limitations are that the published documentation shows no way to stop two tools from overwriting each other's edits, no webhook for showing changes (you poll the showings report instead), and no API control over availability windows, team members, messages or lockboxes. Leasey is not a bank and the API documents no trust, deposit or escrow workflow; you still need your PMS or accounting system for leases, ledgers and money. Note that the young API (first release August 2026) and the Terms' right to change the service without notice are worth watching, even though the API docs promise 12 months of notice before breaking changes.

---

## Compact mark table (resolved; identical across Runs 1–3 except L2, C1.3 and capability coverage, as noted in "Grading runs")

| ID | Check / checklist item | Resolved mark or score |
|---|---|---|
| Step 0 | Qualifying API | yes |
| O1 | Listings (critical 3) | 1.0 |
| O2 | Showings or tours (critical 3) | 1.0 |
| O3 | Prospects or leads (critical 3) | 1.0 |
| O4 | Units/properties (important 2) | 1.0 |
| O5 | Showing availability or schedules (important 2) | 0.5 |
| O6 | Prospect activity (important 2) | 0.5 |
| O7 | Agents or users (important 2) | 0.5 |
| O8 | Syndication to rental sites (important 2) | 1.0 |
| O9 | Access devices (optional 1) | 0.0 |
| O10 | Reporting (optional 1) | 1.0 |
| O11 | Application hand-off links (optional 1) | 1.0 |
| W1 | Create or update a listing (critical 3) | 1.0 |
| W2 | Schedule a showing (critical 3) | 1.0 |
| W3 | Create or update a prospect (critical 3) | 1.0 |
| L1 | Cancel or reschedule a showing (important 2) | 1.0 |
| L2 | Activate or deactivate a listing (important 2) | 1.0 |
| L3 | Update a prospect's status (important 2) | 1.0 |
| L4 | Confirm or complete a showing (important 2) | 1.0 |
| C1.1 | Object coverage | 81.8% |
| C1.2 | Write coverage | 100% |
| C1.3 | Lifecycle coverage | 100% |
| C1.4 | Change notification | partial |
| C2.1 | Modern API conventions | yes |
| C2.2 | Consistent typing | no |
| C2.3 | Structured errors | yes |
| C2.4 | Duplicate prevention | yes |
| C2.5 | Graceful handling under load | partial |
| C2.6 | Pagination | yes |
| C2.7 | Bulk or incremental export | yes |
| C2.8 | Webhook security and delivery | yes |
| C2.9 | Concurrency and conflict control | no |
| C2.10 | Versioning and backward compatibility | partial |
| C2.11 | Request traceability | yes |
| C2.12 | Service availability and status | yes |
| C3.1 | Read-only credentials | yes |
| C3.2 | Scoped credentials | yes |
| C3.3 | Multiple keys | yes |
| C3.4 | Rotation and revocation | yes |
| C3.5 | Test environment and isolation | yes |
| C3.6 | Delegated access | yes |
| C4.1 | Complete self-serve reference | yes |
| C4.2 | Machine-consumable integration path | yes |
| C4.3 | AI-readable documentation | yes |
| C4.4 | Kept current | yes |
| C5.1 | Self-serve API key | yes |
| C5.2 | Not commercially gated | yes |
| Gate 1 / Gate 2 | Highest letters | A / A |
| Capability coverage | | 89.74% |
| Placement share | | 19.0 / 22 = 86.36% |
| Score before / after MCP step | | 95 (A) / 97 (A+) |
