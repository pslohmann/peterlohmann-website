# API Report Card: ShowMojo API (Legacy v3 REST API)

**Published score: 85 / 100 — B.** Gate 2 (documented capability) sets the letter. All three grading runs reached 85 (B).

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date run: 2026-11-20
- Provisional evidence-packet version or ID: `SHOWMOJO-EP-2026-11-20-P1`
- Final evidence-packet version or ID: `SHOWMOJO-EP-2026-11-20-F1` (frozen 2026-11-20 ~18:32Z)
- Evidence-discovery mode: supplied final packet. The grading runs did no discovery, opened no links, and made no API calls.
- Evidence tier: baseline verified
- Credential: one account API token (`Authorization: Token {token}`). It is the account's only token and can read and write. The tester used it for read calls only. The token value is not in the packet or this report.
- Minimum live-test battery: complete (steps 1–5; packet §8 completion record)
- Live tests performed: 22 read-only production calls on 2026-11-20, 18:26:09Z–18:27:23Z: L01–L08 (authentication, paging, `updated_since` and `status` filters), P01–P02 (properties paging), R01–R03 (report export), T01–T03 (tour availability), E01–E06 (deliberate errors, request-ID echo)
- Documentation-graded checks: the write-path checks C1.2, C1.3, C2.4, C2.8, and C2.9, plus C1.4 (push coverage), C2.1, C2.2, C2.7, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1, and C5.2
- Checks applicable: 28 of 28 (no N-A checks, no unverified checks)

## Final evidence packet manifest
- S-01 `https://showmojo.com/` (vendor root, 302 to marketing site) [Documented]
- S-02 `https://hello.showmojo.com/` (marketing home) [Documented]
- S-03 `https://hello.showmojo.com/solutions/showing-management/` [Documented]
- S-04 `https://hello.showmojo.com/integration/` (Integrations; "ShowMojo API" section) [Documented]
- S-05 / S-05b `https://docs.showmojo.com/` and `/docs/category/showmojo-api` (docs home; sandbox note) [Documented]
- S-06 `/docs/legacy/showmojo-legacy-api` (Legacy API intro, request tracing, security schemes) [Documented]
- S-07 `/versioning` (versioning and deprecation policy) [Documented]
- S-08 `/docs/legacy/authentication`, `/docs/legacy/obtain-access-token` [Documented]
- S-09 `/docs/legacy/listings` (listings overview, token lifecycle) [Documented]
- S-10 `/docs/legacy/import-listings` (`POST /api/v3/listings`) [Documented]
- S-11 `/docs/legacy/list-listings` (`GET /api/v3/listings`) [Documented]
- S-12 `/docs/legacy/get-listing` (`GET /api/v3/listings/{uid}`) [Documented]
- S-13 `/docs/legacy/properties`, `/list-properties`, `/get-property` [Documented]
- S-14 `/docs/legacy/reports` and four export pages [Documented]
- S-15 `/docs/legacy/get-available-tour-times`, `/get-screening-questions` [Documented]
- S-16 `/docs/legacy/tours` [Documented]
- S-17 `/docs/legacy/schedule-tour` (`PUT /api/v3/tours/schedule`) [Documented]
- S-18 `/docs/legacy/get-tour-result` (`GET /api/v3/tours/results`) [Documented]
- S-19 `/docs/legacy/leads-and-showings` (Leads & Showings webhook) [Documented]
- S-20 `/openapi/showmojo-api-legacy.yaml` and `/openapi.json` (OpenAPI 3.0.3, Legacy 3.2.2); S-20b `/openapi/showmojo-api-v4.yaml` (empty `paths`) [Documented]
- S-21 `https://docs.showmojo.com/llms.txt`; S-22 `https://docs.showmojo.com/llms-full.txt` [Documented]
- S-23 Zapier Integration API docs and `/openapi/showmojo-api-zapier.yaml` [Documented]
- S-24 Zapier webhook subscriptions and payload pages [Documented]
- S-25 Zapier create listing (`POST /zapier/listings`) [Documented]
- S-26 `https://hello.showmojo.com/property-manager-faqs/` [Documented]
- S-27 `https://hello.showmojo.com/release-notes/` [Documented]
- S-28 `https://hello.showmojo.com/pricing/` [Documented]
- S-29 `https://docs.showmojo.com/changelog` (dated API changelog) [Documented]
- S-30 `https://hello.showmojo.com/terms-and-conditions/` [Documented]
- S-31 `https://status.showmojo.com/` (Site24x7 StatusIQ status page) [Documented]
- S-32 `https://showmojo.com/users/sign_up` [Documented]
- S-33 `https://zapier.com/apps/showmojo/integrations`: excluded (not a first-party host)
- S-34 to S-37: added in the controlled verification pass (see amendment log) [Documented]
- Packet §8 live tests L01–L08, P01–P02, R01–R03, T01–T03, E01–E06 [Live-tested]
- Standard locations checked (2026-11-20, packet §5):
  - docs.showmojo.com: `/llms.txt` 200; `/llms-full.txt` 200; `/openapi.json` 200; `/openapi/showmojo-api-legacy.yaml` 200; `/openapi/showmojo-api-zapier.yaml` 200; `/openapi/showmojo-api-v4.yaml` 200 (empty); `/sitemap.xml` 200; `/changelog` 200; `/openapi.yaml`, `/swagger.json`, `/release-notes`, `/.well-known/api-catalog`, `/mcp`, `/.well-known/mcp.json` 404.
  - showmojo.com: `/llms.txt`, `/llms-full.txt`, `/openapi.json`, `/openapi.yaml`, `/swagger.json`, `/sitemap.xml`, `/changelog`, `/release-notes`, `/.well-known/api-catalog`, `/mcp`, `/.well-known/mcp.json` all 404.
  - hello.showmojo.com: `/release-notes/` 200; `/sitemap.xml` 301 to sitemap index (200); the rest 404.
  - Status: `status.showmojo.com` 200.
  - `developer.`, `developers.`, `api.`, `api-docs.`, `dev.` subdomains: do not resolve.
  - MCP: no MCP page on any host; official MCP Registry search returned 0 results. MCP standard version: N-A.
  - The legacy help center (`showmojo.helpjuice.com`) returns HTTP 402 "Account Canceled" and could not be read.

## Evidence-amendment log
- V-01 (C2.5, C3.5, C3.6): no new rate-limit, sandbox, or OAuth client-registration documentation. Added S-34 (`/faqs/`, same content as S-26) and S-35 (`ShowMojo_Listing_Import_API.pdf`, redirects to S-10).
- V-02 (C2.4, C2.9): no new source.
- V-03 (O2, O3, O7, W3, L1, L3, L4; C1.2, C1.3): no API operation found for cancel, reschedule, confirm, complete, prospect-status update, standalone lead creation, or users.
- V-04 (O8): no syndication API documentation.
- V-05 (C5.1, C5.2): added S-36 (2013 blog post announcing the Listing Import API settings tab, no plan restriction stated) and S-37 (onboarding page telling customers to set up listing import themselves).
- V-06 (C4.2, C4.3, MCP step): no SDK or MCP server.
- V-07 (C2.12): no SLA found.
- No sources were removed.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-20
- Runs 1–3 (PLM; this prompt and the frozen packet only; no vendor-specific guidance): 2026-11-20. The three runs ran at the same time as separate subagents. Each received only the methodology file and the frozen packet.
- Run results:

| Run | Capability coverage | Placement share | Gate 2 | Score | Letter |
|---|---|---|---|---|---|
| Run 1 | 66.67% (26/39) | 54.55% (12.0/22) | B | 85 | B |
| Run 2 | 61.54% (24/39) | 59.09% (13.0/22) | B | 85 | B |
| Run 3 | 66.67% (26/39) | 56.82% (12.5/22) | B | 85 | B |
| **Resolved** | **66.67% (26/39)** | **54.55% (12.0/22)** | **B** | **85** | **B** |

- Check-level agreement: 23 of 28 checks unanimous. Checklist items: 14 of 18 unanimous. C1.1 and C1.3 differ only because they are computed from the disputed checklist items.

| Check / item | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| O4 Units/properties | 0.5 | 1.0 | 0.5 | **0.5** | S-13 states the Properties API gives "read-only access", and S-10 says an existing property assignment cannot be changed through the API. Units can be written only as fields on a listing. That matches the 0.5 definition "present but materially read-only where writes are operationally expected." |
| L1 Cancel/reschedule a showing | 0.5 | 0.0 | 0.5 | **0.5 (alert-only)** | The methodology scores an item 0.5 when it is **alert-only**: "the operator can learn of it only from a webhook or event, with no way to look it up or act on it." No API operation cancels or reschedules (S-17, V-03), but the webhook sends `cancel`, `reschedule_request` and `emergency_reschedule_request` (S-19), and the report has `canceled_by` (S-14). |
| L3 Update a prospect's status | 0.5 | 0.0 | 0.5 | **0.5 (alert-only)** | No operation (V-03). Status changes arrive as `lead_updated`, `blacklisted_prospect` and similar webhook actions (S-19) and the `current_status` report column (S-14). Same alert-only rule. |
| L4 Confirm/complete a showing | 0.5 | 0.0 | 0.5 | **0.5 (alert-only)** | No operation (V-03). Confirmations and outcomes arrive as `confirm`, `confirm_automatically`, `set_no_show` events (S-19), `appointmentStatus` on API-booked tours (S-18), and report `status`/`no_show` (S-14). Same alert-only rule. |
| C1.1 Object coverage | 61.4% | 65.9% | 61.4% | **61.4%** | Follows from O4. |
| C1.3 Lifecycle coverage | 62.5% | 25.0% | 62.5% | **62.5%** | Follows from L1, L3, L4. |
| C2.1 Modern conventions | partial | yes | partial | **partial** | Mixed conventions: a tour is created with action-style `PUT /api/v3/tours/schedule` (S-17); report reads use form-encoded POST (S-14); tours endpoints use camelCase while the rest uses snake_case (S-15, S-18); the response shape changes when paging is added (S-11); JSON is served as `text/plain` (T01, R03). The check's "partial = REST-like or mixed conventions" fits. |
| C2.6 Pagination | partial | partial | yes | **partial** | Listings meet every "yes" element and were confirmed live (S-11; L01–L05). But properties document no stable ordering (S-13), and report export, the only way to read showings and prospects in bulk, "does not support pagination" (S-14). The check's "partial = pagination exists but lacks stable ordering" fits. |
| C3.5 Test environment | no | partial | no | **no** | ShowMojo's own docs say "A testing sandbox is currently under development" (S-05b). The spec's "Sandbox" server (S-20) is a documentation mock with no account, separate credentials, or isolated data. "Partial" is defined as a test environment that exists but only on request, which does not describe this. |

- Unresolved disagreements: none. Every disagreement was resolved against the frozen packet and the methodology's written definitions, and the resolved marks match the majority of runs on every disputed item. Two sensitivities are disclosed for transparency:
  - **Letter-level (B vs C):** Run 2 scored L1, L3 and L4 as absent (0.0) rather than alert-only (0.5). With the other resolved marks, that reading gives capability coverage of 23/39 = 58.97%. Gate 2 would then allow only a C, and the score would be 70 + round(9 × 0.5455) = **75 (C)**. This report follows the methodology's explicit alert-only definition, which two of three runs applied, so the published grade is 85 (B). Capability coverage of 66.67% is 2.6 points above the B threshold.
  - **Placement-level:** the other placement alternatives (C2.1 yes, C2.6 yes, C3.5 partial), applied together, raise the share to 13.5/22 = 61.36%, giving **86 (B)**. Applied singly, each still gives 85.

## API eligibility
- Qualifying API: yes
- Interface label: none
- API operator: ShowMojo. The Legacy API's server is `https://showmojo.com` [S-06; S-20 servers; Documented]
- Access or credential issuer: ShowMojo. The account API token is "generated self-serve in Settings > Listing Import" [S-06 `tokenAuth`; S-09; Documented]
- Eligibility basis: a first-party REST API with a published OpenAPI 3.0.3 specification exposes ShowMojo listings, properties, reports and tours [S-20 paths; Documented]. The supplied token authenticated and returned account data [L01; Live-tested].

## Context
- Product type: Listings and showings
- What the API is for and its core objects and workflows: the API imports and updates rental listings (including on/off market), reads listings and properties, reads open showing times and books tours, exports leasing reports (prospects, showings, lockbox access, metrics), and pushes signed lead and showing events to a webhook. Its core objects are listings, showings, prospects and showing availability.

## Provider and property-management fit
- What this product is: an automated leasing and showing platform that "helps property managers fill vacancies" [S-02; Documented]
- Bank status, when relevant: N-A
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: software for rental advertising and syndication, lead response, showing scheduling and self-guided tour access, plus optional lockbox and smart-lock devices [S-02, S-03, S-28; Documented]
- Property-management fit: PM-specialized [S-02, S-26; Documented]
- Documented PM-specific workflows: listing import keyed to PMS external IDs [S-10, S-13]; tour scheduling with prescreening questions [S-15, S-17]; lead and showing webhooks [S-19]; lockbox access and resident information reports [S-14]; PMS integrations with AppFolio, Yardi, Rent Manager, Entrata and others [S-04]
- Trust or fiduciary workflow support, when relevant: N-A (the product does not hold or move funds)
- Operational role and dependencies: a leasing and showing layer that sits beside the operator's PMS, which remains the system of record for leases, tenants and money.

## Coverage classification (fixed before inspection)
- Checklist: Listings and showings published list, no deviation (frozen 2026-11-20 18:22:18Z, before the spec was read and before any API call; packet §3)
- Size: 18 items, 39 total weight (objects 11 items, weight 22 · workflows 3 items, weight 9 · lifecycle actions 4 items, weight 8). Weights were re-added from the rows by code and match the packet's stated totals.
- One missing critical item = 3 / 39 = 7.69% of capability coverage

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| O1 Listings | object | critical | 3 | present: create, update, list, get, filter [S-10, S-11, S-12; L01–L08] | 1.0 |
| O2 Showings or tours | object | critical | 3 | partial: created by booking [S-17]; read only through report export [S-14], webhook [S-19], or OAuth-only result for API-booked tours [S-18]; no showing list, get, or update endpoint | 0.5 |
| O3 Prospects or leads | object | critical | 3 | partial: read only through reports with a 1-week window [S-14; R03] and webhooks [S-19]; created only as a side effect of booking [S-17]; `LeadRequest` schema used by no path [S-20] | 0.5 |
| O4 Units/properties | object | important | 2 | partial: Properties API is "read-only" [S-13; P01–P02]; units writable only as listing fields; property assignment cannot be changed [S-10] | 0.5 |
| O5 Showing availability or schedules | object | important | 2 | present: `GET /api/v3/tours/{listing_id}/available_times` [S-15; T01] | 1.0 |
| O6 Prospect activity | object | important | 2 | partial: screening questions readable and answers submitted at booking [S-15, S-17]; feedback, pre-screen and messaging only as webhook actions or report columns [S-19, S-14] | 0.5 |
| O7 Agents or users | object | important | 2 | partial: team-member fields in reports, webhook payloads and listing `contact_info` only; no users endpoint [S-14, S-19, S-12; V-03] | 0.5 |
| O8 Syndication to rental sites | object | important | 2 | absent from API documentation; product feature only [S-04, S-27; V-04] | 0.0 |
| O9 Access devices | object | optional | 1 | partial: `digital_access` report and `access_device` column [S-14]; lockbox webhook actions [S-19] | 0.5 |
| O10 Reporting | object | optional | 1 | present: 8 named reports plus custom reports, JSON and CSV [S-14; R01] | 1.0 |
| O11 Application hand-off links | object | optional | 1 | present: `custom_application_url` write [S-10]; `application_url` read [S-12] | 1.0 |
| W1 Create or update a listing | workflow | critical | 3 | present: `POST /api/v3/listings`, up to 100 per request [S-10] | 1.0 |
| W2 Schedule a showing | workflow | critical | 3 | present: `PUT /api/v3/tours/schedule` with token auth [S-17] | 1.0 |
| W3 Create or update a prospect | workflow | critical | 3 | partial: prospect created only by booking a tour; `lead_id` updates only an unscheduled lead while booking it [S-17]; no standalone lead operation [S-20; V-03] | 0.5 |
| L1 Cancel or reschedule a showing | lifecycle | important | 2 | alert-only: no operation [S-17; V-03]; `cancel` and `reschedule_request` events [S-19] | 0.5 |
| L2 Activate or deactivate a listing | lifecycle | important | 2 | present: import `status` `STATUS_ACTIVE` / `STATUS_INACTIVE` / `STATUS_DELETED` [S-10; S-26] | 1.0 |
| L3 Update a prospect's status | lifecycle | important | 2 | alert-only: no operation [V-03]; `lead_updated` and related events [S-19]; `current_status` report column [S-14] | 0.5 |
| L4 Confirm or complete a showing | lifecycle | important | 2 | alert-only: no operation [V-03]; `confirm`, `set_no_show` events [S-19]; OAuth-only tour result [S-18] | 0.5 |

## Functional coverage map
- Core objects: listings present (critical, 3); showings partial (critical, 3); prospects partial (critical, 3); units/properties read-only (important, 2); showing availability present (important, 2); prospect activity partial (important, 2); agents/users partial (important, 2); syndication absent (important, 2); access devices report and alert only (optional, 1); reporting present (optional, 1); application hand-off links present (optional, 1)
- Primary operational workflows: create or update a listing (present); schedule a showing (present); create or update a prospect (partial, only through booking)
- Lifecycle actions: activate/deactivate a listing present (important, 2); cancel/reschedule a showing, update a prospect's status, and confirm/complete a showing are alert-only (important, 2 each)

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: 61.4% (13.5 / 22) [Documented, Live-tested] [S-10–S-19; L01–L08, P01, R01, T01]
- C1.2 Write coverage: 83.3% (7.5 / 9) [Documented] [S-10 `POST /api/v3/listings`; S-17 `PUT /api/v3/tours/schedule`, `lead_id`]
- C1.3 Lifecycle coverage: 62.5% (5 / 8) [Documented] [S-10 status enum; S-17; S-19 actions; V-03]
- C1.4 Change notification: partial [Documented, Live-tested]. The signed Leads & Showings webhook pushes lead and showing creation, updates, cancellations, confirmations, reschedule requests, feedback and pre-screen events [S-19]. Listings, properties, users and syndication have no push events, so push covers roughly 52–56% of the weighted critical-plus-important state changes. Listing changes can be detected by efficient `updated_since` polling [S-11; L06, L08].

Gate 2 math: capability coverage = 66.67% over 39 weight; write coverage 83.3%; C1.4 partial; critical item scored 0: none; unverified weight: 0%; gate 2 allows: **B** (coverage is below 85%); verification coverage = 100%

What this means for you: you can push listings into ShowMojo, take them on and off market, read open showing times, and book tours from your own tools or an AI agent. Prospects and showings mostly come back as report exports or webhook alerts, not as records you can look up one at a time. The published documentation shows no way to cancel, reschedule or confirm a showing, change a prospect's status, manage users, or control syndication through the API.

## Category 2: API Design, Reliability, and Operability (placement)
- C2.1 Modern API conventions: **partial** [Documented S-14, S-15, S-17, S-18, S-20; Live-tested T01, R03]. The API is JSON over HTTPS with path versioning, but conventions are mixed: action-style `PUT /tours/schedule` creates a tour, report reads use form-encoded POST, parameter case differs between endpoints, and some JSON is served as `text/plain`.
- C2.2 Consistent typing: **partial** [Documented S-10, S-11]. Money uses binary floating point (`security_deposit_value`, fee `amount`, and `rent` on import), which caps this check at partial. `rent` is a float on import but an integer in responses. Identifiers and booleans are consistent.
- C2.3 Structured errors: **partial** [Documented S-20; Live-tested E01–E05, R02, R03, T02, T03]. HTTP statuses are correct and messages are usable, but no error carries a stable machine-readable code (`errorCode` repeats the HTTP status). There are five different error body shapes, and a bad token returns 401 with an empty `text/html` body (E04).
- C2.4 Duplicate prevention: **partial** [Documented S-10, S-17]. Listing import is naturally idempotent: it upserts by `code`, `uid` or `mls_id` plus address, and returns 409 while another import is running. Tour booking names "duplicate showing" only as an example error, with no documented rule or idempotency key.
- C2.5 Graceful handling under load: **no** [Documented S-20, S-22 term counts, S-30; Live-tested, all 22 responses]. No 429, `Retry-After`, or rate-limit behavior is documented; the only mention is a Terms clause that ShowMojo "may set and enforce limits". No rate-limit header or 429 appeared on any live response.
- C2.6 Pagination for large collections: **partial** [Documented S-11, S-13, S-14; Live-tested L01–L05, P01–P02]. Listings have offset pagination with a documented stable creation order and `total`/`total_pages`, confirmed live with no overlap. Properties document no stable ordering, and report exports (the bulk read path for showings and prospects) are not paginated.
- C2.7 Bulk or incremental export: **yes** [Documented S-11, S-14; Live-tested L05, L06, R01]. Full listing arrays plus `updated_since` support incremental sync, and JSON and CSV report exports return full datasets by date range.
- C2.8 Webhook security and delivery reliability: **yes** [Documented S-19, S-29]. Deliveries are signed (HMAC-SHA256 over timestamp and body, 5-minute window), retried on a documented schedule (5, 15, 45, 135, 405 minutes), and carry a stable `event.id` with dedup and ordering guidance. Zapier-internal deliveries are unsigned [S-24], but those serve the Zapier integration, not operator-built receivers.
- C2.9 Concurrency and conflict control: **no** [Documented S-10, S-20; V-02]. An import update "replaces all existing listing information", so the last write wins. The 409 is an import lock, not version control. Weak `etag` headers appear on live responses but no conditional request is documented.
- C2.10 Versioning and backward compatibility: **partial** [Documented S-07, S-30]. A URL-path version, a written breaking vs non-breaking definition, and Deprecation/Sunset headers are documented. But the notice period for endpoints, parameters and fields is only 90 days (under 6 months), and the Terms allow ShowMojo to modify the Services "at any time and without prior notice".
- C2.11 Request traceability: **yes** [Documented S-06; Live-tested all 22 responses, E06]. `X-Request-Id` is documented for quoting to support, appeared on every response including errors, and a client-supplied ID was echoed back exactly.
- C2.12 Service availability and status transparency: **yes** [Documented S-31]. A public status page shows day-by-day incident history (a 1-minute outage on 2026-11-16) and uptime percentages, with RSS, email and SMS subscriptions. No SLA is published; the check does not require one alongside uptime data.

Checks earned: 7.0 of 12 applicable; verification coverage = 100%. Evidence parity: C2.3, C2.6 and C2.11 were observed live; C2.5 had no observed signal.

What this means for you: data comes out cleanly and every request can be traced, and the webhooks are properly secured. The weak spots are undocumented rate limits, no protection against two systems overwriting the same listing, and error formats that vary from endpoint to endpoint.

## Category 3: Access Control and Safe Automation (placement)
- C3.1 Read-only credentials: **no** [Documented S-06, S-09, S-20]. The single account token has full access; no read-only credential is documented.
- C3.2 Scoped credentials: **no** [Documented S-06, S-08, S-23]. The operator's token is all-or-nothing. OAuth scopes exist only for partner (`api_inquiries`) and Zapier (`zapier`) use.
- C3.3 Multiple keys: **no** [Documented S-06, S-09]. "Each account has one active token."
- C3.4 Rotation and revocation: **yes** [Documented S-06, S-09]. Generating a new token in settings is self-serve and revokes the old one immediately.
- C3.5 Test environment and isolation: **no** [Documented S-05, S-05b, S-20; V-01]. "A testing sandbox is currently under development." The spec's mock server has no account, separate credentials, or isolated data.
- C3.6 Delegated access: **partial** [Documented S-08, S-17, S-23]. OAuth 2.0 exists, but only for Zapier (authorization code, single `zapier` scope) and partners (client credentials). No first-party page says how an operator obtains OAuth client credentials.

Checks earned: 1.5 of 6 applicable; verification coverage = 100%

What this means for you: any app or AI agent you connect gets your one master key with full read and write power. You cannot give separate tools separate or limited keys, and there is no sandbox to test in. You can cut access off instantly by generating a new token, but that disconnects every tool at once.

## Category 4: Documentation and AI-Agent Readiness (placement)
- C4.1 Complete self-serve reference: **partial** [Documented S-05–S-19, S-07, S-20, S-08]. The public reference has authentication, parameters, examples and errors. But lead creation on `/api/v1` is listed as "Current" in the versioning policy and has no documented operation (the `leads` tag and schemas are used by no path), and OAuth client issuance is undocumented.
- C4.2 Reliable machine-consumable integration path: **yes** [Documented S-20, S-29]. A published, maintained OpenAPI 3.0.3 specification (Legacy 3.2.2, YAML and JSON) covers every documented operation. No official SDK or MCP server.
- C4.3 AI-readable documentation: **yes** [Documented S-21, S-22]. `llms.txt` plus a 110 KB `llms-full.txt` that renders the full contract: endpoints, parameters, authentication, errors and schemas.
- C4.4 Kept current: **yes** [Documented S-29, S-07]. A dated API changelog with entries through 2026-10-16, deprecation notices and version-bump rules.
- AI agent path: none found (no official MCP server); OpenAPI 3.0.3 specification, `llms.txt` and `llms-full.txt` available; no SDKs. MCP standard version checked: N-A [packet §4–5; V-06]

Checks earned: 3.5 of 4 applicable; verification coverage = 100%

What this means for you: an AI coding tool can read ShowMojo's whole API from `llms-full.txt` or the OpenAPI file and build against it accurately. The one gap is the lead-creation endpoint, which is referenced but not documented.

## Category 5: Accessibility and Cost (gate 1)
- C5.1 Self-serve API key: **yes** [Documented S-06, S-09, S-21, S-37]. The token is generated self-serve in Settings > Listing Import.
- C5.2 Not commercially gated: **yes** [Documented S-26, S-28, S-36, S-37]. The FAQ calls it a "public API", onboarding tells every customer to set up listing import themselves, and the pricing page names add-ons without listing the API among them. No plan tier or paid add-on for API access appears on any first-party page.

Gate 1 allows: **A** (both yes); verification coverage = 100%

What this means for you: any ShowMojo customer can turn on the API and generate a key today at no added cost.

## Grade
- Gate 1, open access: allows A (C5.1 yes, C5.2 yes)
- Gate 2, documented capability: allows B (capability coverage 66.67%, below 85%)
- Letter from the gates: B; binding gate: gate 2
- Placement share: 12.0 of 22 Category 2–4 checks = 54.55%
- Score math: 80 + round(9 × 0.54545 = 4.909) = 85 (B)
- Official MCP server (one-step bump): no. The MCP Registry returned 0 results and no vendor host has an MCP page [packet §4–5; V-06]. Not applied.
- Published numeric score: **85 / 100**
- Letter grade: **B**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28 of 28; no group Unable to verify; unverified checklist weight 0%; overall ≥ 80%)
- Partial-result flag: no. The grade rests on the alert-only scoring of L1, L3 and L4; scoring them 0.0 instead would give 75 (C). See "Grading runs".
- Unresolved evaluator disagreements: none (see "Grading runs")

Arithmetic (computed with code): weights re-added to 39 (22 / 9 / 8). Capability coverage = 26 / 39 = 0.66667. Object coverage = 13.5 / 22 = 0.61364. Write coverage = 7.5 / 9 = 0.83333. Lifecycle coverage = 5 / 8 = 0.625. Placement points = Category 2 (7.0) + Category 3 (1.5) + Category 4 (3.5) = 12.0 of 22 = 0.54545. Score = 80 + round(4.909) = 85.

## Good for / Not built for
- Good for: syncing listings from your PMS or spreadsheets, taking them on and off market, booking showings from your own website or AI agent against live availability, pulling leasing reports in bulk, and reacting to signed lead and showing webhooks.
- Not built for: cancelling, rescheduling or confirming showings; updating lead status or creating standalone leads; managing agents or syndication; or giving separate tools limited keys. The published documentation shows no way to do these through the API.

## Bottom line for a property manager
ShowMojo's API is free, self-serve and well documented, and an AI coding tool can read it end to end. It works well as a listings-in, data-out pipe: you can sync listings, book tours, export reports and receive secure, signed webhook alerts about leads and showings. Its biggest limitation is control after a showing is booked: the published documentation shows no way to cancel, reschedule or confirm showings or update a lead's status through the API, so those steps stay in the ShowMojo app. Safe automation is also weak, with one all-powerful key per account, no read-only or scoped option, and no working sandbox. ShowMojo is a PM-specialized leasing and showing front end, not a system of record, so leases, tenants and money still live in your PMS.
