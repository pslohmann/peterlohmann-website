# API Report Card: Blanket (Super CRM and Super Brain API)

**Grade: B+ (87 / 100)**

Source codes (S1–S12, D1, D2, L1, L2) and test names (such as `e6`) are the ones used in the evidence packet. "Packet §" means a section of the packet. The manifest below lists each source.

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) at high effort, for all three grading runs. Claude Opus 5.6 compared the runs, recalculated the score and wrote this report.
- Date run: 2026-12-29
- Provisional evidence-packet version or ID: BLANKET-EP-2026-12-28-P1
- Final evidence-packet version or ID: BLANKET-EP-2026-12-28-F2 (frozen 2026-12-28; file SHA-256 `3fad4511a50792668253bfa3d12635d4baaed2da3f0a785187fecce3b8a8169e`)
- Evidence-discovery mode: supplied final packet (the evidence session that built it used tool-enabled discovery)
- Evidence tier: baseline verified
- Credential: two of the operator's own keys for one production workspace, used for read calls only. Key A appears to be a workspace key and key B is a personal key. Their permission level (read-only or full access) was not stated or tested.
- Minimum live-test battery: complete (steps 1–5)
- Live tests performed (2026-12-28, 283 calls, all reads):
  - Authentication on the MCP server and the REST/GraphQL API
  - Reading and paging contacts, messages, reports, pipelines, cards, tasks, notes, tags, automations and custom fields
  - Updated-since filters
  - Deliberate read errors
  - Rate-limit and tracing headers
- Documentation-graded checks: C1.2, C1.3, C2.4, C2.8, C2.9 (write-path checks), and C3.1–C3.4 (credential controls)
- Checks applicable: 28 of 28 (no N-A or unverified checks)

## Final evidence packet manifest

| ID | Source | Label |
|---|---|---|
| S1 | https://blankethomes.com/ and https://blankethomes.com/about/ | Documented |
| S2 | https://blankethomes.com/llms.txt | Documented |
| S3 | https://blankethomes.com/super-crm/ | Documented |
| S4 | https://blankethomes.com/super-brain/ | Documented |
| S5 | https://blankethomes.com/pricing/ | Documented |
| S6 | https://blankethomes.com/blog/super-brain/ and https://blankethomes.com/blog/property-management-chat-gpt/ | Documented |
| S7 | https://blankethomes.com/faq/ | Documented |
| S8 | https://blankethomes.com/security-policy/ | Documented |
| S9 | https://blankethomes.com/terms-of-use/ | Documented |
| S10 | https://blankethomes.com/privacy-policy/ | Documented |
| S11 | https://api.blankethomes.com/.well-known/oauth-protected-resource | Documented |
| S12 | https://auth.blankethomes.com/v1/apps/P2bIxsiEcyH9cUguTWj6iJLcZNza/.well-known/openid-configuration | Documented |
| D1 | "Blanket for your AI" (version 2026-11), a file the vendor offers inside the app under Settings > API & MCP. Extracts are saved in the packet. | Discovered (supplied by operator) |
| D2 | Operator's screenshot of the key-creation window, transcribed in the packet | Discovered (supplied by operator) |
| L1 | https://api.blankethomes.com/mcp (official MCP server) | Live-tested |
| L2 | https://api.blankethomes.com/external (REST and GraphQL) | Live-tested |

Standard locations checked on 2026-12-28 (packet §3):

| Location | Result |
|---|---|
| Vendor pointers on blankethomes.com | No developer or API documentation link. The footer links to llms.txt and the product menu links to the Super Brain page. |
| docs., developer., developers., api-docs., status. and support.blankethomes.com | These hosts do not exist |
| api.blankethomes.com (root) | 404 with no documentation link; this host serves the API |
| dev.blankethomes.com | Connection timed out |
| app.blankethomes.com | 404 |
| help.blankethomes.com | Login-gated; no article read or used |
| /llms.txt | Root domain: found, a product and marketing index. API host: 404. |
| /llms-full.txt, /openapi.json, /openapi.yaml, /swagger.json | 404 on both hosts |
| /sitemap.xml | Root domain: found. API host: 404. |
| /changelog, /release-notes | 404 on both hosts |
| /.well-known/api-catalog | 404 on both hosts |
| /status, /mcp, /developers, /api, /integrations (root domain) | 404 |
| /docs (root domain) | Redirects to the marketing FAQ |
| MCP Registry, GitHub, npm, PyPI | No Blanket listing found |
| Web searches for "API documentation" and "MCP server" | No documentation returned |

Gated sources that were named but not supplied (packet §3c): the `openapi.json` API reference, the help center, the in-app API & MCP settings pages (only D2 was supplied), and the zip version of the vendor file (`README.md`, `tools.json`).

## Evidence-amendment log
- **C3.6:** S12 was added to show the sign-in flow, scopes and revocation.
- **C3.5:** S8 section 7 was added because it mentions test accounts for security researchers.
- **C4.2 and the AI agent path:** live test `v1_mcp_version` was added to find the newest MCP version offered.
- **C2.3:** live test `v2_report_status_second` was added to repeat a documented read that returned 401.
- **C1.1, C1.3:** live test `v3_capabilities` was added to capture the vendor's own capability summary.
- **Correction, F1 replaced by F2:** F1 wrongly said the workspace held no pipelines. Key A could not see those records. The operator supplied key B, and the core reads were run again. The packet lists C1.1, C1.4, C2.2, C2.3, C2.5, C2.6, C2.7, C2.11, C3.2 and C3.3 as possibly affected.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-12-28
- Runs 1–3 (this prompt and the frozen packet only; no vendor-specific guidance): 2026-12-29, run at the same time as three separate subagents
- Check-level agreement: 28 of 28 checks unanimous. All 18 coverage-table rows also received the same score in all three runs.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| None differed | – | – | – | – | – |

| Result | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| Capability coverage | 78.4% | 78.4% | 78.4% |
| Placement share | 10 of 22 | 10 of 22 | 10 of 22 |
| Score before the MCP step | 84 (B) | 84 (B) | 84 (B) |
| Published score | 87 (B+) | 87 (B+) | 87 (B+) |

- Unresolved disagreements: none.
- **Close call that matters: C4.1 and C4.3.** All three runs marked both checks `no`. Runs 2 and 3 noted that `unverified` was a possible reading, because Blanket's API reference exists behind a login.
  - The `no` marks stand. The full documentation search was completed, and it showed that no public reference or public AI-readable API documentation was found. These checks credit only public documentation, so the login-only reference could not have earned them.
  - If only one of the two were `unverified`, the published result would still be 87 (B+).
  - If both were `unverified`, only 2 of 4 Category 4 checks (50%) would be verified. That is below the 70% minimum, so **the grade would be withheld**.

## API eligibility
- Qualifying API: yes
- Interface label: none (a REST and GraphQL API exists, so "MCP only" does not apply)
- API operator: Blanket Partners Inc. (S9 [Documented]; API host named in S8 [Documented])
- Access or credential issuer: Blanket, through Settings > API & MCP in the app (S4, S6 [Documented]; D1 B2, D2 [Discovered (supplied)])
- Eligibility basis: Blanket runs a REST and read-only GraphQL API at `https://api.blankethomes.com/external` and an official MCP server at `https://api.blankethomes.com/mcp`. Both expose Blanket's own CRM records and actions. (D1 B3 and Part C [Discovered (supplied)]; packet §6.1, §6.3, §6.7 [Live-tested])

## Context
- Product type: Workflow/CRM tool
- What the API is for and its core objects and workflows: Blanket is a CRM that property managers use to win, keep and grow owner relationships. Its core objects are contacts, properties, pipelines, cards, tasks, automations and conversations. The core workflows are creating and updating those records, moving cards through stages, and starting or reacting to automations.

## Provider and property-management fit
- What this product is: a CRM with built-in AI tools for property managers, covering the owner relationship from first lead to retention (S1, S3 [Documented]).
- Bank status, when relevant: N-A. The reviewed material does not present Blanket as holding or moving client funds.
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: a software subscription. Super BDM, Super PM and Super Broker each start at $299 a month, and the Bundle is custom priced. The CRM, API and MCP server are included in every plan (S5, S7 [Documented]).
- Property-management fit: PM-specialized (S1, S3 [Documented])
- Documented PM-specific workflows: owner lead pipelines, owner-risk and retention tracking, rent analysis reports, owner dashboards, lead finding by service area, and referral-partner tracking (D1 Part E [Discovered (supplied)]; S3 [Documented])
- Trust or fiduciary workflow support, when relevant: N-A. No trust, escrow or security-deposit workflow is documented, and Blanket describes the PMS as keeping the property and tenant side (S2 [Documented]).
- Operational role and dependencies: Blanket is the owner-side system of record. An operator still needs a property management system for the property and tenant side (S2, S7 [Documented]).

## Coverage classification (fixed before inspection)
- Checklist: Workflow/CRM published list, with no deviation (packet §2)
- Size: 18 items, 37 total weight (objects 11, 21 · workflows 2, 6 · lifecycle actions 5, 10). The weights were re-added from the rows and match the packet.
- One missing critical item = 8.1% of capability coverage

| # | Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|---|
| 1 | Records | object | critical | 3 | Present | 1.0 |
| 2 | Automations/triggers | object | critical | 3 | Partial | 0.5 |
| 3 | Boards/pipelines | object | important | 2 | Present | 1.0 |
| 4 | Custom fields | object | important | 2 | Present | 1.0 |
| 5 | Tasks/activities | object | important | 2 | Present | 1.0 |
| 6 | Users/assignees | object | important | 2 | Present | 1.0 |
| 7 | Templates or checklists | object | important | 2 | Absent | 0.0 |
| 8 | Email and text conversation history | object | important | 2 | Present | 1.0 |
| 9 | Notes/comments | object | optional | 1 | Present | 1.0 |
| 10 | Files | object | optional | 1 | Partial | 0.5 |
| 11 | Reporting/exports | object | optional | 1 | Present | 1.0 |
| 12 | Create/update records | workflow | critical | 3 | Present | 1.0 |
| 13 | Fire and receive triggers | workflow | critical | 3 | Partial | 0.5 |
| 14 | Move a record through stages or statuses | lifecycle | critical | 3 | Present | 1.0 |
| 15 | Archive or delete a record | lifecycle | important | 2 | Present | 1.0 |
| 16 | Enable or disable an automation | lifecycle | important | 2 | Absent | 0.0 |
| 17 | Complete a task | lifecycle | important | 2 | Present | 1.0 |
| 18 | Delete notes or files | lifecycle | optional | 1 | Partial | 0.5 |

## Functional coverage map

Write actions come from D1 B3 [Discovered (supplied)] unless noted. Reads marked "live" are [Live-tested].

**Core objects**
- **Records (critical, 3): present.** Contacts and cards can be created, changed and deleted. Properties can be created, changed and archived. Live: 2,753 contacts and 177 cards read (packet §6.7).
- **Automations/triggers (critical, 3): partial.** Automations can be read (39 live, §6.7), and `POST /items/automations/run` runs a pipeline's create-time automations on existing cards. The documentation shows no way to create or edit one (§7).
- **Boards/pipelines (important, 2): present.** Pipelines and stages can be created, changed and deleted. Live: 7 pipelines and 28 stages read.
- **Custom fields (important, 2): present.** Pipeline fields can be created, changed and deleted, and values can be set on records. Live: 44 fields read.
- **Tasks/activities (important, 2): present.** Tasks can be created, changed and deleted, and card activity can be read (live, `p3_tasks`, `d1_card`).
- **Users/assignees (important, 2): present.** People can be assigned to cards, tasks and contacts, and assignees can be read (D1 D2; schema §6.2). The live user-profile list returned no rows for either key.
- **Templates or checklists (important, 2): absent.** No endpoint or tool for task or process templates was found (§7).
- **Email and text conversation history (important, 2): present.** 6,270 messages were read live (§6.3). Emails and texts can be sent with `POST /send-email` and `POST /send-sms`.
- **Notes/comments (optional, 1): present.** Notes can be read (live, `p6_notes`) and added with `blanket_add_note` (§6.1) or `POST /comments`.
- **Files (optional, 1): partial.** Attachment details and signed documents can be read, and files can be added to the company Brain. No endpoint attaches a file to a contact, property or card (§7).
- **Reporting/exports (optional, 1): present.** Company and pipeline reports (D1 Part E) and Property Analyzer reports (live, `r2_report`) are available.

**Primary operational workflows**
- **Create/update records (critical, 3): present.** `POST` and `PATCH` on `/contacts` and `/items`; `POST` and `PUT` on `/property`.
- **Fire and receive triggers (critical, 3): partial.** Automations can be started through the API. A pipeline webhook is mentioned in D1 C4, but no source gives setup steps, an event list or the payload format (§7).

**Lifecycle actions**
- **Move a record through stages (critical, 3): present.** `PATCH /items/{id}` with `stageID`.
- **Archive or delete a record (important, 2): present.** `archived` and `DELETE` on cards, `isArchived` and `DELETE` on contacts, `isArchive` on properties.
- **Enable or disable an automation (important, 2): absent.** No endpoint or tool turns an automation on or off (§6.1, §7).
- **Complete a task (important, 2): present.** `PATCH /tasks/{id}` with `status`.
- **Delete notes or files (optional, 1): partial.** Brain documents can be deleted. No way to delete a note or comment is documented.

## Category 1: Functional Coverage and Usefulness (gate 2)
- **C1.1 Object coverage: 81.0%** (17 of 21 weighted points) [Discovered (supplied); Live-tested] D1 B3; packet §6.2, §6.3, §6.7
- **C1.2 Write coverage: 75.0%** (4.5 of 6) [Discovered (supplied)] D1 B3 and C4; packet §7
- **C1.3 Lifecycle coverage: 75.0%** (7.5 of 10) [Discovered (supplied)] D1 B3; packet §6.1 tool facts, §7
- **C1.4 Change notification: partial** [Discovered (supplied); Live-tested] D1 C4; `q_comms_since`, `c2_contacts_since`, `f_items_since_p1`. The limitation: a pipeline webhook is mentioned with no event list. The dependable route is polling with an updated-since filter, which worked in live tests. The filter runs inside each page, so every page must still be read.

Gate 2 math: capability coverage = 29 ÷ 37 = 78.4% over 37 weight; write coverage 75.0%; C1.4 partial; critical item scored 0: none; unverified weight: 0%; gate 2 allows: B; verification coverage = 100%

What this means for you: the documentation covers most of what you do in the CRM each day: adding contacts, moving cards, assigning tasks and sending messages. The main gaps are automations, which can be read and run but not built or switched on and off, and process templates, which are missing.

## Category 2: API Design, Reliability, and Operability (placement)

| Check | Mark | Label | Evidence and reason |
|---|---|---|---|
| C2.1 Modern conventions | yes | Discovered (supplied); Live-tested | D1 B3; L2. REST paths and standard verbs for changes, plus read-only GraphQL for lists. |
| C2.2 Consistent typing | partial | Live-tested | Packet §6.2, `r2_report`, `d1_card`. IDs and booleans are consistent. Money is not: rents are whole numbers, other amounts are decimals, and card value and cost are floating-point fields. |
| C2.3 Structured errors | partial | Live-tested | `e2`, `e3`, `e5`, `e6`, `e8`, `r1_report_status`; packet §8. REST errors carry a numeric code and message. GraphQL errors come back as HTTP 200 in a different shape, code 4000 has two meanings, the documented `errorID` was not seen, and a documented read returned 401. |
| C2.4 Duplicate prevention | partial | Discovered (supplied) | D1 B3; packet §7. Reports, tasks, automation runs, imports, owner scans and service areas have protection. Contacts, properties, cards, comments, emails, texts and calls have none documented. |
| C2.5 Graceful handling under load | yes | Discovered (supplied); Live-tested | D1 B3 documents 429 with `Retry-After`. Rate-limit headers were seen on ordinary live reads (packet §6). |
| C2.6 Pagination | partial | Discovered (supplied); Live-tested | D1 C1; `c1_contacts_all`. A full list of 2,753 contacts was read with no duplicates, but the report list is documented as having no set order, the live lists were unsorted, and there is no total count. |
| C2.7 Bulk or incremental export | partial | Live-tested | `c2_contacts_since`, `q_comms_since`; packet §7. Updated-since reads work on standard lists. No bulk export path was found. |
| C2.8 Webhook security and delivery | no | Discovered (supplied) | D1 C4; packet §7. A pipeline webhook is mentioned, with no signing method, retry policy or repeat-delivery guidance. |
| C2.9 Concurrency control | partial | Discovered (supplied) | D1 B3; packet §7. Drafts, Brain documents and skills check for stale edits. Contacts, properties, cards, pipelines and tasks do not. |
| C2.10 Versioning | no | Discovered (supplied); Live-tested | D1 header; packet §6, §7. D1 says "for Blanket API 2", but there is no version in the address or headers and no policy on breaking changes. |
| C2.11 Request traceability | no | Live-tested | Packet §6, §6.7. No response carried a request or trace ID, and none is documented. |
| C2.12 Status transparency | no | Documented | Packet §3a, §3b. No public status page, uptime figure or SLA was found. |

Checks earned: 5 of 12 applicable; verification coverage = 100%

What this means for you: everyday reads work, and the API tells your code how close it is to the rate limit. Changes carry more risk. If a request to add a contact or send a text times out, no documented safeguard stops a retry from doing it twice. There is also no public page to check when something is down.

## Category 3: Access Control and Safe Automation (placement)

| Check | Mark | Label | Evidence and reason |
|---|---|---|---|
| C3.1 Read-only credentials | yes | Discovered (supplied) | D1 B2, B3. A "Read only" key can read and gets a 403 on changes. |
| C3.2 Scoped credentials | partial | Discovered (supplied); Documented | D1 B2, F2 rule 7; S3, S4, S6. Limits are broad: read-only or full access, Brain access, and the person's role for personal keys. No limit by record type or action is documented. |
| C3.3 Multiple keys | yes | Discovered (supplied); Documented | D1 B2 advises one key per setup; S4 describes workspace and personal keys. |
| C3.4 Rotation and revocation | yes | Discovered (supplied); Documented | D1 B2 and lines 1–30. You can delete a key, make a new one and set an expiry date. S3 describes one-click cut-off. |
| C3.5 Test environment | no | Documented | S8 section 7; packet §7. The only test accounts mentioned are for security researchers. No sandbox or test mode was found. |
| C3.6 Delegated access | partial | Documented | S3, S7, S11, S12. AI apps can connect to the MCP server by signing in, and access can be cut off. The sign-in scopes cover identity only, so they do not limit which records or actions the app gets. |

Checks earned: 4 of 6 applicable; verification coverage = 100%

What this means for you: you can give each tool its own key, keep some keys read-only, and shut any of them off yourself. You can't limit a key to, say, tasks only, and no practice environment is documented, so new automations have to be tried on your live account.

## Category 4: Documentation and AI-Agent Readiness (placement)

| Check | Mark | Label | Evidence and reason |
|---|---|---|---|
| C4.1 Complete self-serve reference | no | Documented | Packet §3a, §3b; S2, S4. The full search found no public API reference. The reference exists only inside the app and was not supplied. |
| C4.2 Machine-consumable path | yes | Documented | S4, S7, S10, S11. An official MCP server works with owners, doors, pipelines and conversations. The live tool list (`m2_tools`, 94 tools including writes) agrees. |
| C4.3 AI-readable documentation | no | Documented | S2; packet §3b. The public llms.txt is a product and marketing index with no endpoints, sign-in details or errors. |
| C4.4 Kept current | no | Documented | Packet §3b; S6. No changelog or release notes. Blog posts announce products, not API changes. |

- AI agent path: official MCP (read-write). No public OpenAPI specification or SDK was found. MCP standard version checked: 2025-11-25 (`m1_initialize`, `v1_mcp_version` [Live-tested])

Checks earned: 1 of 4 applicable; verification coverage = 100%

What this means for you: connecting an AI assistant is the easy path. A developer can't read up on the API before you have an account. Once you do, the vendor file under Settings > API & MCP is detailed, but this category credits only public documentation.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes** [Documented; Discovered (supplied)] S4, S6; D1 B2; D2. You create keys yourself in Settings > API & MCP.
- **C5.2 Not commercially gated: yes** [Documented] S4, S5. The pricing table ticks both API and MCP for all four plans, with no API add-on listed.

Gate 1 allows: A (both checks are yes); verification coverage = 100%

What this means for you: if you already pay for Blanket, you can start today at no extra cost for the API. Some actions made through it are still billed, such as Property Analyzer reports beyond your plan's count and owner-contact reveals (D1 B3, B5).

## Grade
- Gate 1, open access: allows A (C5.1 and C5.2 are both yes)
- Gate 2, documented capability: allows B (capability coverage 78.4%; an A needs 85%)
- Letter from the gates: B; binding gate: gate 2
- Placement share: 10 of 22 Category 2–4 checks = 45.5% (5 of 12, 4 of 6, 1 of 4)
- Score math: 80 + round(9 × 0.4545) = 80 + round(4.09) = 84 (B)
- Official MCP server (one-step bump): yes (S4, S7, S11 [Documented]; `m1_initialize`, `m2_tools` [Live-tested]); after the step: 87 (B+)
- Published numeric score: 87 / 100
- Letter grade: B+
- Evidence tier: baseline verified
- Overall verification coverage: 100% (gate: no group Unable to verify; unverified checklist weight 0%; overall ≥ 80%)
- Partial-result flag: no. The result does depend on the C4.1 and C4.3 reading explained under "Grading runs".
- Unresolved evaluator disagreements: none

## Good for / Not built for
- Good for: connecting an AI assistant to your CRM, and syncing or updating contacts, properties, pipeline cards, tasks and messages from other tools.
- Not built for: building or switching automations, managing process templates, attaching files to records, or relying on instant alerts when something changes.

## Bottom line for a property manager

Blanket's API lets you build useful tools around the owner side of your business, and it comes with every plan. You can create your own key, connect an assistant like Claude or ChatGPT, and work with contacts, pipelines, tasks and conversations. Its biggest strength is the official AI connection (MCP server), which can make changes as well as read.

Its biggest limitation is what surrounds the API. The published documentation shows no public API reference, test environment, status page or change log, and it shows no way to create an automation or turn one on or off. Start with read-only keys, and be careful with any automation that sends messages or creates records, because duplicate protection covers only some actions.

Blanket is a CRM for property managers. It does not replace your property management system, which you still need for the property and tenant side. No trust accounting is documented in Blanket.
