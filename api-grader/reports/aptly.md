# API Report Card: Aptly Core API (with official MCP server)

**Published score: 77 / 100 · Letter grade: C+**

Why: the API is not included in Aptly's entry-level Essential plan, which caps the letter at C (gate 1). Placement inside the C range gives 76. Aptly's official MCP server then lifts the grade one step, to C+ (77). All three grading runs reached exactly this score.

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) at high effort, for all three runs
- Date run: 2026-12-03
- Provisional evidence-packet ID: `APTLY-EP-20261202-P1`
- Final evidence-packet ID: `APTLY-EP-20261202-F1` (frozen 2026-12-03, about 02:05 UTC)
- Evidence-discovery mode: supplied final packet. The grading runs repeated no discovery, added no sources and made no API calls.
- Evidence tier: baseline verified
- Credential: an account Core API key, used only for read calls. The packet does not record its permission settings, and the key value appears in neither the packet nor this report.
- Minimum live-test battery: complete (LT-1 to LT-5)
- Live tests performed:
  - Authenticate: `GET /api/boards` (LT-1)
  - Read and page a core resource: `POST /api/board/{id}/list`, pages 0–5 over 447 cards (LT-2)
  - Type tallies across four boards (LT-2)
  - Incremental filters: `updatedAtMin` on cards and `updated_after` on contacts (LT-3)
  - Nine deliberate errors, E1–E9 (LT-4)
  - Rate-limit and request-ID header observation over about 50 responses (LT-5)
- Documentation-graded checks:
  - The write-path checks: C1.2, C1.3, C2.4, C2.8, C2.9
  - Also graded from documentation: C1.1 (partly), C1.4 (partly), C2.1, C2.7 (partly), C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1, C5.2
- Checks applicable: 28 of 28. No check is N-A and none is unverified.

## Final evidence packet manifest
All sources are first-party and were accessed 2026-12-03 UTC.

- S-01 https://docs.getaptly.com/introduction [Documented]
- S-02 https://docs.getaptly.com/llms.txt [Documented]
- S-03 https://docs.getaptly.com/openapi.yaml, OpenAPI 3.0.3 "Aptly API" v1.1 with 115 operations (S-03a–g) [Documented]
- S-04 https://docs.getaptly.com/pagination [Documented]
- S-05 https://docs.getaptly.com/rate-limits [Documented]
- S-06 https://docs.getaptly.com/authentication [Documented]
- S-07 https://docs.getaptly.com/changelog [Documented]
- S-08 https://docs.getaptly.com/llms-full.txt [Documented]
- S-09 https://docs.getaptly.com/mcp-server [Documented]
- S-10 https://docs.getaptly.com/mcp (documentation-search MCP endpoint) [Documented]
- S-11 https://docs.getaptly.com/delegate-tokens [Documented]
- S-12 https://docs.getaptly.com/field-types [Documented]
- S-13 further operation excerpts from S-03 [Documented]
- S-14 https://www.getaptly.com/ and https://www.getaptly.com/llms.txt [Documented]
- S-15 https://www.getaptly.com/pricing, including the "Compare all features" table, and /pricing.md [Documented]
- S-16 https://www.getaptly.com/platform/api-mcp [Documented]
- S-17 https://www.getaptly.com/terms (Last Updated: June 2025) [Documented]
- S-18 https://docs.getaptly.com/building-embedded-apps-&-dashboards [Documented] (verification pass)
- S-19 https://docs.getaptly.com/aptly-sdk-reference [Documented] (verification pass)
- LT-1 to LT-5: read-only calls to https://core-api.getaptly.com [Live-tested]

Standard locations checked (2026-12-03):

| Location | docs.getaptly.com | www.getaptly.com |
|---|---|---|
| `/llms.txt` | 200 (API index) | 200 (marketing) |
| `/llms-full.txt` | 200 (full API corpus) | 200 (marketing) |
| `/openapi.json` | 404 | 404 |
| `/openapi.yaml` | 200 | 404 |
| `/swagger.json` | 404 | 404 |
| `/sitemap.xml` | 200 | 200 |
| `/changelog` | 200 | 404 |
| `/release-notes` | 404 | 404 |
| `/.well-known/api-catalog` | 404 | 404 |
| MCP page | `/mcp-server` and `/mcp` both 200 | `/platform/api-mcp` 200 |

- status.getaptly.com: navigation was denied or failed, and no first-party page links to a status page.
- MCP standard version: not stated in any first-party page.
- Documentation home: step 1 (vendor pointers) found docs.getaptly.com through the homepage footer link "Developer Portal". Steps 2–3 were not needed. The MCP Registry was not checked because the evidence session had no search tool.

## Evidence-amendment log
- A-1 (affects C2.2, C2.3, C2.5): added S-18, which documents an error-code table, value-format differences and a per-connection rate limit.
- A-2 (affects C1.3, item L4): added S-19: "Complete a task with `checked: true`."
- A-3 (C2.9), A-4 (C2.4), A-5 (C3.4), A-6 (C2.10, C4.4), A-7 (C3.6), A-8 (L3, L5), A-9 (C3.5, C2.12) and A-10 (C2.7): targeted re-checks that found nothing new. No source was added and none was removed.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-12-02/03
- Runs 1–3 (PLM; methodology and frozen packet only; no vendor-specific guidance): 2026-12-03, run in parallel as three separate subagents
- Results:
  - Run 1: 77 (C+), placement 14.0/22
  - Run 2: 77 (C+), placement 14.5/22
  - Run 3: 77 (C+), placement 15.0/22
- Check-level agreement: **25 of 28 checks unanimous**, and 17 of 18 checklist items unanimous. The runs agreed on every gate-1 mark, the binding gate, the letter, the MCP step and the published score.

| Check or item | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| W2 Fire and receive triggers (critical workflow) | 0.5 | 0.5 | 1.0 | **0.5** | **Receive:** the board webhook exists and issues a signing key (S-03g), but no event list, payload, signature header or delivery behavior is documented (S-03g gap note, S-08), so an operator cannot build the receive side as written. **Fire:** API card updates do start stage automations (S-07, Sep 25), but an automation created through the API is "always created paused … the API can't set one live" (S-03f). The workflow works only partly as written. |
| C1.2 Write coverage | 75.0% | 75.0% | 100% | **75.0%** | Follows from W2 = 0.5 |
| C2.4 Duplicate prevention | no | partial | partial | **partial** | Contacts are created through a documented upsert ("Creates a new contact or updates an existing one", A-4), which gives natural duplicate protection for one core object. No idempotency key or dedupe mechanism exists for cards, tasks, comments, email or SMS (S-03 keyword counts: `Idempotency` 0). That is "protection covers only a meaningful subset". |
| C2.7 Bulk or incremental export | partial | partial | yes | **partial** | Updated-since filters plus paging exist on cards (`updatedAtMin`, honored live in LT-3), contacts (`updated_after`) and tasks (`updatedAt` range, but task search has no page parameter). Other resources (inbox threads, comments, automations) have no updated-since filter, and there is no bulk or export endpoint (A-10). The pagination guide offers a timestamp filter only "if available" (S-04). This matches partial: "there is no dedicated bulk/export path, or export covers only some resources". |

- Effect of the resolutions:
  - W2 at 0.5 puts capability coverage at 83.8%, so gate 2 allows a B. Run 3's 1.0 would give 87.8%, and gate 2 would allow an A. Gate 1 binds at C either way, so the letter does not change.
  - The C2.4 and C2.7 resolutions put placement at 14.5/22. The range across runs is 14.0–15.0/22, and every value in that range rounds to 76 before the MCP step and 77 after it (computed in code).
- Unresolved disagreements: none.
- Sensitivity (agreed by all three runs, not a disagreement): C5.2 is the one mark that would move the letter. All three runs marked it `no`, because "API access" appears only on the plan Aptly names Premium and above (S-15), and C5.2's written definition says "no when the API requires a premium plan". If a future methodology version treated a mid-tier, non-top plan as `partial`, gate 1 would allow a B: 80 + round(9 × 0.659) = 86, and the MCP step would make it B+ (87).

## API eligibility
- Qualifying API: yes
- Interface label: none. A public REST API exists, so "MCP only" does not apply.
- API operator: Invisible Apps, Inc., d/b/a Aptly. The terms say the API "is considered a part of the Services" [S-17, Documented].
- Access or credential issuer: Aptly. The operator creates keys in the Aptly app, under Setup → Developer [S-01] or the board's Card Sources → API [S-06] [Documented].
- Eligibility basis: a public OpenAPI 3.0.3 specification with 115 operations at `https://core-api.getaptly.com` [S-03, Documented]. The supplied key authenticated live [LT-1, Live-tested].

## Context
- Product type: Workflow/CRM
- What the API is for and its core objects and workflows: the API reads and writes Aptly's boards (workspaces for leasing, maintenance, residents and similar), cards (individual records on a board), fields, contacts, tasks, comments, files, templates, inboxes and automations [S-01]. Its jobs are syncing records with a PMS, creating and updating cards, moving them through stages, and reacting to changes.

## Provider and property-management fit
- What this product is: an AI-assisted CRM, workflow and communications layer that property management teams run on top of their PMS [S-14, Documented]
- Bank status: N-A. Aptly is not a bank, and no first-party source describes it holding funds [S-14; packet discovery log].
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: SaaS workflow boards and cards, a unified inbox (calls, texts, email), workflow automation, a knowledge base and AI agents [S-14, S-15]
- Property-management fit: PM-specialized. S-01 says "Aptly is a property management platform", and the site positions it as an "operating layer for modern property management teams" [S-14].
- Documented PM-specific workflows:
  - Leasing, Maintenance and Residents boards [S-01]
  - Card links to `unit`, `lease` and `location` [S-03d; LT-2]
  - Showing, lease and application merge fields [S-02]
  - Tour-feedback endpoints [S-03a]
  - A renter screening-portal API [S-02]
  - Two-way integrations with Yardi, RealPage, Entrata, AppFolio, Buildium and others [S-14]
- Trust or fiduciary workflow support: N-A. No ledger, bank-account, trust or security-deposit objects are documented [packet discovery log].
- Operational role and dependencies: Aptly runs the work and the conversations. The operator still needs a PMS or accounting system as the system of record for leases, ledgers and money.

## Coverage classification (fixed before inspection)
- Checklist: the Workflow/CRM published list, used as written with no deviation. It was recorded 2026-12-03T01:45Z, before any endpoint material was read.
- Size: 18 items, total weight 37 (re-added in code; the packet states no total)
  - Objects: 11 items, weight 21
  - Workflows: 2 items, weight 6
  - Lifecycle actions: 5 items, weight 10
- One missing critical item costs 8.1% of capability coverage (3 ÷ 37).

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| O1 Records | object | critical | 3 | present: list, get, create/update, archive [S-03a, S-03c–e; LT-2] | 1.0 |
| O2 Automations/triggers | object | critical | 3 | partial: list and create only; created paused; no update or delete [S-03f, S-03a] | 0.5 |
| O3 Boards/pipelines | object | important | 2 | present: list, create, archive, configure, add or reorder stages [S-03a, S-13, S-07 Oct 11] | 1.0 |
| O4 Custom fields | object | important | 2 | present: schema, list, add, update, delete [S-03a, S-12] | 1.0 |
| O5 Tasks/activities | object | important | 2 | present: search, create, get, update, bulk update [S-13; LT-3] | 1.0 |
| O6 Users/assignees | object | important | 2 | present: list company and board users; assign on cards, tasks and threads [S-13, S-03a] | 1.0 |
| O7 Templates or checklists | object | important | 2 | present: template list, create, get, update; tasks mirror card checklists [S-13] | 1.0 |
| O8 Email and text conversation history | object | important | 2 | present: inbox threads and messages, contact email/SMS/call conversations, send email [S-02, S-03a] | 1.0 |
| O9 Notes/comments | object | optional | 1 | present: list, add, update [S-13] | 1.0 |
| O10 Files | object | optional | 1 | present: upload to a card, presigned upload [S-03a] | 1.0 |
| O11 Reporting/exports | object | optional | 1 | present: board diagnostics, inbox analytics and trends [S-02, S-03a] | 1.0 |
| W1 Create/update records | workflow | critical | 3 | present: `POST /api/board/{boardId}` [S-03d] | 1.0 |
| W2 Fire and receive triggers | workflow | critical | 3 | partial: see "Grading runs" [S-03f, S-03g, S-07 Sep 25] | 0.5 |
| L1 Move a record through stages | lifecycle | critical | 3 | present: `stage` is a writable card field [S-13 stage note, S-07 Sep 25, S-09, S-16] | 1.0 |
| L2 Archive or delete a record | lifecycle | important | 2 | present: `DELETE /api/board/{boardId}/{cardId}` (soft delete) [S-03e] | 1.0 |
| L3 Enable or disable an automation | lifecycle | important | 2 | absent: "the API can't set one live" [S-03f, A-8] | 0.0 |
| L4 Complete a task | lifecycle | important | 2 | present: `PUT /api/tasks/{taskId}` with `checked: true` [S-13, S-19] | 1.0 |
| L5 Delete notes or files | lifecycle | optional | 1 | absent: no delete operation for comments or files [S-03a, A-8] | 0.0 |

## Functional coverage map
- Core objects: 10 of 11 fully present. Automations/triggers (critical, weight 3) is partial: they can be listed and created, but not updated, deleted or switched on.
- Primary operational workflows:
  - Create and update records: present
  - Fire and receive triggers: partial
- Lifecycle actions:
  - Present: move through stages (critical, 3), archive a record (important, 2), complete a task (important, 2)
  - Absent: enable or disable an automation (important, 2), delete notes or files (optional, 1)

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: **92.9%** (19.5 of 21) [Documented, Live-tested] [S-03a, S-03c–f, S-13; LT-2, LT-3]
- C1.2 Write coverage: **75.0%** (4.5 of 6) [Documented] [W1: S-03d; W2: S-03f, S-03g, S-07 Sep 25]
- C1.3 Lifecycle coverage: **70.0%** (7 of 10) [Documented] [S-03e, S-03f, S-13, S-19]
- C1.4 Change notification: **partial** [Documented, Live-tested]
  - Push coverage cannot be shown to reach 0.85, because the board webhook's events and payload are undocumented [S-03g, S-08].
  - Efficient incremental polling does detect the critical changes:
    - `updatedAtMin` on cards [S-03c], honored live [LT-3]
    - Cards carry `stage`, `stageUpdatedAt` and `stageHistory` [LT-2]
    - `updated_after` on contacts [S-13; LT-3]
    - An `updatedAt` range on tasks [S-13]

Gate 2 math (computed in code):
- Capability coverage: 31.0 ÷ 37 = 83.8%
- Write coverage: 75.0%
- C1.4: partial
- Critical item scored 0: none
- Unverified weight: 0%
- Gate 2 allows: **B** (below 85%)
- Verification coverage: 100%

What this means for you: you can create, update, move, archive and read the records your boards run on, and work with tasks, contacts, templates and conversation history. The gaps are on the automation side. The published documentation shows no way to:
- switch an automation on or off, or edit or delete one
- see exactly what the board webhook sends
- delete comments or files

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes** [Documented, Live-tested]. JSON REST using GET, POST, PUT, PATCH and DELETE on resource paths [S-03a; LT-1]. A few RPC-style paths (`/tasks/search`, `/routing-groups/create`, POST `/list` for reads) are minor.
- **C2.2 Consistent typing: no** [Live-tested, Documented]
  - `number` fields came back as numeric strings 896 times on one board [LT-2].
  - `boolean` fields came back as strings 8 times, and `multiselect` fields as strings 13 times [LT-2].
  - `contactType` came back as both string and array [LT-2].
  - The vendor's own docs say checkbox values may arrive as `true`, `"true"`, `"Yes"` or `1`, and dates as ISO or `MM-DD-YYYY` [S-18].
  - Money is read as `{amount, currency}` with a binary-float `amount`, but written as a bare number [S-12, S-18; LT-2].
  - These are core card fields, not a few non-core exceptions.
- **C2.3 Structured errors: yes** [Live-tested]
  - All nine observed errors used one envelope, `{"error":{"code","message"},"requestId"}`, with stable codes (`CARD_NOT_FOUND`, `UNAUTHORIZED`, `INVALID_DATA`, `MISSING_DATA`, `BOARD_NOT_FOUND`, `NOT_FOUND`) and fitting statuses [LT-4].
  - The spec's generic `Error` schema (`error` as a string) and the documented 429 body `{reason}` describe other shapes [S-03b, S-05]. Observed behavior was scored. A 429 was not met.
- **C2.4 Duplicate prevention: partial** [Documented]. Contact creation is an upsert. No idempotency mechanism is documented for cards, tasks, comments, email or SMS [S-03 keyword counts; A-4].
- **C2.5 Graceful handling under load: partial** [Documented]. A 429 with `Retry-After` and backoff guidance is documented [S-05]. No rate-limit header appeared on about 50 ordinary responses and no 429 was met [LT-5], so evidence parity caps this at partial.
- **C2.6 Pagination: partial** [Documented, Live-tested]
  - `page`/`pageSize` paging with a total `count` worked live: 447 of 447 unique cards [S-04; LT-2].
  - No ordering guarantee is documented, and the guide warns that page boundaries can shift [S-04, S-03c].
  - The observed default page size for contacts (200) differs from the documented default (20) [LT-3].
- **C2.7 Bulk or incremental export: partial** [Documented, Live-tested]. Updated-since filters plus paging work on cards and contacts, and tasks can be filtered by `updatedAt` but not paged [S-03c, S-13; LT-3]. Other resources have no such filter, and there is no bulk or export endpoint [A-10].
- **C2.8 Webhook security and delivery reliability: partial** [Documented]. A `webhookSigningKey` is issued and rotates whenever the webhook is re-pointed [S-03g]. No signature header or algorithm, retry policy or replay guidance is documented [S-03g gap note; S-08].
- **C2.9 Concurrency and conflict control: no** [Documented]. No If-Match, ETag or version-field mechanism is documented (`If-Match` 0, `ETag` 0, `412` 0) [S-03 keyword counts; A-3]. The weak `etag` headers seen on responses have no documented conditional-write behavior [LT-5].
- **C2.10 Versioning and backward compatibility: partial** [Documented, Live-tested]
  - Present: an `X-Api-Version: 1.1` header, a `GET /version` endpoint, and dated deprecation notices in the changelog [S-07 Sep 23, Oct 8; LT-1].
  - Missing: a definition of breaking changes, a notice period of at least 6 months, and Deprecation or Sunset headers [A-6].
  - The terms allow API changes "with or without notice" [S-17].
- **C2.11 Request traceability: yes** [Documented, Live-tested]. `X-Request-Id` is documented as "sent on every response" [S-03b, S-07 Oct 21]. It was present on every response, including 401s, and matched the error body's `requestId` [LT-5].
- **C2.12 Service availability and status transparency: partial** [Documented]
  - No first-party page links to a public status page, and status.getaptly.com could not be loaded [discovery log; A-9].
  - An SLA appears only in the Enterprise plan ("SLA and compliance support") [S-15], which counts as an SLA available only inside a contract.

Checks earned: 6.5 of 12 applicable. Verification coverage: 100%.

What this means for you:
- Errors and request IDs are clean and easy to act on.
- Expect to normalize data types yourself, because numbers and booleans sometimes arrive as text.
- Build your own guards against duplicate records on retries and against two systems overwriting each other.
- Treat webhooks with care until Aptly documents their contents and retries.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: yes** [Documented]. A key can be limited to Read, Insert and Update in any combination [S-01, S-03 header, S-07 Aug 13].
- **C3.2 Scoped credentials: yes** [Documented]. A key can be limited to specific boards and inboxes, to specific permissions, and by resource toggles (Knowledge, Contacts, Users, Templates, Routing Groups, Create Boards, Automations). Out-of-scope requests return 403 `FORBIDDEN` [S-01, S-03].
- **C3.3 Multiple keys: yes** [Documented]. "Give each integration its own key" [S-01]. "Multiple keys from the same company…" [S-05].
- **C3.4 Rotation and revocation: yes** [Documented]. Keys are revoked or archived self-serve in Setup → Developer, can carry an expiry date, and archived keys return 401 [S-01, S-06].
- **C3.5 Test environment and isolation: no** [Documented]. Only a Production server is declared, and no sandbox or test account is documented [S-03, S-08, A-9]. The automation `testMode` fields are not an isolated API test environment.
- **C3.6 Delegated access: partial** [Documented]. The official hosted MCP server signs in with OAuth [S-01]. However, it has "the same broad permissions as the user who signs in… not limited to particular boards or actions" [S-01], so the grant is unscoped. Scoped delegate tokens require the user's session JWT and are not an operator consent flow [S-11, A-7].

Checks earned: 4.5 of 6 applicable. Verification coverage: 100%.

What this means for you: you can give each tool its own read-only or board-limited key and revoke it yourself, which is a real strength. There is no sandbox, so testing happens against live data. An AI assistant connected through MCP gets the full access of whoever signs in.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial** [Documented]. There is a full public reference with per-endpoint pages, authentication instructions and examples [S-02, S-03, S-06]. Gaps:
  - Board webhook events and payload are undocumented [S-03g].
  - `POST /api/platform/user-token` is missing from the spec [S-11].
  - First-party pages disagree on field formats, error shapes, hosts and the key-creation path [S-03b, S-06, S-11, S-12, S-16].
- **C4.2 Reliable machine-consumable integration path: yes** [Documented]. A published, maintained OpenAPI 3.0.3 specification covering 115 operations, also served by the API [S-03, S-02]. The official MCP server can also write (create-card, update-card-field, send-email and others) [S-09].
- **C4.3 AI-readable documentation: yes** [Documented]. `llms.txt` indexes per-endpoint Markdown [S-02], `llms-full.txt` holds a 323 KB API corpus [S-08], and there is a docs-search MCP server [S-10].
- **C4.4 Kept current: yes** [Documented]. The changelog has 50+ dated entries from April 7 to November 12, 2026, including breaking-change and deprecation notes [S-07].
- AI agent path: official MCP, read and write (`https://mcp.getaptly.com/mcp`, OAuth, 33 tools) [S-01, S-09]. Also an OpenAPI 3.0.3 spec, a docs-search MCP server and a browser-only embed SDK; no server-side SDK [S-19]. MCP standard version: not stated [S-09].

Checks earned: 3.5 of 4 applicable. Verification coverage: 100%.

What this means for you: an AI coding tool can read Aptly's docs and spec directly and build against them. Expect to work out webhook contents and some value formats by trial.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes** [Documented]. On an entitled account the operator clicks "Create New Key". There is no approval step [S-01, S-06].
- **C5.2 Not commercially gated: no** [Documented]
  - In the pricing comparison table, "API access" is not included on Essential and is included only on Premium and Enterprise [S-15].
  - The Premium plan card lists "Access to Aptly API", and "Enterprise API" is Enterprise-only [S-15].
  - The API therefore requires the Premium plan.

Gate 1 allows: **C** (C5.2 is no). Verification coverage: 100%.

What this means for you: you can make your own keys, but the entry-level Essential plan does not include the API. You need Premium or higher. The pricing page says there is no free trial, and every plan starts with "Book Demo" [S-15].

## Grade
- Gate 1, open access: allows **C** (API requires the Premium plan)
- Gate 2, documented capability: allows **B** (capability coverage 83.8%, write coverage 75.0%, C1.4 partial, no critical item at 0)
- Letter from the gates: **C**. Binding gate: gate 1.
- Placement share: 14.5 of 22 Category 2–4 checks = 65.9%
- Score math (computed in code): 70 + round(9 × 0.659091) = 70 + round(5.93) = **76 (C)**
- Official MCP server (one-step bump): **yes**. `https://mcp.getaptly.com/mcp` is official, vendor-hosted, and reads and acts on Aptly data [S-01, S-09]. After the step: **77 (C+)**
- **Published numeric score: 77 / 100**
- **Letter grade: C+**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (no group Unable to verify; unverified checklist weight 0%; overall coverage at or above 80%)
- Partial-result flag: no
- Unresolved evaluator disagreements: none. The three runs differed on W2, C1.2, C2.4 and C2.7. All four were resolved against the frozen packet, and none changes the published score (see "Grading runs").

## Good for / Not built for
- Good for: syncing PMS data into Aptly boards; creating, updating, stage-moving and archiving leasing, maintenance and resident cards; managing tasks, contacts, fields and templates; reading email, text and call history; and connecting AI assistants through the official MCP server, all with narrowly scoped, self-serve keys.
- Not built for: switching automations on or off (or editing or deleting them); verified, retry-safe webhook pipelines; duplicate-safe or conflict-safe writes; testing outside production; and any ledger, payment or trust-accounting work.

## Bottom line for a property manager
Aptly's API lets you build real tools on top of your leasing, maintenance and resident boards. You can create and update cards, move them through stages, archive them, complete tasks, manage contacts and templates, and read conversation history. Its biggest strengths are self-serve keys you can limit to read-only or to specific boards, plus a public OpenAPI spec, AI-readable docs and an official MCP server that AI assistants can use.

Its biggest limits:
- The API requires the Premium plan, which is what holds the grade to the C range.
- Data types come back inconsistently.
- The published documentation shows no sandbox, no protection against duplicate creates or overwrites, no way to switch automations on through the API, and no description of what the board webhook sends.

Aptly is not a bank and documents no trust-accounting or security-deposit workflows. It is a workflow and communications layer on top of your PMS, which remains your system of record for leases, ledgers and money.
