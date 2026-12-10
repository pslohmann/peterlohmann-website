# API Report Card: LeadSimple, Inc. LeadSimple (LeadSimple One) REST API

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) for all three runs and the reconciliation. The runs were launched as subagents without an explicit effort override. They ran at the session's inherited effort setting, and this report cannot independently confirm it was "high" as step 13 specifies.
- Date run: 2026-12-10
- Provisional evidence-packet version or ID: LS-API-EP-2026-12-10-P1
- Final evidence-packet version or ID: LS-API-EP-2026-12-10-F1 (frozen 2026-12-10)
- Evidence-discovery mode: supplied final packet. The packet itself was built with tool-enabled discovery.
- Evidence tier: baseline verified
- Credential: one account REST API key, used for read calls only. Its permission level (read-only or read-and-write) was not determined, because that would need a write call. The key appears nowhere in the packet or this report.
- Minimum live-test battery: complete (steps 1–5; packet §7)
- Live tests performed (all 2026-12-10, T-01–T-37):
  - authentication (T-01, T-02)
  - page-number paging on contacts, deals and processes (T-03–T-08), plus the per_page cap (T-10) and reads of pipelines, stages, steps, users, process types, tasks, custom fields, webhook subscriptions, texts, property groups and properties (T-11–T-22)
  - cursor paging on stage changes (T-36, T-37); the unfiltered call returned a 500 (T-09)
  - `updated_since`, `status` and `since` filters (T-23–T-28)
  - deliberate errors (T-29–T-34)
  - rate-limit and request-ID headers on every response
  - MCP `initialize` with the REST key, which was rejected with 401 (T-35)
- Documentation-graded checks: C1.2, C1.3, C2.4, C2.8, C2.9 (write path); C1.4 push coverage; C2.10, C2.12; C3.1–C3.6; C4.1–C4.4; C5.1–C5.2
- Checks applicable: 28 of 28 (no N-A, no unverified)

## Final evidence packet manifest
- S-01 https://docs.leadsimple.com/openapi.json — OpenAPI 3.0.0, 61 paths, 74 operations; digest in packet Appendix B [Documented]
- S-02 https://docs.leadsimple.com/ — Scalar-rendered reference [Documented]
- S-03 https://www.leadsimple.com/one#platform — "API + MCP" section [Documented]
- S-04 /property-management/crm · S-05 /property-management/workflow-automation · S-06 /about [Documented]
- S-07 /pricing · S-08 /property-management/ai-engine · S-09 /integrations [Documented]
- S-10 Help article "Find or rotate your REST API key" (June 3, 2026) [Documented]
- S-11 Help article "Connect LeadSimple to ChatGPT or Claude with MCP" (Oct 9, 2026) [Documented]
- S-12 https://app.leadsimple.com/api_docs — behind a login and not read. The public reference (S-01/S-02) was used instead, so no check depends on S-12 alone.
- S-13a–d Zapier help articles, including S-13c on rate limits and the 429 response [Documented]
- S-14 https://status.leadsimple.com (+ /history, /uptime, RSS, summary.json) [Documented]
- S-15 https://product.leadsimple.com public changelog [Documented]
- S-16 /legal/terms (Oct 6, 2026) [Documented]
- S-17 Help article "9: Settings Menu" (July 27, 2026) [Documented]
- T-01–T-37 live calls, 2026-12-10 [Live-tested]
- Standard locations checked (packet §2–3, 2026-12-10):
  - `/llms.txt` and `/llms-full.txt`: 404 on every host checked
  - `/openapi.json`: 200 on docs.leadsimple.com only
  - `/openapi.yaml`, `/swagger.json`: 404
  - `/sitemap.xml`: 200 on www (marketing pages only), 404 on docs
  - `/changelog`, `/release-notes`: 404; the changelog is at product.leadsimple.com
  - `/.well-known/api-catalog`: 404 on all three hosts
  - Status page: status.leadsimple.com, 200
  - MCP server: `https://api.leadsimple.com/mcp`, OAuth only; MCP standard version not stated
  - Not listed in the official MCP Registry
  - developer., developers., api-docs. and dev. subdomains do not exist
  - No SDK on GitHub, npm or PyPI

## Evidence-amendment log
- None. The tester's controlled verification pass added no sources (packet §6). No grading run or the reconciliation added any evidence.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-12-10
- Runs 1–3 (methodology file and frozen packet only; no vendor-specific guidance; run in parallel as three independent agents, each told only its run number): 2026-12-10
- Results before reconciliation:

| Run | Capability coverage | Placement share | Score before MCP step | After MCP step |
|---|---|---|---|---|
| Run 1 | 60.81% | 12.0 / 22 | 85 (B) | **87 (B+)** |
| Run 2 | 66.22% | 13.5 / 22 | 86 (B) | **87 (B+)** |
| Run 3 | 70.27% | 11.5 / 22 | 85 (B) | **87 (B+)** |

- Check-level agreement: **22 of 28** checks unanimous. Checklist rows: 15 of 18 unanimous.
- Note: run 3 did not list C2.4 on its own line. Its Category 2 total (5.5 of 12) and its summary ("no protection against duplicate writes, except for leads") only work with C2.4 = partial, so it is recorded as partial. That matches runs 1 and 2.

**Checklist rows where runs differed**

| Row | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| Automations/triggers (critical object) | 0.5 | 1.0 | 1.0 | **1.0** | Workflow definitions are readable (process types, stages and steps, T-14–T-16), and triggers are fully manageable through webhook-subscription create, read, update and delete (S-01; T-19). All three runs scored the other read-only setup objects (boards/pipelines, templates) at 1.0, on the basis that API writes to setup are not operationally expected. The same rule applies here. Turning automations on or off is scored on its own lifecycle row (0.0), so scoring it here too would count it twice. |
| Reporting/exports (optional object) | 0.5 | 1.0 | 1.0 | **1.0** | Seven filterable report endpoints exist (POST `/reports/deal_*`, S-01). Reports are computed outputs, so no write is required. Bulk export is graded separately in C2.7. |
| Fire and receive triggers (critical workflow) | 0.5 | 0.5 | 1.0 | **0.5** | Receiving is documented (19 webhook events, S-01). The packet documents no endpoint that fires or runs an automation. It also does not say whether API writes start workflows; S-11 says MCP lead creation does *not* start them. C1.2 credits a workflow at 1.0 only "if it can be performed as written," so firing gets only half credit. |

**Checks where runs differed**

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| C1.1 Object coverage | 71.43% | 80.95% | 80.95% | **80.95%** | Follows from the resolved rows above. |
| C1.2 Write coverage | 75.0% | 75.0% | 100% | **75.0%** | Follows from "fire and receive triggers" = 0.5. |
| C2.9 Concurrency control | no | partial | no | **no** | Run 2 credited the MCP server's stale-edit rejection (S-11). The methodology gives an MCP server credit only in C3.6, C4.2 and C4.3 and through the MCP step (Final integrity check). No REST write documents ETag/If-Match, version fields or 409/412 behavior (S-01). |
| C3.2 Scoped credentials | partial | yes | partial | **partial** | Run 2 credited the MCP OAuth category scopes (S-11). Under the same rule, those scopes earn credit in C3.6, not C3.2. REST keys offer only read-only vs read-and-write (S-01, S-15). That is role-based scoping, which earns partial. |
| C4.2 Machine-consumable path | yes | yes | partial | **yes** | A public OpenAPI 3.0.0 spec covers all 74 operations (S-01), and the changelog shows the docs being re-synced (S-15 Jul 6, Aug 28). Its wrong field types are a limited set of fields, and C2.2 already penalizes them. Treating them as "substantial manual correction" here would count the same defect twice. |
| C4.4 Kept current | partial | yes | partial | **partial** | A weekly public changelog exists with regular API entries through Dec 4, 2026 (S-15). But they are brief notes inside a product-wide changelog. The spec's deprecated fields carry no dated notices. The help article on keys (S-10) is stale against the Aug 28 / Sep 4 changes. The spec's types and error example do not match live behavior (§8). Together that is "thin … incomplete" visibility, which earns partial. |

- **Unresolved disagreements: none affect the published result.** Every combination of the run-level alternatives still lands on B+ (87):
  - Capability coverage stays between 60.81% and 70.27% (gate 2 allows B) under any combination of the three disputed rows.
  - Placement share stays between 11.5/22 and 13.5/22, which puts the pre-step score at 85 or 86 (B). The MCP step then gives 87 (B+).
- **Sensitivity (a shared judgment, not a disagreement):** all three runs scored three read-only setup objects at 1.0: automations/triggers (two of three runs), boards/pipelines and templates/checklists. If a future rule says setup objects need write access, those rows drop to 0.5. Capability coverage would fall to 56.76%, gate 2 would allow only C, and the result would be 75 (C), then **77 (C+)** after the MCP step. Runs 1, 2 and 3 each flagged this independently.

## API eligibility
- Qualifying API: yes
- Interface label: none. A public REST API exists, so "MCP only" does not apply.
- API operator: LeadSimple, Inc. [Documented: S-01 `servers` https://api.leadsimple.com/rest, contact support@leadsimple.com; packet §5]
- Access or credential issuer: LeadSimple account admins, in Settings → Integrations → REST API [Documented: S-10; S-15 Aug 28 / Sep 4, 2026]
- Eligibility basis: a public OpenAPI 3.0 reference documents 74 operations on LeadSimple's own records (S-01). The supplied key authenticated and read live data (T-01–T-28). A vendor-hosted MCP server is also documented (S-08, S-11).

## Context
- Product type: Workflow/CRM
- What the API is for: it reads and writes the CRM and operations records a property management company runs in LeadSimple. The records are leads ("deals") in pipelines and stages; workflow instances ("processes") built from process-type templates with stages and steps; contacts; properties and units; tasks; conversations, calls and texts; and custom fields. The core workflows are creating and updating records, moving them through stages, and receiving webhook events about them.

## Provider and property-management fit
- What this product is: a CRM and workflow-automation platform for property management companies, with built-in phone/inbox, maintenance, AI and reporting modules [S-06 "CRM + Workflow solution"; S-07 "Six products"]
- Bank status, when relevant: N-A (not a bank; no funds-holding product found) [packet §5]
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: a subscription priced per door ("One" $199/month or "One Max" $499/month) that includes all six products, with REST API and MCP access to the account's data [S-07, S-03]
- Property-management fit: **PM-specialized** [S-04, S-05, S-06; S-07 per-door pricing; S-09 PMS integrations; S-01 `Contact.contact_type` owner/tenant/vendor]
- Documented PM-specific workflows:
  - owner-lead pipelines and handoff into owner onboarding [S-04]
  - processes from owner onboarding to renewal [S-05]
  - sync with AppFolio, Buildium, Rentvine, Propertyware and Rent Manager for owners, tenants, units, leases, vendors, delinquencies and work orders [S-09]
  - unit lease, rent and delinquency fields on the API's `Unit` object [S-01]
- Trust or fiduciary workflow support: N-A. No funds are handled. Rent and delinquency values are synced from the operator's PMS [S-09; packet §5].
- Operational role and dependencies: LeadSimple is the lead, workflow and communication layer. It sits beside the operator's PMS, which stays the system of record for leases, ledgers and trust funds.

## Coverage classification (fixed before inspection)
- Checklist: Workflow/CRM published list, used as written. No deviation was recorded (packet §1).
- Size, re-added in code from the item rows: **18 items, total weight 37**. Objects: 11 items, weight 21. Workflows: 2 items, weight 6. Lifecycle actions: 5 items, weight 10. This matches the tester's Appendix A.
- One missing critical item = 3/37 = **8.11%** of capability coverage

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| Records | object | critical | 3 | present (create, read, update; delete scored as lifecycle) | 1.0 |
| Automations/triggers | object | critical | 3 | present (workflow definitions readable; triggers fully managed) | 1.0 |
| Boards/pipelines | object | important | 2 | present (read; records placed and moved via `pipeline_id`/`stage_id`) | 1.0 |
| Custom fields | object | important | 2 | partial (definitions list/create; values readable; setting values not documented) | 0.5 |
| Tasks/activities | object | important | 2 | partial (tasks read-only; calls, texts, notes can be logged) | 0.5 |
| Users/assignees | object | important | 2 | present | 1.0 |
| Templates or checklists | object | important | 2 | present (process types, stages, steps readable; used via POST `/processes`) | 1.0 |
| Email and text conversation history | object | important | 2 | partial (texts and calls listable; email only `first_email` + snippet) | 0.5 |
| Notes/comments | object | optional | 1 | partial (create only) | 0.5 |
| Files | object | optional | 1 | partial (upload only) | 0.5 |
| Reporting/exports | object | optional | 1 | present (seven deal reports) | 1.0 |
| Create/update records | workflow | critical | 3 | present | 1.0 |
| Fire and receive triggers | workflow | critical | 3 | partial (receive documented; firing not documented) | 0.5 |
| Move a record through stages or statuses | lifecycle | critical | 3 | present | 1.0 |
| Archive or delete a record | lifecycle | important | 2 | absent | 0.0 |
| Enable or disable an automation | lifecycle | important | 2 | absent | 0.0 |
| Complete a task | lifecycle | important | 2 | absent | 0.0 |
| Delete notes or files | lifecycle | optional | 1 | absent | 0.0 |

## Functional coverage map
All citations are S-01 / Appendix B.1 [Documented] unless marked otherwise.
- Core objects:
  - Records (critical, 3): present. GET/POST/PUT on `/deals`, `/processes`, `/contacts`; GET/PUT on properties and units [Live-tested T-03–T-08, T-22].
  - Automations/triggers (critical, 3): present. Process types, stages and steps are GET-only (T-14–T-16). Webhook subscriptions support full create, read, update and delete across 19 events (T-19).
  - Boards/pipelines (important, 2): present, read (T-11, T-12).
  - Custom fields (important, 2): partial. GET/POST `/custom_fields` (T-18); no request body documents setting a value.
  - Tasks/activities (important, 2): partial. `/tasks` is GET-only (T-17); POST `/calls`, `/text_messages`, `/notes` log activity.
  - Users/assignees (important, 2): present. GET `/users` (T-13); assignment via `assignee_id`/`user_id`.
  - Templates/checklists (important, 2): present, read (T-14–T-16).
  - Email and text history (important, 2): partial. Texts listable (T-20); calls listable with `recording_url`; conversations listable with status filters (T-27); no full email thread.
  - Notes (optional, 1): create-only. Files (optional, 1): upload-only. Reporting (optional, 1): present.
- Primary operational workflows:
  - Create and update leads, processes, contacts, properties and units: present. S-03 shows a worked POST `/deals` example.
  - Receive webhook events: present.
  - Fire an automation from outside: not documented.
- Lifecycle actions:
  - Move through stages (critical, 3): present. `stage_id` on PUT `/deals/{id}` and `/processes/{id}`; conversation status via PATCH.
  - Archive or delete a record (important, 2): absent.
  - Enable or disable an automation (important, 2): absent.
  - Complete a task (important, 2): absent. Only an MCP pilot was announced (S-15 Nov 20).
  - Delete notes or files (optional, 1): absent.

## Category 1: Functional Coverage and Usefulness (gate 2)
- **C1.1 Object coverage: 80.95%** (17.0 / 21) [Documented S-01; Live-tested T-03–T-22]
- **C1.2 Write coverage: 75.00%** (4.5 / 6). Create/update records 1.0; fire and receive triggers 0.5 [Documented S-01 create/update operations; S-03 worked example]
- **C1.3 Lifecycle coverage: 30.00%** (3 / 10). Only stage moves are available [Documented S-01; packet §6 verification searches]
- **C1.4 Change notification: partial** [Documented S-01 `event_name` enum; Live-tested T-19, T-23–T-25, T-28, T-36, T-37]
  - Push events cover deals, processes, tasks, calls and conversation creation.
  - Push misses contacts, properties, units, custom fields, texts, setup changes and deletions. Push coverage is about 42% of critical-plus-important weight, below the 0.50 band.
  - Efficient incremental polling still detects the critical changes. `updated_since` works on deals, processes, contacts, properties, units, tasks, conversations and calls, and was live-confirmed (every returned `updated_at` at or after the threshold; 555/23,124 contacts, 4,770/17,317 deals, 537/8,311 processes). Stage moves are readable through cursor-paged `/deal_stage_changes` with `since`.

Gate 2 math: capability coverage = 24.5 / 37 = **66.22%** over weight 37; write coverage 75.00%; C1.4 partial; critical item scored 0: none; unverified weight: 0%; **gate 2 allows B**; verification coverage = 4/4 = 100%.

What this means for you: you can create and update leads, processes, contacts and properties through the API, move them between stages, and get webhook alerts for lead, process, task, call and conversation events. The published documentation shows no way to delete or archive records, create or complete tasks, turn automations on or off, set custom-field values, or read notes and files back.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes.** Resource-oriented REST with GET/POST/PUT/PATCH/DELETE and JSON responses [Documented S-01; Live-tested T-01–T-37].
- **C2.2 Consistent typing: no.** The spec contradicts live reads on core fields [Documented S-01 B.3; Live-tested T-03, T-07, T-16, T-22; packet §8]:
  - `Contact.emails` and `phone_numbers`: spec string, live arrays
  - `Process.assignee_roles` and `contact_roles`: spec string, live arrays of objects
  - `Deal.next_task_kind`: spec integer, live string
  - `Property.unit_count` and `Unit.square_feet`: spec string, live integer
  - `Step.delay_minutes` and `sort_order`: spec string, live integer
  - Money fields (`Deal.cost`, `Deal.value`, unit rents) are strings with no documented scale.
  - `num_units` is sent as a string but returned as an integer.
  - Timestamp formats vary between record types.
- **C2.3 Structured errors: partial.** Status codes are correct (404 T-29/T-30, 400 T-32, 401 T-33/T-34) and messages are usable, but no error body carries a machine-readable code. Shapes vary (validation errors are an array; the 500 adds `status`). An invalid `per_page=abc` was silently ignored with a 200 (T-31). [Documented S-01 error schemas; Live-tested]
- **C2.4 Duplicate prevention: partial.** POST `/deals` deduplicates on email or phone by default (`deal[accept_duplicates]` defaults to false). No idempotency mechanism is documented for writes to processes, contacts, notes, calls, texts or files. [Documented S-01]
- **C2.5 Graceful handling under load: yes.** `X-RateLimit-*` count and limit headers and `X-RateLimit-Retry-After` (seconds) are documented (S-01 B.2). A first-party help article documents the 429 and a one-minute wait (S-13c). Rate-limit headers were observed on every authenticated live response, with counters resetting each minute (100 requests and 2,000 records per minute). No 429 was provoked. Caveat: the 429 status appears in the help center, not in the spec. [Documented; Live-tested]
- **C2.6 Pagination for large collections: partial.** Page-number paging returns `total_count`/`total_pages`, and pages were disjoint live (T-03–T-08). But no stable ordering is documented on the root lists, the `meta` object is not in the spec, and `per_page=500` was silently capped at 200 (T-10). Cursor paging on stage changes is documented as stable and worked (T-36, T-37), but returned a 500 after 29 s without a date filter (T-09). [Documented S-01; Live-tested]
- **C2.7 Bulk or incremental export: partial.** There is no bulk or export endpoint. Incremental sync via `updated_since` plus paging works on the main lists (T-23–T-25), but `/text_messages` has no `updated_since` and notes and files cannot be listed. [Documented S-01; Live-tested]
- **C2.8 Webhook security and delivery reliability: no.** Webhooks exist (S-01; T-19), but no signature or verification, retry policy, payload format or replay guidance is documented. A changelog line mentions "queued retries" without a policy (S-15 Jul 31). [Documented; packet §6 searches]
- **C2.9 Concurrency and conflict control: no.** No ETag/If-Match, version field or 409/412 behavior is documented for REST writes. Weak ETags on GET responses are undocumented, and no conditional write is documented. The MCP server's stale-edit rejection (S-11) is not credited here (see Grading runs). [Documented S-01; packet §8]
- **C2.10 Versioning and backward compatibility: no.** There is no version identifier in the path or headers (`/rest`; `info.version` "1.0.0" is a document label only), no breaking-change definition, no notice period and no Deprecation/Sunset signal. Five fields are marked "[Deprecated]" without dates. [Documented S-01, S-16]
- **C2.11 Request traceability: partial.** A unique `x-request-id` appeared on every response, including errors and the 500 (T-01–T-37). It is undocumented, so evidence parity caps the mark at partial. [Live-tested; S-01 documents none]
- **C2.12 Service availability and status transparency: yes.** Public Statuspage with a REST API component, an incident history page and RSS feed (25 items, latest Sep 14, 2026), and a 90-day uptime page. No SLA is published. [Documented S-14]

Checks earned: **5.5 of 12** applicable; verification coverage = 12/12 = 100%.

What this means for you: it is a conventional REST API with visible rate limits and an honest status page. Developers should expect field types that don't match the docs, text-only error messages, no bulk export, unsigned webhooks with no published retry policy, no protection against two writers overwriting each other, and no versioning promise.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: yes.** Read-only keys can read and run reports, and writes with them get a 403 (S-01 security scheme). Admins can make individual keys read-only (S-15 Aug 28, Sep 4). [Documented]
- **C3.2 Scoped credentials: partial.** REST keys can only be read-only or read-and-write. There is no resource-level or action-level scoping, and S-01 defines no scopes. [Documented S-01, S-15]
- **C3.3 Multiple keys: yes.** Admins can create a separate named key per integration (S-15 Aug 28, Sep 4). This supersedes the June help article that describes one key (S-10). [Documented]
- **C3.4 Rotation and revocation: yes.** Self-serve "Rotate API key" (S-10), and keys can be revoked independently (S-15 Aug 28, Sep 4). [Documented]
- **C3.5 Test environment and isolation: no.** No sandbox, test mode or test account is documented. Help-center searches for "sandbox" and "test account" found nothing relevant. [Documented S-18; packet §6]
- **C3.6 Delegated access: yes.** The official hosted MCP server uses OAuth sign-in with MFA. Users approve Read and Write categories, with optional writes unchecked by default, and connections can be revoked at Settings → Integrations → AI apps (S-11). T-35 confirmed the OAuth protected-resource challenge. The REST API itself has no OAuth. [Documented S-11; Live-tested T-35]

Checks earned: **4.5 of 6** applicable; verification coverage = 6/6 = 100%.

What this means for you: you can give each integration its own key, make keys read-only, and rotate or revoke them yourself. AI assistants connect by signing in, not by pasting a key. Keys can't be limited to specific record types, and the published documentation shows no sandbox, so testing happens against live data.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial.** The public reference covers all 74 operations with parameters and bearer auth (S-01, S-02). But the spec has zero response examples, request snippets are only renderer-generated, the pagination `meta` and webhook payloads are undocumented, and there are no prose guides. [Documented]
- **C4.2 Reliable machine-consumable integration path: yes.** A public, downloadable OpenAPI 3.0.0 spec covers every operation (S-01), and the docs are being kept in sync (S-15 Jul 6, Aug 28). The few wrong field types are already penalized in C2.2. Other mechanisms: official MCP server with read and limited write tools (S-03, S-11). No official SDKs (packet §2). [Documented]
- **C4.3 AI-readable documentation: no.** `llms.txt` and `llms-full.txt` return 404 on every host, and there is no Markdown corpus or documentation-search MCP (packet §3). The OpenAPI spec is credited only under C4.2. [Documented]
- **C4.4 Kept current: partial.** A weekly public changelog is current to Dec 4, 2026 and has regular API entries (S-15: Jul 6, 17, 24, 31; Aug 28; Sep 4; Oct 23; Nov 20). But these are brief notes in a product-wide changelog. Deprecated spec fields have no dated notices, the key help article is stale (S-10), and the spec's types and error example don't match live behavior. [Documented]
- AI agent path: **official MCP (read-write, limited writes)** at `https://api.leadsimple.com/mcp`, OAuth only. It reads contacts, properties, processes and workflows, leads and pipelines, tasks and notes. When allowed, it can create and update contacts and leads and create to-dos. Also available: a public OpenAPI 3.0.0 spec. No SDKs. MCP standard version checked: not stated in any first-party source, and it could not be read without a sign-in (T-35). [S-03, S-08, S-11]

Checks earned: **2.0 of 4** applicable; verification coverage = 4/4 = 100%.

What this means for you: a developer or AI coding tool can load the OpenAPI file and build against it. Expect to correct some field types and to work without response examples or AI-ready doc files.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** An admin selects "Enable REST API access" and the article says Support is not needed (S-10). Admins create named keys in Settings (S-15 Aug 28). [Documented]
- **C5.2 Not commercially gated: yes.** Both plans "include every product" (S-07). The Settings menu lists "Custom development – REST API" without an add-on flag (S-17), and enabling it is self-serve (S-10). No paid API tier is documented. The only plan-marked endpoints are GET `/accounts` ("ENTERPRISE ONLY"), which list sub-accounts for multi-account enterprises (S-01). Caveat: the pricing page never mentions the API, so inclusion is shown by the help center and settings documentation. [Documented]

Gate 1 allows: **A** (both yes); verification coverage = 2/2 = 100%.

What this means for you: on either plan, an account admin can switch on the API and create keys without a sales call or an extra fee.

## Grade
- Gate 1, open access: allows **A** (C5.1 yes, C5.2 yes)
- Gate 2, documented capability: allows **B** (capability coverage 66.22%; write coverage 75.00%; C1.4 partial; no critical item at 0)
- Letter from the gates: **B**; binding gate: **gate 2**
- Placement share: 12.0 of 22 Category 2–4 checks = **54.55%** (Category 2: 5.5/12 · Category 3: 4.5/6 · Category 4: 2.0/4)
- Score math (computed in code): 80 + round(9 × 0.545455) = 80 + round(4.909) = **85 (B)**
- Official MCP server (one-step bump): **yes**. It is vendor-hosted at `https://api.leadsimple.com/mcp`, reads LeadSimple data and can create and edit some records (S-08, S-11, S-03). After the step: **87 (B+)**.
- Published numeric score: **87 / 100**
- Letter grade: **B+**
- Evidence tier: baseline verified
- Overall verification coverage: 28/28 = **100%**. No group is Unable to verify; unverified checklist weight is 0% (≤ 30%); overall coverage is ≥ 80%.
- Partial-result flag: no
- Unresolved evaluator disagreements: none that change the result. See "Grading runs" for the sensitivity note: if setup objects were held to a write requirement, the result would be 77 (C+).

## Good for / Not built for
- Good for: pushing new leads and processes into LeadSimple from your website or other tools; updating contacts, properties and units; moving leads and processes through stages; logging calls, texts and notes; reacting to lead, process and task webhooks; syncing changed records on a schedule; and letting ChatGPT or Claude read and lightly edit your data through a scoped sign-in.
- Not built for: deleting or archiving records, creating or completing tasks, turning automations on or off, setting custom-field values, reading full email threads or notes and files back, bulk export, or safe testing in a sandbox. The published documentation shows no way to do any of these.

## Bottom line for a property manager
LeadSimple's API is a real, free, self-serve REST API on a CRM and workflow platform built for property managers. You can create and update owner leads and operational processes, move them through stages, and sync most of your data out on a schedule. Its biggest strengths are easy access (an admin turns it on and can issue separate read-only or read-write keys, then rotate or revoke them) and an official AI connection that signs in with scoped permissions instead of a shared key. Its biggest limitation is the last mile of workflow control: the published documentation shows no way to delete or archive records, create or complete tasks, set custom-field values, or turn automations on or off. Webhooks also come without signatures or a documented retry policy, and there is no versioning promise or test environment. LeadSimple is not a bank and does no trust accounting. Your PMS (AppFolio, Buildium, Rentvine, Propertyware or Rent Manager) stays the system of record for leases and money, and LeadSimple is the lead and workflow layer beside it.
