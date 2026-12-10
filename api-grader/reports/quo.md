# API Report Card: Quo (formerly OpenPhone) Quo API

**Published score: 90 / 100 (A−)**. Before the MCP step it is 87 (B+). Evidence tier: baseline verified.

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) at high effort, for all three runs and the reconciliation
- Date run: 2026-12-01
- Provisional evidence-packet version or ID: QUO-EP-2026-11-30-P1
- Final evidence-packet version or ID: QUO-EP-2026-11-30-F1 (frozen 2026-11-30 local, 2026-12-01 02:59 UTC)
- Evidence-discovery mode: supplied final packet. No discovery was repeated, no sources were added and no API calls were made during grading.
- Evidence tier: baseline verified
- Credential: one workspace API key. Per S7 and S21, every Quo key has full API access. The tester used it for read (GET) calls only.
- Minimum live-test battery: complete. All five steps were run (T1a–T4g, 22 GET calls).
- Live tests performed:
  - Authentication on the 2026-03-30 and v1 APIs (T1a–T1c).
  - Cursor paging through contacts, calls and messages (T2a–T2f), plus reads of phone numbers and webhooks (T2g, T2h).
  - Filtered and incremental queries: `updatedAt[gte]`, `createdAt[gte]` and `direction`, with a future-date control (T3a–T3d).
  - Seven deliberate errors (T4a–T4g).
  - Rate-limit and correlation headers recorded on every response.
- Documentation-graded checks:
  - The write-path checks: C1.2, C1.3, C2.4, C2.8, C2.9.
  - Also C1.4, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1 and C5.2.
- Checks applicable: 28 of 28 (none N-A, none unverified)

## Final evidence packet manifest
Every source is first-party (Quo / OpenPhone Technologies, Inc.) and was retrieved 2026-11-30 (local).

- **Discovery and docs indexes [Documented]:**
  - S1 `https://www.quo.com/`
  - S2 `https://www.quo.com/llms.txt`
  - S3 `https://www.quo.com/docs/llms.txt`
  - S4 `https://www.quo.com/docs/llms-full.txt`
- **2026-03-30 guides [Documented]:**
  - S5 introduction
  - S6 quickstart
  - S7 authentication
  - S8 making requests
  - S9 sorting and filtering
  - S10 errors
  - S11 rate limits
  - S12 versioning
  - S13 AI and agents
- **Webhook guides [Documented]:**
  - S14 overview
  - S15 signature validation
  - S16 migration guide
  - S17 legacy signature validation
- **OpenAPI specifications [Documented]:**
  - S18 2026-03-30, at `https://cdn.quo.com/public-api/openphone-public-api-2026-03-30-prod.json` (68 operations)
  - S19 v1, at `https://cdn.quo.com/public-api/openphone-public-api-v1-prod.json` (43 operations)
- **v1 guides [Documented]:**
  - S20 introduction
  - S21 authentication
  - S22 response codes
  - S23 rate limits
  - S24 API pricing
- **Changelog and terms [Documented]:**
  - S25 developer changelog, with RSS
  - S26 Developer API Terms of Service
- **MCP pages [Documented]:**
  - S27 overview
  - S28 connect
  - S29 tools
  - S30 security
  - S31 OAuth discovery metadata
  - S32 MCP product page
- **Product, pricing and status pages [Documented]:**
  - S33 pricing
  - S34 API page
  - S35 `status.quo.com`
  - S36 property-management solution page
  - S37 property-management AI answering page
  - S38 building with AI LLMs
  - S39 per-endpoint reference pages
- **Help-center pages added during controlled verification [Documented]:**
  - S40 APIs
  - S41 message opt-out
  - S42 webhooks
  - S43 help-center full-text FAQ entries
  - S44 export data
- **Live calls [Live-tested]:** T1a–T4g, GET calls to `https://api.quo.com`, 2026-12-01 02:51:20–02:51:37 UTC.
- **Standard locations checked:**
  - On `www.quo.com`:
    - 200: `/llms.txt` (marketing content only), `/sitemap.xml`, the status page and `/product/ai/mcp`.
    - 404: `/llms-full.txt`, `/openapi.json`, `/openapi.yaml`, `/swagger.json`, `/changelog`, `/release-notes` and `/.well-known/api-catalog`.
  - On `www.quo.com/docs`:
    - 200: `llms.txt`, `llms-full.txt`, `sitemap.xml`, `changelog` (with RSS) and per-page Markdown (140 of 143 pages).
    - The OpenAPI pages redirect to CDN JSON specs, which return 200 for both versions.
    - 404: `openapi.json`, `openapi.yaml`, `swagger.json` and `release-notes`.
  - The MCP OAuth metadata returns 200.
  - **MCP standard version:** not stated on any Quo page.
- **Documentation-home sequence:** step 1 (vendor pointers) found `https://www.quo.com/docs`. Steps 2 and 3 were also recorded:
  - The `docs.`, `developer.`, `developers.` and `api-docs.` hosts do not resolve.
  - `dev.` is a marketing page.
  - There is no Quo entry in the MCP Registry.
  - Quo's GitHub organization has no SDK, specification or MCP repository, and Quo publishes no npm package.

## Evidence-amendment log
These amendments were made by the tester before the freeze. Nothing was added during grading.
- A1: opt-out status. Added S41 and S43(a). Affects O7, C1.1 and C1.4.
- A2: analytics and export. Added S43(b) and S44. Affects O8 and C2.7.
- A3: user and number lifecycle. Added S43(c). Affects L2 and C1.3.
- A4: deleting a recording or voicemail. No source added (no evidence found). Affects L3.
- A5: idempotency. No source added. Affects C2.4.
- A6: concurrency. No source added. Affects C2.9.
- A7: rate-limit headers. No source added. Affects C2.5.
- A8: request identifiers. No source added. Affects C2.11.
- A9: read-only or scoped keys. No source added. Affects C3.1 and C3.2.
- A10: sandbox. No source added. Affects C3.5.
- A11: delegated access for the REST API. No source added. Affects C3.6.
- A12: deprecation notice. No source added. Affects C2.10.
- A13: webhooks help page. Added S42. Affects C1.4, C2.8 and C5.2.
- A14: APIs help page. Added S40. Affects C5.1 and C5.2.

## Grading runs
- **Evidence session:** run by the tester on 2026-11-30 local (2026-12-01 02:44–02:59 UTC). It covered discovery, controlled verification and the live battery, then froze the packet.
- **Runs 1–3:** run by PLM on 2026-12-01 as three separate, simultaneous subagents. Each received only the methodology file and the frozen packet, with no vendor-specific guidance. Each graded the packet once.
- **Run results:**

| Run | Capability coverage | Placement | Before MCP step | Published |
|---|---|---|---|---|
| Run 1 | 75.0% | 16.0 / 22 | 87 (B+) | 90 (A−) |
| Run 2 | 81.25% | 15.5 / 22 | 86 (B) | 87 (B+) |
| Run 3 | 82.8% | 16.0 / 22 | 87 (B+) | 90 (A−) |

- **Check-level agreement:** 26 of 28 checks were unanimous.
  - C1.1 differed only as a percentage, because of the checklist-row differences in the table below.
  - C2.4 was the only scored check where the runs gave different marks.
  - C1.2 (100%), C1.3 (40%) and the C1.4 mark (partial) were the same in every run.
  - The C1.4 push percentage differed between runs (71–80%), but every figure falls inside the partial band.

| Check or row | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| C2.4 Duplicate prevention | partial | no | partial | **partial** | A "no" needs two things: consequential retries can create duplicates, **and** no mechanism is documented. A key-based mechanism is documented on the official MCP server's Sona start tools, which take an `idempotencyKey` so a retried request never places a second call or starts a second conversation (S29). Those are consequential, billed writes. All three runs credit the same official MCP server elsewhere (C3.6, C4.2), so its evidence is counted here too. The mark is not yes, because the core send (`POST /messages`) and the REST writes have no protection (S10, S18, A5). |
| O2 Messages (SMS/MMS), feeds C1.1 | 0.5 | 1.0 | 1.0 | **0.5** | The row is named "Messages (SMS/MMS)" and must be scored as written. MMS can be read (the `media` array, S5), but sending MMS is documented as unsupported: "MMS is not supported in the current API version" (S24), and the 2026-11-03 changelog entry says text only, no media yet (S25). That is a missing non-critical operation, which scores 0.5. Runs 2 and 3 recorded the same limitation but did not apply the 0.5 rule. |
| O4 Users and phone numbers, feeds C1.1 | 0.5 | 1.0 | 1.0 | **1.0** | The object can be listed and retrieved, number members can be read, and number name, hours and settings can be updated (S18; T1a, T2g). The missing user and number writes (enable, disable, reassign) are exactly lifecycle row L2, which is already 0.0. Lowering O4 for the same gap would count it twice. |
| O8 Analytics or reports, feeds C1.1 | 0.5 | 0.0 | 0.5 | **0.5** | There is no REST endpoint (packet §5.3, S44). Grouped, read-only totals are available through the official MCP `get-analytics` tool (S29). An official MCP server is a qualifying vendor interface, so the item is present but limited. Its aggregate-only output earns 0.5. |

- **Unresolved disagreements:** none remain after resolution. The resolved O2, O4 and O8 rows do not affect the score: capability coverage ranges from 75.0% to 82.8% across every run, always below 85%, and gate 1 holds the letter at B either way.
- **Score sensitivity (disclosed):** C2.4 decides the score.
  - Resolved as partial (as here): 16/22 → 87 (B+) → MCP step → **90 (A−)**.
  - If C2.4 were "no" (run 2's mark): 15.5/22 → 86 (B) → MCP step → **87 (B+)**.
  - The resolved score sits on a rounding line: 9 × 0.7273 = 6.545, which rounds up to 7.

## API eligibility
- Qualifying API: yes
- Interface label: none. Quo has a public REST API and an official hosted MCP server.
- API operator: OpenPhone Technologies, Inc., which owns and operates the service and the API [Documented: S26, Developer API Terms of Service, opening and §2.1]
- Access or credential issuer: Quo. A workspace owner or admin generates keys in Workspace Settings → API [Documented: S7; S21; S40]
- Eligibility basis:
  - Two public OpenAPI 3.1.0 specifications for `https://api.quo.com`: version 2026-03-30 with 68 operations, and v1 with 43 [Documented: S18, S19].
  - The supplied key authenticated and read live data [Live-tested: T1a–T1c].

## Context
- Product type: Phone/communications
- What the API is for:
  - The Quo API lets an operator read the business's call and text history, including recordings, transcripts, summaries and voicemail.
  - It can send texts, keep contacts in sync and manage tasks.
  - It can push real-time webhooks for calls, messages, contacts and tasks.
  - Its core objects are calls, messages, contacts, users and phone numbers.

## Provider and property-management fit
- What this product is: a cloud business phone and texting system for small businesses [Documented: S1 page title; S2]
- Bank status: N-A [S2, S33: a phone and communications product]
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: phone service per user, shared numbers, a team inbox, recordings and transcription, the Sona AI agent, and API and MCP access on every plan [Documented: S33 "All plans include"]
- Property-management fit: **dedicated PM offering** [Documented: S36 `/solutions/property-management`; S37 `/answering-service/property-management`]
- Documented PM-specific workflows. All of these are product features, not API workflows:
  - routing calls by property and on-call schedule (maintenance or leasing)
  - after-hours capture
  - one inbox for residents, owners and vendors
  - repair tasks created from calls and texts
  - call analytics by property [S36]
  - Sona answering tenant and prospect calls and collecting the unit number and issue for maintenance requests [S37]
  - No PMS integration and no PM-specific API workflow is documented [S36].
- Trust or fiduciary workflow support: N-A (the product does not hold or move client funds)
- Operational role and dependencies: Quo is the communications layer. An operator still needs a PMS as the system of record, and can link the two through the contact `externalId` field (S18).

## Coverage classification (fixed before inspection)
- Checklist: the published Phone/communications list, frozen at 2026-12-01T02:44:44Z before any API documentation was opened. No deviation.
- Size: 14 items, total weight 32. Objects: 8 items, weight 18. Workflows: 3 items, weight 9. Lifecycle actions: 3 items, weight 5. The weights were re-added in code and match the packet.
- One missing critical item = 3 / 32 = **9.375%** of capability coverage

| Item | Kind | Class | Weight | Present / partial / alert-only / absent | Score |
|---|---|---|---|---|---|
| O1 Calls and call logs | object | critical | 3 | Present. List, retrieve and filter calls; include summary and voicemail [S18 `/calls*`; T2c, T2d, T3c] | 1.0 |
| O2 Messages (SMS/MMS) | object | critical | 3 | Partial. List, retrieve (with media), send text and retry all work, but sending MMS is not supported [S18 `/messages*`; S24; S25 2026-11-03; T2e, T2f, T3b] | 0.5 |
| O3 Contacts | object | critical | 3 | Present. List, search, retrieve, create, update and delete, plus notes, properties and shares [S18; S19; T2a, T2b] | 1.0 |
| O4 Users and phone numbers | object | important | 2 | Present. Read users and numbers and number members; update number name, business hours and settings [S18; T1a, T2g]. User and number lifecycle is scored in L2 | 1.0 |
| O5 Recordings or transcripts | object | important | 2 | Present. Generated records, read only: `GET /calls/{callId}/recordings`, `/transcripts`, `include=summary` [S18]; v1 `/v1/call-recordings`, `/v1/call-transcripts`, `/v1/call-summaries` [S19] | 1.0 |
| O6 Voicemail | object | important | 2 | Present. `include=voicemail` [S18]; `GET /v1/call-voicemails/{callId}` [S19] | 1.0 |
| O7 Text-message consent and opt-out status | object | important | 2 | Absent. No field or endpoint exposes it; it appears only as a `User Opted Out` error on a send [S18; S19 `0201400`]. The help center says there is no master opt-out list [S43(a); S41] | 0.0 |
| O8 Analytics or reports | object | optional | 1 | Partial. No REST endpoint [§5.3]; grouped, read-only totals are available only through the official MCP `get-analytics` tool [S29] | 0.5 |
| W1 Send a message | workflow | critical | 3 | Present. `POST /messages` (up to 10 recipients) [S18; S25 2026-11-03]; `POST /v1/messages` [S19] | 1.0 |
| W2 Read call and message history | workflow | critical | 3 | Present, live-tested [S18; T2c–T2f, T3b, T3c] | 1.0 |
| W3 Create or update contacts | workflow | critical | 3 | Present. `POST /contacts`, `PATCH /contacts/{contactId}` [S18]; v1 equivalents [S19] | 1.0 |
| L1 Delete or archive a contact | lifecycle | important | 2 | Present. `DELETE /contacts/{contactId}` (204) [S18]; `DELETE /v1/contacts/{id}` [S19] | 1.0 |
| L2 Enable, disable, or reassign a user or number | lifecycle | important | 2 | Absent from both specs and from the MCP server; in-app only [§5.3; S29; S43(c)] | 0.0 |
| L3 Delete a recording or voicemail | lifecycle | optional | 1 | Absent from both specs and from the MCP server [§5.3; S29; A4] | 0.0 |

## Functional coverage map
- **Core objects:**
  - Present: calls (critical, 3), contacts (critical, 3), users and phone numbers (important, 2), recordings and transcripts (important, 2, read-only by nature), voicemail (important, 2, read-only by nature).
  - Partial: messages (critical, 3; no MMS send), analytics (optional, 1; MCP only).
  - Absent: opt-out status (important, 2).
- **Primary operational workflows:** send a text (single or group); read call and message history; create, update and delete contacts. Also available: tasks, conversation status (read, done, open), and webhook subscription management.
- **Lifecycle actions:**
  - Present: delete a contact (important, 2).
  - Absent: enable, disable or reassign a user or number (important, 2); delete a recording or voicemail (optional, 1).

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: **77.8%** (14 / 18) [Documented + Live-tested; see the table]
- C1.2 Write coverage: **100%** (W1, W3) [Documented: S18 `POST /messages`, `POST /contacts`, `PATCH /contacts/{contactId}`]
- C1.3 Lifecycle coverage: **40.0%** (2 / 5) [Documented: S18 `DELETE /contacts/{contactId}`; §5.3 absences]
- C1.4 Change notification: **partial** [Documented: S18 `POST /webhooks` events enum; S14]
  - Webhooks cover calls (`call.*`), messages (`message.received`, `message.delivered`, `message.failed`, `message.undelivered`), contacts (`contact.created`, `contact.updated`, `contact.deleted`), recordings and transcripts, and voicemail.
  - Nothing covers users and numbers, opt-out status, or user and number reassignment.
  - Weighted push coverage of the critical-plus-important state changes is 21/27 = 77.8%, inside the 0.50–0.84 partial band. W2 is excluded because it is a read-only workflow; every run's alternative basis (71–80%) also lands in that band.
  - Efficient incremental polling also works [Live-tested: T3a–T3d].

Gate 2 math: capability coverage = **78.1%** (25 / 32); write coverage 100%; C1.4 partial; no critical item scored 0; unverified weight 0%. **Gate 2 allows: B** (coverage below 85%). Verification coverage = 4/4 = 100%.

What this means for you: you can get nearly everything that matters out of Quo, including calls, texts, recordings, transcripts, voicemail and contacts, and you can send texts and keep contacts in sync. The published documentation shows no way to:
- see which tenants have texted STOP
- turn staff seats or numbers on or off, or reassign them
- delete a recording
- send a picture message (MMS) through the API

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes.** A REST/JSON API with standard verbs and resource paths [Documented: S5, S8, S18; Live-tested: T1a–T3d].
- **C2.2 Consistent typing: yes.**
  - IDs are always strings, timestamps are ISO 8601 UTC strings, `duration` is an integer, enums are typed, and the core objects have no money fields [Documented: S18 field types, S8; Live-tested: T1a–T3c].
  - The only mismatch is a capitalized `errors[].schema.type` value ("Integer") in an error-detail field, which is cosmetic and not core.
- **C2.3 Structured errors: partial.**
  - Every error uses one structured envelope (`title`, `message`, `docs`, `trace`, `errors[]`) with correct HTTP status semantics [Documented: S10; Live-tested: T4a–T4e].
  - **Limitation:** the current 2026-03-30 version has no populated, machine-readable error `code`. Only v1 carries `code` [S19; T4f, T4g], so the error shape differs between the two versions.
- **C2.4 Duplicate prevention: partial** (graded from documentation).
  - The official MCP Sona start tools take an `idempotencyKey` [Documented: S29].
  - **Limitation:** REST writes, including `POST /messages`, have no idempotency key, and the docs warn that a retried POST can repeat its effect [S10; S18; A5].
  - Resolved from a split vote; see "Grading runs".
- **C2.5 Graceful handling under load: yes.**
  - The docs describe a 429 at 10 requests per second per key, with numeric exponential-backoff guidance [Documented: S10, S11].
  - `ratelimit` and `ratelimit-policy` headers were observed on every live response [Live-tested: T1a–T4g].
  - No `Retry-After` header is documented or observed.
- **C2.6 Pagination: yes.**
  - Cursor paging with `limit`/`after` and `nextCursor`; a null cursor means the end; each endpoint's fixed order is documented [Documented: S8, S9].
  - Live paging showed no overlap between pages and a steady newest-first order [Live-tested: T2a–T2f].
- **C2.7 Bulk or incremental export: partial.**
  - Incremental sync works with `updatedAt[gte]`/`createdAt[gte]` plus pagination [Documented: S9; Live-tested: T3a–T3d].
  - **Limitation:** there is no bulk or async export path. The help center says bulk export through the API is "not yet" available [S43(b)], and the CSV export is in-app only [S44].
- **C2.8 Webhook security and delivery reliability: yes** (graded from documentation).
  - Deliveries are signed with HMAC-SHA256 over `webhook-id.timestamp.body`.
  - The retry schedule is documented: 8 attempts over about 27.5 hours, plus manual retry.
  - The docs give `webhook-id` idempotency guidance, replay protection by timestamp, and signing-secret rotation [Documented: S14, S15, S18].
- **C2.9 Concurrency and conflict control: no** (graded from documentation). There is no ETag/If-Match/412 or version-token mechanism. The task `revision` field appears in responses only, and the contact 409 is not described [Documented: S18; A6]. A weak `etag` header was observed but is undocumented and was not tested for enforcement.
- **C2.10 Versioning and backward compatibility: partial.**
  - It has explicit version identifiers (the `Quo-Api-Version` date header and the `/v1` path) and a written definition of breaking versus non-breaking changes [Documented: S12].
  - **Missing:**
    - a minimum deprecation notice period
    - `Deprecation`/`Sunset` signals
    - The terms also let OpenPhone modify the API "at any time" [S26 §2.4].
- **C2.11 Request traceability: partial.**
  - A unique `x-correlation-id` was on every response [Live-tested: T1a–T4g], but it is undocumented [A8].
  - The documented `trace` id that support can use appears only in error bodies, and "not always" [S10]. It was absent on T4g.
- **C2.12 Service availability and status transparency: yes.** The public status page has a "Quo API" component with 90-day uptime (100%) and an incident-history RSS feed [Documented: S35].

Checks earned: **8.5 of 12** applicable. Verification coverage = 12/12 = 100%. Evidence parity: C2.5 and C2.6 are yes only because they were observed live. C2.3 and C2.11 were observed and scored on what was observed.

What this means for you: the API behaves predictably, with clean paging, visible rate limits, signed and retried webhooks, and a public status page. The documentation shows two weak spots:
- If a "send text" request is retried, the tenant could get the text twice. Nothing on the core send prevents that.
- If two tools edit the same contact, the last write wins.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: no.** Each key has full access to the workspace's API, with admin-level reach [Documented: S7, S21; A9].
- **C3.2 Scoped credentials: partial.**
  - REST keys are all-or-nothing [S7].
  - The official MCP connection is limited to the authorizing user's access and numbers, and Quo advises using the user with the narrowest access [Documented: S27, S30; S18 "with an OAuth token" descriptions].
  - This is role-based scoping only, and what each scope grants is not documented [S31].
- **C3.3 Multiple keys: yes.** Separate named keys per integration are supported [Documented: S7, S21].
- **C3.4 Rotation and revocation: yes.** Self-serve: Workspace Settings → API → Delete, effective immediately, and other keys keep working [Documented: S7, S21].
- **C3.5 Test environment and isolation: no.** No sandbox, test mode or test account is documented; webhook test events are the only test feature [Documented: A10; S14].
- **C3.6 Delegated access: yes.**
  - The official hosted MCP server uses OAuth 2.1 Authorization Code with S256 PKCE, dynamic client registration and user consent [Documented: S28, S31, S32].
  - Scopes are published, there is a revocation endpoint, and the operator can disconnect at any time [S28, S31, S32].
  - The REST API itself has no OAuth flow [A11].

Checks earned: **3.5 of 6** applicable. Verification coverage = 6/6 = 100%.

What this means for you: you can give each integration or AI agent its own key and kill it instantly. But every key can do everything, including send texts and delete contacts. There is no test account to practice in, so build carefully against your live workspace. The safer way to connect Claude or ChatGPT is Quo's official connector, which uses a sign-in rather than a pasted key.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: yes.** Full guides and per-endpoint reference with worked examples. 65 of 68 current operations have response examples; the three without are non-core [Documented: S5–S15, S18, S39].
- **C4.2 Machine-consumable integration path: yes.** Public OpenAPI 3.1.0 specifications for both API versions, which the vendor calls the ground truth for codegen; the official MCP server is read-write [Documented: S18, S19, S13, S29]. There are no official SDKs.
- **C4.3 AI-readable documentation: yes.** `https://www.quo.com/docs/llms.txt` indexes the full docs, `llms-full.txt` is the entire docs as one 230 KB file, and every page is available as Markdown [Documented: S3, S4; §4.2].
- **C4.4 Kept current: yes.** The developer changelog has 51 dated entries through 2026-11-24 and an RSS feed, and covers both the REST API and MCP [Documented: S25]. One small lag: the `contact.note.*` events announced on 2026-11-19 are not yet in the spec's event list [S18].
- **AI agent path:** official MCP (read-write), plus two OpenAPI 3.1.0 specifications; no SDKs. MCP standard version checked: not stated on any Quo page, and not observable without an OAuth sign-in [S28; §4.2].

Checks earned: **4 of 4** applicable. Verification coverage = 4/4 = 100%.

What this means for you: this is a standout. An AI coding tool can read Quo's docs directly and build against them reliably, and Claude or ChatGPT can connect to your Quo account through an official connector.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** An owner or admin generates keys in the app, with no approval step [Documented: S7, S21, S40].
- **C5.2 Not commercially gated: partial.**
  - The API, webhooks and the MCP connector are included on every plan, with no monthly API fee [Documented: S33 "All plans include"; S40; S32].
  - **Limitations:**
    - Texts sent through the API are a metered add-on, "Automated SMS (API, Zapier, Make)", at 1¢ per segment from prepaid credits [S33; S24].
    - The call transcripts and summaries the API reads require the Business plan [S33; S29].

Gate 1 allows: **B** (C5.1 yes, C5.2 partial). Verification coverage = 2/2 = 100%.

What this means for you: any paying Quo customer can switch on the API today without a sales call. Budget about a penny per automated text, and plan on the Business tier if you want transcripts.

## Grade
- Gate 1, open access: allows **B** (C5.2 partial: API-sent texts are a paid add-on, and transcripts are tier-gated)
- Gate 2, documented capability: allows **B** (capability coverage 78.1%, below 85%; write coverage 100%; C1.4 partial; no critical item at 0)
- Letter from the gates: **B**; binding gate: **both**
- Placement share: 16.0 of 22 Category 2–4 checks = 72.73%
- Score math: 80 + round(9 × 0.727273 = 6.545) = **87 (B+)**
- Official MCP server (one-step bump): **yes**. Quo operates a hosted server at `https://mcp.quo.com/mcp` that reads and acts on workspace data [S27, S28, S29]. After the step: **90 (A−)**.
- Published numeric score: **90 / 100**
- Letter grade: **A−**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28/28). No group is Unable to verify; unverified checklist weight is 0%.
- Partial-result flag: no
- Unresolved evaluator disagreements: none after resolution. C2.4 was resolved from a 2–1 split. Run 2's alternate mark ("no") would publish 87 (B+); see "Grading runs".

## Good for / Not built for
- **Good for:**
  - syncing calls, texts, recordings, transcripts and voicemail into your PMS, CRM or data warehouse
  - sending automated texts
  - two-way contact sync
  - automations triggered by webhooks
  - letting Claude or ChatGPT work in your Quo inbox through the official connector
- **Not built for, going by the published documentation:**
  - reading tenants' opt-out (STOP) status
  - managing staff seats or number assignments
  - sending MMS
  - bulk export
  - deleting recordings
  - testing in a sandbox

## Bottom line for a property manager
Quo's API is one of the easier phone-system APIs to build on. You can pull every call, text, recording, transcript and voicemail into your own tools, send automated texts, and keep tenant and owner contacts in sync with your PMS. Its biggest strength is AI readiness: the documentation is published in formats AI coding tools read directly, there is a public OpenAPI specification, and an official Claude and ChatGPT connector uses a proper sign-in instead of a shared key.

Its biggest limitation is safety for automation. Every key has full power and there is no sandbox. The published documentation also shows no way to stop a retried text from sending twice, or to read which tenants have opted out. Quo is not a bank and not a PMS. It is the communications layer, so you still need your PMS as the system of record and would link the two through contact IDs.
