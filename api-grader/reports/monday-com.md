# API Report Card: monday.com Platform API (GraphQL), with the hosted Platform MCP server

**Published score: 90 / 100 · Grade: A−** (B+ 87 from the gates and placement, raised one step by the official MCP server)

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) at high effort, used for all three runs
- Date run: 2026-12-01
- Provisional evidence-packet version or ID: `MONDAY-EP-2026-11-30-P1`
- Final evidence-packet version or ID: `MONDAY-EP-2026-11-30-F1` (frozen 2026-11-30)
- Evidence-discovery mode: supplied final packet. The tester ran discovery with tools on 2026-11-30. The grading runs used only the methodology and the frozen packet: they did no discovery, opened no links and made no API calls.
- Evidence tier: baseline verified
- Credential: an account API key (a personal V2 token, which mirrors the user's permissions and so can read and write), used for read calls only. It is redacted in the packet.
- Minimum live-test battery: complete. Steps 1–5 all ran (packet §7, completion record).
- Live tests performed:
  - L01–L03: authentication, version and identity (also L00b, which checked the Authorization header format)
  - L04: complexity budget
  - L05–L07 and L10: page-number paging of boards
  - L08–L09: cursor paging of items
  - L26: automations list
  - L11–L14: filtered and incremental reads (last-updated filter; activity-log date window and paging)
  - L15–L23: deliberate errors
  - L24–L25: schema downloads
  - Rate-limit and request-ID headers checked on every response
- Documentation-graded checks:
  - Write-path: C1.2, C1.3, C2.4, C2.8, C2.9
  - Also: C1.1 (operations), C1.4, C2.7, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1, C5.2
  - C2.1 and C2.2 were also checked against live reads
- Checks applicable: 28 of 28. None are N-A and none are unverified.
- Disclosed tester deviations (packet §1), which no run found to affect any mark:
  - 4 read queries went out with an **empty** Authorization header because of a script bug. They returned 401 with no data and are not part of the battery.
  - 2 board IDs were written to a temp file and deleted within a minute.

## Final evidence packet manifest
- **Documented** (first-party, accessed 2026-11-30):

  | Source | Content |
  |---|---|
  | S01 | developer.monday.com/llms.txt, with per-page Markdown |
  | S02 | monday.com/llms.txt |
  | S04 | Basics |
  | S05 | Authentication |
  | S06 | Versioning |
  | S07 | Rate limits |
  | S08 | Idempotency |
  | S09 | Error handling |
  | S10 | Release notes |
  | S11 | API changelog |
  | S12 | Webhooks |
  | S13 | Items page / next items page |
  | S14 | Last updated column |
  | S15 | Activity logs |
  | S16 | Board export |
  | S17 | Developer sandbox |
  | S18 | OAuth / OAuth 2.1 |
  | S19 | App authentication and lifecycle webhooks |
  | S20 | Platform MCP pages |
  | S21 | MCP automation tools |
  | S22 | Reference pages for items, subitems, groups, columns, boards and updates |
  | S23 | Assets and files column |
  | S24 | Templates |
  | S25 | Emails & Activities, and sequences |
  | S26 | Users, teams, workspaces, docs, account, search and aggregate |
  | S27 | Bulk import |
  | S28 | Developer Center and API analytics |
  | S29 | SDKs and package listings |
  | S30 | monday.com/openapi.json |
  | S31 | mcp.json and the API catalogs |
  | S32 | status.monday.com and /history |
  | S33 | Pricing |
  | S34 | monday.com/w/mcp |
  | S35 | Agent API keys |
  | S36 | App workflow and recipe triggers |
  | S37 | Get help |
  | S38 | GraphQL schema (SDL), current and `dev` versions |
  | A1–A8, A11 | Added in the verification pass (see the amendment log) |

- **Live-tested:** L00b and L01–L26, run 2026-11-30 between 19:25 and 19:32 UTC.
- **Documentation home:** found at step 1 (vendor pointers), at developer.monday.com/api-reference, on 2026-11-30. The official MCP Registry lists the server as `com.monday/monday.com`.
- **Standard locations checked (2026-11-30):**

  | Location | monday.com | developer.monday.com |
  |---|---|---|
  | `/llms.txt` | 200, marketing index | 200, 82,981 bytes, full API index with per-page Markdown |
  | `/llms-full.txt` | 404 | Redirects to the home page |
  | `/openapi.json` | 200, OpenAPI 3.1.0 for the single GraphQL endpoint | Redirects to the home page |
  | `/openapi.yaml` and `/swagger.json` | 404 | Redirect to the home page |
  | `/sitemap.xml` | 200 | 200 |
  | Changelog | `/changelog` 404 | `/api-reference/changelog` 200, entries through 2026-11-27 |
  | Release notes | `/release-notes` 404 | `/api-reference/docs/release-notes` 200 |
  | Status page | status.monday.com 200, `/history` 200 | n/a |
  | MCP server card | `/.well-known/mcp.json` 200, protocolVersion `2025-06-18` | Redirects (301) to the monday.com card |
  | `/.well-known/api-catalog` | 200 linkset | 200 linkset |

## Evidence-amendment log
From the tester's controlled verification pass (packet §8). The grading runs added nothing.

| Entry | Check | What it added or found |
|---|---|---|
| A1 | C2.2 | Column-value typing. `value` is JSON, and typed per-column types exist. |
| A2 | C2.7, O11 | Board history (`items_history`, `aggregate_history`). |
| A3 | C2.7, O11 | Board-export output fields and options. |
| A4 | C3.1, C3.6, C5.1 | How to create an OAuth app. No admin-only or plan restriction was found. |
| A5 | C2.10 | Developer Terms. No explicit "API may change with or without notice" clause. |
| A6 | C2.9 | Best-practices page: send mutations one at a time. No item-level conditional update. |
| A7 | C2.9 | The column `revision` field gives optimistic concurrency for column-settings updates only. Also the HTTP 423 board lock. |
| A8 | C2.8 | HMAC signatures on external-agent webhooks. No replay guidance for board webhooks. |
| A9 | C3.3 | No new source. |
| A10 | O8 | No SMS or text-message API was found. |
| A11 | O2, L3, W2 | MCP automation-tools changelog. Turning automations on or off exists only in the `dev` preview schema and in MCP. |
| A12–A15 | C2.3, L5, C2.12, C5.2 | No new sources. The findings were recorded in the packet. |

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-30
- Runs 1–3: PLM, 2026-12-01. They ran at the same time as three separate subagents, each given only the methodology and the frozen packet, with no vendor-specific guidance.
- Check-level agreement: **26 of 28 checks unanimous**. All 18 checklist rows of the coverage map were also unanimous, so capability coverage, C1.1–C1.3 and C1.4 matched across runs. Each run computed the same values:

  | Value | All three runs |
  |---|---|
  | Capability coverage | 87.8% |
  | C1.2 write coverage | 100% |
  | C1.4 | partial |
  | Gate 1 | B |
  | Gate 2 | A |

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| C2.7 Bulk or incremental export | partial | yes | partial | **partial** | The only dedicated export (`create_board_export`, S16/A3) produces a CSV of one board's items. No export path is documented for updates, files, users, activity or E&A timelines. That matches "export covers only some resources." The updated-since filter (S14) offers only relative windows (TODAY, THIS_WEEK…), not an arbitrary timestamp. Board export being Enterprise-only is plan gating, which is scored under C5.2, not here. |
| C4.1 Complete self-serve reference | partial | yes | yes | **partial** | The packet does record worked examples, but only for errors (S06, S09), webhook payloads (S12), item sorting (S13), timeline items (S25) and OAuth token responses (S18). It has **no** worked request/response example for the core record writes (`create_item`, `change_column_value`). The reference also documents a root `items_page` that is absent from the current `2026-10` schema (S13 vs. L24/S38), even though S06 says the docs always reflect the current version. Under "evidence or nothing," a `yes` for "worked request and response examples for the core endpoints" can't be cited, so the mark is partial (S01 shows a broad, usable reference). |

- Unresolved disagreements: none. **Score effect of the alternate marks: none.** All four combinations of C2.7 and C4.1 give a pre-step score of 87 or 88 (B+). After the MCP step, all four publish as **90 (A−)** (computed in Python; see Grade).
- Context-only difference, not scored: Run 2 labeled property-management fit "general-purpose", while Runs 1 and 3 labeled it "not evidenced". Resolved as **not evidenced**: packet §9 says the industry-fit search was not fully run and fit should be treated as "not established by this packet."

## API eligibility
- Qualifying API: yes
- Interface label: none (a public API exists)
- API operator: monday.com, which runs `https://api.monday.com/v2` [Documented: S30 servers and paths; S31 api-catalog]
- Access or credential issuer: monday.com. Personal tokens come from the Developer Center or Administration; OAuth tokens come from `auth.monday.com` [Documented: S05, S18]
- Eligibility basis: a documented GraphQL endpoint, `POST /v2`, reads and updates boards, items, columns, users and workspaces, and token issuance is documented [Documented: S04, S05, S30]. It answered authenticated reads [Live-tested: L01–L14, L26]. monday.com also runs an official hosted MCP server [S20, S31].

## Context
- Product type: Workflow/CRM
- What the API is for: it reads and changes a monday.com account's work data:
  - workspaces, boards, groups, and items/subitems (records) with typed columns (custom fields)
  - updates (comments), files, and users and teams
  - CRM email and activity timelines
  - automations and webhooks

  The core workflows are creating and updating records, moving them through statuses or groups, and firing or receiving triggers.

## Provider and property-management fit
- What this product is: a cloud work-management and CRM platform built on workspaces → boards → groups → items, with typed columns, automations, dashboards, docs and forms [Documented: S02, S04]
- Bank status: N-A. No banking or regulated-funds service is described [packet §6]
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: per-seat software (Free, Basic, Standard, Pro, Enterprise). The GraphQL API is included on all plans, with daily call limits that depend on the plan. A hosted MCP server and official SDKs are also included [Documented: S02, S07, S33]
- Property-management fit: **not evidenced.** The reviewed indexes and reference pages contain no property-management, real-estate, tenant or lease material. The packet notes that a targeted first-party search was not run, so this is "not established", not "confirmed absent" [packet §6, §9]
- Documented PM-specific workflows: none found in the reviewed materials
- Trust or fiduciary workflow support: N-A. The product does not hold or move funds.
- Operational role and dependencies: a general task, pipeline and CRM layer that would sit around a property manager's PMS and accounting system. Those systems stay the record for properties, leases, ledgers and trust funds. Any SMS or phone system would also stay separate.

## Coverage classification (fixed before inspection)
- Checklist: the Workflow/CRM published list, with no deviation. It was recorded at 2026-11-30 19:19 UTC, before inspection (packet §2).
- Size, re-added from the item rows in code: **18 items, total weight 37**. This matches the tester's stated totals.
  - Objects: 11 items, weight 21
  - Workflows: 2 items, weight 6
  - Lifecycle actions: 5 items, weight 10
- One missing critical item = 3/37 = **8.1%** of capability coverage

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| O1 Records | object | critical | 3 | present: get, create, duplicate, move, archive and delete items, subitems and groups [S22, S38; L08–L11] | 1.0 |
| O2 Automations/triggers | object | critical | 3 | partial: the stable API reads automations (`board_automations`, L26) and `trigger_events`. Creating, activating and deactivating automations is only in the MCP tools or the `dev` preview schema [S21, S38, A11] | 0.5 |
| O3 Boards/pipelines | object | important | 2 | present: create, update, duplicate, archive and delete [S22; L05–L07] | 1.0 |
| O4 Custom fields | object | important | 2 | present: column create/update/delete; column values read and write [S22, A1] | 1.0 |
| O5 Tasks/activities | object | important | 2 | present: items/subitems; E&A custom activities and timeline items [S22, S25] | 1.0 |
| O6 Users/assignees | object | important | 2 | present: get, invite, change role, activate/deactivate, teams [S26; L02] | 1.0 |
| O7 Templates or checklists | object | important | 2 | partial: `use_template` and install status exist, but there is no public query to list templates [S24] | 0.5 |
| O8 Email and text conversation history | object | important | 2 | partial: the E&A email/activity timeline can be read, created and deleted, plus email sequences. No SMS/text API was found [S25, A10] | 0.5 |
| O9 Notes/comments | object | optional | 1 | present: updates create/edit/delete [S22] | 1.0 |
| O10 Files | object | optional | 1 | present: `assets` read; add files to a column or update; clear a files column [S23] | 1.0 |
| O11 Reporting/exports | object | optional | 1 | present: `aggregate`, board history, activity logs, CSV board export [S26, A2, S15, S16] | 1.0 |
| W1 Create/update records | workflow | critical | 3 | present: `create_item`, `change_column_value`, `change_multiple_column_values`, `ingest_items` [S22, S27, S38] | 1.0 |
| W2 Fire and receive triggers | workflow | critical | 3 | present: `create_webhook` (21 event types); app trigger blocks [S12, S36, S38] | 1.0 |
| L1 Move a record through stages/statuses | lifecycle | critical | 3 | present: `move_item_to_group`; status-column writes [S22, S38] | 1.0 |
| L2 Archive or delete a record | lifecycle | important | 2 | present: `archive_item`, `delete_item` [S22, S38] | 1.0 |
| L3 Enable or disable an automation | lifecycle | important | 2 | partial: only in the `dev` preview schema (`activate_/deactivate_live_workflow`) and the MCP `manage_automations` tool. Not in the stable `2026-10` schema [S21, S38, A11] | 0.5 |
| L4 Complete a task | lifecycle | important | 2 | present: status-column change via `change_column_value` [S22] | 1.0 |
| L5 Delete notes or files | lifecycle | optional | 1 | present: `delete_update`; clear a files column [S22, S23, A13] | 1.0 |

## Functional coverage map
- Core objects:
  - Present: records (3), boards (2), custom fields (2), tasks/activities (2), users (2), notes (1), files (1), reporting/exports (1)
  - Partial: automations (3; the stable API can only read them), templates (2; can't be listed), conversation history (2; email only, no SMS)
- Primary operational workflows: create/update records (3) and fire/receive triggers (3), both present
- Lifecycle actions:
  - Present: move through statuses (3), archive/delete (2), complete task (2), delete notes/files (1)
  - Partial: enable/disable automation (2; preview schema or MCP only)

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: **83.3%** (17.5/21) [Documented: S22–S26, S38; Live-tested: L05–L11, L26]
- C1.2 Write coverage: **100%** (6/6) [Documented: S22 `create_item` / `change_column_value`; S27 `ingest_items`; S12 `create_webhook`; S36 trigger blocks]
- C1.3 Lifecycle coverage: **90.0%** (9/10) [Documented: S22, S38; S21/A11 for L3]
- C1.4 Change notification: **partial** [Documented: S12 WebhookEventType, 21 values; Live-tested: L11, L13 filters honored]
  - Push events cover 21/33 = 63.6% of the critical-plus-important weight.
  - Covered: item creation, column and status changes, group moves, archive, delete and restore, subitem events, and update events.
  - No events for: automation state, users, templates, E&A timeline items, or most board-level changes.

**Gate 2 math** (computed in Python):
- Capability coverage = 32.5/37 = **87.8%**
- Write coverage: 100%
- C1.4: partial
- Critical items scored 0: none
- Unverified weight: 0%
- **Gate 2 allows: A**
- Verification coverage: 100%

What this means for you: you can create, update, move, archive and delete records, fields, boards, comments and files, and get webhooks when items change. The weak spots:
- The published documentation shows no way to create automations or turn them on and off in a stable API version. That's only possible through monday's MCP server or an unstable preview version.
- Templates can't be listed.
- There is no API for text-message history.

## Category 2: API Design, Reliability, and Operability (placement)

| Check | Mark | Evidence and reasoning |
|---|---|---|
| C2.1 Modern API conventions | **yes** | A modern GraphQL API with a public, typed schema [Documented: S04, S30, S38; Live-tested: L01–L26]. |
| C2.2 Consistent typing | **partial** | Core item fields are consistent: IDs are `ID`/String, `items_count` is Int, `updated_at` is an ISO-8601 string. The inconsistencies are in non-core fields: activity-log `created_at` is a 17-digit numeric string; `account_id`/`user_id` are `String!` on board logs but `ID` on the preview user-log type; the old `trigger_events` filters take `[Int!]`; raw column `value` is JSON [Documented: S15, S11, A1; Live-tested: L11, L13]. |
| C2.3 Structured errors | **partial** | Some errors carry codes (`NOT_AUTHENTICATED` 401, `CursorException`, `PARSING_ERROR` 400). GraphQL validation errors (L17, L23) carry **no** `extensions.code`. Code naming is mixed, and application errors return HTTP 200 [Documented: S09; Live-tested: L15–L23]. |
| C2.4 Duplicate prevention | **yes** | An `Idempotency-Key` header works on any mutation: responses are replayed for 30 minutes with `Idempotency-Replayed: true`, and a concurrent duplicate gets 409 `IDEMPOTENCY_CONFLICT` [Documented: S08, S30]. |
| C2.5 Graceful handling under load | **yes** | 429 behavior, `Retry-After` and `retry_in_seconds` are documented [S07]. `RateLimit` and `RateLimit-Policy` headers were observed on every authenticated response [Live-tested: L01–L26]. No 429 was provoked. |
| C2.6 Pagination | **partial** | Item cursor paging was observed with no overlap between pages [Live-tested: L08–L09]. Limits: boards use page numbers with no next token or total count (L06, L10); no default ordering is stated for unsorted item pages; cursors expire after 60 minutes [Documented: S13, S22]. |
| C2.7 Bulk or incremental export | **partial** *(resolved)* | CSV board export covers board items only. Incremental reads use relative windows, plus activity-log from/to dates [Documented: S16, A3, S14, S15, A2]. |
| C2.8 Webhook security and delivery | **partial** | Retries are documented (once a minute for 30 minutes). The JWT signature applies only to webhooks created with an integration-app token. No duplicate or replay guidance is given for board webhooks [Documented: S12, S19, S08, A8]. |
| C2.9 Concurrency and conflict control | **partial** | Optimistic concurrency (`revision`) is documented only for column-settings updates. Item and column-value writes have no If-Match or version argument [Documented: A7, A6, S09; Schema: S38]. |
| C2.10 Versioning | **partial** | There is a required `API-Version` header, at least 6 months' deprecation notice, dated deprecation entries, and no "with or without notice" API-change clause. **No written definition of breaking changes.** Live L19 contradicted the docs: a malformed version string was silently served the current version [Documented: S06, S10, A5]. |
| C2.11 Request traceability | **yes** | A documented `request_id` "for troubleshooting" [S09]. An `x-request-id` UUID was on every authenticated response and equalled `extensions.request_id` [Live-tested: L01, L05, L17, L18, L21, L23]. |
| C2.12 Service availability and status | **yes** | A public status page with an API component, 90-day uptime and incident history. No SLA percentage was found [Documented: S32, A14]. |

Checks earned: **8.5 of 12** applicable; verification coverage = 100%.

What this means for you: day to day, the API behaves predictably:
- every response shows how much rate-limit room you have left;
- every request carries a tracking ID you can give support;
- "create" calls can be retried safely without making duplicates.

Things to watch for:
- some errors come back without a code;
- webhooks are signed only when you create them through an app;
- the published documentation shows no protection against two automations overwriting the same item at once;
- the only full export is a CSV per board.

## Category 3: Access Control and Safe Automation (placement)

| Check | Mark | Evidence and reasoning |
|---|---|---|
| C3.1 Read-only credentials | **yes** | An operator can create an OAuth app limited to read scopes such as `boards:read` [Documented: S18, S20 control-mcp-access-with-oauth-app, A4]. |
| C3.2 Scoped credentials | **yes** | Each resource has its own read and write scopes (`boards:*`, `updates:*`, `users:read`, `webhooks:*`, `docs:*`…). Agent keys can be limited to specific boards or docs [Documented: S18, S35]. |
| C3.3 Multiple keys | **yes** | Separate OAuth apps, each with its own client and scopes, can be created self-serve. Agent API keys are a further, distinct credential. The personal token is one per user [Documented: S18, A4, S35; S05, A9]. |
| C3.4 Rotation and revocation | **yes** | The personal token can be regenerated self-serve, which invalidates the old one immediately. There is an OAuth revoke endpoint, and client-secret rotation and per-user removal for MCP [Documented: S05, S18, S20]. |
| C3.5 Test environment | **yes** | A free, self-serve developer sandbox account, kept separate from production data [Documented: S17]. |
| C3.6 Delegated access | **yes** | OAuth 2.1 with PKCE, scopes and revocable grants, available for an operator's own app. The hosted MCP connects over OAuth [Documented: S18, S20, S34, A4]. |

Checks earned: **6 of 6**; verification coverage = 100%.

What this means for you: you can give an app or AI agent a read-only or board-limited connection, test in a free separate sandbox, and cut access off yourself. Don't hand out your personal token, because it can do everything you can.

## Category 4: Documentation and AI-Agent Readiness (placement)

| Check | Mark | Evidence and reasoning |
|---|---|---|
| C4.1 Complete self-serve reference | **partial** *(resolved)* | The public reference is broad: about 80 object pages plus guides [Documented: S01, S04–S27]. But no worked request/response examples are evidenced for the core record writes, and the documented root `items_page` is missing from the current schema (S13 vs. S38). |
| C4.2 Machine-consumable path | **yes** | A public, versioned GraphQL schema (SDL and introspection) [S38]. Official SDKs: JS `@mondaydotcomorg/api` 14.3.1 and Python 1.6.8 [S29]. An official MCP server that reads and writes data [S20]. `openapi.json` covers only the single endpoint [S30]. |
| C4.3 AI-readable documentation | **yes** | The developer llms.txt indexes every guide, reference, MCP tool and changelog page, each with a per-page Markdown version [Documented: S01]. |
| C4.4 Kept current | **yes** | Changelog entries are dated through 2026-11-27, there are per-version release notes, and pages carry `updatedAt` dates from Sept–Nov 2026 [Documented: S11, S10, S01]. |

- AI agent path: **official MCP (read-write)**, hosted at `https://mcp.monday.com/mcp`, with 60+ tools, including one that runs any GraphQL query or mutation. Also available: the GraphQL schema, a thin OpenAPI 3.1 file, JS and Python SDKs, and Agent Skills. MCP standard version checked: `2025-06-18` [Documented: S31 mcp.json `protocolVersion`; S20; S29]

Checks earned: **3.5 of 4**; verification coverage = 100%.

What this means for you: AI coding tools and agents are well supported, with an official MCP server, a downloadable schema, SDKs and Markdown docs. The reference is thinner on worked examples for the main write calls.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** Admins and members get their own token from the Developer Center with no ticket, and OAuth apps are created self-serve [Documented: S05, A4]
- **C5.2 Not commercially gated: partial.** The API is "a free feature across all plans", but some meaningful capabilities are tied to the plan or a paid add-on:
  - Daily call limits rise by plan: Free 200, Basic/Standard 1,000, Pro 10,000, Enterprise 25,000. Going higher means buying the paid API add-on.
  - Board export is Enterprise-only.
  - API analytics needs Enterprise or the add-on.
  - The sandbox and MCP are on all plans.

  [Documented: S07, S28, S33, S16, S17, S34]

**Gate 1 allows: B** (C5.1 yes, C5.2 partial); verification coverage = 100%.

What this means for you: every plan gets the API without a sales call. Heavy daily use and bulk export cost more, through a higher plan or the paid add-on.

## Grade
- Gate 1, open access: allows **B** (C5.2 partial)
- Gate 2, documented capability: allows **A** (capability coverage 87.8%, write coverage 100%, C1.4 partial, no critical item at 0)
- Letter from the gates: **B**. Binding gate: **gate 1**
- Placement share: **18 of 22** Category 2–4 checks = 81.82% (Cat 2: 8.5/12, Cat 3: 6/6, Cat 4: 3.5/4)
- Score math: 80 + round(9 × 0.818182) = 80 + round(7.364) = **87 (B+)**
- Official MCP server (one-step bump): **yes.** monday.com maintains a hosted Platform MCP that reads and writes account data [S20, S31, S34; MCP Registry `com.monday/monday.com`]. B+ (87) → **A− (90)**
- **Published numeric score: 90 / 100**
- **Letter grade: A−**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28/28). No group is Unable to verify, unverified checklist weight is 0% (the limit is 30%), and overall coverage is above the 80% minimum.
- Partial-result flag: no. One caveat: the industry-fit discovery sub-step was not fully run (packet §9). That affects only the property-management context, not any scored check.
- Unresolved evaluator disagreements: none. The C2.7 and C4.1 alternates give 90 (A−) either way.
- Sensitivity (unanimous marks, shown for transparency):
  - C5.2 alone sets the letter. If it were `yes`, the score would be 90 + round(6 × 0.818) = 95 (A), then **97 (A+)** after the MCP step.
  - If C5.2 were `no`, the gates would allow at most a C: 70 + round(9 × 0.818) = 77 (C+), then **80 (B−)** after the MCP step.

Arithmetic was computed with Python. The script is in the session scratchpad, at `/private/tmp/claude-501/-Users-andrewswensen--claude-spares-spare-Es8zpB/8cce86ec-6f21-43c6-a3e8-4112d5e13605/scratchpad/final/score.py`.

| Quantity | Value |
|---|---|
| Object coverage | 17.5/21 = 0.8333 |
| Workflow coverage | 6/6 = 1.0 |
| Lifecycle coverage | 9/10 = 0.9 |
| Capability coverage | 32.5/37 = 0.8784 |
| C1.4 push coverage | 21/33 = 0.6364 |
| Placement share (resolved) | 18/22 = 0.8182 → pre-step 87 (B+) → after MCP step **90 (A−)** |

Alternate placement shares from the run disagreements:

| C2.7 | C4.1 | Share | Pre-step score | After MCP step |
|---|---|---|---|---|
| yes | partial | 0.8409 | 88 (B+) | 90 (A−) |
| partial | yes | 0.8409 | 88 (B+) | 90 (A−) |
| yes | yes | 0.8636 | 88 (B+) | 90 (A−) |

## Good for / Not built for
- **Good for:**
  - Syncing tasks, records, statuses, comments, files and users between your PMS (or other tools) and monday boards.
  - Triggering outside workflows from item-change webhooks.
  - Letting AI agents work in monday through scoped OAuth or the official MCP server.
- **Not built for:**
  - Managing automations through a stable API version.
  - Text-message history, listing templates, or conflict-safe edits when several writers change the same item.
  - Full-account bulk export below Enterprise.
  - Serving as a PMS, ledger or trust-accounting system.

## Bottom line for a property manager
monday.com's API is one of the more buildable ones. You can create, update, move, archive and delete records and statuses, get webhooks when items change, and connect apps or AI agents with limited, revocable access, including through monday's own MCP server.

**Biggest strengths:** a free sandbox, read-only and scoped app logins, safe retries, visible rate limits, request IDs for support, and AI-ready documentation.

**Biggest limitations:**
- The published documentation shows no way to turn automations on or off in a stable API version, and no API for text-message history.
- Webhooks are signed only when created through an app.
- Daily API call caps depend on your plan, with a paid add-on to go higher. This is what held the letter at B before the MCP server lifted it to A−.

monday.com is a general-purpose work-management and CRM tool, not a bank, PMS or trust-accounting system. The reviewed materials show no property-management-specific workflows. You would keep your PMS as the record for properties, leases, ledgers and owner funds, and use monday as the task and workflow layer around it.
