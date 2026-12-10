# API Report Card: Justa CRM (REST API v1)

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date run: 2026-12-01 (final report card; three grading runs compared and resolved per Step 12)
- Provisional evidence-packet version or ID: JUSTACRM-EVP-2026-12-01-P1
- Final evidence-packet version or ID: JUSTACRM-EVP-2026-12-01-F1 (frozen 2026-12-01T16:28:29Z)
- Evidence-discovery mode: supplied final packet (no discovery, browsing, or API calls in any grading run)
- Evidence tier: baseline verified
- Credential: two account API keys (one read-only, one read/write), used for GET calls only in the evidence session; neither appears in the packet or this report
- Minimum live-test battery: complete (steps 1–5; packet Part 6.1)
- Live tests performed: T01–T37 (39 GET calls): authentication and scope enforcement (T01, T18–T21, T30); cursor pagination and full traversal (T04–T08.3, T22, T23, T29); updated_since filtering (T09–T11, T24, T28); deliberate errors (T30–T37); rate-limit, request-ID, version and ETag headers on every response (Part 6.2)
- Documentation-graded checks: C1.2, C1.3, C2.4, C2.8, C2.9 (write paths), plus C1.4 push events, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1–C5.2
- Checks applicable: 28 of 28 (no N-A, no unverified)
- Arithmetic: each run computed its scores with its own script; the resolved scores were recomputed by code from the resolved marks (see "Score calculation" under Grade)

## Final evidence packet manifest
- S01 homepage https://www.justacrm.com/ [Documented]
- S02 pricing /pricing [Documented]
- S03 tools /tools [Documented]
- S04 docs index /docs [Documented]
- S05 API reference "REST API v1" /docs/api [Documented]
- S06 API changelog /docs/api/changelog [Documented]
- S07 API-enabled workflows guide /docs/api/triggers [Documented]
- S08 OpenAPI 3.1 /api/v1/openapi.json [Documented]
- S09 /llms.txt, S10 /llms-full.txt [Documented]
- S11 status page /status [Documented]
- S12 /docs/api/keys, S13 /docs/ai [Documented, "Outline" pages]
- S14 /login, S15 /signup [Documented]
- S16–S53 product docs pages (almost all "Outline / Coming soon") [Documented]
- T01–T37 live GET tests against https://www.justacrm.com/api/v1 on 2026-12-01 [Live-tested]
- Standard locations checked (packet Part 3, 2026-12-01): /llms.txt 200 (S09); /llms-full.txt 200 (S10); /openapi.json, /openapi.yaml, /swagger.json 404 at root and /docs; /api/v1/openapi.json 200 (S08); /sitemap.xml 404; /changelog and /release-notes 404, /docs/api/changelog 200 (S06); status.justacrm.com no response, /status 200 (S11); /mcp, /docs/mcp, /.well-known/mcp.json, /.well-known/api-catalog 404; MCP Registry no listing; docs./developer./developers./api./api-docs./dev. subdomains no response; GitHub, npm, PyPI no first-party presence. Documentation-home sequence completed in order (Part 2).

## Evidence-amendment log
- None. The controlled verification pass (packet Part 5) added no sources and affected no checks. No grading run added anything.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-12-01 (packet frozen 2026-12-01T16:28:29Z)
- Runs 1–3 (PLM; this prompt and the frozen packet only; no vendor-specific guidance): all 2026-12-01, run at the same time as three separate, independent subagents on Claude Opus 5.5 (`claude-opus-5-5`) at high effort. Each was told only which run it was and to grade the packet once.
- Run results before resolution: Run 1 = 86 (B); Run 2 = 86 (B); Run 3 = 87 (B+).
- Checklist-item agreement: 18 of 18 coverage rows unanimous (same state and score in all three runs), so capability coverage (60.81%), C1.1 (54.76%), C1.2 (100%) and C1.3 (50%) are identical across runs.
- Check-level agreement: 27 of 28 checks unanimous.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| C2.9 Concurrency and conflict control | partial | partial | yes | **partial** | The check gives `yes` only when *core* mutable records support optimistic concurrency, and `partial` when "the mechanism exists on only some core resources." Step 1 lists tasks as a core Workflow/CRM object, and tasks are an "important" object row in the frozen checklist. ETag/If-Match with 412 is documented only for leads, contacts and properties (S05 Idempotency; S06 v1.3.0; S10 Conventions), and the live task GET returned no ETag (T27; packet 6.2 and Part 7). Run 3 recorded the same facts (it noted "tasks have none (T27)") but still marked `yes`. The evidence supports `partial`. |

- Basis-level note (no mark difference): all three runs marked C1.4 `partial` for the same reason (lead-only webhooks plus working updated_since polling), but estimated the push share differently (about 16.7%, 22.7% and 31.8% of critical-plus-important weight). Every estimate is well below the 0.50 push threshold, so the mark is the same either way.
- Unresolved disagreements: none. The single disagreement (C2.9) was resolved against the frozen evidence. For transparency: had C2.9 been `yes`, the placement share would be 16/22 = 72.73% and the score 87 (B+), one point higher, with the same letter allowed by the gates.

## API eligibility
- Qualifying API: yes
- Interface label: none
- API operator: Justa CRM ("REST API v1 # Justa CRM", base URL https://www.justacrm.com/api/v1) [S05 header; S08 info.title "Justa CRM API", servers]. No legal entity is named on any retrieved page (packet Part 3); the site says "Powered by RentScale. Perfected by CLOZR." [S01]
- Access or credential issuer: Justa CRM, self-serve by the account owner in Settings → API keys [S05 "Create keys in Settings → API keys. No sales call required."; S10 "self-serve, account owner"]
- Eligibility basis: a documented public REST API exposing Justa CRM's own leads, contacts, properties, tasks, notes, pipelines, triggers, custom fields, and webhooks [S05 Resources; S08 paths], confirmed live with a Bearer key [T01].

## Context
- Product type: Workflow/CRM
- What the API is for and its core objects and workflows: Justa CRM is a sales CRM for property management companies trying to win new owner clients. The API reads and writes the sales records (leads tied to contacts and properties, sitting on pipeline stages), tasks and notes, and lets an operator fire a stage's published automation from outside (an "API-enabled workflow") and receive signed webhooks when leads change.

## Provider and property-management fit
- What this product is: a sales and business-development CRM built for property management companies, with outbound prospecting tools (FRBO Factory, Stale Listings Lab), deal pages, and training [S01; S03].
- Bank status, when relevant: N-A (no banking or funds functions documented) [S01; S02].
- Who provides any bank account or regulated banking service: N-A.
- What the customer actually receives: a hosted CRM subscription ($280/month base, unlimited doors) with API access included; the product is in early access [S02].
- Property-management fit: PM-specialized. Its central purpose is property-management company growth ("A sales-first platform built specifically for property management companies") [S01; S02].
- Documented PM-specific workflows: FRBO owner prospecting with skip tracing and direct mail [S01; S03]; stale-listing "rental Plan B" outreach [S03]; owner-facing Deal Pages [S03; S24]; rental analysis from a lead [S32]; property merge fields such as {{property.recent_rent}} [S39]. These are sales workflows, not leasing, maintenance, or accounting workflows.
- Trust or fiduciary workflow support, when relevant: N-A (the product does not hold, move, or account for client funds).
- Operational role and dependencies: Justa CRM manages the business-development pipeline only; an operator still needs a separate PMS/accounting system for managed properties, and Justa relies on connected providers (Twilio, Nylas, Lob, HeyGen) for calling, email, mail, and video [S25; S38; S40].

## Coverage classification (fixed before inspection)
- Checklist: Workflow/CRM published list, unchanged; no deviation recorded [packet Part 1, frozen 2026-12-01T16:17:46Z].
- Size (re-added by code): 18 items, total weight 37 (objects 11 items / weight 21 · workflows 2 / 6 · lifecycle actions 5 / 10). Matches the packet's stated totals.
- One missing critical item = 3 ÷ 37 = 8.11% of capability coverage.

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| Records (leads, contacts, properties) | object | critical | 3 | Present: GET/POST and GET/PATCH by id for leads, contacts, properties [S05 Resources; S08 /leads, /contacts, /properties; T01, T13, T14, T25, T26] | 1.0 |
| Automations/triggers | object | critical | 3 | Partial: GET /triggers lists only stages an account owner has API-enabled, and POST /triggers/{key} fires them [S07; S08 /triggers]; the stage workflows themselves (steps, other automations) cannot be read, created, or edited through the API | 0.5 |
| Boards/pipelines | object | important | 2 | Partial (read-only): GET /pipelines with stages [S05; T03]; "pipelines:write is reserved; pipeline lists are read-only today" [S05 Scopes] | 0.5 |
| Custom fields | object | important | 2 | Present: GET /custom-fields definitions; values read and written on leads, contacts, properties with custom_fields:write [S05; S06 v1.2.0–v1.3.0; S08; T12, T17] | 1.0 |
| Tasks/activities | object | important | 2 | Present: GET/POST /tasks, GET/PATCH /tasks/{id} [S05; S08; T15, T27, T29] | 1.0 |
| Users/assignees | object | important | 2 | Partial: assignee_user_id readable on leads and tasks and writable on lead PATCH and trigger POST [S08 Lead/Task, PATCH /leads/{id}, /triggers/{key}; T01, T15]; no users endpoint, so user IDs and names cannot be looked up [S05 Resources] | 0.5 |
| Templates or checklists | object | important | 2 | Absent: templates are configured only in the app [S45]; no API resource [S05; S08] | 0.0 |
| Email and text conversation history | object | important | 2 | Absent: messages appear on the lead timeline in the app [S22] but no messages endpoint exists; communications:send is reserved [S05; S10] | 0.0 |
| Notes/comments | object | optional | 1 | Present: GET/POST /notes [S05; S08; T16, T22] | 1.0 |
| Files | object | optional | 1 | Absent [S05; S08] | 0.0 |
| Reporting/exports | object | optional | 1 | Absent: no reporting or export resource [S05; S08] | 0.0 |
| Create/update records | workflow | critical | 3 | Present: POST/PATCH leads, contacts, properties [S05; S08] | 1.0 |
| Fire and receive triggers | workflow | critical | 3 | Present: fire via POST /triggers/{key} [S07]; receive via signed webhooks (lead.created, lead.updated, lead.stage_changed) [S05 Webhooks, example 2] | 1.0 |
| Move a record through stages or statuses | lifecycle | critical | 3 | Present: PATCH /leads/{id} with stage_id [S05 example 1; S08]; trigger moves an existing lead [S07] | 1.0 |
| Archive or delete a record | lifecycle | important | 2 | Absent: no DELETE or archive for leads, contacts, properties [S05; S08; packet Part 7] | 0.0 |
| Enable or disable an automation | lifecycle | important | 2 | Absent: triggers are enabled only in Settings → Pipelines [S07]; no API operation | 0.0 |
| Complete a task | lifecycle | important | 2 | Present: PATCH /tasks/{id} "Update or complete a task" [S08]; "set completed=true to complete" [S10] | 1.0 |
| Delete notes or files | lifecycle | optional | 1 | Absent: notes have no DELETE [S05; S08] | 0.0 |

## Functional coverage map
- Core objects: records present (3); automations/triggers partial (3); boards/pipelines read-only (2); custom fields present (2); tasks present (2); users/assignees partial (2); templates absent (2); conversation history absent (2); notes present (1); files absent (1); reporting/exports absent (1).
- Primary operational workflows: create/update leads, contacts, properties; fire API-enabled stage workflows; receive lead webhooks; create and complete tasks; add notes.
- Lifecycle actions: stage moves present (3); archive/delete absent (2); enable/disable automation absent (2); complete task present (2); delete notes/files absent (1).

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: 54.76% (11.5 / 21) [Documented + Live-tested] [S05 Resources; S08 paths; T01, T03, T12–T17]
- C1.2 Write coverage: 100% (6 / 6) [Documented] [S05 Resources and examples 1 and 3; S07; S08 POST/PATCH operations]
- C1.3 Lifecycle coverage: 50.00% (5 / 10) [Documented] [S05; S08; S10 "set completed=true"]
- C1.4 Change notification: partial [Documented + Live-tested]. Documented events cover only leads: lead.created, lead.updated, lead.stage_changed [S05 Webhooks example; S07]; no event catalog and no events for contacts, properties, tasks, notes, or automations (packet Part 7). Push covers about 31.8% of critical-plus-important weight (below 0.50). The critical changes can be detected by efficient polling: documented updated_since with updated_at ordering on all list endpoints [S05 "Pagination and incremental sync"], honored live on leads, notes, and contacts [T09–T11, T24, T28].

Gate 2 math: capability coverage = 22.5 / 37 = 60.81% over 37 weight; write coverage 100%; C1.4 partial; critical item scored 0: none; unverified weight: 0%; gate 2 allows: B (coverage is between 0.60 and 0.85); verification coverage = 100% (4 of 4)

What this means for you: you can create and update leads, contacts, and properties, move leads between stages, create and complete tasks, add notes, and kick off a stage's automation from your website, Zapier, or an AI agent. The published documentation shows no way to delete or archive a record, turn an automation on or off, read or send emails and texts, use templates, look up your users, or work with files and reports. Change alerts exist for leads only; for everything else you would check for changes on a schedule.

## Category 2: API Design, Reliability, and Operability (placement)
- C2.1 Modern API conventions: yes [Documented + Live-tested]. Resource-oriented REST with GET/POST/PATCH/DELETE and JSON [S05 Resources; S08]; observed JSON envelopes [T01].
- C2.2 Consistent typing: yes [Documented + Live-tested]. Published schemas type IDs as uuid strings, timestamps as date-time, booleans as booleans [S08 components]; "Numbers stay numbers, booleans stay booleans" [S10]; live reads match (position numeric, has_more boolean, IDs strings) [T03, T01; 6.4]. Live timestamps use a +00:00 offset with 0–6 fractional digits rather than the documented Z/3-digit example [6.4]; both are valid ISO-8601 date-time strings, so this is a formatting difference, not a type change. No core monetary fields exist.
- C2.3 Structured errors: yes [Documented + Live-tested]. Error schema with a stable code enum and message [S05 Errors; S08 Error schema]; observed 401 unauthorized [T30], 403 forbidden [T18–T20], 404 not_found [T31, T32], 422 validation_error [T35, T36]. Note: out-of-range limit=500 and limit=0 were silently accepted [T33, T34] and an undocumented entity=invoice returned 200 with no data [T37]. That is loose input checking, not failures hidden behind success codes.
- C2.4 Duplicate prevention: yes [Documented]. "Consequential writes accept an Idempotency-Key header. Replaying the same key … returns the original response" [S05 Idempotency]; header on POST /leads, PATCH, and POST /triggers/{key} [S08]; idempotency_conflict code [S08].
- C2.5 Graceful handling under load: yes [Documented + Live-tested]. X-RateLimit-Limit/Remaining/Reset on authenticated responses and Retry-After on 429 [S05 Authentication; S10 Conventions]; rate_limited code [S08]. Observed limit 120 per roughly 60-second window on ordinary reads [6.2]. No 429 was triggered.
- C2.6 Pagination for large collections: partial [Documented + Live-tested]. Documented cursor pagination (limit up to 200), stable ordering (updated_at desc, then id), has_more and next_cursor [S05; S10]; full traversal works on leads [T04–T08.3; 6.4]. Observation contradicts the documentation for notes: with 25 notes, limit=1 and limit=2 return has_more=true with next_cursor=null [T16, T23], so a notes collection larger than one page cannot be traversed. Scored on observed behavior.
- C2.7 Bulk or incremental export: partial [Documented + Live-tested]. There is no bulk or export endpoint. Incremental sync uses updated_since plus cursors [S05; T09–T11], but list responses leave out custom_fields, which need one GET per record [T07.1 vs T12], and notes cannot be paged past the first page [T16, T23].
- C2.8 Webhook security and delivery reliability: yes [Documented]. HMAC-SHA256 signature over timestamp and raw body (X-Justa-Signature, X-Justa-Timestamp); retries with exponential backoff up to 8 attempts; "Treat deliveries as at-least-once and dedupe on payload id" [S05 Webhooks and example 2; S10 Webhooks].
- C2.9 Concurrency and conflict control: partial (resolved; runs split 2–1, see "Grading runs") [Documented + Live-tested]. ETag/If-Match with 412 precondition_failed on leads, contacts, and properties [S05 Idempotency; S06 v1.3.0; S08]; ETags observed on those GETs [T12, T25, T26]. Tasks, a core Workflow/CRM object, have no ETag [T27] and task PATCH has no If-Match [S08], so the mechanism covers only some core resources. Enforcement was not tested because it needs a write.
- C2.10 Versioning and backward compatibility: partial [Documented + Live-tested]. Path version /api/v1 and an X-API-Version header [S05; observed 6.2]; additive versus breaking changes defined [S06]; dated changelog where deprecations are announced [S06; S11]; no "with or without notice" terms found (no terms pages exist, Part 3). Missing element: the notice period is "at least 90 days" [S06; S10], below the required 6 months.
- C2.11 Request traceability: yes [Documented + Live-tested]. "Every JSON response includes X-Request-Id" [S05; S10]; present and unique on all 38 API responses, including errors, and a client-supplied ID is echoed [6.2; T01].
- C2.12 Service availability and status transparency: partial [Documented]. A public status page shows component health and incident history [S11], but no uptime percentage or SLA was found on any page [packet Part 7].

Checks earned: 9.5 of 12 applicable; verification coverage = 100% (12 of 12)
What this means for you: the API behaves predictably. Errors are clear, retries won't create duplicates, rate limits are visible, every call has a trace ID, and lead and contact edits can't silently overwrite each other. Weak spots: notes don't page correctly past the first page, there's no bulk export, tasks lack overwrite protection, the promised notice before breaking changes is only 90 days, and there's no published uptime figure.

## Category 3: Access Control and Safe Automation (placement)
- C3.1 Read-only credentials: yes [Documented + Live-tested]. "Keys can be read-only, read/write, or custom" [S05 Scopes]; the read-only key read records [T01] and was refused on /webhooks and /triggers [T18, T19].
- C3.2 Scoped credentials: yes [Documented + Live-tested]. Per-resource read/write scopes plus webhooks:manage, automations:run, and custom_fields:* on custom keys [S05 Scopes; S10]; enforcement observed: the read/write key could read /webhooks [T21] but not /triggers [T20].
- C3.3 Multiple keys: yes [Documented]. "Prefer a dedicated key per integration so you can revoke one without breaking the rest" [S07 Credentials]; the tester held two distinct keys [packet header].
- C3.4 Rotation and revocation: yes [Documented]. "Scoped API keys with rotate/revoke in Settings → API keys" [S06 v1.0.0]; self-serve by the account owner [S10].
- C3.5 Test environment and isolation: no [Documented]. No sandbox, test mode, or test-account material in any source after discovery and verification searches [packet Part 5; Part 7]. Keys use the justa_live_ prefix only [S05].
- C3.6 Delegated access: no [Documented]. No OAuth or delegated-authorization flow is documented [packet Part 5; Part 7]; access is by static Bearer key only [S05]; there is no MCP server [S05; S10].

Checks earned: 4 of 6 applicable; verification coverage = 100% (6 of 6)
What this means for you: you can give each tool or AI agent its own narrowly scoped key, including read-only, and revoke or rotate it yourself. The published documentation shows no test sandbox, so building means working against live data, and no "Sign in with Justa" style connection for third-party apps.

## Category 4: Documentation and AI-Agent Readiness (placement)
- C4.1 Complete self-serve reference: partial [Documented]. A public reference covers auth, scopes, errors, pagination, idempotency, and webhooks, with worked request and response examples for lead GET/PATCH, webhook creation, and trigger firing [S05]. Missing: worked examples and request-body definitions for creating or updating contacts, properties, tasks, and notes [S05; S08, where those operations have no request schema]; no webhook event catalog or payload definition [packet Part 7]; task completion is described only in S10.
- C4.2 Reliable machine-consumable integration path: partial [Documented]. An OpenAPI 3.1 spec is published [S08], but only /leads has full parameter, request, and response schemas. Contacts, properties, tasks, notes, pipelines, and webhooks operations mostly carry one-line response descriptions with no body schemas or list parameters [S08; packet Part 7], so generated clients would need substantial manual correction. No SDK (GitHub/npm/PyPI checks, Part 2) and no MCP server [S05; S10].
- C4.3 AI-readable documentation: partial [Documented]. /llms.txt indexes the API docs [S09], and /llms-full.txt is an API-specific guide for coding agents covering endpoints, scopes, conventions, errors, pagination, and webhooks [S10]. It is short (3,024 bytes) and omits request-body fields for most writes (for example the required pipeline_id and stage_id on lead creation, documented only in S08), so it covers only part of the API's parameters.
- C4.4 Kept current: partial [Documented]. A dated API changelog with versioned entries v1.0.0–v1.3.0 exists and is linked from the reference [S06]. But all entries share one date (2026-11-17), and the OpenAPI spec reports version 1.3.1 [S08], which the changelog does not record. The change record is thin and incomplete.
- AI agent path: none found (no MCP server: "MCP support is planned and not available yet" [S05]; "MCP is planned and not available yet" [S10]; no MCP Registry listing, Part 2), plus an OpenAPI 3.1 spec [S08] and llms.txt / llms-full.txt [S09, S10]; no SDKs. MCP standard version checked: N-A.

Checks earned: 2 of 4 applicable; verification coverage = 100% (4 of 4)
What this means for you: the main API page is clear, and an AI coding tool can start from llms.txt and the OpenAPI file. For anything beyond leads, though, the documentation and spec leave out field-level details. Most product help pages are still "coming soon" outlines.

## Category 5: Accessibility and Cost (gate 1)
- C5.1 Self-serve API key: yes [Documented]. "Create keys in Settings → API keys. No sales call required." [S05]; "self-serve, account owner" [S10].
- C5.2 Not commercially gated: yes [Documented]. "Full API access at no additional cost" on the base plan; "No API access fees"; "API access is included with every subscription. No upgrades." [S02]; a free tier "Coming in 2027" also includes API access [S02]. Paid usage credits cover direct mail and skip tracing, not API access [S02].

Gate 1 allows: A (both C5.1 and C5.2 yes); verification coverage = 100% (2 of 2)
What this means for you: any paying Justa CRM account gets the full API and can create its own keys with no sales call or extra fee. Getting an account still means joining the early-access program through RentScale [S02; S15].

## Grade
- Gate 1, open access: allows A (C5.1 yes, C5.2 yes)
- Gate 2, documented capability: allows B (capability coverage 60.81%; write coverage 100%; C1.4 partial; no critical item at 0)
- Letter from the gates: B; binding gate: gate 2
- Placement share: 15.5 of 22 Category 2–4 checks = 70.45% (Cat 2 9.5/12, Cat 3 4/6, Cat 4 2/4)
- Score math: 80 + round(9 × 0.704545) = 80 + round(6.3409) = 86 (B)
- Score calculation (recomputed by code from the resolved marks):
  ```
  capability: 22.5/37 = 60.8108%
  C1.1 objects: 11.5/21 = 54.7619%
  C1.2 writes: 6/6 = 100.0000%
  C1.3 lifecycle: 5/10 = 50.0000%
  C2.9=partial (resolved): share 15.5/22=0.704545; 80+round(6.3409)=86
  C2.9=yes (Run 3 alternative): share 16.0/22=0.727273; 80+round(6.5455)=87
  ```
- Official MCP server (one-step bump): no (MCP "planned and not available yet" [S05; S10]); not applied
- Published numeric score: 86 / 100
- Letter grade: B
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28 of 28; no group Unable to verify; unverified checklist weight 0% ≤ 30%; overall ≥ 80%)
- Partial-result flag: no. The grade is fully verified (28 of 28 checks, 0% unverified weight). Sensitivity note: capability coverage (60.81%) clears the 60% B line by only 0.81 points. All three runs scored every checklist row identically, but a single half-point drop on one row would change the letter. For example, Users/assignees at 0.0 instead of 0.5 gives 58.11%, which drops gate 2 to C and the score to 76 (C). Adding any one missing important capability to the API (for example a users endpoint, record archive/delete, or automation enable/disable) would move coverage clearly above the line.
- Unresolved evaluator disagreements: none (one disagreement, C2.9, resolved; see "Grading runs")

## Good for / Not built for
- Good for: syncing leads, contacts, and properties to or from other tools; pushing website or Zapier leads into a pipeline stage and starting its follow-up automation; creating and completing tasks; reacting to lead changes through signed webhooks; giving AI agents narrowly scoped keys.
- Not built for: reading or sending emails and texts, managing templates, deleting or archiving records, turning automations on or off, looking up users, handling files or reports, or testing in a sandbox (none of these is in the published documentation).

## Bottom line for a property manager
Through Justa CRM's API you can build tools that feed new owner leads into your sales pipeline, move them through stages, kick off the follow-up sequences you already set up in Justa, and keep contacts, properties, tasks, and notes in sync with your other systems, all with self-serve, narrowly scoped keys at no extra cost. The biggest strength is a clean, predictable design: clear errors, duplicate-safe retries, signed webhooks, visible rate limits, and trace IDs. The biggest limitation is reach. The published documentation shows no way to work with email and text history, templates, users, files, or reports, to delete or archive records, or to switch automations on and off, and change alerts cover leads only. Justa CRM is a business-development CRM for winning management clients, not a bank, PMS, or accounting system. You would still need your property management software for the properties you actually manage.
