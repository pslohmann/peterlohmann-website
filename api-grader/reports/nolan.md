# API Report Card: Nolan (Palisade Technologies inc.) Nolan API

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) at high effort, for all three runs
- Date run: 2026-11-25
- Provisional evidence-packet version or ID: NOLAN-EP-2026-11-25-v0.1
- Final evidence-packet version or ID: NOLAN-EP-2026-11-25-v1.0 (frozen 2026-11-25 17:33:14 UTC)
- Evidence-discovery mode: supplied final packet (the three grading runs did no discovery, made no API calls and added no sources)
- Evidence tier: baseline verified
- Credential: an organization API key with read and write access (`GET /me` showed `access: "full"`, T01). The tester used it for GET requests only. It does not appear in the packet or in this report.
- Minimum live-test battery: complete (packet §9.1). Step 3 has one stated limit: the test account held no leads, events, showings or tickets. Valid filtered queries returned `200` with empty arrays, so we could not see a valid filter exclude non-matching records. Invalid filter values were rejected with specific `400` codes (T15, T17, T20).
- Live tests performed (T01–T25, 2026-11-25, 17:25:26–17:27:06 UTC):
  - authentication: T01, plus T18 (invalid key) and T19 (no key)
  - reading and paging listings (T02 → T03) and properties (T04)
  - filtered and list reads of leads, events, showings, tickets and conversations (T05–T13)
  - deliberate errors (T14–T21)
  - boundary values (T22–T25)
  - a check of the headers on all 25 responses (§9.2)
- Documentation-graded checks: the write-path checks C1.2, C1.3, C2.4, C2.8 and C2.9; also C1.4, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1 and C5.2
- Checks applicable: 28 of 28 (none N-A); 27 scored and 1 unverified (C3.4, could not access the login-gated page S24)
- Session disclosures carried from the packet (§2):
  - The tester sent one unauthenticated request to an undocumented path (`/api/v1/openapi.json`). It is not used as evidence.
  - A first script attempt failed locally before any request was sent.

## Final evidence packet manifest
- S01 https://getnolan.ai/ and /index.md [Documented]
- S02 https://getnolan.ai/llms.txt [Documented]
- S03 https://getnolan.ai/llms-full.txt [Documented]
- S04 https://getnolan.ai/openapi.json (OpenAPI 3.1.0, "Nolan API", version 2026-10-05, 14 operations; SHA-256 `16c39044…30ce6`) [Documented]
- S05 https://getnolan.ai/.well-known/api-catalog [Documented]
- S06 https://getnolan.ai/api/v1/ (public API root) [Documented]
- S07 https://getnolan.ai/agents.md [Documented]
- S08 https://getnolan.ai/developers/llms.txt [Documented]
- S09 https://getnolan.ai/developers/webhooks/ and its .md version [Documented]
- S10 https://getnolan.ai/pricing/ and .md [Documented]
- S11 https://getnolan.ai/terms/ (updated 2026-11-13) [Documented]
- S12 https://getnolan.ai/trust/ (updated 2026-10-15) [Documented]
- S13 https://getnolan.ai/integrations/ [Documented]
- S14 https://getnolan.ai/integrations/zapier.md [Documented]
- S15 https://getnolan.ai/integrations/make.md [Documented]
- S16 https://getnolan.ai/how-it-works.md [Documented]
- S17 https://getnolan.ai/leasing.md [Documented]
- S18 https://getnolan.ai/inbox-and-pipeline.md [Documented]
- S19 https://getnolan.ai/residents.md [Documented]
- S20 https://getnolan.ai/robots.txt [Documented]
- S21 https://getnolan.ai/sitemap-index.xml and /sitemap-0.xml [Documented]
- S22 https://getnolan.ai/integrations/llms.txt [Documented]
- S23 https://getnolan.ai/ca/developers/webhooks.md [Documented; added in verification, A1]
- S24 https://getnolan.ai/account/integrations/ [Documented; inaccessible behind a login wall; added in verification, A2]
- T01–T25 https://getnolan.ai/api/v1/... [Live-tested]
- Standard locations checked (all 2026-11-25):
  - Found (200): `/llms.txt`, `/llms-full.txt`, `/openapi.json`, `/sitemap-index.xml` (`/sitemap.xml` itself is 404), `/developers/llms.txt`, and `.md` versions of pages
  - Not found (404): `/openapi.yaml`, `/swagger.json`, every changelog and release-notes path, `/status`, `/developers/` variants of the spec and llms files, and every MCP path
  - Does not resolve: `status.getnolan.ai`, `mcp.getnolan.ai`, and the `docs.`, `developer.`, `developers.`, `api.`, `api-docs.` and `dev.` subdomains
  - Documentation home: `/developers/webhooks/`, found through the site footer's "Developers" link and confirmed by the api-catalog and the API root's `Link` header
  - MCP Registry, GitHub and npm: no Nolan entry. MCP standard version: N-A.

## Evidence-amendment log
- A1 (C1.4, C2.8, C2.10, C3.1, C4.1, C4.4): S23 added. The Canadian developer page is identical to S09 apart from sample data.
- A2 (C3.2–C3.4): S24 added as inaccessible. The key-management page is login-gated, and the tester attached no screenshot of it.
- A3–A10: targeted searches for rate limits, status and SLA, changelog and deprecation, scopes, sandbox, OAuth and revocation, idempotency and request IDs, export, write and lifecycle endpoints, and MCP. None found a new source.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-25
- Runs 1–3 (PLM; each run received only the methodology file and the frozen packet, with no vendor-specific guidance; run in parallel as separate subagents): 2026-11-25
- Results by run:
  - Run 1: 75/100, C
  - Run 2: 75/100, C
  - Run 3: 75/100, C
- Check-level agreement: 25 of 28 checks unanimous (including C3.4, which all three runs marked unverified). 16 of 18 checklist items unanimous.

| Check or item | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| Item 5: Showing availability or schedules | 0.0 | 0.5 | 0.5 | 0.5 | The item reads "availability **or** schedules". `GET /showings` returns the booked-showing schedule by date range, read-only [S04]. Open-time availability stays in Google Calendar or Outlook [S13, S16]. Something is present but read-only, which is a 0.5 under the Category 1 rule. |
| Item 8: Syndication to rental sites | 0.0 | 0.5 | 0.5 | 0.5 | The item accepts "read syndication status". The Listing schema exposes a `listed` boolean, `/properties` counts `units.listed`, and `GET /listings` returns "every unit, online or not" [S04]. That is a single online/offline flag, with no per-site status and no publish or unpublish [S04], so it is present but materially limited: 0.5. This is the weakest of the four resolutions, and Run 1's 0.0 is a defensible reading. |
| C1.1 Object coverage | 40.9% | 50.0% | 50.0% | 50.0% | Follows from items 5 and 8 above. |
| C2.9 Concurrency and conflict control | no | partial | partial | partial | No ETag, If-Match, version field or stale-write rejection exists [S04]. But the only update path, `POST /leads` on an existing lead, is documented to fill only empty fields and never overwrite what Nolan or the team recorded [S04], and the API has no PUT or PATCH. So "last-write-wins with no mechanism" (the definition of no) does not describe it. The protection covers one core resource and is not a conditional-update mechanism, so it is partial, not yes. |
| C4.3 AI-readable documentation | yes | partial | partial | partial | `agents.md` / `developers/llms.txt` and the Markdown developer page cover authentication, the endpoint list, the error format and webhooks [S07, S08, S09]. They do not carry per-endpoint parameters and schemas, which are only in the OpenAPI file. The OpenAPI file is credited under C4.2 and may not also be credited here. Coverage of the API is therefore incomplete: partial. |

- Unresolved disagreements: none affect the result. Every combination of the disputed marks gives the same published score:
  - Run 1's marks (C2.9 no, C4.3 yes, items 5 and 8 at 0.0): share 11.5/21, capability coverage 41.03%, **75, C**
  - C2.9 no with C4.3 partial: share 11/21 = 52.38%, **75, C**
  - C2.9 partial with C4.3 yes: share 12/21 = 57.14%, **75, C**
- Sensitivities on unanimous marks (not disagreements, recorded for transparency):
  - C3.3 (multiple keys) was marked yes by all three runs on documented but indirect evidence. If it were unverified, Category 3 verification coverage would fall to 4/6 = 66.7%, and the grade would be withheld.
  - All three runs scored the four lifecycle rows 0.5 each (state visible through reads and events, no action available). If they were 0.0, capability coverage would fall to 35.9% (still C). Combined with Run 1's 0.0 on items 5 and 8, it would fall to 30.8%, a D.

## API eligibility
- Qualifying API: yes
- Interface label: none
- API operator: Palisade Technologies inc., which operates Nolan [S11 "These terms", Documented]
- Access or credential issuer: Nolan. The account owner creates an organization key under Integrations → API keys, and it is shown once [S04 `securitySchemes.apiKey`; S07 "Acting for a Nolan customer"; S09 "REST API", Documented]
- Eligibility basis: a public REST API at `https://getnolan.ai/api/v1`, described by an OpenAPI 3.1 document. It exposes Nolan's own leads, conversations and messages, listings, properties, showings, maintenance tickets and webhook events for one organization [S04 `info`, `servers`]. Confirmed live: `GET /me` returned 200 [T01, Live-tested].

## Context
- Product type: Listings and showings
- What the API is for: Nolan is an AI leasing agent and renter inbox. Its API lets an operator's own scripts, Zapier, Make or an AI assistant:
  - read listings, buildings, showings, tickets, leads and renter conversations
  - add leads and reply to renters
  - subscribe to signed events when leads, messages and showings change

  The core objects are listings, showings and prospects (leads).

## Provider and property-management fit
- What this product is: an AI leasing agent and renter inbox for US and Canadian property managers. It answers renters by phone, text, chat, email, Facebook and Instagram, books showings, and keeps a seven-stage leasing pipeline [S02 summary; S01, Documented].
- Bank status: N-A. Nolan never takes payments from renters [S12 "No promises, offers or payments"].
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: a monthly software subscription:
  - Nolan Leasing: $399/month with 10 active listings
  - Nolan Residents: an optional add-on at $1.59 a door, covering tenant questions, maintenance triage and rent reminders

  [S10; S17; S19]
- Property-management fit: PM-specialized [S02; S13; S16–S19]
- Documented PM-specific workflows:
  - posting units to rental sites [S17]
  - answering inquiries and booking showings [S16, S17]
  - an inquiry-to-lease pipeline [S18]
  - maintenance triage and rent reminders [S19]
  - connectors to Buildium, AppFolio, Rentec Direct and TenantCloud [S13]
- Trust or fiduciary workflow support: N-A (Nolan holds and moves no funds)
- Operational role and dependencies: Nolan works alongside the manager's PMS or CRM. Applications, screening, rent and accounting stay in that system, and showing availability comes from Google Calendar or Outlook [S02 "When not to"; S16; S17 "What it doesn't do"; S18 FAQ].

## Coverage classification (fixed before inspection)
- Checklist: the published Listings and showings list, with no deviation (recorded 2026-11-25 17:25:04Z, before the first live call; packet §5)
- Size (re-added with code from the item rows; matches the packet): 18 items, total weight 39
  - Objects: 11 items, weight 22
  - Workflows: 3 items, weight 9
  - Lifecycle actions: 4 items, weight 8
- One missing critical item = 7.69% of capability coverage

| # | Item | Kind | Class | Weight | Present / partial / alert-only / absent | Score |
|---|---|---|---|---|---|---|
| 1 | Listings | object | critical | 3 | partial: read-only `GET /listings`; no create or update [S04; T02–T03] | 0.5 |
| 2 | Showings or tours | object | critical | 3 | partial: read-only `GET /showings` (date-bounded), plus events [S04; S09] | 0.5 |
| 3 | Prospects or leads | object | critical | 3 | present: list, filter, detail and `POST /leads` create or fill-in [S04] | 1.0 |
| 4 | Units/properties | object | important | 2 | partial: read-only `GET /listings`, `GET /properties` [S04; T04] | 0.5 |
| 5 | Showing availability or schedules | object | important | 2 | partial: booked-showing schedule readable; open times not exposed [S04; S13; S16] | 0.5 |
| 6 | Prospect activity | object | important | 2 | present: conversations and messages read, reply write, `wants` prescreening answers, `showing_outcome` [S04] | 1.0 |
| 7 | Agents or users | object | important | 2 | absent: no users resource; only embedded `owner`, `agent_user_id` and `author_user_id` references [S04] | 0.0 |
| 8 | Syndication to rental sites | object | important | 2 | partial: one `listed` flag; no per-site status, no publish or unpublish [S04] | 0.5 |
| 9 | Access devices | object | optional | 1 | absent: "access instructions stay in the app" [S04 `/showings`] | 0.0 |
| 10 | Reporting | object | optional | 1 | absent: reports are in the app only [S18; S04] | 0.0 |
| 11 | Application hand-off links | object | optional | 1 | absent [S04; S16] | 0.0 |
| 12 | Create or update a listing | workflow | critical | 3 | absent: no listing write [S04] | 0.0 |
| 13 | Schedule a showing | workflow | critical | 3 | absent: no booking endpoint [S04] | 0.0 |
| 14 | Create or update a prospect | workflow | critical | 3 | present: `POST /leads` [S04; S09 curl example] | 1.0 |
| 15 | Cancel or reschedule a showing | lifecycle | important | 2 | partial: visible through `showing.cancelled`, rescheduled `showing.booked`, `state` and `cancelled_at`; no action [S09; S04] | 0.5 |
| 16 | Activate or deactivate a listing | lifecycle | important | 2 | partial: `active` readable; no action [S04] | 0.5 |
| 17 | Update a prospect's status | lifecycle | important | 2 | partial: `lead.status_changed` event and readable `status`; not settable [S09; S04] | 0.5 |
| 18 | Confirm or complete a showing | lifecycle | important | 2 | partial: `showing.showed` event, `confirmed` and `state` fields; no action [S09; S04] | 0.5 |

## Functional coverage map
- Core objects:
  - Present: leads (read and create), prospect activity (conversations read and reply)
  - Read-only: listings, showings, units/properties, showing schedule, syndication flag
  - Absent: agents/users, access devices, reporting, application links
- Primary operational workflows:
  - add or fill in a lead
  - reply to a renter by SMS or email
  - subscribe and unsubscribe webhooks
  - the published documentation shows no way to create or update a listing or book a showing
- Lifecycle actions: all four (cancel or reschedule a showing, activate or deactivate a listing, update a prospect's status, confirm or complete a showing) can be seen through reads or events, but none can be performed through the API

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: 50.0% (11/22) [Documented S04; Live-tested T02–T13]
- C1.2 Write coverage: 33.3% (3/9). Only "create or update a prospect" can be done (`POST /leads`). The OpenAPI file has 3 POST and 1 DELETE operations and no PUT or PATCH [Documented S04].
- C1.3 Lifecycle coverage: 50.0% (4/8). Each lifecycle state is visible but not actionable [Documented S04 schemas; S09 "Event types"].
- C1.4 Change notification: partial [Documented S09 "Event types"; S04 `GET /events`]
  - Signed webhooks and a 30-day `/events` feed cover `lead.created`, `lead.updated`, `lead.status_changed`, `conversation.message`, `showing.booked` (including reschedules), `showing.cancelled` and `showing.showed`.
  - Push covers 20/36 = 55.6% of critical-plus-important weight, in the 0.50–0.84 band.
  - There are no listing, unit, user or syndication events, and no updated-since filter.

Gate 2 math:
- Capability coverage: 46.15% (18/39)
- Write coverage: 33.3%
- C1.4: partial
- Critical items scored 0: #12 create or update a listing, and #13 schedule a showing. These alone would cap gate 2 at B.
- Unverified weight: 0%
- Gate 2 allows: **C**
- Verification coverage: 100%

What this means for you: you can pull your listings, buildings, upcoming showings, leads and full renter conversations into your own tools. You can add leads from your own forms and reply to renters, and you get an alert the moment a lead or showing changes. The published documentation shows no way to create or edit a listing, book or cancel a showing, or move a lead to a new stage through the API. Those jobs stay in the Nolan app.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern conventions: yes.** Resource-oriented REST with GET, POST and DELETE, JSON bodies, and an OpenAPI 3.1 description [Documented S04; Live-tested T01–T25].
- **C2.2 Consistent typing: partial.**
  - What works: IDs are always strings, and booleans and counts are native JSON types. Schemas and live responses agree [Documented S04; Live-tested T02–T04, §9.3].
  - Limitation: listing `rent` is a JSON `number` with no documented unit or scale [S04 Listing, ListingRef; S09], which caps this check at partial. The webhook showing object also uses different field names (`status`, `starts_at`) from the REST Showing (`state`, `start`) [S09 vs S04].
- **C2.3 Structured errors: yes.** Documented shape `{"error":{"code","message"}}` [S04 Error; S07; S09], observed with stable snake_case codes and matching statuses [Live-tested T14–T21]:
  - 404 `not_found`
  - 400 `invalid_status`, `invalid_cursor`, `invalid_to` and `invalid_type`
  - 401 `unauthorized`

  Caveat: out-of-range or non-numeric `limit` values and a showings range over the documented 62-day maximum returned 200 instead of an error [T22–T25].
- **C2.4 Duplicate prevention: partial.**
  - Protected: `POST /leads` matches on phone or email and fills in the existing lead rather than duplicating it (`created: false`) [Documented S04]. Webhooks carry a stable `Nolan-Event-Id` [S09].
  - Not protected: `POST /conversations/{id}/messages`, which sends a message to a renter, has no documented idempotency, so a retried request could send the renter the message twice [S04; A7].
- **C2.5 Graceful handling under load: no.**
  - No 429 behavior, rate limits or `Retry-After` are documented [S04; A3]; only sign-in limits are [S12].
  - No rate-limit headers appeared on any of the 25 live responses [Live-tested §9.2].
- **C2.6 Pagination: partial.**
  - What works: cursor pagination with `next_cursor` and a documented ordering works on `/listings` and `/properties`. It was observed live: two non-overlapping pages, ending in `null` [Documented S04, S09; Live-tested T02–T04, T16].
  - Limitation: `/leads`, `/conversations`, `/events` and `/tickets` accept only `limit` (maximum 100), with no cursor or next-page signal, so those collections cannot be fully traversed [S04 "Response shapes"].
- **C2.7 Bulk or incremental export: partial.**
  - Listings and properties can be pulled in full.
  - There is no export endpoint, no updated-since parameter, and lead lists stop at 100 [S04; A8].
  - CSV export exists only in the app [S18; S11 "Your data"].
- **C2.8 Webhook security and delivery: yes** [Documented S09]:
  - HMAC-SHA256 signatures over the timestamp and raw body, with a five-minute tolerance ("Check the signature")
  - a documented retry schedule of eight attempts over about two days ("Retries and failures")
  - at-least-once delivery, with `Nolan-Event-Id` stable across retries for skipping duplicates ("What Nolan sends")
- **C2.9 Concurrency and conflict control: partial.** No ETag, version field or conditional update exists [S04 "Not in the document"]. The only update path, `POST /leads` on an existing lead, fills only empty fields and never overwrites recorded values [Documented S04]. That protects one core resource but is not a general stale-write mechanism. (Resolved 2–1; see "Grading runs".)
- **C2.10 Versioning: partial.**
  - Present: version identifiers (`/api/v1`, `info.version` 2026-10-05, `api_version` on events) [S04; S09 "Versions"]; a written rule that removing or renaming a field gets a new version while added fields are non-breaking [S09 "Versions"]; and no "with or without notice" wording in the terms [S11].
  - Missing: a minimum deprecation notice period and a deprecation signal (headers or dated notices).
- **C2.11 Request traceability: partial.** Cloudflare's `cf-ray` was present on all 25 responses, but Nolan does not document it for support use, and there is no Nolan request-ID header [Live-tested §9.2; A7].
- **C2.12 Status transparency: no.**
  - No status page exists: `status.getnolan.ai` does not resolve and `/status` is 404 [§6.2].
  - No SLA or uptime figure is published, and the terms disclaim availability [S11 "Availability"; A4].
- Evidence parity: C2.3 earns yes from live observation. C2.5 and C2.11 have no qualifying observed or documented signal. C2.6 is limited by the documented missing cursors.
- Checks earned: 6.5 of 12 applicable; verification coverage = 100%

What this means for you: the API is clean, predictable and returns clear error messages, and its webhooks are well secured and retried. But it gives no rate-limit warnings and has no status page. You can't page past 100 leads or conversations, so a full lead sync through the API isn't possible. And a retried message to a renter could go out twice.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: yes.** "A key can read and write, or only read"; a read-only key answers `403 read_only_key` to anything but GET [Documented S09 "REST API"; S04 `Me.key.access` enum `full`/`read`].
- **C3.2 Scoped credentials: partial.** Only two access levels (full or read), each limited to one organization. No per-resource or per-action scopes are documented [S09; S04; A6].
- **C3.3 Multiple keys: yes** [Documented S04; S09; S14; S15; T01]:
  - Keys are named, prefixed objects (`Me.key.name`, `key.prefix`).
  - Keys are created under an "API keys" area.
  - Zapier, Make and your own scripts are each told to create a key, each shown once.

  The key-management page itself (S24) is login-gated.
- **C3.4 Rotation and revocation: unverified (could not access).** Revoked keys exist as a state: a 401 says "This API key is not valid or was revoked" [S04; Live-tested T18]. How a key is revoked or rotated, and whether it is self-serve, would be shown on the login-gated `/account/integrations/` page (S24). A screenshot of that page should be supplied before a rerun.
- **C3.5 Test environment: no.** No sandbox, test mode or test account is documented on the accessible developer, pricing, terms or trust pages [S03; S09; S10; S12; A6]. "Send test event" only pings a webhook endpoint.
- **C3.6 Delegated access: no.** No OAuth or other delegated sign-in flow is documented, and there is no MCP server. Zapier and Make connect with a pasted key [S14; S15; A6].
- Checks earned: 2.5 of 5 scored (6 applicable, 1 unverified); verification coverage = 83.3%

What this means for you: you can give an AI tool or dashboard a read-only key. You can't limit a key to particular records or actions, there's no test environment, and apps connect by pasting a key rather than signing in. Whether you can revoke a key yourself sits behind the login and couldn't be checked.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial.**
  - What works: the public OpenAPI file covers all 14 operations with parameters, schemas, authentication and error codes [Documented S04], and the developer page covers keys, errors and webhooks [S09].
  - Limitation: worked request examples exist only for `POST /leads` (curl) and a webhook event payload [S09]. The other core endpoints lack worked request and response examples.
- **C4.2 Machine-consumable path: yes.** A published OpenAPI 3.1 document, discoverable from `/.well-known/api-catalog`, the API root's `Link` header and `llms.txt` [Documented S04; S05; S06; S02].
- **C4.3 AI-readable documentation: partial.**
  - What exists: `agents.md` / `developers/llms.txt` and the Markdown developer page cover authentication, the endpoint list, the error format and webhooks [Documented S07; S08; S09 .md; S02].
  - Limitation: per-endpoint parameters and schemas are only in the OpenAPI file, which is credited under C4.2. `llms.txt` and `llms-full.txt` are mostly a product index. (Resolved 2–1; see "Grading runs".)
- **C4.4 Kept current: partial.**
  - What exists: a dated spec version (2026-10-05) and a policy that breaking changes are "announced on this page first" [Documented S04; S09 "Versions"].
  - Missing: a changelog, release notes or deprecation history; every changelog path is 404 [§6.2; A5].
- AI agent path: none found (no official MCP server), plus a published OpenAPI 3.1 specification; no official SDKs. MCP standard version checked: N-A [§6.1; §6.2].
- Checks earned: 2.5 of 4 applicable; verification coverage = 100%

What this means for you: an AI coding tool can build against this API straight from its OpenAPI file and agent-friendly Markdown pages. The docs are short on examples, and there is no changelog to warn you when something changes.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** The account owner creates keys self-serve under Integrations → API keys [Documented S07; S09 "REST API"; S14].
- **C5.2 Not commercially gated: yes.**
  - The plan table marks "REST API, webhooks and developer docs" as Included on both plans [Documented S10 "What's in each plan"].
  - Connecting Zapier or Make costs nothing extra [S14; S15].
  - No API fee, API tier or rate-limit tier is mentioned [S10].
- Gate 1 allows: **A** (both yes); verification coverage = 100%

What this means for you: any paying Nolan customer can create an API key today at no extra cost, with no sales call or upgrade.

## Grade
- Gate 1, open access: allows A (C5.1 yes, C5.2 yes)
- Gate 2, documented capability: allows C (capability coverage 46.15%; critical items #12 and #13 score 0)
- Letter from the gates: C; binding gate: gate 2
- Placement share: 11.5 of 21 Category 2–4 checks = 54.76%
  - Category 2: 6.5/12
  - Category 3: 2.5/5
  - Category 4: 2.5/4
- Score math: 70 + round(9 × 0.547619) = 70 + round(4.93) = 75 (C)
- Official MCP server (one-step bump): no (no MCP server found in the Registry, standard locations or searches, packet §6); not applied
- Published numeric score: **75 / 100**
- Letter grade: **C**
- Evidence tier: baseline verified
- Overall verification coverage: 96.4% (27 of 28). No group is Unable to verify (lowest is Category 3 at 83.3%), unverified checklist weight is 0%, and overall coverage is at least 80%.
- Partial-result flag: yes, minor. C3.4 is unverified because the key-management page is behind a login. A screenshot of `/account/integrations/` attached to the next launch prompt would resolve it. Even at its best (yes) or worst (no) value it would not move the score off 75.
- Unresolved evaluator disagreements: none that affect the result. Four marks differed across runs (items 5 and 8, C2.9 and C4.3) and were resolved 2–1 against the evidence. Every alternative combination still gives 75, C (see "Grading runs").

## Good for / Not built for
- Good for:
  - syncing Nolan's leads, renter conversations, listings, buildings and upcoming showings into your PMS, CRM or dashboards
  - adding leads from other sources
  - replying to renters
  - triggering automations from signed lead and showing webhooks, directly or through Zapier and Make
- Not built for: the published documentation shows no way to do any of these through the API:
  - creating or editing listings
  - booking, cancelling or confirming showings
  - moving leads through pipeline stages
  - managing users or syndication
  - pulling reports
  - fully exporting large lead lists

## Bottom line for a property manager
Nolan is a property-management-focused AI leasing agent with a small, clean API that's free on every plan and easy to set up yourself. Today you can read your leasing data, add leads, reply to renters, and get secure real-time alerts when leads and showings change, and an AI coding tool can build on it straight from the published OpenAPI file. The biggest limit is that most leasing actions are read-only: the published documentation shows no way to create or edit listings, book or cancel showings, or change a lead's stage through the API. That's why the grade is a C even though access is wide open. Builders also get no test environment, no rate-limit guidance, no status page and no changelog. Nolan is not a bank and handles no money. It works beside your property management software, which still holds applications, leases, rent and accounting.
