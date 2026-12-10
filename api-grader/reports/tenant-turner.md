# API Report Card: Tenant Turner Tenant Turner API (v1)

**Published score: 84 / 100. Letter grade: B.** Gate 2 (documented capability) sets the letter. No official MCP server was found, so the one-step MCP bump does not apply.

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`), high effort. All three grading runs used this model and setting.
- Date run: 2026-12-09
- Provisional evidence-packet version or ID: TT-EP-2026-12-09-P1
- Final evidence-packet version or ID: TT-EP-2026-12-09-F1 (frozen 2026-12-09, about 19:45 UTC)
- Evidence-discovery mode: supplied final packet. The grading runs did no discovery, made no API calls and added no sources.
- Evidence tier: baseline verified
- Credential: one customer account API key (`tt_live_` prefix). The documentation says it has full read and write access. The tester used it for read calls (GET) only, and its value does not appear in the packet or this report. A second webhooks key was supplied to the tester and was not used.
- Minimum live-test battery: complete.
  - Step 1, authenticate: L01, L02
  - Step 2, read and page: L03–L20
  - Step 3, incremental filter: L21, L22
  - Step 4, deliberate errors: L02, L23–L31
  - Step 5, rate-limit and trace signals: header tabulation over all responses
- Live tests performed:
  - authentication (L01) and a wrong-key 401 (L02)
  - full reads of the properties, property sync and multi-family lists (L03–L05)
  - cursor traversal of all 75 showings (L06–L10) and all 194 applications (L11–L14)
  - single-record reads: property, availability, prequalification questions, showing, application, multi-family property (L15–L20)
  - `SinceDateUpdated` filter on showings and applications (L21, L22)
  - deliberate 404, 422 and 400 errors (L23–L31)
  - rate-limit and traceability header tabulation
- Evidence-session disclosures (from the packet; no effect on any mark):
  - L32 (GET `/v1/leases`, a path not in the documentation) was sent by mistake. The packet discloses it, and no run used it as evidence.
  - The live battery ran before the controlled verification pass, not after it. The battery's scope was fixed and did not change.
  - The run prompt said "[PLATFORM]". The tester identified the vendor as Tenant Turner from the `tt_live_` key prefix (which S03 documents) and the run folder name.
- Documentation-graded checks: C1.2, C1.3, C2.4, C2.8, C2.9 (write paths), plus the webhook side of C1.4, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1 and C5.2
- Checks applicable: 28 of 28 (none N-A, none unverified)

## Final evidence packet manifest
- S01 https://api.tenantturner.com/ (API home page) [Documented]
- S02 https://api.tenantturner.com/docs (Redoc reference; renders publicly without sign-in, A6) [Documented]
- S03 https://api.tenantturner.com/openapi/tenantturner_v1.json (OpenAPI 3.1.1; 20 operations, 47 schemas, 21 webhook events; SHA-256 `084b736b…9342`) [Documented]
- S04 https://tenantturner.com/release-notes/ [Documented]
- S05 https://tenantturner.com/integrations/ [Documented]
- S06 https://tenantturner.com/plans-pricing/ [Documented]
- S07 https://tenantturner.com/terms/ [Documented]
- S08 https://status.tenantturner.com/ (+ `/history`, `/uptime`, `/history.atom`, `/api/v2/summary.json`) [Documented]
- S09–S12 tenantturner.com blog posts (2025-05-30, 2025-07-08, 2025-12-11, 2026-08-13) [Documented]
- S13 Vendor press release, 2026-07-06, hosted on financialcontent.com (a third-party newswire host) [Documented, vendor-issued]. All three runs used it only to back up S09 and S12.
- S14 https://help.tenantturner.com/ [Documented]
- S15a–d docs.showmojo.com (sister brand ShowMojo: docs home, API category, versioning policy, changelog) [Documented, ShowMojo material]. None of them mention Tenant Turner or its `/v1` endpoints, so nothing in them is credited to Tenant Turner.
- S16 https://tenantturner.com/ navigation; S17 product pages [Documented]
- L01–L31 live read-only GETs, 2026-12-09 19:29–19:30 UTC [Live-tested]. L32 is excluded.
- Standard locations checked (packet §5, 2026-12-09):
  - `/llms.txt` and `/llms-full.txt`: 404 on both tenantturner.com and api.tenantturner.com
  - `/openapi.json`, `/openapi.yaml`, `/swagger.json`: 404 on both. The spec is at `/openapi/tenantturner_v1.json` (200), linked from `/docs`.
  - `/sitemap.xml`: 200 on the root (sitemap index), 404 on api.
  - `/changelog`: 404 on both. `/release-notes`: 200 on the root (S04), 404 on api.
  - `/.well-known/api-catalog`: 404 on both
  - Status page `status.tenantturner.com`: 200 (S08)
  - MCP server page: none on either domain, the help center, GitHub, npm or the MCP Registry. MCP standard version: N-A.
- Documentation-home sequence (packet §4, 2026-12-09):
  - Vendor pointers: no API, Developers or Docs link in the site header, footer or help center. The integrations page's "Learn More" button goes to ShowMojo's docs.
  - Common hosts: `api.tenantturner.com` is the documentation home (S01 → S02 → S03, all public). `docs.`, `developer.`, `developers.`, `api-docs.` and `dev.` have no DNS record.
  - Search, GitHub, npm, PyPI and the MCP Registry (R1–R6): no first-party API docs result, SDK or MCP server.

## Evidence-amendment log
Carried from the frozen packet (§6). The grading runs added nothing.
- A1 (C3.6, C1.4/C2.8, C2.11, O8, C3.1–C3.4, MCP): first-party domain searches. No new source.
- A2 (C3.5, C2.10, C4.4, C5.2): site-restricted search. No first-party page on a sandbox, API versioning or API deprecation.
- A3 (C5.2): a help article behind sign-in could not be read. Not counted.
- A4 (C2.10): `/customer-terms` redirects to S07. No new content.
- A5 (C3.6, C2.10, C4.4, eligibility): S15b–d added. They show the OAuth2 claim, versioning policy and changelog belong to ShowMojo.
- A6 (C4.1, C4.3): Chrome render of `/docs` confirmed the reference is public and matches S03.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-12-09
- Runs 1–3 (PLM; this prompt and the frozen packet only; no vendor-specific guidance): 2026-12-09. The three runs ran at the same time as separate agents. Each received only the methodology file and the frozen packet, was told which run it was, and graded once.
- Results before reconciliation: run 1 84 (B), run 2 84 (B), run 3 84 (B)
- Check-level agreement: **26 of 28 checks unanimous.** The two differences are C1.1 (a percentage that follows from checklist rows O5 and O6) and C2.12.
- Checklist-row agreement: 16 of 18 rows unanimous. O5 and O6 differed.
- Other checks:
  - C1.2 (100%), C1.3 (62.5%) and C1.4 (partial) were identical in all runs.
  - Every Category 2–5 mark apart from C2.12 matched.
  - The runs' push-coverage figures for C1.4 differed (72.2%, 65–72%, 76.4%), but all three fall in the 0.50–0.84 band, so the mark is partial in every run.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| O5 Showing availability or schedules (row) | 1.0 | 1.0 | 0.5 | **0.5** | The only operation is a read of computed slots (GET `/v1/properties/{id}/availability`). The showing settings returned on a property (`EnableShowings`, `ShowingInstructions`, `EnableSelfAccessViewings`, `SelfAccessViewingType`, `EnableWaitlist`) are not in `PropertyPostPutRequest`, and no operation sets showing hours or rules [S03]. S17 documents showing rules (types, hours, buffers, blackout dates) as something the operator configures, so writes are operationally expected. The rule gives 0.5 for "materially read-only where writes are operationally expected." Run 2 noted the same gap but scored 1.0. |
| O6 Prospect activity (row) | 1.0 | 0.5 | 0.5 | **0.5** | Prescreening answers can be read and written, and showing feedback can be read [S03]. But messages, the first example the row names, have no resource at all. That is a missing non-critical part of the row, so the score is 0.5. |
| C1.1 Object coverage | 84.1% | 79.5% | 75.0% | **75.0%** | Follows from the O5 and O6 resolutions (16.5 / 22). |
| C2.12 Status transparency | yes | partial | yes | **yes** | The public status page has incident history (`/history` and an Atom feed of 21 incidents through 2026-04-16) [S08]. A 99.9% monthly availability commitment with service credits is in the publicly readable customer terms [S07]. That satisfies "uptime or SLA information." The partial clause "SLA exists only inside a contract" is read as an SLA a builder cannot see. These terms are public. Limitation: the status page shows an uptime percentage only for CodeBox, not for the Tenant Turner component. |

- Unresolved disagreements: none affect the result.
  - O5 and O6: under the alternate scores (both 1.0, as in run 1), capability coverage would be 83.3%. That is still below the 85% needed for an A, so gate 2 still allows a B.
  - C2.12: as partial (run 2), the placement share would be 9.5/22 = 43.2%, and the score 80 + round(3.886) = 84.
  - Every combination of the runs' marks gives **84 (B)**.

## API eligibility
- Qualifying API: yes
- Interface label: none
- API operator: Tenant Turner [S01 footer "© 2026 Tenant Turner"; S03 `servers` `https://api.tenantturner.com`] [Documented]
- Access or credential issuer: Tenant Turner. Account administrators get or refresh the customer key in the product at Settings → API (`app.tenantturner.com/api/key`). Partner integrations receive separately issued, scope-limited keys. [S03 `info.description`] [Documented]
- Eligibility basis:
  - There is a public REST/JSON API at `api.tenantturner.com/v1`, described by a public OpenAPI 3.1.1 document. It exposes Tenant Turner's own properties, multi-family properties, showings, applications and webhooks [S01, S03].
  - A customer key authenticated and returned the account's data live [L01–L22].
  - The integrations page's OAuth2 and bulk-import claims link to ShowMojo's documentation [S05 → S15]. They belong to the sister brand and are not credited to Tenant Turner.

## Context
- Product type: Listings and showings
- What the API is for and its core objects and workflows: the API lets a property manager create and update rental listings (single properties and multi-family buildings) and turn them on and off. It also reads showing availability, books showings, creates leads (called "applications") and submits their prescreening answers. Signed webhooks push lead, rental and viewing events. The core objects are listings, showings and prospects. The core workflows are listing upkeep, showing scheduling and lead intake.

## Provider and property-management fit
- What this product is: a leasing automation platform for residential property managers. It covers lead qualification, self-scheduling, self-showings with smart locks and lockboxes, follow-up and reporting. [S06 FAQ "What is Tenant Turner?"] [Documented]
- Bank status, when relevant: N-A. No funds-holding or banking product is evidenced. [packet §1]
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: SaaS leasing software with listing syndication to 20+ sites, showing scheduling, prescreening and self-access control, priced per unit or per listing. Access devices are sold separately. [S06] [Documented]
- Property-management fit: PM-specialized [S06 FAQ "Who is it for?": residential property managers, especially single-family and mixed portfolios; S17] [Documented]
- Documented PM-specific workflows [S06, S17, S04 May 2026] [Documented]:
  - listing sync from a PMS and syndication to 20+ sites
  - customizable prequalification
  - 24/7 self-scheduling of in-person or self-access showings
  - auto-cancel of unconfirmed showings
  - waitlists
  - lead, source, call, days-on-market and owner reports
  - PMS integrations (AppFolio, Buildium, Rent Manager, Rentvine and others)
- Trust or fiduciary workflow support, when relevant: N-A (the product does not hold or move funds)
- Operational role and dependencies: Tenant Turner is the leasing front end (listings, leads, showings). The operator still needs a PMS for leases, ledgers and the system of record, and lockbox or smart-lock hardware for self-showings.

## Coverage classification (fixed before inspection)
- Checklist: the published Listings and showings list, used unchanged. No deviation. Frozen 2026-12-09 19:26:20 UTC, before any schema was read or API call made (packet §2).
- Size, re-added from the rows by code: **18 items, total weight 39.** Objects: 11 items, weight 22. Workflows: 3 items, weight 9. Lifecycle actions: 4 items, weight 8. This matches the packet's stated totals.
- One missing critical item = 3/39 = **7.69%** of capability coverage

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| O1 Listings | object | critical | 3 | present: POST, PUT, GET and list `/v1/properties`; activate and deactivate | 1.0 |
| O2 Showings or tours | object | critical | 3 | present: GET list (cursor), GET by id, POST create | 1.0 |
| O3 Prospects or leads | object | critical | 3 | present: POST create, GET list (cursor) and by id, POST prequalify. No update operation. | 1.0 |
| O4 Units/properties | object | important | 2 | present: properties plus multi-family create, read and update; property sync | 1.0 |
| O5 Showing availability or schedules | object | important | 2 | partial: computed slots readable; showing hours and rules can't be set | 0.5 |
| O6 Prospect activity | object | important | 2 | partial: prescreening answers read and write, feedback read; no messages | 0.5 |
| O7 Agents or users | object | important | 2 | partial: user embedded on showings; `AssignedUserEmail` on property writes; no users endpoint | 0.5 |
| O8 Syndication to rental sites | object | important | 2 | partial: one writable flag (`UsesTenantCloudFreeSyndication`); no syndication status or per-site publish | 0.5 |
| O9 Access devices | object | optional | 1 | partial: access type, codes and the Lockbox Code Sent event readable; no device resource | 0.5 |
| O10 Reporting | object | optional | 1 | absent | 0.0 |
| O11 Application hand-off links | object | optional | 1 | present: `ApplicationUrl` read and write; application `Url` and `Key` | 1.0 |
| W1 Create or update a listing | workflow | critical | 3 | present | 1.0 |
| W2 Schedule a showing | workflow | critical | 3 | present | 1.0 |
| W3 Create or update a prospect | workflow | critical | 3 | present (create, plus prequalify answers) | 1.0 |
| L1 Cancel or reschedule a showing | lifecycle | important | 2 | partial: reschedule only, by creating a replacement; no cancel | 0.5 |
| L2 Activate or deactivate a listing | lifecycle | important | 2 | present | 1.0 |
| L3 Update a prospect's status | lifecycle | important | 2 | partial: only qualification can be set (prequalify); archive, decline and select arrive only as webhooks | 0.5 |
| L4 Confirm or complete a showing | lifecycle | important | 2 | partial: `Status` readable and confirm/no-show events pushed; no action endpoint | 0.5 |

## Functional coverage map
- **Core objects** [Documented S03 paths and schemas; Live-tested L01–L20]
  - Listings (critical, 3): present. `GET/POST /v1/properties`; `GET/PUT /v1/properties/{propertyId}`; `PUT …/activate` and `…/deactivate`.
  - Showings (critical, 3): present. `GET /v1/showings` (cursor), `GET /v1/showings/{showingId}`, `POST /v1/showings`.
  - Prospects or leads (critical, 3): present. `GET/POST /v1/applications`, `GET /v1/applications/{applicationId}`, `POST …/prequalify`. No documented way to update a lead's details.
  - Units/properties (important, 2): present. Properties, plus `GET/POST /v1/multifamilyproperties` and `GET/PUT /v1/multifamilyproperties/{id}`.
  - Showing availability (important, 2): read-only. `GET /v1/properties/{propertyId}/availability` (L16).
  - Prospect activity (important, 2): partial.
    - Prescreening: `GET …/prequalification`, plus answers written by `POST …/prequalify`.
    - Feedback: `ShowingFeedback` on showings and the Viewing Feedback event.
    - No message or conversation history.
  - Agents or users (important, 2): partial, embedded only.
  - Syndication (important, 2): partial, one write flag only.
  - Access devices (optional, 1): partial. Read-only fields and one event.
  - Reporting (optional, 1): absent.
  - Application hand-off links (optional, 1): present.
- **Primary operational workflows:**
  - create or update a listing: POST and PUT `/v1/properties`
  - schedule a showing: POST `/v1/showings` with `Times`, `Type`, `ApprovalType`, `ApplicationId`
  - create a prospect: POST `/v1/applications`, plus prequalify
- **Lifecycle actions:**
  - Activate or deactivate a listing (important, 2): present.
  - Cancel or reschedule a showing (important, 2): partial. A new POST for the same application replaces the active showing and sets the old one `IsActive=false`. There is no cancel operation.
  - Update a prospect's status (important, 2): partial.
  - Confirm or complete a showing (important, 2): partial.

## Category 1: Functional Coverage and Usefulness (gate 2)
- **C1.1 Object coverage: 75.0%** (16.5 / 22) [Documented: S03 operations and schemas listed in the coverage map] [Live-tested: L01–L20]
- **C1.2 Write coverage: 100%** (9 / 9) [Documented: S03 POST/PUT `/v1/properties` (W1); POST `/v1/showings`, `ShowingCreateRequest` (W2); POST `/v1/applications`, `ApplicationPostRequest`, and POST `…/prequalify` (W3)]
- **C1.3 Lifecycle coverage: 62.5%** (5 / 8) [Documented: S03 PUT `…/activate` and `…/deactivate` (L2); the POST `/v1/showings` replacement description (L1); prequalify (L3); the webhooks Viewing Confirmed, Viewing No Show, Lead Archived, Lead Declined and Tenant Selected (L3, L4 alert-only parts)]
- **C1.4 Change notification: partial** [Documented: S03 `webhooks`, 21 events] [Live-tested: `SinceDateUpdated` honored on showings and applications, L21 and L22]
  - Push covers leads (Created, Contact Info Updated, Qualified, Disqualified, Declined, Archived, Unarchived, Tenant Selected), showings (Requested, Scheduled, Confirmed, Cancelled, No Show, Feedback), listing activation and waitlist events, and Lockbox Code Sent.
  - No events exist for listing content changes, availability, users or syndication.
  - Weighted push coverage of critical-plus-important state changes is in the 0.50–0.84 band (each run's figure was between 65% and 76%).
  - Properties and multi-family lists have no updated-since filter, so polling cannot fill those gaps.

**Gate 2 math** (computed by code):
- Capability coverage = 30.5 / 39 = **78.2%** over 39 weight
- Write coverage = 100%; C1.4 = partial
- Critical item scored 0: none. Unverified weight: 0%.
- **Gate 2 allows: B** (at least 60% but below 85%)
- Verification coverage = 4/4 = 100%

**What this means for you:** through the API you can push listings, turn them on and off, book showings and create leads with their prescreening answers. You also get pushed alerts for most lead and showing events. The published documentation shows no way to:
- cancel or confirm a showing
- archive, decline or select a lead, or edit one
- change showing hours
- manage users, lockboxes or syndication
- read message history or reports.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes.** Resource-oriented REST/JSON with GET, POST and PUT on `/v1/properties`, `/v1/showings`, `/v1/applications` and `/v1/multifamilyproperties` [Documented: S03 paths]. JSON responses with correct status codes [Live-tested: L01–L31].
- **C2.2 Consistent typing: no.** Core listing fields are stringly typed and change type between read and write. [Documented: S03 ApiProperty, PropertyPostPutRequest, ApiFee] [Live-tested: "Observed JSON types" and "Observed value formats"; L01, L15]
  - Read: `RentAmount`, `DepositAmount`, `Bedrooms`, `Bathrooms` and `SquareFootage` are declared `null|string` in ApiProperty and returned as strings (`"RentAmount": "1175"`, `"Bedrooms": "3"`).
  - Write: the same fields are `number|string (double)` or `integer|string` in PropertyPostPutRequest.
  - `Bathrooms` mixes `"2"` and `"2.0"`.
  - Money has no single representation. Rent is a string with no documented scale, while `PropertyFees[].Amount` is a binary double returned as `35.0`. Binary floating-point money alone would cap this check at partial.
  - Every ID is declared `integer|string`.
  - `RequestedTime1/2/3` return the sentinel `0001-01-01T00:00:00` with no UTC marker.
- **C2.3 Structured errors: partial.** [Documented: S03 `ApiErrorResponse {StatusCode, ErrorMessages}`] [Live-tested: L02, L23–L31]
  - HTTP statuses are correct (401, 404, 422, 400), and the JSON bodies carry readable messages, for example `{"StatusCode":422,"ErrorMessages":["Limit must be between 1 and 100."]}` (L26).
  - There is no stable machine-readable error code: `StatusCode` only repeats the HTTP status.
  - Both 400s returned only "General error." (L27, L31).
- **C2.4 Duplicate prevention: partial.** [Documented: S03 POST operation descriptions]
  - Protected: POST `/v1/properties` and `/v1/multifamilyproperties` return the existing id (201) for a matching address. POST `/v1/applications` returns 422 with the existing `ApplicationId` for a matching email or phone.
  - Not protected: a retried POST `/v1/showings` replaces the showing just created with a new `ShowingId`. For a future showing, this can trigger cancellation processing, including a cancellation SMS to the applicant.
  - No idempotency-key header is documented.
- **C2.5 Graceful handling under load: partial** (evidence parity applied).
  - Documented: 300 requests per 5 minutes per key, a 429 with `Retry-After` and `RateLimit-Limit/Remaining/Reset`, and backoff guidance [Documented: S03 `info.description`; every operation's 429 response].
  - Not observed: none of the 32 live responses carried a rate-limit header, and no 429 was met. None was provoked. [Live-tested: Step 5]
- **C2.6 Pagination for large collections: partial.** [Documented: S03 `Limit`, `SinceDateUpdated`, `NextPage`, `TotalCount`] [Live-tested: L06–L14]
  - The cursor works on showings and applications: full traversals returned 75 of 75 and 194 of 194 records with no duplicates, in ascending (DateUpdated, Id) order.
  - No stable-ordering guarantee is documented.
  - `/v1/properties`, `/v1/properties/sync` and `/v1/multifamilyproperties` have no pagination and return whole lists (L03–L05).
- **C2.7 Bulk or incremental export: partial.** [Documented: S03] [Live-tested: L03, L15, L21, L22, L28]
  - Incremental sync (`SinceDateUpdated` plus cursor) works on showings and applications, but only back 2 years (L28 returned 422).
  - There is no dedicated bulk or export endpoint.
  - Properties have no updated-since filter, and list items return nested collections (photos, fees) as null, so full listing detail needs one call per record.
- **C2.8 Webhook security and delivery reliability: yes.** [Documented: S03 Webhooks tag]
  - Signatures: Standard Webhooks v1, HMAC-SHA256.
  - Retries: 5 attempts over about 36 minutes, plus manual retry.
  - Replay protection: a 5-minute timestamp window.
  - Consumer guidance: delivery is at least once; dedupe on `webhook-id`; order by `EventDate`.
- **C2.9 Concurrency and conflict control: no.** No ETag, If-Match, version field, 409 or 412 on any operation. PUT is a full replace (omitting `SquareFootage` clears it), so the last write wins. [Documented: S03 operations note and PropertyPostPutRequest]
- **C2.10 Versioning and backward compatibility: partial.** [Documented]
  - Present: a version identifier (the `/v1` path; `info.version` "v1") [S03].
  - Missing: a definition of breaking changes, a deprecation notice period, and deprecation signals beyond one `deprecated: true` header flag [S03; A2].
  - The customer terms allow changes "at any time and without notice" [S07].
  - ShowMojo's policy [S15c] covers only ShowMojo's APIs and is not credited.
- **C2.11 Request traceability: partial** (evidence parity applied). `x-azure-ref` was unique on 32 of 32 responses, but it is undocumented and not described as usable with support. `Request-Context` is the same on every response. [Live-tested: Step 5] [Documented: S03 names no request ID]
- **C2.12 Service availability and status transparency: yes** (resolved; see "Grading runs"). [Documented]
  - Public Statuspage with incident history: `/history`, and an Atom feed of 21 incidents through 2026-04-16 [S08].
  - A 99.9% monthly availability commitment with service credits in the publicly readable customer terms [S07].
  - Limitation: uptime percentages are shown only for CodeBox, not for the Tenant Turner component.

Checks earned: 6.5 of 12 applicable; verification coverage = 100%

**What this means for you:** the API is a familiar REST design, and its webhooks are well secured and retried. Expect some friction:
- rent, bedrooms and similar fields come back as text, so your automation has to convert them
- errors carry only messages, not codes your automation can branch on
- the rate-limit headers the documentation describes did not appear on live responses
- retrying a showing booking can text the prospect a cancellation
- nothing stops two tools from overwriting each other's listing edits
- the published documentation gives no deprecation notice promise.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: no.** "Read-only or scoped customer keys are not available." [Documented: S03 `info.description`]
- **C3.2 Scoped credentials: no.** Each customer account has one key with full access. Scope-limited keys are issued only to partner integrations. [Documented: S03 `info.description`]
- **C3.3 Multiple keys: no.** One active API key per customer account. [Documented: S03 `info.description`]
- **C3.4 Rotation and revocation: yes.** Administrators refresh the key self-serve at Settings → API, and refreshing immediately invalidates the old key. The webhook signing key also refreshes self-serve. [Documented: S03 `info.description`; Webhooks tag "Key rotation"]
- **C3.5 Test environment and isolation: no.** No sandbox, test mode or test account is documented, and S03 lists only the production server. The A1 and A2 searches found no first-party test-environment page. S15b's sandbox note concerns ShowMojo. [Documented: S03 `servers`; packet §6]
- **C3.6 Delegated access: partial.** [Documented: S01 "API Partners" card; S03 `info.description`, `securitySchemes`, `CustomerId` parameters]
  - Partner-only: partner integrations get separately issued, scope-limited keys and use `CustomerId` to reach a customer's data without that customer's master key.
  - No operator-usable OAuth or grant flow: the only security scheme is `ApiKey`.
  - The OAuth2 claim on S05 refers to ShowMojo [S15].
  - No MCP server [R2, R6].

Checks earned: 1.5 of 6 applicable; verification coverage = 100%

**What this means for you:** each account gets one all-powerful key. Any app or AI agent you connect gets full read and write control of the account. You can't issue a read-only, limited or second key, and the published documentation shows no test environment, so you build against live data. You can revoke and reissue the key yourself at any time, but every connected tool then needs the new key.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial.** [Documented: S01, S02, S03 "Schema examples"]
  - A public Redoc reference and OpenAPI document cover authentication, rate limits, all 20 operations, their parameters and the 21 webhooks.
  - All 44 examples are generator placeholders (`"string"`, `0`, `StatusCode: 100`). There are no worked request or response examples and no code samples.
- **C4.2 Reliable machine-consumable integration path: yes.** A public OpenAPI 3.1.1 document at `/openapi/tenantturner_v1.json`, linked from `/docs`, covers every operation and webhook. Live response shapes matched it. [Documented: S02, S03] There are no SDKs [R3–R5] and no MCP server [R2, R6].
- **C4.3 AI-readable documentation: no.** [Documented: packet §5; S13]
  - `/llms.txt` and `/llms-full.txt` return 404 on both domains, and there is no Markdown corpus or docs-search MCP server.
  - S13 says the in-portal documentation is formatted for AI agents but names no public resource.
  - The OpenAPI document is credited under C4.2 only.
- **C4.4 Kept current: partial.** [Documented: S04, S12]
  - Release notes carry dated, API-relevant entries for Q1, April, June and July 2026, and S12 announces a documentation upgrade (2026-08-13).
  - There is no API changelog (`/changelog` is 404) and no section after September 2026.
  - One entry names a field `DateLastUpdated` that the spec and live responses call `DateUpdated`. Another announces a "Knowledge API" that is not in S03.
- AI agent path: none found (no official MCP server). Public OpenAPI 3.1.1 specification; no SDKs. MCP standard version checked: N-A. [R2, R3, R6; packet §5]

Checks earned: 2 of 4 applicable; verification coverage = 100%

**What this means for you:** a developer or AI coding tool can load the public OpenAPI file and generate a working client. The docs have no realistic examples and no AI-oriented text version. Change notes come only through general product release notes, which have not had an API entry since July.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** Account administrators get or refresh the key in the product at Settings → API [Documented: S03 `info.description`]. S12 says there is "no formal process and no waiting on us" [Documented].
- **C5.2 Not commercially gated: yes.** [Documented]
  - S09: "Free API Now Available For Customers."
  - S13: "available to all customers at no cost" (corroboration only).
  - The pricing page puts the API in no plan or add-on [S06], and the rate limit is stated with no plan tiers [S03].
  - The sign-in-gated help article (A3) was not counted.

Gate 1 allows: **A** (both yes); verification coverage = 100%

**What this means for you:** any Tenant Turner customer can get a key from the settings page today, free, without a sales call.

## Grade
- Gate 1, open access: allows **A** (C5.1 yes, C5.2 yes)
- Gate 2, documented capability: allows **B** (capability coverage 78.2%; write coverage 100%; C1.4 partial; no critical item at 0)
- Letter from the gates: **B**; binding gate: **gate 2**
- Placement share: 10.0 of 22 Category 2–4 checks = **45.45%** (Category 2: 6.5/12; Category 3: 1.5/6; Category 4: 2/4)
- Score math (computed by code): 80 + round(9 × 0.454545) = 80 + round(4.0909) = **84 (B)**
- Official MCP server (one-step bump): no [R2, R3, R6; packet §5]; not applied
- **Published numeric score: 84 / 100**
- **Letter grade: B**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28/28). No group is Unable to verify, unverified checklist weight is 0% (limit 30%), gate 1 is verified, and overall coverage is above the 80% minimum.
- Partial-result flag: no
- Unresolved evaluator disagreements: none affect the result (see "Grading runs"). Every combination of the three runs' marks gives 84 (B).

## Good for / Not built for
- **Good for:** syncing listings from your own system and turning them on and off, booking showings into open slots, creating leads and submitting prescreening answers, incrementally syncing every showing and lead, and triggering automations from signed, retried lead, rental and viewing webhooks.
- **Not built for:** cancelling, confirming or completing showings; changing a lead's status or editing a lead; managing showing hours, team users, lockboxes or syndication status; reading message history or reports; and giving a tool or AI agent a read-only, limited or test-only key.

## Bottom line for a property manager
Tenant Turner gives every customer a free, self-serve REST API with a public OpenAPI file. You can build a PMS-to-listing sync or a lead-to-showing automation on it today. Its biggest strength is coverage of the core leasing loop plus well-built webhooks: listings in, leads in, showings booked, signed events out.

Its biggest limitation is safety and control. Each account has one full-access key, with no read-only, scoped or test option, so anything you connect, including an AI agent, can change live data. The published documentation also shows no way to cancel or confirm a showing or to archive or decline a lead. Prices and room counts come back as text, and nothing protects against overwrites.

Tenant Turner is a PM-specialized leasing and showings tool. It is not a bank, and it is not a system of record for leases or money. You still need your PMS for leases, ledgers and accounting.
