# API Report Card: LeadSimple, LeadSimple One (REST API and MCP server)

**Published score: 77 / 100. Grade: C+.**

## Run metadata
- Methodology version: 1.2
- Grading model: Claude Opus 5.5 (`claude-opus-5-5`), set to high effort for all three runs.
- Date run: 2026-11-30
- Evidence packets:
  - Provisional: LS-EVP-2026-11-27-P1
  - Final: LS-EVP-2026-11-27-F1, frozen 2026-11-27
- Evidence-discovery mode: supplied final packet. The three grading runs did no discovery, opened no links, and made no API calls.
- Evidence tier: baseline verified
- Credential: one account REST API key. It was used only for read (GET) calls during the evidence session. The packet does not say whether the key is read-only or read-write.
- Minimum live-test battery: complete, steps 1–5 (packet §7.1).
- Live tests performed (L01–L33, 2026-11-27, 17:17–17:19 UTC):
  - Authentication: valid key, wrong key, no key.
  - Paging through properties and pipelines, including past the last page.
  - `updated_since` filtering on properties and on pipeline deals.
  - Sort-order checks.
  - Deliberate errors: 404, 400, 401, and `per_page` set to 0 or 500.
  - Rate-limit, `x-request-id` and ETag headers recorded on every response.
- Documentation-graded checks:
  - The write-path checks: C1.2, C1.3, C2.4, C2.8, C2.9.
  - Also C1.4 (webhook part), C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1, C5.2.
- Checks applicable: 28 of 28. None are N-A and none are unverified.

## Final evidence packet manifest
- **Specification and MCP:**
  - S1: `https://docs.leadsimple.com/`, the rendered Scalar API reference. [Documented]
  - S2: `https://docs.leadsimple.com/openapi.json`. OpenAPI 3.0.0, info.version 1.0.0, 72 operations, SHA-256 `a9e4e21a…b48b`. [Documented]
  - S3: `https://api.leadsimple.com/mcp`, which returns 401 with OAuth resource metadata. [Documented]
  - S4: the OAuth protected-resource metadata and authorization-server metadata (10 scopes, a revocation endpoint, PKCE). [Documented]
- **Help center (training.leadsimple.com):** [Documented]
  - H1: finding and rotating the REST API key.
  - H2: connecting ChatGPT or Claude through MCP.
  - H3: the Zapier key.
  - H4: Zapier rate limits and the 429 example.
  - H5: user permissions.
  - H6: legacy plans.
  - H7 and H8: Zapier.
  - H9: the help-center `llms.txt`.
  - H10: help-center collections and searches.
  - H11: the Settings menu, which lists the REST API under "Custom development". H11 was added during the verification pass.
- **Changelog (product.leadsimple.com):** C1–C7, including C2–C2i. Weekly entries, the latest dated 2026-11-20. [Documented]
- **Vendor site:** [Documented]
  - M1: home page.
  - M2: the One / Platform page.
  - M3: pricing.
  - M4: integrations.
  - M5: AI Engine.
  - M6: Terms of Service, updated 2026-10-06.
  - M7: Acceptable Use Policy.
  - M8: the status page, status.leadsimple.com.
  - M9: the CRM and workflow pages.
  - M10: the Learn lesson on connecting MCP.
- **Live tests:** L01–L33 against `https://api.leadsimple.com/rest`. [Live-tested]
- **Standard locations checked** (packet §2.2, all on 2026-11-27):

  | Location | Result |
  |---|---|
  | `/llms.txt` | Found only on training.leadsimple.com, as a help-center index with no API content |
  | `/llms-full.txt` | 404 everywhere |
  | `/openapi.json` | 200 on docs.leadsimple.com only |
  | `/openapi.yaml`, `/swagger.json` | 404 |
  | `/sitemap.xml` | 200 on www. and training. |
  | Changelog | product.leadsimple.com |
  | Status page | status.leadsimple.com, 200 |
  | `/mcp` | 401 on api.leadsimple.com, with OAuth metadata |
  | `/.well-known/api-catalog` | 404 |
  | developer., developers., api-docs., dev. subdomains | Do not resolve |
  | Official MCP Registry | No listing |
  | GitHub and npm | No API SDK |
- **Gated source:** `app.leadsimple.com/api_docs` requires a login and was not read. No mark depends on it.

## Evidence-amendment log
- The verification pass (V1–V7) ran once on 2026-11-27.
- V2 added H11, which affects C5.2.
- V1 and V3–V7 added no sources.
- No source was removed.
- The three grading runs added no sources.

## Grading runs
- Evidence session: 2026-11-27. The tester did discovery and the verification pass, ran the live battery, and froze the packet.
- Runs 1–3: all on 2026-11-30, run at the same time as three separate subagents.
  - Each run received only the methodology file and the frozen packet, plus its run number.
  - Each run was told to grade once, start no other runs, and use no other files, links or API calls.
  - None received any guidance specific to LeadSimple.
- All three runs reached the same result: **77 / 100, C+**.
- Check-level agreement:
  - Checks: 24 of 28 unanimous.
  - Checklist items: 17 of 18 unanimous.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| Item 9, Notes/comments (optional, 1) | 1.0 | 0.5 | 0.5 | **1.0** | REST can create notes (S2 #22). The official MCP server reads notes on contacts, properties and processes (H2; M2 `list_notes`). Step 0 and the Category 3 MCP note treat the official MCP server as a qualifying interface, graded the same as the API. Runs 1 and 3 also used MCP evidence for C2.4 and C2.9. Create plus read is the set of operations a note needs; deleting notes is scored separately in item 18. |
| C1.1 Object coverage | 66.67% | 64.29% | 64.29% | **66.67%** | Follows from item 9. |
| C2.8 Webhook security and delivery | no | no | partial | **no** | None of the three elements for this check is documented: signatures, a retry policy, or replay guidance (S2-e; V6; packet §8.4). The changelog line C2g ("paused webhooks no longer fire queued retries") shows retries exist but states no schedule, count, or delivery guarantee. That falls short of a documented retry policy. |
| C2.9 Concurrency and conflict control | partial | no | partial | **partial** | The REST API has no conditional writes. The weak ETags are undocumented. But H2 documents that the official MCP server rejects edits to contacts and leads if the record changed since the last read. This is a mechanism on only some core resources, which the methodology defines as partial. |
| C3.2 Scoped credentials | yes | partial | yes | **yes** | REST keys offer only read-only or read-and-write (C3, C4). The methodology grades "a credential used through the vendor's official MCP server ... the same as the API". MCP OAuth tokens are limited by resource and action (S4: `contacts`, `properties`, `workflows`, `tasks`, `communications`, `contacts_write`, `leads_write`, `tasks_write`, `task_completion_write`; H2). That is fine-grained scoping. |

The runs also differed in three totals, each a direct result of the five rows above:

| Total | Run 1 | Run 2 | Run 3 | Final |
|---|---|---|---|---|
| Capability coverage | 58.11% | 56.76% | 56.76% | 58.11% |
| Placement share | 13.0/22 | 12.0/22 | 13.5/22 | 13.0/22 |
| Score before the MCP step | 75 | 75 | 76 | 75 |

- **Unresolved disagreements: none that affect the result.** All eight combinations of the disputed C2.8, C2.9 and C3.2 marks were checked in code. Every one gives a placement score of 75 or 76, which is a C. After the MCP step, every one gives 77 (C+). Item 9 moves capability coverage only between 56.76% and 58.11%, and gate 2 stays a C either way.
- **Sensitivity all three runs flagged, though none disagreed on it:**
  - Items 2 (automations/triggers) and 13 (fire and receive triggers) were scored 0.5 in every run.
  - Scoring either one at 1.0 would lift capability coverage to 62.16% (with item 9 at 1.0). Gate 2 would then allow a B, and the score would be 85 (B), or 87 (B+) after the MCP step.
  - The frozen evidence supports 0.5. The spec has no endpoint that runs, creates, edits, enables or disables an automation, and it does not say whether creating a process or changing a stage starts workflow steps (packet §1.2, items 2 and 13; H2).
  - M2's line "start processes from your own integrations" describes creating a process record. It does not document that an automation fires.

## API eligibility
- Qualifying API: **yes**
- Interface label: none. A public REST API exists alongside an official MCP server.
- API operator: LeadSimple, Inc. [M6 Terms, party; S2 `info.contact`; API host `api.leadsimple.com`]
- Access or credential issuer: LeadSimple.
  - REST keys: account admins create them in Settings → Integrations → REST API [H1; C3; C4].
  - MCP access: goes through LeadSimple's own OAuth server at `app.leadsimple.com` [S4; H2].
- Eligibility basis: a documented bearer-token REST API at `api.leadsimple.com/rest` with 72 operations [S2 §4 S2-a, S2-h], confirmed live [L01, L02]. An official hosted MCP server also exists [S3, S4, H2].

## Context
- Product type: Workflow/CRM
- What the API is for: it reads and writes the CRM and operations records a property manager runs in LeadSimple.
  - Records: deals (leads) in pipelines; processes (operational workflows such as move-ins and renewals); contacts, properties and units.
  - Activity: calls, texts, conversations, tasks, notes, files, and deal reports.
  - Change alerts: webhooks push deal, process, task, call and conversation events.
  - Workflow structure (stages and steps) can be read but not edited.

## Provider and property-management fit
- What this product is: a web-based CRM, workflow-automation, phone/inbox and AI platform for property management businesses. [M6 §1; M3]
- Bank status: N-A. No banking or fund-holding service. [packet §6]
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: software for lead pipelines, operations workflows, phone and inbox, and AI. Data syncs from the operator's accounting system. [M3; M4]
- Property-management fit: **PM-specialized** [M1; M3; M6; M9]
- Documented PM-specific workflows:
  - Owner-lead pipelines [M2; M9]
  - Onboarding, move-in, move-out and renewal processes [M2 nav; H6]
  - Sync of owners, tenants, properties, units, leases, delinquencies and work orders from AppFolio, Buildium, Rentvine, Propertyware and Rent Manager [M4]
- Trust or fiduciary workflow support: not documented. The Unit fields `delinquent_rent` and `amount_receivable` are synced data only. [S2 Unit schema; M4]
- Operational role and dependencies: a CRM and workflow layer. The operator still needs a property accounting system as the system of record. [M3; M4]

## Coverage classification (fixed before inspection)
- Checklist: the published Workflow/CRM list, unchanged. No deviation was recorded. [packet §1.1]
- Size, re-added in code from the item rows (matches the packet's stated totals):

  | Group | Items | Weight |
  |---|---|---|
  | Objects | 11 | 21 |
  | Workflows | 2 | 6 |
  | Lifecycle actions | 5 | 10 |
  | **Total** | **18** | **37** |
- One missing critical item = 3 ÷ 37 = **8.11%** of capability coverage.

| # | Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|---|
| 1 | Records | object | critical | 3 | Present. Deals and processes: list, get, create (POST), update (PUT). Contacts: list, POST, PUT. Properties and units: read and PUT. [S2 #6–8, 16–19, 44–52] | 1.0 |
| 2 | Automations/triggers | object | critical | 3 | Partial. Webhook subscriptions have full create/read/update/delete [S2 #68–72]. Workflows, steps and Autopilot are read-only [S2 #29–31, 40–42]. | 0.5 |
| 3 | Boards/pipelines | object | important | 2 | Read-only. Pipelines, process types, stages, sources and roles can be read, but not created or updated. [S2 #23–43] | 0.5 |
| 4 | Custom fields | object | important | 2 | Partial. Definitions can be read and created, and values can be read. No record write body sets a value. [S2 #13–15; CustomField `key`] | 0.5 |
| 5 | Tasks/activities | object | important | 2 | Partial. Tasks are read-only through REST (GET /tasks). The MCP server can create only a manual to-do [H2]. Calls, texts and notes can be written. [S2 #3–5, 22, 61–65] | 0.5 |
| 6 | Users/assignees | object | important | 2 | Present. Users can be read. Records are assigned through `assignee_id`, `user_id` and `users_in_roles`. [S2 #11, 17, 19, 45, 47, 67] | 1.0 |
| 7 | Templates or checklists | object | important | 2 | Partial. Workflow steps can be read. There are no email or SMS template endpoints. [S2 #31, 42] | 0.5 |
| 8 | Email and text conversation history | object | important | 2 | Partial. Texts and calls can be listed. Conversations show only the first email or text plus a snippet. No endpoint lists the emails in a conversation. MCP reading of communications is temporarily unavailable. [S2 #3, 9, 62, 64; Conversation schema; H2] | 0.5 |
| 9 | Notes/comments | object | optional | 1 | Present. Created through REST (POST /notes); read through the official MCP server. [S2 #22; H2; M2] | 1.0 |
| 10 | Files | object | optional | 1 | Partial. Upload only (POST /uploaded_files). No read. [S2 #66] | 0.5 |
| 11 | Reporting/exports | object | optional | 1 | Present. Seven deal report queries. [S2 #54–60] | 1.0 |
| 12 | Create/update records | workflow | critical | 3 | Present. As in item 1. [S2; M2 POST /rest/deals example] | 1.0 |
| 13 | Fire and receive triggers | workflow | critical | 3 | Partial. Receiving works through 19 webhook events [S2-e; L27]. No documented way to fire an automation. [S2; packet §1.2] | 0.5 |
| 14 | Move a record through stages or statuses | lifecycle | critical | 3 | Present. PUT `stage_id` / `closed_at` on deals and processes; PATCH conversation `status`. [S2 #11, 19, 47] | 1.0 |
| 15 | Archive or delete a record | lifecycle | important | 2 | Absent. The only DELETE in the spec is for webhook subscriptions. [S2; V1] | 0.0 |
| 16 | Enable or disable an automation | lifecycle | important | 2 | Absent. [S2; V1] | 0.0 |
| 17 | Complete a task | lifecycle | important | 2 | Absent. No REST route. MCP task completion is only "coming in a limited pilot". [C7; H2] | 0.0 |
| 18 | Delete notes or files | lifecycle | optional | 1 | Absent. [S2; V1] | 0.0 |

## Functional coverage map
- **Core objects:**
  - Present: records (critical, 3), users/assignees (important, 2), notes (optional, 1), reporting (optional, 1).
  - Partial: automations/triggers (critical, 3), pipelines (important, 2), custom fields (important, 2), tasks/activities (important, 2), templates (important, 2), conversation history (important, 2), files (optional, 1).
  - Absent: none.
- **Primary operational workflows:**
  - Create/update records: present.
  - Fire and receive triggers: partial (receive only).
- **Lifecycle actions:**
  - Present: move through stages (critical, 3).
  - Absent: archive/delete (important, 2), enable/disable automation (important, 2), complete task (important, 2), delete notes/files (optional, 1).

## Category 1: Functional Coverage and Usefulness (gate 2)
- **C1.1 Object coverage: 66.67%** (14.0 of 21) [Documented: S2 §4 S2-a; H2; M2]
- **C1.2 Write coverage: 75.00%** (4.5 of 6) [Documented: S2 #7, 8, 17, 19, 45, 47, 50, 52, 68–72]
- **C1.3 Lifecycle coverage: 30.00%** (3 of 10) [Documented: S2 #11, 19, 47; V1; C7]
- **C1.4 Change notification: partial.** All three runs agreed.
  - Webhooks cover roughly 48% of the weighted critical and important state changes. Deal, process and task events exist. There are no events for contacts, properties, units, custom fields, automations or deletes. [Documented: S2-e]
  - The critical changes can still be detected by efficient polling. `updated_since` exists on deals, processes, contacts, properties, units, tasks, calls and conversations [S2-c], and it was honored live [Live-tested: L08–L12, L29].

**Gate 2 math (computed in code):**
- Capability coverage = 21.5 ÷ 37 = **58.11%**
- Write coverage: 75.00%
- C1.4: partial
- Critical items scored 0: none
- Unverified weight: 0%
- **Gate 2 allows a C** (the 35–59% band)
- Verification coverage: 100%

**What this means for you:** you can create and update leads, processes, contacts and property/unit details, and move them through stages. You can log calls, texts and notes, and get notified when deals, processes and tasks change. The published documentation shows no way to:
- delete or archive records
- complete tasks
- turn automations on or off
- edit workflows or templates
- set custom-field values
- read full email threads

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern conventions: yes.** A resource-oriented REST API using GET, POST, PUT, PATCH and DELETE, with JSON responses. [Documented S2; Live-tested L01–L33]
- **C2.2 Consistent typing: partial.** IDs (UUID strings), booleans and ISO timestamps are consistent. The inconsistencies:
  - Money fields (deal `cost` and `value`, unit rent fields) are strings with no documented scale.
  - `unit_count` is a string in the spec but an integer live.
  - `square_feet` is a string in the spec but sometimes an integer live.
  - `num_units` is a string in write bodies but an integer in reads.
  - [Documented S2-g; Live-tested L03, L08, L28; packet §7.2]
- **C2.3 Structured errors: partial.**
  - Status codes are correct, and errors carry a readable `error` message.
  - There is no machine-readable error code.
  - Error shapes vary: a string, an array for validation errors, and `{"status","error"}` at the `/rest` root.
  - [Live-tested L14, L15, L18–L21; Documented S2-f]
- **C2.4 Duplicate prevention: partial.**
  - Deal creation can check for duplicates by email or phone (`deal[accept_duplicates]`, S2 #17).
  - The MCP server protects supported retries (H2).
  - Process, contact, call, text, note and file creates have no documented protection. [Documented; V3]
- **C2.5 Graceful handling under load: yes.**
  - Documented: the `X-RateLimit-*` headers, including `X-RateLimit-Retry-After` in seconds [S2-d], and a 429 response with "wait 1 minute" guidance [H4].
  - Observed: limit and count headers appeared on every ordinary read [Live-tested L01–L33].
- **C2.6 Pagination: partial.**
  - What works: `page`/`per_page` paging, with `meta.total_count` and `total_pages` observed live.
  - Limitations:
    - The `meta` wrapper is undocumented.
    - No stable sort order is guaranteed.
    - `order_field` and `order_direction` were ignored: every combination returned results sorted by `created_at`, newest first.
    - Out-of-range `per_page` values were silently clamped or defaulted instead of rejected.
  - [Live-tested L03–L07, L16, L17, L22–L26, L28, L30–L33; Documented S2-b, S2-c]
- **C2.7 Bulk or incremental export: partial.** Incremental sync works through `updated_since` plus paging on the standard list endpoints, verified live. There is no dedicated bulk or export path and no sync guide, and `/text_messages` and `/users` have no `updated_since`. [Documented S2-c; Live-tested L08–L12, L29]
- **C2.8 Webhook security and delivery: no.** No signature or secret, no retry policy, and no replay guidance is documented. C2g shows only that queued retries exist. [Documented S2-e; V6; packet §8.4]
- **C2.9 Concurrency and conflict control: partial.** REST has no conditional writes, and its weak ETags are undocumented [L01; S2-d]. The official MCP server documents rejecting stale edits on contacts and leads [H2]. [Documented]
- **C2.10 Versioning: no.**
  - There is no version in the path or headers: `/rest` is unversioned, and `info.version` 1.0.0 labels the document, not the API.
  - There is no breaking-change definition, deprecation period, or deprecation header.
  - The Terms (M6) contain no API change-notice clause.
  - [Documented S2-h; V3; M6]
- **C2.11 Request traceability: partial.** Every response carried an `x-request-id` UUID, including 401 and 404 responses. No document describes it or says support can use it. [Live-tested L01–L33; V3]
- **C2.12 Status transparency: yes.** A public Statuspage shows a "REST API" component, incident history (`/history`, 50 incidents in the feed) and a 90-day uptime display. There is no SLA. [Documented M8]

Checks earned: **6.5 of 12** applicable. Verification coverage: 100%.

**What this means for you:** it is a conventional REST API with visible rate-limit counters, and it supports incremental sync. Your integrations will need defensive code, because:
- errors are messages rather than codes
- sort parameters were ignored in testing
- webhooks can't be verified as coming from LeadSimple
- no version contract protects you from breaking changes

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: yes.** Individual REST keys can be set to read-only [Documented C3, C4]. MCP connections can also be approved for reading only [H2].
- **C3.2 Scoped credentials: yes.** MCP OAuth tokens are limited by resource and action [S4; H2]. REST keys alone offer only read-only or read-write [C3, C4]. [Documented]
- **C3.3 Multiple keys: yes.** Admins can create a separate named key for each integration. [Documented C3, C4]
- **C3.4 Rotation and revocation: yes.**
  - Self-serve rotation [H1; C2].
  - Each key can be revoked on its own [C3, C4].
  - MCP has a revocation endpoint and a disconnect option [S4; H2].
  - [Documented]
- **C3.5 Test environment: no.** No sandbox, test mode or test account is documented. [Documented V7; packet §8.9]
- **C3.6 Delegated access: yes.** The hosted official MCP server uses OAuth 2.0 (authorization code with PKCE). Users approve scopes, and grants can be revoked in Settings → Integrations → AI apps (MCP). [Documented S4; H2; M10]

Checks earned: **5 of 6** applicable. Verification coverage: 100%.

**What this means for you:**
- You can give each tool its own key, make keys read-only, and cut off one key without breaking the others.
- AI tools connect through a scoped sign-in instead of a shared key.
- There is no test environment, so everything you build is tested against live data.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial.** The public reference covers authentication, every endpoint and its parameters, with generated curl examples [S1]. Its gaps:
  - Response examples are type placeholders only; the spec has no `example` fields.
  - List responses are documented without their real `data`/`meta` envelope.
  - There are no guides on errors, pagination or webhook payloads.
  - The endpoints announced in C6 are missing.
  - [Documented S1, S2]
- **C4.2 Machine-consumable integration path: partial.**
  - The OpenAPI 3.0 file is public [S2]. It would need substantial manual correction before generating code: every list response is typed as a single object, GET /deals is typed as a Pipeline, and the spec lags the changelog [C6; packet §8.2].
  - The official MCP server's writes are limited (create and edit contacts and leads, create to-dos), so it does not count as operations-capable [H2].
  - There is no SDK.
  - [Documented]
- **C4.3 AI-readable documentation: no.** The only `llms.txt` is the help center's product index, with no endpoint, parameter or error content. [Documented H9; V4]
- **C4.4 Kept current: partial.** A weekly, dated changelog carries API items through 2026-11-20 [C1–C7]. But the reference lags it: features announced on 2026-10-23 (C6) were still missing from the spec on 2026-11-27, and H1 is out of date compared with C3 and C4. [Documented]
- **AI agent path:**
  - An official MCP server: read plus limited write, hosted, OAuth [S3, S4, H2].
  - The OpenAPI 3.0 specification [S2].
  - No SDKs.
  - MCP standard version: not stated publicly [packet §2.2].

Checks earned: **1.5 of 4** applicable. Verification coverage: 100%.

**What this means for you:** a developer or AI coding tool can find every endpoint. They will have to discover the real response shapes and the newer endpoints by trial, because the specification's response definitions are wrong for lists and there is no AI-ready API documentation.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** An admin turns on REST API access and creates, rotates and revokes keys in Settings, with no need to contact support. [Documented H1; C3; C4]
- **C5.2 Not commercially gated: yes.**
  - The One page presents "API + MCP" as part of One [M2].
  - The pricing page says both plans include every One product and lists no API add-on [M3].
  - No first-party page limits the API by plan [H11; V2].
  - All three runs agreed. All three also noted weaker signals that would support a partial mark:
    - C4 refers to "accounts with REST API access".
    - The `/accounts` endpoints are marked "ENTERPRISE ONLY".
    - The MCP page may need support to enable it [M10].
  - A partial here would cap gate 1 at a B, which would not change the grade.

Gate 1 allows an **A** (both checks are yes). Verification coverage: 100%.

**What this means for you:** on current plans, an admin can switch the API on and create keys without a sales call or an add-on fee. No first-party page explicitly says which plans include it.

## Grade
- **Gate 1, open access:** allows an A (C5.1 yes, C5.2 yes).
- **Gate 2, documented capability:** allows a C. Capability coverage 58.11%; write coverage 75.00%; C1.4 partial; no critical item at 0.
- **Letter from the gates:** C. The binding gate is **gate 2**.
- **Placement share:** 13.0 of 22 checks in Categories 2–4 = 59.09%. By category: Category 2, 6.5/12; Category 3, 5/6; Category 4, 1.5/4.
- **Score math:** 70 + round(9 × 0.590909) = 70 + round(5.318) = **75 (C)**
- **Official MCP server (one-step bump):** yes. LeadSimple hosts it at `api.leadsimple.com/mcp`, and it reads and writes account data through OAuth [S3, S4, H2]. After the step: **77 (C+)**.
- **Published numeric score: 77 / 100**
- **Letter grade: C+**
- **Evidence tier:** baseline verified
- **Overall verification coverage:** 100% (28 of 28). No group is "Unable to verify", unverified checklist weight is 0%, and overall coverage is at least 80%.
- **Partial-result flag:** no.
- **Unresolved evaluator disagreements:** none that affect the score. See "Grading runs": every alternate mark still yields 77 (C+).

## Good for / Not built for
- **Good for:**
  - Pushing leads and processes in from your own forms and tools.
  - Syncing contacts, properties and units.
  - Moving records between stages.
  - Logging calls, texts and notes.
  - Reacting to deal, process and task webhooks.
  - Connecting ChatGPT or Claude through a scoped sign-in.
- **Not built for:** the published documentation shows no way to:
  - delete or archive records
  - complete tasks
  - build, edit or toggle automations and templates
  - set custom-field values
  - read full email threads
  - test outside live data

## Bottom line for a property manager
- **What it is:** LeadSimple is a CRM and workflow tool built for property managers. It is not a bank or an accounting system. You still need your property management software (AppFolio, Buildium, Rentvine and similar) as the system of record, and LeadSimple documents no trust or fiduciary workflows.
- **What you can build today:** its API lets you push leads in, create and update processes and contacts, update property and unit details, move records through stages, and get webhook alerts when deals, processes and tasks change.
- **Biggest strength: open, safe access.** Any admin can create separate, read-only, revocable keys at no extra cost. An official MCP server lets AI assistants connect through a scoped sign-in.
- **Biggest limitation: thin lifecycle control.** The published documentation shows no way to delete or archive records, complete tasks, or manage automations.
- **Other gaps:**
  - no test environment
  - unsigned webhooks
  - no version contract
  - a specification whose response shapes don't match what the API actually returns
