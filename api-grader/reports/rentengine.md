# API Report Card: RentEngine Technologies Inc — RentEngine Public API and RentEngine MCP server

**Published score: 90 / 100 · Letter grade: A−** (B+ 87 from the gates, raised one step for the official MCP server)

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`), high effort, for all three grading runs
- Date run: 2026-11-30
- Provisional evidence-packet version or ID: RE-EP-2026-11-27-P1
- Final evidence-packet version or ID: RE-EP-2026-11-27-F1, frozen 2026-11-27 at about 17:15 UTC
- Evidence-discovery mode: supplied final packet. The tester session ran tool-enabled discovery. The grading runs did no discovery, opened no links and made no API or MCP calls.
- Evidence tier: baseline verified
- Credential: account API key, used for read calls only. Its observed behavior matches the documented Read-only level (packet §1; O-15).
- Minimum live-test battery: complete. Step 1 T1; step 2 T2a–T2d; step 3 T3a–T3d; step 4 T4a–T4d; step 5 headers on every response plus T5a–T5b. T4e was sent with no key against the rules (disclosure D-2) and was not relied on.
- Live tests performed:
  - Authentication: `GET /accounts`
  - Paging: units (Format A) pages 0–1 and tasks (Format B) pages 0–1
  - Filters: `updated_after` on units (past and future dates) and on prospects; `statuses=Available` on units
  - Four deliberate errors: invalid `limit` (400), unknown task (404), wrong key (401), missing required parameter (400)
  - Request IDs: `X-Request-Id` echoed and replaced
  - MCP: `initialize`, `notifications/initialized` and `tools/list`
- Documentation-graded checks:
  - Write-path checks: C1.2, C1.3, C2.4, C2.8, C2.9
  - Also graded from documentation: C1.4, C2.7, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1, C5.2
- Checks applicable: 28 of 28. None is N-A and none is unverified.

## Final evidence packet manifest
- S1 https://docs.rentengine.io/ (Redocly reference, including the docs mock-server entry) [Documented]
- S2 https://docs.rentengine.io/_bundle/openapi/openapi.json?download and `.yaml?download`, OpenAPI 3.1.0 v1.38.0, SHA-256 recorded [Documented]
- S3 https://app.rentengine.io/openApi/api/public/v1/openApiSpec.yaml (source of truth, CI-linted) [Documented]
- S4.1–S4.12 guide sections: Scope, Authorization, Token permissions, Invalidating tokens, Pagination, Rate limiting, Errors, Idempotency, Request tracing, Compatibility, Webhooks, Service status [Documented]
- S5 https://app.rentengine.io/llms.txt [Documented]
- S6 https://app.rentengine.io/llms-full.txt (S6.1–S6.15) [Documented]
- S7 https://app.rentengine.io/openApi/api/public/v1/CHANGELOG.md [Documented]
- S8 https://app.rentengine.io/openApi/api/public/v1/compatibility.md [Documented]
- S9 https://status.rentengine.io/ and `/history/1` [Documented]
- S10 `/.well-known/oauth-authorization-server` and `/.well-known/oauth-protected-resource` on app.rentengine.io [Documented]
- S11 https://app.rentengine.io/mcp HTTP check [Documented]
- S12 https://docs.rentengine.io/mcp, a documentation MCP endpoint [Documented]
- S13 Help article "Access the RentEngine MCP" [Documented]
- S14 Help article "How to get a RentEngine API key" [Documented]
- S15 Blog post "RentEngine MCP", 2026-08-26 [Documented]
- S16 Homepage [Documented]
- S17 Pricing page [Documented]
- S18 Terms of Use, last updated 2026-10-12 [Documented]
- S19 Help-center search result pages [Documented]
- T1–T5b and D1: REST tests; M1–M3: MCP tests [Live-tested]
- Standard locations checked (all on 2026-11-27; packet §5–6):
  - `app.rentengine.io`:
    - `/llms.txt` 200 and `/llms-full.txt` 200
    - `/openapi.json`, `/openapi.yaml` and `/swagger.json` 404
    - Spec at `/openApi/api/public/v1/openApiSpec.yaml` 200
    - CHANGELOG.md 200 (linked from the docs)
    - `/mcp` 405 on GET (`Allow: POST, OPTIONS`); live over POST with protocol `2025-06-18`
    - `/.well-known/api-catalog` 404
  - `docs.rentengine.io`:
    - Home 200 (Redocly), with the spec bundle downloads 200
    - `/llms*`, `/openapi.*`, `/swagger.json`, `/sitemap.xml`, `/changelog` and `/release-notes` all 404
    - `/mcp` 405: a documentation MCP server
  - `www.rentengine.io` (read in a browser because of a bot check):
    - `/sitemap.xml` present, with listing pages only and no API pages
    - Other standard locations not found
    - `/.well-known/api-catalog` returns "Invalid .well-known request"
  - Other hosts:
    - `status.rentengine.io` 200
    - The `developer.`, `developers.`, `api.`, `api-docs.`, `dev.`, `help.` and `support.` subdomains have expired TLS certificates and return 404
  - Registries: no MCP Registry listing, no official GitHub organization, and 0 npm packages.

## Evidence-amendment log
Recorded by the tester in packet §9 (one controlled verification pass, 2026-11-27, 16:55–17:05 UTC). The grading runs added nothing.
- V-1, C3.5: added the S1 mock-server entry and S19. There are 0 "sandbox" results, nothing about an API test account, and no staging server in the spec.
- V-2, C2.9: no ETag, If-Match or version mechanism found. No source added.
- V-3, C2.10: 30-day notice; no Deprecation or Sunset headers; S18 §18 says the Services may change "without notice". No source added.
- V-4, C2.12: added S9 `/history/1` (monthly uptime and notice history).
- V-5, C3.6: OAuth exists only for the MCP server, with identity scopes only. No source added.
- V-6, C2.7: added S19. There is no bulk or export endpoint.
- V-7 and V-8, checklist rows 2, 5, 14, 15, 17 and 18: re-read. No source added.
- V-9, C5.2, and V-10, C2.2: re-reads. No source added.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-27
- Runs 1–3 (PLM; this prompt and the frozen packet only; no vendor-specific guidance): all on 2026-11-30, run at the same time as three separate, independent subagents
- Final results by run:
  - Run 1: A− 90
  - Run 2: A− 90
  - Run 3: A+ 97
- Check-level agreement:
  - 25 of 28 checks were unanimous. Every Category 2, 3, 4 and 5 check matched, and so did C1.4.
  - C1.1, C1.2 and C1.3 differed only because the runs scored four checklist rows differently.
  - 14 of 18 checklist rows were unanimous.

| Check / row | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| Row 5: Showing availability or schedules (important, 2) | 0.5 | 1.0 | 1.0 | **1.0** | Availability is readable (`GET /showings/availability`, S6.6). The settings that shape a unit's schedule are writable through `POST /units`: `earliest_showing_date`, `showing_method`, and `structured_access_instructions` with assigned agents and notice rules (S6.3; packet §8.3 row 5). The object is therefore not "materially read-only". No score effect. |
| Row 14: Create or update a prospect (critical workflow, 3) | 0.5 | 0.5 | 1.0 | **0.5** | C1.2 counts a workflow as 1.0 only if it "can be performed as written". Create is complete (`POST /prospects`). Update is limited to profile attributes (`PATCH /prospects/{id}/profile`) and agent assignment (`Assign to User`). The packet records that "no documented operation updates a prospect's `name`, `email`, `phone` or `status` fields directly" (§8.3 row 14; S6.4, S6.5). So the workflow can be done only partly. Status is set aside, because row 17 scores it. **This is the only score-moving call** (see "Unresolved disagreements"). |
| Row 17: Update a prospect's status (important, 2) | 0.0 | 0.5 | 0.5 | **0.5** | First-party documentation conflicts. The Scope section says lease stages can be posted to `POST /leasing_events` (S4.1). That operation's own schema allows only `Assign to User` and `Application Received` (S6.5; O-1; V-7). Status is readable through `GET /prospects` and `GET /leasing_events` and is pushed by the Prospects and Leasing-events webhooks (S6.4, S6.15). Under the item rules, even an alert-only item scores 0.5. Status here is both pushed and readable, so 0.0 is not supported. No score effect. |
| Row 18: Confirm or complete a showing (important, 2) | 0.0 | 0.5 | 0.0 | **0.5** | No write operation exists. However, `Showing Confirmed` and `Showing Complete` can be read through `GET /leasing_events` and `/reporting/showings` and are pushed by the Leasing-events webhook (S6.5, S6.7, S6.15). The rubric gives alert-only items 0.5, and this item is pushed and readable, so it cannot score below 0.5. No score effect: with 0.0 the published score is still 90. |
| C1.1 Object coverage | 88.64% | 93.18% | 93.18% | **93.18%** | Follows from row 5. |
| C1.2 Write coverage | 83.33% | 83.33% | 100.00% | **83.33%** | Follows from row 14. |
| C1.3 Lifecycle coverage | 37.50% | 62.50% | 50.00% | **62.50%** | Follows from rows 17 and 18. |

- Unresolved disagreements: none left open. The score-sensitive call is row 14, resolved at 0.5 for the reason given above.
  - If row 14 were scored 1.0 with the other resolved marks, capability coverage would be 88.46% and write coverage 100%. Gate 2 would then allow an A: 95 (A), then **97 (A+)** after the MCP step.
  - Run 3 reached that alternate result.
  - No other single disagreement changes the published score.

## API eligibility
- Qualifying API: yes
- Interface label: none. A public REST API exists, so "MCP only" does not apply.
- API operator: RentEngine Technologies Inc, a Florida company, 66 W Flagler St, Suite 900 PMB 11531, Miami, FL 33130 [Documented, S18 opening section]
- Access or credential issuer: RentEngine.
  - Customers create keys themselves in the developer portal at `https://app.rentengine.io/developer/portal` [Documented, S4.2, S14].
  - MCP access uses OAuth with `https://app.rentengine.io` as the authorization server [Documented, S10, S13, S15].
- Eligibility basis: a REST API at `https://app.rentengine.io/api/public/v1` with 76 operations on 63 paths [Documented, S2 `servers`/`paths`; packet §8.1]. It answered authenticated reads with the supplied key [Live-tested, T1–T5].

## Context
- Product type: Listings and showings tool
- What the API is for and its core objects and workflows: RentEngine runs leasing from first lead to approved applicant. Its core objects are:
  - unit listings and syndication
  - prospects and their conversations
  - showings and showing availability
  - lockboxes
  - rental applications and screening decisions

  Leases, tenant ledgers, rent and owner accounting stay in the operator's PMS [S4.1].

## Provider and property-management fit
- What this product is: an AI-powered leasing platform for property management teams. It covers marketing and syndication, lead response, showings with lockbox integrations, rental applications, and screening [Documented, S16].
- Bank status, when relevant: N-A. Nothing in the evidence indicates banking, and the site describes RentEngine as a leasing technology platform [Documented, S16, S17; packet §3].
- Who provides any bank account or regulated banking service: N-A, none.
  - Screening reports come from TransUnion and Asurint [S16].
  - Payroll income data can come from Argyle [S7 1.33.0].
  - Fees are paid by card, PayPal or Stripe methods [S18 §5].
- What the customer actually receives: leasing software, with the Open API and MCP included in one all-inclusive plan [Documented, S17, S14].
- Property-management fit: PM-specialized [Documented, S16, S4.1]
- Documented PM-specific workflows:
  - Unit listings with rent, deposit, pet policy, fees, specials and syndication pause (`POST /units`, S6.3)
  - Prospect intake with an acknowledgement text message (`POST /prospects`, S6.4)
  - Showing booking and rescheduling (`POST /showings/create`, S6.6)
  - Lockbox codes and events (S6.11)
  - Prescreening (S6.12)
  - Rental applications with approve, reject and conditional approval (S6.13)
  - Leasing-stage timeline (`/leasing_events`, S6.5)
  - Zillow-network and Craigslist syndication status (S6.7)
  - Market comps (S4.6)
- Trust or fiduciary workflow support: not documented. `security_deposit_amount` is a listing attribute only. No trust-account, deposit-holding, escrow or client-fund workflow appears [S6.2; packet §3].
- Operational role and dependencies: RentEngine is the front-of-funnel leasing system. The operator still needs a PMS for leases, tenant ledgers, rent collection and owner accounting, and screening relies on TransUnion and Asurint.

## Coverage classification (fixed before inspection)
- Checklist: the methodology v1.2 published Listings and showings list, used as written. No deviation was recorded [packet §4].
  - Disclosure D-1: the table was written into the record after some schemas had been read, but it matches the published list word for word.
  - The vendor's rental-application and screening features have no rows on this list, apart from the optional "application hand-off links" row. The table was not changed for them.
- Size, re-added from the item rows by code: 18 items, 39 total weight.
  - Objects: 11 items, weight 22
  - Workflows: 3 items, weight 9
  - Lifecycle actions: 4 items, weight 8
  - These match the packet's stated totals.
- One missing critical item = 3/39 = 7.69% of capability coverage.

| # | Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|---|
| 1 | Listings | object | critical | 3 | Present: `GET`/`POST /units` (create, update, `status`, marketing fields), `GET /marketing/listings/{accountId}` [S6.2, S6.3, S6.8; T2a, T3d] | 1.0 |
| 2 | Showings or tours | object | critical | 3 | Partial: create and reschedule through `POST /showings/create`. Reads come only from the `GET /reporting/showings` report, with windows of at most 32 days. There is no showings resource [S6.6, S6.7] | 0.5 |
| 3 | Prospects or leads | object | critical | 3 | Present: `GET /prospects` (filters including `status` and `updated_after`), `POST /prospects`, `GET`/`PATCH /prospects/{id}/profile` [S6.4; T3c] | 1.0 |
| 4 | Units/properties | object | important | 2 | Present: units, multifamily properties and floorplans, each with GET and POST [S6.2, S6.3; §8.1] | 1.0 |
| 5 | Showing availability or schedules | object | important | 2 | Present: `GET /showings/availability`. Schedule settings are writable through `POST /units` [S6.6, S6.3] | 1.0 |
| 6 | Prospect activity | object | important | 2 | Present: `GET /messages`, `POST /external-messages`, calls and recordings, notes and follow-ups (GET and POST), and feedback and prescreening through reports [S6.10, S6.7] | 1.0 |
| 7 | Agents or users | object | important | 2 | Present: `GET`/`POST /users`, `PATCH /users/{user_id}`, `GET /subteams` [S6.9] | 1.0 |
| 8 | Syndication to rental sites | object | important | 2 | Present: pause and resume through `block_syndication_to_ils` and `marketing_paused_until`. Status through `/reporting/syndication-status`, which covers the Zillow network and Craigslist only [S6.3, S6.7, S7 1.37.0] | 1.0 |
| 9 | Access devices | object | optional | 1 | Present: lockbox create, notes update, delete, transfer, `generate_code`; lockbox events and installations [S6.11] | 1.0 |
| 10 | Reporting | object | optional | 1 | Present: 13 `GET /reporting/*` endpoints [S6.7] | 1.0 |
| 11 | Application hand-off links | object | optional | 1 | Present: `custom_application_url` read and write; `POST /rental_applications` [S6.2, S6.3, S6.13] | 1.0 |
| 12 | Create or update a listing | workflow | critical | 3 | Present: `POST /units` creates or updates [S6.3] | 1.0 |
| 13 | Schedule a showing | workflow | critical | 3 | Present: `POST /showings/create` [S6.6] | 1.0 |
| 14 | Create or update a prospect | workflow | critical | 3 | Partial: create is complete. Update covers profile attributes and assignment only. No documented update of name, email or phone [S6.4, S6.5; §8.3] | 0.5 |
| 15 | Cancel or reschedule a showing | lifecycle | important | 2 | Partial: reschedule through `rescheduleEvent`. There is no cancel operation [S6.6; V-7] | 0.5 |
| 16 | Activate or deactivate a listing | lifecycle | important | 2 | Present: the `POST /units` `status` enum (`Available`, `On Hold`, `Withdrawn`, `Archived`, …) plus the marketing pause fields [S6.3; S15] | 1.0 |
| 17 | Update a prospect's status | lifecycle | important | 2 | Partial: the documentation conflicts (S4.1 against the S6.5 request enum; O-1). Status is readable and pushed, but no write is confirmed [S6.4, S6.5, S6.15] | 0.5 |
| 18 | Confirm or complete a showing | lifecycle | important | 2 | Partial: no write operation. Confirmations and completions are readable through leasing events and reports and pushed by webhook [S6.5, S6.7, S6.15] | 0.5 |

## Functional coverage map
- Core objects:
  - Present: listings (critical), prospects (critical), units/properties, showing availability, prospect activity, agents/users and syndication (important), plus access devices, reporting and application hand-off links (optional).
  - Partial: showings (critical). They can be created and rescheduled, but read only through a report.
- Primary operational workflows:
  - Create or update a listing: present
  - Schedule a showing: present
  - Create or update a prospect: partial (create is complete; update is limited)
- Lifecycle actions:
  - Activate or deactivate a listing: present
  - Cancel or reschedule a showing: partial (reschedule only)
  - Update a prospect's status: partial (read and push only; conflicting documentation)
  - Confirm or complete a showing: partial (read and push only)

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: **93.18%** (20.5 of 22) [Documented and Live-tested; S6.2–S6.13; T2–T3]
- C1.2 Write coverage: **83.33%** (7.5 of 9) [Documented; `POST /units` S6.3, `POST /showings/create` S6.6, `POST /prospects` and `PATCH /prospects/{id}/profile` S6.4]
- C1.3 Lifecycle coverage: **62.50%** (5 of 8) [Documented; S6.3, S6.5, S6.6; V-7]
- C1.4 Change notification: **yes** [Documented; S2 `webhooks` (10 types), S6.15, packet §8.2]
  - Webhooks cover:
    - Units and listings: create, update, and status changes including archive
    - Prospects
    - Leasing events, including Showing Scheduled, Confirmed, Complete, Canceled and Reassign, and prospect statuses
    - Text messages
  - All three runs measured push coverage of critical-plus-important state changes at 86.1–94.4%, above the 0.85 threshold.
    - The strictest reading counts showing availability and users as uncovered and syndication as half covered. That gives 31 of 36 = 86.1%.
  - Incremental polling with `updated_after` is also documented and was observed working [T3a–T3c].

Gate 2 math:
- Capability coverage = 33.0 / 39 = 84.62% over 39 weight
- Write coverage 83.33%; C1.4 yes
- Critical item scored 0: none
- Unverified weight: 0%
- **Gate 2 allows B**, because 84.62% is below the 85% needed for an A.
- Verification coverage = 4/4 = 100%

What this means for you:
- You can do these through the API:
  - create and edit listings
  - take units on and off the market and pause syndication
  - add prospects and update their profile details
  - book and reschedule showings
- You get a webhook for nearly every change.
- The published documentation shows no way to:
  - cancel, confirm or complete a showing
  - set a prospect's status
  - correct a prospect's name, email or phone
- You can only read those changes or receive them by webhook.
- Showings can be read only through a report covering up to 32 days at a time.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes.** REST and JSON, using GET, POST, PATCH and DELETE, described in OpenAPI 3.1 [Documented, S2]. Live reads behaved as documented [Live-tested, T1–T3].
- **C2.2 Consistent typing: partial.**
  - Live rows showed 0 type mismatches against the spec, and identifiers and booleans keep one type [Live-tested, O-9].
  - Limitations:
    - Money fields (`target_rental_rate`, `security_deposit_amount`, `application_fee`, `commission_amount`, fee `amount`s) are JSON numbers in dollars, not integer cents or decimal strings. That caps this check at partial [Documented, S6.2, S6.3; V-10; O-8].
    - The `security_deposit_amount` example contradicts the dollars convention (O-7).
    - Prospect `updated_at` values have no timezone offset, while unit values do (O-5).
- **C2.3 Structured errors: yes.**
  - Documented: an `error` message plus a stable `code` table [Documented, S4.7].
  - Observed [Live-tested, T4a–T4d; O-12]:
    - T4a: 400 `validation_error`, with `details`
    - T4b: 404 `not_found`
    - T4c: 401 `unauthorized`
    - T4d: 400 `validation_error`
- **C2.4 Duplicate prevention: partial.**
  - `Idempotency-Key` is supported on every Bearer POST, with 24-hour replay and 409/422 handling. `POST /prospects` is also naturally idempotent on phone number [Documented, S4.8, S2; §8.1].
  - Limitation: `POST /showings/create`, the core schedule-a-showing write, does not honor the key and documents no other protection [S4.8].
- **C2.5 Graceful handling under load: yes.**
  - Documented: a 429 with code `rate_limited`, a `Retry-After` header and backoff advice [Documented, S4.6].
  - Observed: `X-Ratelimit-Limit`, `X-Ratelimit-Remaining` and `X-Ratelimit-Reset` on ordinary reads [Live-tested, T1–T5].
  - Caveats:
    - The headers were absent on 400 and 401 responses (O-3).
    - The help article states 20 requests per 5 seconds, while the guide and the live headers say 30 (O-2).
  - No 429 was provoked.
- **C2.6 Pagination for large collections: yes.**
  - Documented: `limit`/`page_number` with a stated order per endpoint, plus `X-Has-More`/`X-Next-Page-Number` or a `page` envelope [Documented, S4.5].
  - Both formats were paged in the documented order [Live-tested, T2a–T2d; O-10].
  - Minor: calls and messages have no `id` tiebreaker in their sort order.
- **C2.7 Bulk or incremental export: partial.**
  - Incremental sync (`updated_after`/`updated_before` plus paging) is documented for units, prospects and application groups. Tasks use their own date filters [Documented, S5, S4.5, S6.2, S6.4; Live-tested, T3a–T3c].
  - Limitations:
    - There is no bulk or export endpoint [V-6; S19].
    - Messages, calls, notes and leasing events are listed one prospect at a time.
    - Showings come only through 32-day report windows.
- **C2.8 Webhook security and delivery reliability: yes.** [Documented, S4.11]
  - Standard Webhooks HMAC-SHA256 signatures, with secret rotation.
  - A retry policy: up to 5 retries on a stated schedule.
  - Duplicate-handling guidance: deduplicate on `webhook-id`, reject timestamps more than 5 minutes off, and make handlers idempotent per record.
- **C2.9 Concurrency and conflict control: no.** No ETag, If-Match, version or sync-token mechanism is documented. The 409 codes are business-state or idempotency conflicts only [Documented, V-2; S4.7].
- **C2.10 Versioning and backward compatibility: partial.**
  - Present: the `/api/public/v1` path version and a written definition of breaking versus non-breaking changes [Documented, S8].
  - Missing:
    - The breaking-change notice is 30 days, short of the required 6 months [S4.10, S8].
    - There are no `Deprecation` or `Sunset` headers and no dated endpoint deprecations [V-3; S7].
    - The Terms allow changes to the Services "without notice" [S18 §18].
- **C2.11 Request traceability: yes.**
  - `X-Request-Id` is documented as the ID to quote to support [Documented, S4.9].
  - It was present on every response, including errors. A valid client value was echoed and an invalid one was replaced [Live-tested, T5a, T5b; O-13].
- **C2.12 Service availability and status transparency: yes.** [Documented, S9; V-4]
  - A public status page shows 90-day component uptime (APIs 100.0%), a monthly uptime history and a notice history, with RSS and Atom feeds.
  - No SLA is published, but the uptime data meets the check.

Checks earned: 9.0 of 12 applicable (7 yes, 4 partial, 1 no). Verification coverage = 12/12 = 100%. Evidence parity was met: C2.3, C2.5, C2.6 and C2.11 are each `yes` with a live observation.

What this means for you:
- The API behaves predictably. Errors are clear, paging is reliable, rate-limit warnings come back on responses, every request has a support ID, and webhooks are signed and retried.
- Things to watch:
  - A retried showing booking can create a duplicate.
  - Nothing stops two tools from overwriting each other's edits.
  - There is no bulk export.
  - Money is sent as plain dollar numbers.
  - Breaking changes come with only 30 days' notice.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: yes.** A Read-only key level allows GET and HEAD only; writes return 403 `read_only_token` [Documented, S4.2, S4.3]. With the supplied key, the MCP server listed only the 43 GET tools [Live-tested, M3; O-15].
- **C3.2 Scoped credentials: yes.** Custom keys are granted per resource at Read or Write, across 10 resource groups. Calls outside the grant return 403 `insufficient_permission` [Documented, S4.3].
- **C3.3 Multiple keys: yes.** The portal has an API Keys table and a "Create New API Key" button, and the docs advise separate tokens for each integration or environment [Documented, S4.2, S4.4].
- **C3.4 Rotation and revocation: yes.** Revoking a key is self-serve in the portal and permanent, after which calls return 401 `api_key_revoked`. An optional expiry can also be set [Documented, S4.4].
- **C3.5 Test environment and isolation: no.**
  - The published documentation shows no sandbox, test mode or test account [Documented, V-1; S19, where "sandbox" returns 0 results].
  - The Redocly mock server (S1) is a documentation mock, with no documented credentials or isolated working data.
  - Webhook "Send Test Event" (S4.11) does not isolate data.
- **C3.6 Delegated access: partial.**
  - The hosted official MCP server uses OAuth with PKCE: you sign in and click Allow, without pasting a key [Documented, S10, S13, S15].
  - Limitations [S10; V-5]:
    - Only identity scopes are advertised (`email`, `profile`, `offline_access`); there are no resource or action scopes.
    - There is no OAuth flow for the REST API.
    - Revoking a grant is not documented step by step.

Checks earned: 4.5 of 6 applicable. Verification coverage = 6/6 = 100%.

What this means for you:
- You can give an app or AI agent a read-only key, or a key limited to specific areas, keep separate keys for separate tools, and revoke any of them yourself.
- The published documentation shows no test environment, so any write automation you test will touch your live account.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: yes.**
  - The public Redocly reference covers all 76 operations, with parameters, schemas, and request and response examples.
  - It also has guides on authorization, paging, errors, rate limits, idempotency and webhooks [Documented, S1, S4, S6].
  - Minor contradictions noted: O-1 (leasing-event types), O-6 (whether two endpoints need a key), O-7 (deposit example).
- **C4.2 Reliable machine-consumable integration path: yes.**
  - A public OpenAPI 3.1 spec (v1.38.0), CI-linted and published on merge [Documented, S2, S3].
  - The official MCP server is also documented as able to read and act [S13, S15].
  - No SDKs were found.
- **C4.3 AI-readable documentation: yes.**
  - `llms.txt`, an API-specific index [Documented, S5].
  - `llms-full.txt`, 395 KB covering every endpoint, parameter, field, example and webhook payload [Documented, S6].
  - A documentation MCP endpoint also exists [S12].
- **C4.4 Kept current: yes.** The changelog has 48 versioned, dated entries labeled by kind. The latest, 1.38.0 on 2026-11-26, matches the spec's `info.version` [Documented, S7, S2].
- AI agent path: official MCP (read-write).
  - The docs say it can edit listings, schedule showings, create prospects and generate lockbox codes [S13, S15].
  - Only read tools were observed, because the supplied key is read-only [M3].
  - An OpenAPI 3.1 specification is also available. No SDKs were found.
  - MCP standard version checked: `2025-06-18` [Live-tested, M1].

Checks earned: 4 of 4 applicable. Verification coverage = 4/4 = 100%.

What this means for you: a developer, or an AI coding tool like Claude, can learn the whole API from the spec or the full text reference and build against it without guesswork.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** You create keys yourself in the developer portal with "Create New API Key", with no ticket or approval step [Documented, S4.2, S14].
- **C5.2 Not commercially gated: yes.**
  - API access is included with the subscription [Documented, S14].
  - The single "Everything included" plan lists "Open API & MCP" [Documented, S17].
  - There is no API tier or add-on.
  - Two things carry a per-use charge, which all three runs treated as usage pricing rather than a gate on API access:
    - `GET /market-tool/comps` is metered at $0.50 per successful call [S4.6].
    - Screening calls start paid screening [S5].

Gate 1 allows **A** (both yes). Verification coverage = 2/2 = 100%.

What this means for you: if you're a RentEngine customer, you can make API keys today at no extra subscription cost. Only market-comps lookups and screening have per-use charges.

## Grade
- Gate 1, open access: allows A (C5.1 yes, C5.2 yes)
- Gate 2, documented capability: allows B. Capability coverage is 84.62%, just under the 85% needed for an A. Write coverage is 83.33%, C1.4 is yes, and no critical item scored 0.
- Letter from the gates: B; binding gate: gate 2
- Placement share: 17.5 of 22 Category 2–4 checks = 79.55% (Category 2: 9.0/12; Category 3: 4.5/6; Category 4: 4/4)
- Score math: 80 + round(9 × 0.795455) = 80 + round(7.159) = 87 (B+)
- Official MCP server (one-step bump): yes.
  - The vendor runs it at `https://app.rentengine.io/mcp` (`serverInfo` `rentengine-public-api` 1.0.0). It reads the vendor's data, and the docs say it can also act on it [Live-tested, M1, M3; Documented, S13, S15].
  - After the step: 90 (A−).
- **Published numeric score: 90 / 100**
- **Letter grade: A−**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28/28)
  - No group is Unable to verify.
  - Unverified checklist weight is 0%.
  - Overall coverage is above 80%.
- Partial-result flag: no
- Unresolved evaluator disagreements: none left open (see "Grading runs").
  - The closest call is checklist row 14. If it were scored 1.0, the published score would be 97 (A+), the result of Run 3.
- All arithmetic was computed with code, and the weights were re-added from the 18 item rows.

## Good for / Not built for
- Good for:
  - syncing listings and units
  - taking units on and off the market and pausing syndication
  - capturing leads
  - booking and rescheduling showings
  - managing lockbox codes
  - driving rental-application decisions
  - pulling leasing reports
  - running webhook-driven automations or AI assistants on scoped, revocable keys
- Not built for (per the published documentation):
  - cancelling, confirming or completing showings
  - setting prospect status or correcting contact details
  - bulk data export
  - testing writes in a sandbox
  - anything involving leases, ledgers, deposits or trust money

## Bottom line for a property manager
RentEngine has one of the more buildable leasing APIs:
- It is included with the subscription, and you create keys yourself.
- Keys can be read-only or limited to specific areas.
- Errors, paging, rate-limit signals and request IDs were all confirmed live.
- An official MCP server lifts the grade one step to A−.

Its biggest gap is the showing and prospect lifecycle:
- The published documentation shows no way to cancel, confirm or complete a showing, or to set a prospect's status, through the API.
- Showings can be read only through a report.
- There is no sandbox, so testing write automations means touching your live account.

RentEngine is leasing software, not a bank or a PMS. It documents no trust, security-deposit or escrow workflows, so you still need your property management system for leases, tenant ledgers, rent and owner accounting.
