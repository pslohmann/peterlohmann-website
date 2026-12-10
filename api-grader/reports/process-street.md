# API Report Card: Process Street Public API v1.1 and MCP Server

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) at high effort
- Date run: 2026-11-30 (three grading runs plus reconciliation)
- Provisional evidence-packet version or ID: PS-EVID-2026-11-27-v0
- Final evidence-packet version or ID: PS-EVID-2026-11-27-v1 (frozen 2026-11-27)
- Evidence-discovery mode: supplied final packet. The grading runs did no discovery, added no sources and made no API calls.
- Evidence tier: baseline verified
- Credential: one organization API key, used for read calls only. The tester session could not see the key's role or permissions.
- Minimum live-test battery: complete (steps 1–5, packet Section 9)
- Live tests performed:
  - T1: authenticate (`GET /test-auth`)
  - T2: read and page through `GET /workflow-runs/list` (30 pages, 600 unique rows), plus a read of `GET /workflows`
  - T3a/T3b: incremental `updatedDateFrom/To` queries
  - T3c: `status` filter
  - T4a–T4e: deliberate errors (404; two kinds of 400; 401 with a wrong key; 401 with no key)
  - T5: rate-limit and request-ID headers, observed on every response
  - M1–M3: MCP `initialize`, `notifications/initialized` and `tools/list`. No tool was invoked.
- Documentation-graded checks:
  - The write-path checks: C1.2, C1.3, C2.4, C2.8, C2.9
  - Also: C1.4 push coverage, C2.2, C2.10, C2.12, all of Category 3, all of Category 4, and all of Category 5
- Checks applicable: 28 of 28. No check is N-A or unverified.

## Final evidence packet manifest
- S01 https://www.process.st/ (navigation) [Documented]
- S02 https://www.process.st/help/docs/process-street-api/ [Documented]
- S03 https://public-api.process.st/api/v1.1/docs/openapi.json (OpenAPI 3.1.0, 110 paths, 201 operations; YAML at …/docs.yaml; rendered reference via developer.process.st) [Documented]
- S04 https://www.process.st/help/docs/mcp-server/ [Documented]
- S05 https://www.process.st/help/docs/webhooks/ [Documented]
- S06 https://www.process.st/help/docs/webhook-triggers/ [Documented]
- S07 https://www.process.st/help/docs/automations/ [Documented]
- S08 https://www.process.st/pricing/ [Documented]
- S09 https://www.process.st/help/docs/restricted-api-keys/ [Documented]
- S10 https://www.process.st/terms/ [Documented]
- S11 https://www.process.st/help/docs/code-task-versus-api/ [Documented; context only]
- S12 https://www.process.st/industries/property-management/ [Documented]
- S13 https://www.process.st/llms.txt [Documented]
- S14 https://www.process.st/enterprise/ [Documented]
- S15 https://status.process.st/ [Documented]
- S16 https://status.process.st/history.rss [Documented]
- S17 https://www.process.st/help/blog/ (Release Blog and its RSS feed) [Documented]
- S18 https://www.process.st/help/api/ (Feb 2022 post) [Documented]
- S19 https://www.process.st/help/105-new-api-and-mcp-endpoints-build-and-automate-pretty-much-anything-in-process-street/ (May 2026) [Documented]
- S20 https://github.com/process-street and https://github.com/process-street/process-street-mcp [Documented]
- S21 https://registry.modelcontextprotocol.io/v0/servers?search=io.github.process-street [Documented]
- S22 https://www.process.st/help/kb/integrations/ [Documented]
- S23 Web search, used only to locate pages; not evidence
- T1–T5 and M1–M3: live observations, 2026-11-27 17:35:40–17:38:17 UTC [Live-tested]
- Standard locations checked (packet Section 4, 2026-11-27):
  - On www.process.st:
    - `/llms.txt`: 200, but it is an SEO site index with no API content.
    - `/sitemap.xml`: 200.
    - 404 (not found): `/llms-full.txt`, `/openapi.json`, `/openapi.yaml`, `/swagger.json`, `/changelog`, `/release-notes`, `/releases/`, `/.well-known/mcp.json`.
    - Release notes live at /help/blog/ instead.
  - On developer.process.st: every path redirects to the reference shell.
  - On public-api.process.st:
    - Host root paths: 403.
    - `/api/v1.1/docs/openapi.json` and `docs.yaml`: 200.
    - Other docs paths: 401.
  - status.process.st: 200 (Atlassian Statuspage), with a history RSS feed of 25 incidents.
  - MCP page: 200. Protocol 2025-06-18 was negotiated live.

## Evidence-amendment log
The tester recorded the controlled verification pass in the frozen packet. No grading run added anything.
- A1 (C2.8, C1.4): the retry note was found on S05 ("maximum of 3 tries"). No signature material was found.
- A2 (C2.10, C4.4): no versioning or deprecation policy was found. S18 was added.
- A3 (C3.5): no sandbox was found. S19 was added ("All endpoints are available to all plans").
- A4 (C2.12): no SLA or uptime commitment was found.
- A5 (C3.1, C3.2): no read-only key type is documented. Only S09 applies.
- A6 (coverage row 8): no e-mail or SMS history endpoint was found.
- A7 (C4.3): no API-specific llms.txt, Markdown corpus or docs-search MCP was found.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-27
- Runs 1–3: all on 2026-11-30, run at the same time as three separate subagents. Each received only this methodology and the frozen packet, with no vendor-specific guidance.
- Check-level agreement: **28 of 28 checks unanimous.**
  - All three runs gave identical marks on C1.4 and on every Category 2–5 check.
  - All three runs reached the same gates, placement share (14 / 22), pre-MCP score (86 B) and published grade (87 B+).
- Coverage-map rows: 17 of 18 unanimous. One row differed:

| Item | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| Users/assignees (coverage row 6, important, weight 2; feeds C1.1 and gate 2) | 1.0 | 0.5 | 1.0 | **0.5** | All three runs agree on the facts. Users can be listed (with Active/Inactive status) and assigned or unassigned on runs and tasks. The spec has no endpoint to create, invite or deactivate a user [S03 §6.1, §6.2; packet Section 2 row 6]. The rubric scores 0.5 when an item is "missing a non-critical operation," and user provisioning is such an operation. The user record itself is read-only through the API. |
| C1.1 Object coverage (follows from the row above) | 83.33% | 78.57% | 83.33% | **78.57%** | Follows the row resolution. |

- Context-only difference (no score effect): run 2 labeled property-management fit "general-purpose"; runs 1 and 3 labeled it "dedicated PM offering". Resolved: **dedicated PM offering**. S12 is a dedicated first-party property-management industry page. It documents PM-specific workflows (tenant onboarding/move-in, maintenance and work orders with approvals, lease management and renewals) and PM templates, which matches the methodology's definition. Run 2's point stands as a caveat: these are workflow templates, and the API has no PM-specific objects and no documented PMS integration.
- Unresolved disagreements: none.
  - If the Users/assignees row were scored 1.0 (runs 1 and 3), capability coverage would be 87.84% instead of 85.14%, and C1.1 would be 83.33% instead of 78.57%.
  - Gate 2 still allows A, the letter from the gates is still B, and the published score is still **87 (B+)**.

## API eligibility
- Qualifying API: yes
- Interface label: none (a public REST API exists alongside the MCP server)
- API operator: Process Street [S03 info "Process Street Public API" v1.1; S02; S20; S21]
- Access or credential issuer: Process Street. Organization admins generate keys on the API Keys page (app.process.st/organizations/manage/api-keys) [S02 "Generating an API key"; S03 info "Authentication"]
- Eligibility basis: a public OpenAPI 3.1 document describes a REST API at `https://public-api.process.st/api/v1.1` that exposes Process Street workflows, runs, tasks, data sets and more [S03]. The supplied key authenticated (T1, HTTP 200) and read workflow runs and workflows (T2) [Live-tested].

## Context
- Product type: Workflow/CRM
- What the API is for and its core objects and workflows: Process Street is checklist and workflow software. Through the API, an operator can:
  - start and update workflow runs (instances of checklist templates)
  - fill form fields
  - complete and assign tasks
  - manage data set records
  - wire up triggers: outgoing webhooks, incoming webhooks and schedules

  Its core objects are records (workflow runs and data set records), automations/triggers, templates (workflows), tasks, form fields and users.

## Provider and property-management fit
- What this product is: a general workflow and checklist platform, marketed as a "Compliance Operations Platform," for running repeatable processes with tasks, approvals, forms and data sets [S13 title; S02; S03 info].
- Bank status, when relevant: N-A (it does not hold or move funds)
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: workflow software (templates, runs, tasks, forms, data sets) plus an API and a hosted MCP server to operate it [S02; S04].
- Property-management fit: dedicated PM offering [S12]. (Run 2 alternative: general-purpose. See "Grading runs.")
- Documented PM-specific workflows [S12]:
  - tenant onboarding/move-in workflow
  - maintenance and work-order tracking with approvals
  - lease management and renewal triggers
  - templates "Property management work order template", "Yardi resident screening process" and "Property condition assessment"

  These are workflow templates. No PM-system integration through the public API is documented [S12 note].
- Trust or fiduciary workflow support, when relevant: N-A. The product does not hold, move or account for funds.
- Operational role and dependencies: a process and checklist layer that sits beside the operator's PMS. Leases, ledgers, tenants and money stay in the PMS. The operator connects the two through this API, webhooks, or tools like Zapier.

## Coverage classification (fixed before inspection)
- Checklist: the Workflow/CRM published list, used as written. No deviation was recorded [packet Section 2].
- Size: 18 items, 37 total weight. Objects: 11 items, weight 21. Workflows: 2 items, weight 6. Lifecycle actions: 5 items, weight 10. Weights were re-added from the item rows by code and match the packet's stated totals.
- One missing critical item = 3 / 37 = 8.11% of capability coverage.

| Item | Kind | Class | Weight | Present / partial / alert-only / absent | Score |
|---|---|---|---|---|---|
| Records | object | critical | 3 | Present: workflow runs create/read/update/delete/undelete; form field values read/write; data set records CRUD + CSV import [S03 §6.1, §6.3] | 1.0 |
| Automations/triggers | object | critical | 3 | Present: outgoing webhooks CRUD; workflow and data-set incoming webhooks CRUD; scheduled workflows CRUD; logic, assignment and due-date rules on revisions [S03 §6.1, §6.4]. Limitation: the in-app integration "Automations" (Salesforce, Jira, DocuSign…) appear in `exclusions` and have no endpoint [S03 §6.5; S07] | 1.0 |
| Boards/pipelines | object | important | 2 | Partial: no board or pipeline object. The nearest surfaces are data set saved views (CRUD) and run/task status sequences [S03 §6.1] | 0.5 |
| Custom fields | object | important | 2 | Present: form fields read; values batch-written; task widgets CRUD on draft revisions; data set columns [S03 §6.1, §6.3] | 1.0 |
| Tasks/activities | object | important | 2 | Present: run tasks read/update; assign/unassign; one-off tasks CRUD + complete/uncomplete; My Work [S03 §6.1, §6.3] | 1.0 |
| Users/assignees | object | important | 2 | Partial: `GET /users` (Active/Inactive) and assign/unassign on runs and tasks by e-mail. No endpoint to create, invite or deactivate a user, which is a missing non-critical operation [S03 §6.1, §6.2] | 0.5 |
| Templates or checklists | object | important | 2 | Present: workflows CRUD; duplicate; revisions create/update/publish; definition read; forms and pages [S03 §6.1] | 1.0 |
| Email and text conversation history | object | important | 2 | Absent: no endpoint [S03 inventory; A6] | 0.0 |
| Notes/comments | object | optional | 1 | Present: comments CRUD [S03 §6.1, §6.3] | 1.0 |
| Files | object | optional | 1 | Present: attachments list/upload/delete; files CRUD + revisions; form-field uploads [S03 §6.1] | 1.0 |
| Reporting/exports | object | optional | 1 | Partial: page Markdown export, `GET /work/stats` and `GET /search` only. No reporting export endpoint; data sync and BI are listed as Custom on pricing [S03 §6.1; S08; S18] | 0.5 |
| Create/update records | workflow | critical | 3 | Present: `POST /workflow-runs`, `PUT /workflow-runs/{id}`, `POST …/form-fields`, data set record POST/PUT, CSV import Append/Upsert/Sync [S03 §6.3] | 1.0 |
| Fire and receive triggers | workflow | critical | 3 | Present. Receive: outgoing webhooks (11 trigger values, managed through the API). Fire: create a run, incoming webhooks, scheduled workflows [S03 §6.4; S05; S06] | 1.0 |
| Move a record through stages or statuses | lifecycle | critical | 3 | Present: run status Active/Completed/Archived with 412 transition rules; task status; approvals Approved/Rejected [S03 §6.3] | 1.0 |
| Archive or delete a record | lifecycle | important | 2 | Present: run `Archived` status; `DELETE /workflow-runs/{id}` + undelete; `DELETE` data set record [S03 §6.3] | 1.0 |
| Enable or disable an automation | lifecycle | important | 2 | Partial: only incoming webhooks take an Active/Disabled `status` on update. Outgoing webhook and scheduled workflow update bodies have no enable field, and app automations are UI-only [S03 §6.4; S07] | 0.5 |
| Complete a task | lifecycle | important | 2 | Present: `PUT …/tasks/{taskId}` status Completed; `POST /work/tasks/{id}/complete` [S03 §6.3] | 1.0 |
| Delete notes or files | lifecycle | optional | 1 | Present: `DELETE /comments/{id}`, `/attachments/{id}`, `/files/{id}`, and form-field upload deletes [S03 §6.1, §6.3] | 1.0 |

## Functional coverage map
- Core objects:
  - Present: records (critical, 3); automations/triggers (critical, 3); custom fields (important, 2); tasks (important, 2); templates (important, 2); notes (optional, 1); files (optional, 1)
  - Partial: boards/pipelines (important, 2); users/assignees (important, 2), read and assign only; reporting/exports (optional, 1)
  - Absent: e-mail/text history (important, 2)
- Primary operational workflows: create/update records (critical, 3, present); fire and receive triggers (critical, 3, present)
- Lifecycle actions:
  - Present: move through statuses (critical, 3); archive/delete (important, 2); complete a task (important, 2); delete notes/files (optional, 1)
  - Partial: enable/disable an automation (important, 2)

## Category 1: Functional Coverage and Usefulness (gate 2)
- **C1.1 Object coverage: 78.57%** (16.5 / 21) [Documented; Live-tested for run and workflow reads] [S03 §6.1–6.4; T2, T2w]
- **C1.2 Write coverage: 100%** (6 / 6; both workflow rows write or act) [Documented]
  - S03 §6.3: `createWorkflowRun`, `updateWorkflowRun`, `batchUpdateFormFieldValues`, `createDataSetRecord`
  - S03 §6.4: `createWebhook`, `createWorkflowIncomingWebhook`, `createScheduledWorkflow`
- **C1.3 Lifecycle coverage: 90.0%** (9 / 10) [Documented]
  - S03 §6.3: `updateWorkflowRun` 412 rules, `deleteWorkflowRun`, `undeleteWorkflowRun`, `updateTask`, `completeOneOffTask`, `deleteComment`, `deleteAttachment`
  - S03 §6.4: `updateWorkflowIncomingWebhook` status
- **C1.4 Change notification: partial** [Documented; Live-tested polling]
  - Push events: the API `triggers` enum has 11 values (TaskChecked, TaskUnchecked, TaskCheckedUnchecked, TaskReady, WorkflowRunCreated, WorkflowRunCompleted, DataSetRecordCreated/Updated/Deleted, CommentCreated, AttachmentCreated) [S03 §6.4; S05].
  - What they cover: run creation and completion, task checks, and data set record changes.
  - What they miss: run archive, delete and reactivate; form-field value edits; template or automation changes; user changes.
  - Push coverage of critical-plus-important state changes is about 38% weighted, below the 0.85 needed for yes.
  - The critical changes can still be detected by combining those events with documented incremental polling: `GET /workflow-runs/list?updatedDateFrom=…&updatedDateTo=…` plus the `status` filter. Both were honored live (T3a, T3c).
  - Limitation: the updated-since bound covers the run audit timestamp only, "not every task or form-field change", and is "not a … deletion/change feed" [S03 §6.2].

Gate 2 math (computed with code):
- Capability coverage = 31.5 / 37 = 85.14% over 37 weight.
- Write coverage: 100%.
- C1.4: partial.
- Critical item scored 0: none.
- Unverified weight: 0%.
- Gate 2 allows: **A**.
- Verification coverage = 4/4 = 100%.

What this means for you: almost everything you would run in Process Street can be created, changed, completed, archived and deleted through the API. That includes checklist runs, form answers, tasks, approvals, data set rows, comments, files, and the triggers that start runs. The published documentation shows these gaps:
- no e-mail or text history
- no board-style pipeline object
- no way to add or deactivate users
- limited reporting export
- only partial on/off control of automations

Webhooks tell you when runs start or finish, when tasks are checked, and when data set rows change. They don't cover every change, so some syncs need periodic polling.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes** [Documented; Live-tested]. S03 info: "organized around REST… resource-oriented URLs… standard HTTP response codes, authentication, and verbs". JSON GETs were observed (T1–T4).
- **C2.2 Consistent typing: yes** [Documented; Live-tested].
  - Every `id` is typed string; booleans are typed boolean; timestamps are ISO-8601 UTC [S03 §6.7].
  - The API has no monetary fields.
  - Live reads match: string IDs, `shared: false`, ISO timestamps (T2, T2w, T3).
- **C2.3 Structured errors: partial** [Live-tested; Documented].
  - The spec's ErrorInfo documents `error`, an `errorCode` enum, `requestId` and `details` [S03 §6.0, §6.0b].
  - Every observed error carried only `{"error": "<message>"}`, with no `errorCode` and no `requestId`: T4a 404, T4b 400, T4c 401, T4d 401, T4e 400 (packet §8).
  - HTTP statuses and messages were correct and usable. Evidence parity applied: scored on observed behavior.
- **C2.4 Duplicate prevention: partial** [Documented].
  - Covered: PUT and DELETE are documented as idempotent. CSV import Upsert/Sync with a key, and data-set incoming webhooks with `keyColumn`, upsert instead of duplicating [S03 §6.0 "Idempotency and retries", §6.3, §6.4].
  - Limitation: `referenceId` for `createWorkflowRun` is described in the info text but is absent from the `CreateWorkflowRunRequest` schema (packet §8).
  - Limitation: "POST is generally not safe to blindly retry," and there is no key for creating data set records, one-off tasks or comments.
- **C2.5 Graceful handling under load: yes** [Documented; Live-tested].
  - Documented: a 429 with `Retry-After` in integer seconds [S03 §6.0 "Rate limits", §6.0b 429].
  - Observed: `X-Api-Key-Rate-Limit-Limit/Remaining/Reset` and `X-Ip-Rate-Limit-*` headers on ordinary reads, decrementing per call (T1, T2, T5).
  - These headers are not described in the spec. No 429 was provoked.
- **C2.6 Pagination for large collections: yes** [Documented; Live-tested].
  - Documented: a cursor `_` with a `links[].name == "next"` entry [S03 §6.0 "Pagination"], and stable ordering, "sorted by creation date (newest first)" [S03 §6.2].
  - Live walk: 30 pages, 600 rows, 600 unique IDs, non-increasing createdDate, with `next` present throughout (T2).
- **C2.7 Bulk or incremental export: partial** [Documented; Live-tested].
  - Documented incremental sync with `updatedDateFrom/To` plus pagination on `GET /workflow-runs/list`, honored live (T3a).
  - There is no dedicated bulk or export path.
  - The updated-since filter exists only for workflow runs, so other resources and form-field values need per-resource reads [S03 §6.2].
- **C2.8 Webhook security and delivery reliability: partial** [Documented].
  - Retry is documented: "we will attempt to send the webhook again, for a maximum of 3 tries" [S05].
  - There is no signature, shared secret or verification procedure, and no replay or idempotency guidance for consumers [S05 note; A1].
- **C2.9 Concurrency and conflict control: no** [Documented].
  - The spec has no ETag, If-Match, If-Unmodified-Since or version precondition.
  - `baseVersion` from `getWorkflowDefinition` is not accepted by any update operation, and PUT replaces all values.
  - 409 covers business-state or concurrent-request conflicts, not stale-write rejection [S03 §6.7, §6.5, §6.3].
- **C2.10 Versioning and backward compatibility: partial** [Documented].
  - Present: an explicit path version `/api/v1.1` and `info.version` "1.1" [S03 §6.0a, §6.7].
  - Missing: a definition of breaking changes; a deprecation notice of at least 6 months; a deprecation signal (no Deprecation/Sunset headers or `deprecated` flags).
  - The Terms allow modifying the Service "at any time… without notice" [S10; A2].
- **C2.11 Request traceability: partial** [Live-tested; Documented].
  - Every keyed response carried a unique `x-process-street-request-id` (T1–T5), but that header is undocumented.
  - The documented support identifier, the `requestId` error-body field, did not appear on any observed error (packet §8).
- **C2.12 Service availability and status transparency: partial** [Documented].
  - Present: a public status page with a "Process Street APIs" component, a past-incidents list, an Incident History link, and an RSS history of 25 incidents [S15; S16].
  - Missing: no uptime percentage or SLA was found [S15; A4].

Checks earned: 7.5 of 12 applicable; verification coverage = 12/12 = 100%

What this means for you: the API is clean, modern REST with predictable types, reliable paging and visible rate-limit counters, so it is easy for a developer or AI agent to build on. Its weak spots:
- The error codes promised in the docs did not appear in practice.
- Webhooks are not signed, so anyone who learns your webhook address could send fake events.
- The published documentation shows nothing that stops two tools from overwriting each other's edits.
- There is no written promise about how long old versions keep working.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: no** [Documented]. Keys carry "the permissions of the user that created it," and new API key users default to Admin [S03 info; S09]. Restricted keys can be given a role and per-resource permissions, but no read-only key type or read-only role is documented [S09; A5].
- **C3.2 Scoped credentials: yes** [Documented]. Restricted API keys "scope an API key user's access to specific resources — workflows, pages, forms, files, data sets, folders, or saved views", with an assignable role [S09]. Enterprise-only; that is recorded under C5.2.
- **C3.3 Multiple keys: yes** [Documented]. "Click New API Key… default name, such as API Key #2" [S02]. Each key has its own API key user [S09].
- **C3.4 Rotation and revocation: yes** [Documented]. Self-serve "regenerate button… replaces the old key with a new one" [S02; S09]. OAuth apps can be disconnected self-serve [S04].
- **C3.5 Test environment and isolation: no** [Documented]. No sandbox, test mode or test account was found after controlled verification [A3]. The 14-day Pro trial [S08] is not an isolated test environment.
- **C3.6 Delegated access: yes** [Documented].
  - The hosted official MCP server signs in with OAuth and Dynamic Client Registration.
  - The authorization screen shows the requesting app, "the permissions (scopes) it needs", and the organization.
  - Grants can be reviewed and revoked under Profile → Apps → Disconnect [S04; S20 README].
  - Available on all plans [S04].

Checks earned: 4 of 6 applicable; verification coverage = 6/6 = 100%

What this means for you: you can make a separate key for each tool, rotate keys yourself, and connect AI tools like Claude or ChatGPT by signing in instead of pasting a master key. The limits:
- A standard key acts as an Admin.
- Limiting a key to specific workflows or data sets needs the Enterprise plan.
- The published documentation shows no true read-only key.
- There is no sandbox, so testing happens against your live account.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial** [Documented].
  - Present: a public, complete OpenAPI 3.1 reference (110 paths, 201 operations) with auth instructions, parameters and schemas, and named request examples on 61 of the 75 operations that take a body [S03; §6.7].
  - Limitation: only 2 of 201 operations carry a worked response example. Other response bodies are documented by schema and property-level examples only [S03 §6.7].
- **C4.2 Reliable machine-consumable integration path: yes** [Documented]. Two mechanisms, either sufficient on its own:
  - a published OpenAPI 3.1 spec (JSON and YAML) suitable for code and tool generation [S03; Section 4]
  - an official, operations-capable MCP server with 188 tools, including create, update and delete [S04; S21; M3]

  No official SDK was found [packet Section 3].
- **C4.3 AI-readable documentation: no** [Documented].
  - www `/llms.txt` is an SEO-plugin site index with no endpoint, parameter, auth or error content [S13].
  - `/llms-full.txt` returns 404.
  - No API Markdown corpus or docs-search MCP was found [Section 4; A7].
  - The OpenAPI spec is credited in C4.2, not here.
- **C4.4 Kept current: yes** [Documented].
  - The Release Blog and its RSS feed carry dated, API/MCP-tagged change notes (2026-11-26, 11-24, 11-17, 11-11), plus the 2026-05-21 "105 New API and MCP Endpoints" post [S17; S19].
  - The API help articles were updated in November 2026 [S02; S04].
- AI agent path: official MCP (read-write), plus a published OpenAPI 3.1 specification. No official SDK. MCP standard version checked: protocol 2025-06-18, negotiated live (registry metadata schema 2025-12-11) [S04; S20; S21; M1].

Checks earned: 2.5 of 4 applicable; verification coverage = 4/4 = 100%

What this means for you: an AI coding tool can load the full OpenAPI file, or connect straight to Process Street's MCP server, and start working. The reference is thorough on requests but light on sample responses, and there is no AI-ready text version of the API docs. Release notes are frequent and current.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes** [Documented]. An organization administrator creates keys on the API Keys page, with no ticket or approval step [S02 "Generating an API key"; S09].
- **C5.2 Not commercially gated: partial** [Documented].
  - Included on all plans: the API ("Available on All plans"; "All endpoints are available to all plans") [S02; S19] and the MCP server [S04].
  - Limitation: call volume is plan-tiered. Startup gets "Public API (50 calls/month)", Pro gets "Custom", and Enterprise gets "Unlimited Public API access" [S08; S14].
  - Limitation: Restricted (scoped) API keys are Enterprise-only [S09].
  - All plans are "Contact sales," with no public prices [S08].

Gate 1 allows: B (C5.1 yes, C5.2 partial); verification coverage = 2/2 = 100%

What this means for you: every plan includes the API, and an admin can make a key in minutes. But the entry plan allows only 50 API calls a month, which is too few for real automation, and scoped keys need Enterprise. Plan on Pro or Enterprise for serious use.

## Grade
- Gate 1, open access: allows **B**. C5.2 is partial because call volume is plan-tiered and scoped keys are Enterprise-only.
- Gate 2, documented capability: allows **A** (capability coverage 85.14%, write coverage 100%, C1.4 partial, no critical item at 0).
- Letter from the gates: B; binding gate: gate 1
- Placement share: 14 of 22 Category 2–4 checks = 63.64% (Category 2: 7.5/12; Category 3: 4/6; Category 4: 2.5/4)
- Score math: 80 + round(9 × 0.636364) = 80 + round(5.727) = 86 (B)
- Official MCP server (one-step bump): yes. `https://mcp.process.st/` is vendor-maintained, listed in the Official MCP Registry, and exposes read and write tools [S04; S20; S21; M1–M3]. After the step: 87 (B+).
- **Published numeric score: 87 / 100**
- **Letter grade: B+**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28/28). No group is Unable to verify; unverified checklist weight is 0% (limit 30%); overall coverage is at least 80%.
- Partial-result flag: no
- Unresolved evaluator disagreements: none (see "Grading runs")

Calculation (code output, reconciled marks):
```
== resolved (Users/assignees 0.5)
object: items 11 weight 21 earned 16.5 coverage 0.785714
workflow: items 2 weight 6 earned 6.0 coverage 1.000000
lifecycle: items 5 weight 10 earned 9.0 coverage 0.900000
total items 18 weight 37 earned 31.5 capability 0.851351; one critical = 0.081081
== alternate (Users/assignees 1.0, runs 1 and 3)
object: items 11 weight 21 earned 17.5 coverage 0.833333
total items 18 weight 37 earned 32.5 capability 0.878378
cat2 7.5/12 cat3 4/6 cat4 2.5/4 share 14.0/22 = 0.636364
resolved: gate2 A, letter from gates B (gate 1 binds)
alternate: gate2 A, letter from gates B (gate 1 binds)
score = 80 + round(9 x 0.636364) = 80 + round(5.727273) = 86 -> B (83-86); MCP step B -> B+ = 87
```

Sensitivity:
- C5.2 is the one check that would move the published grade:
  - At yes, gate 1 would allow A, the score would be 94 (A), and the MCP step would make it 97 (A+).
  - At no, gate 1 would allow only C, the score would be 76 (C), and the MCP step would make it 77 (C+).
- Capability coverage clears the 85% line by 0.14 points. One more important or critical row scored lower would drop gate 2 to B. That would not change the letter, because gate 1 already caps it at B.

## Good for / Not built for
- Good for: starting and tracking checklist runs (move-ins, make-readies, work-order approvals, renewals); completing and assigning tasks; filling form answers; syncing data set rows; letting an AI agent operate workflows through MCP.
- Not built for: holding leases, tenants, ledgers or payments; e-mail and text conversation history; managing users; bulk reporting exports; safe testing in a sandbox.

## Bottom line for a property manager
Process Street's API supports real automations today. Your own tools or an AI agent can:
- start a move-in or work-order checklist
- fill in its fields
- assign and complete tasks
- approve steps
- get a webhook when a run starts or finishes

Its biggest strength is breadth: nearly everything in the app is in a public OpenAPI spec, and in an official MCP server you can connect to Claude or ChatGPT by signing in.

Its biggest limitations are commercial and safety-related:
- The entry plan's 50 calls a month is too small for real use.
- Scoped keys need Enterprise.
- The published documentation shows no read-only key, no sandbox, no webhook signatures, and no protection against one tool overwriting another's edits.

Process Street is not a PMS and not a bank. It does not hold leases, tenants, rent or trust funds, so you would still connect it to your PMS (for example AppFolio, Buildium or Yardi) for it to be part of your operation.
