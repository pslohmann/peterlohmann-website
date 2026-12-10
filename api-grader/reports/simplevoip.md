# API Report Card: SimpleVoIP hosted voice platform (Customer API)

**Published score: 62 / 100 · Letter grade: D−** (2 of 3 runs scored a C−; see "Grading runs")

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) at high effort
- Date run: 2026-11-24
- Provisional evidence-packet version or ID: SVOIP-EP-2026-11-24 v0.1
- Final evidence-packet version or ID: SVOIP-EP-2026-11-24 v1.0 (frozen 2026-11-24, about 20:26 UTC)
- Evidence-discovery mode: supplied final packet. The grading runs did no discovery, added no sources and made no API calls.
- Evidence tier: baseline verified
- Credential: one SimpleVoIP account bearer token. The packet does not document its scope. It was used for read (GET) calls only, and it does not appear in the packet or this report.
- Minimum live-test battery: complete.
  - Step 2: the core read completed. Paging could not be exercised because the API documents no pagination, and no response carried a page token, next link, total count or `Link` header (packet §9.1).
  - Step 3: the filter was honored. The window was echoed back exactly (T3c), and the 7-day default was confirmed (T3d). Every window was empty, so record-level filtering could not be seen.
- Live tests performed: D1–D2 (discovery), T1a–T1c, T2a, T3a–T3d, T4a–T4f. That is 16 GET requests on 2026-11-24, 20:18:56Z–20:20:26Z.
- Documentation-graded checks:
  - The write-path checks: C1.2, C1.3, C2.4, C2.8, C2.9
  - Also: C1.4, C2.1, C2.2, C2.7, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1–C5.2
- Checks applicable: 28 of 28 (no N-A and no unverified checks)

## Final evidence packet manifest
- **Vendor site** [Documented]:
  - S01 simplevoip.com homepage
  - S02 `/apis/`
  - S12 Features and Plans
  - S13 Property Management
  - S14 Connect for AppFolio
  - S15 Connect for Buildium
  - S16 Applications and Custom Solutions
- **Customer API reference** [Documented]: S03 https://simplevoip.github.io/sv_portal/. This is a Redoc page with an embedded OpenAPI 3.1.0 spec, `info.version` 1.8.0, extracted in packet Appendix A.
- **Help center (support.simplevoip.com)** [Documented]:
  - S04 Outbound SMS API
  - S05 Time of Day Bulk Change API
  - S06 CDR Webhooks
  - S08 SLA
  - S09 Terms of Service
  - S10 Legal Notices
  - S11 Service Descriptions
  - S17 release notes
  - S19 Simple Intelligence SLA and Security
  - S20 AppFolio CRM Connect SMS Options
  - S21 CRM Connect Installation and Usage
  - A12–A17: Enhanced Analytics, 10DLC and SMS privacy template, Optional Service Activation, Firewall Guide, Admin Portal Directories, Download Call Records
- **Status** [Documented]: S07 status.simplevoip.us, with `/history`, `/history.atom` and `/uptime`. The uptime numbers are drawn in the browser and were not captured.
- **Platform API pages** [Documented (third-party-hosted; linked by the vendor as its "Platform APIs")]: S18 and A03–A11 on docs.2600hz.com. They are not credited to SimpleVoIP (see API eligibility).
- **Other discovery sources:**
  - S22 GitHub org (no SDK)
  - S23 api.simplevoip.us (app shell only)
  - S24 support.simplevoip.com/mcp (an undocumented Zendesk 401)
  - S25 and S25b web searches
  - S26 npm (0 packages)
  - S27 PyPI (404)
  - S28 help-center inventory
  - A19 MCP Registry (0 results)
- **Live-tested:** packet §8 (D1–D2, T1a–T4f)
- **Standard locations checked** (packet §6.2):
  - `/llms.txt`, `/llms-full.txt`, `/openapi.json`, `/openapi.yaml`, `/swagger.json`, `/changelog`, `/release-notes` and `/.well-known/api-catalog` all returned 404 on simplevoip.com, simplevoip.github.io (root and `/sv_portal`) and support.simplevoip.com.
  - `/sitemap.xml` returned 200 on simplevoip.com only.
  - `/mcp` returned 404, except for an undocumented Zendesk 401 on support.simplevoip.com.
  - Status page: status.simplevoip.us returned 200; status.simplevoip.com failed TLS.
  - The `docs.`, `developer.`, `developers.`, `api-docs.` and `dev.` subdomains do not resolve.
  - MCP standard version: N-A (no server).

## Evidence-amendment log
- A01–A19, as recorded in packet §7:
  - spec and help-center keyword sweeps
  - the 2600Hz Platform API pages
  - targeted help-center articles
  - the `/legal/` retry
  - the MCP Registry search
- No sources were removed, and the grading runs added nothing.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-24
- Runs 1–3 (PLM; this prompt and the frozen packet only; no vendor-specific guidance): all 2026-11-24. They ran at the same time as three separate agents, and none saw another's marks.
- Run results:
  - Run 1: **72 (C−)**
  - Run 2: **72 (C−)**
  - Run 3: **62 (D−)**
- Check-level agreement:
  - **24 of 28 checks unanimous.**
  - **13 of 14 checklist items unanimous.**
  - All three runs agreed on eligibility (Customer API qualifies; the 2600Hz Platform API is not credited), on the product type and table, on both gates' inputs except item 5, and on "no MCP step".

| Check / item | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| Item 5 Recordings or transcripts (important, 2) | 1.0 | 1.0 | 0.5 | **0.5** | See the note below this table. |
| C1.1 Object coverage | 41.7% | 41.7% | 36.1% | **36.1%** | Follows from item 5. |
| C2.2 Consistent typing | partial | partial | no | **partial** | The type mismatches sit mainly in Time-of-Day fields (`_forced` strings on read vs an `enabled` boolean on write; `HH:MM` strings vs integer seconds) and in raw call-leg fields (Gregorian seconds, UNIX microseconds). These are not checklist objects. The core call, SMS and voicemail payloads are consistently typed apart from `duration_seconds` (integer vs number). That fits "a few inconsistencies, confined to non-core fields" [S03 A.4; T1a]. |
| C2.10 Versioning | no | partial | partial | **partial** | The reference carries an explicit version (1.8.0) and a field-level `deprecated: true` marker with a named replacement, so a versioning scheme exists [S03]. Missing: a path or header version, a breaking-change definition, a 6-month notice period and sunset signals [A01, S09]. "No" is reserved for no versioning scheme at all. |
| C5.2 Not commercially gated | yes | partial | partial | **partial** | No plan or add-on prices the core API [S11, S12]. But the CDR Analysis webhook is one of only three documented webhooks and the only API path to call transcripts. It fires only for users on the paid per-user SimplyAI add-on [S03 A.3; S11]. That is a meaningful API capability behind a paid add-on. |

- **Note on item 5 (resolved against the 2–1 majority):**
  - Item 5 is the only disagreement that changes the letter. It was resolved against the final evidence, not by vote.
  - What the API offers: it can fetch a call recording by ID (`GET /recording/{account_id}/{recording_id}`).
  - **Recording IDs arrive only in the CDR webhook.** No endpoint lists or searches recordings [S03 op 5].
  - **Call transcripts arrive only by webhook** (`cdrAnalysisNotification`), with no way to look one up later [S03 A.3].
  - That is "missing a non-critical operation" (list or look up), plus a partly alert-only object. This is the same pattern for which all three runs scored Messages and Calls 0.5.
  - Voicemail transcripts are already credited in item 6 (Voicemail, 1.0).
- **Disagreement on record, with its score effect:**
  - Runs 1 and 2 read item 5 as fully present, which gives capability coverage of 37.5%.
  - Under that reading gate 2 would allow C, and the published score would be **72 (C−)** instead of 62 (D−).
  - The resolution above follows the checklist rule's wording. The two readings differ by 0.625 percentage points around the 35% C/D line, so the result is disclosed as boundary-sensitive.
- The C2.2, C2.10 and C5.2 resolutions do not change the score under either letter: 62 under D, 72 under C.

## API eligibility
- Qualifying API: **yes**
- Interface label: none
- API operator: SimpleVoIP LLC. The spec is titled "SimpleVoIP API", it is served from `https://public.simplevoip.us`, it is hosted on the first-party `simplevoip` GitHub Pages site, and the ToS names SimpleVoIP as provider [S03 A.1; S02; S09] [Documented]
- Access or credential issuer: SimpleVoIP. Tokens are issued through the account manager and the Engineering team on request [S03 A.1; S05 Prerequisites; S04] [Documented]
- Eligibility basis:
  - The footer link "SimpleVoIP APIs" leads to a first-party Customer API reference with 7 operations and 3 webhooks [S01, S02, S03].
  - The supplied token authenticated live: `GET /accounts/{ACCT_B}/tod_rules` and `GET /accounts/{ACCT_B}/voicemails` both returned 200 [T1a, T2a; Live-tested].
  - The "Platform APIs" link goes to 2600Hz's generic KAZOO Crossbar documentation [S18]. No SimpleVoIP first-party source gives a host, a customer credential process or SimpleVoIP-specific behavior for it [packet §4, §10].
  - Under Step 0 those capabilities are not credited to SimpleVoIP. All three runs agreed.

## Context
- Product type: Phone or communications
- What the API is for: SimpleVoIP's Customer API is a small convenience API for its phone customers.
  - It sends SMS and MMS.
  - It bulk-changes Time-of-Day routing and music on hold across sites.
  - It fetches call recordings, and lists voicemails (with transcripts) and fetches their audio.
  - It pushes SMS, completed-call (CDR) and AI call-analysis events by webhook.
  - Of the checklist's core objects, calls arrive only by webhook, messages can be sent but not read back, and contacts are absent.

## Provider and property-management fit
- What this product is: a hosted business phone system (UCaaS) with SMS, call center, AI call analytics and CRM screen-pop integrations [S01, S11] [Documented]
- Bank status: N-A
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: managed cloud phone service (numbers, users, devices, apps, voicemail, SMS) and an admin portal. It is licensed per user or location, with paid add-ons such as SimplyAI, CRM Integration and Connect [S11, S12] [Documented]
- Property-management fit: **dedicated PM offering**. SimpleVoIP serves a broader market, and has a documented "Connect for Property Management" offering with AppFolio and Buildium integrations [S13, S14, S15] [Documented]
- Documented PM-specific workflows [S13–S15, S20, S21]:
  - screen pops matching tenant, owner or vendor records
  - click-to-call from AppFolio or Buildium
  - contact sync every six minutes
  - call and 1:1 SMS logging to PMS records
  - tenant voice broadcasts
  - AI call summaries saved as notes

  All of these run through SimpleVoIP's Connect app or browser extension, **not the public API**.
- Trust or fiduciary workflow support: N-A
- Operational role and dependencies: it is the phone and texting layer. Tenant, owner and vendor records stay in the PMS, and PMS sync runs through SimpleVoIP's own Connect product, not an operator-buildable API.

## Coverage classification (fixed before inspection)
- Checklist: Phone/communications published list, used as written, with no deviation (recorded 2026-11-24 20:13:23Z; packet §2)
- Size, re-added with code: **14 items, total weight 32**. Objects: 8 items, weight 18. Workflows: 3 items, weight 9. Lifecycle actions: 3 items, weight 5. This matches the packet's stated totals.
- One missing critical item = 3 ÷ 32 = **9.375%** of capability coverage

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| Calls and call logs | object | critical | 3 | alert-only (CDR webhook; no call-history endpoint; CSV is portal-only) [S03 A.3; S06; A17] | 0.5 |
| Messages (SMS/MMS) | object | critical | 3 | partial (send, plus sent/received webhooks; no message lookup; attachments not retrievable) [S03 op 1, A.3, A.4] | 0.5 |
| Contacts | object | critical | 3 | absent [S03 A.2 closing list; A08 and A16 are IVR directories, portal only] | 0.0 |
| Users and phone numbers | object | important | 2 | absent from the Customer API [S03 A.2] | 0.0 |
| Recordings or transcripts | object | important | 2 | partial (fetch by ID; IDs and call transcripts arrive only by webhook; no list or lookup) [S03 op 5, A.3] | 0.5 |
| Voicemail | object | important | 2 | present (list with time filter and transcripts; audio download) [S03 ops 6–7; T2a, T3c] | 1.0 |
| Text-message consent and opt-out status | object | important | 2 | absent [A13; A01, A02] | 0.0 |
| Analytics or reports | object | optional | 1 | report or push only (Scheduled Reports by webhook or CSV, set up in the portal; CDR Analysis sentiment) [A12; S03 A.3] | 0.5 |
| Send a message | workflow | critical | 3 | present (one recipient per message) [S03 op 1; S04] | 1.0 |
| Read call and message history | workflow | critical | 3 | alert-only (CDR and SMS webhooks only) [S03 A.2 closing list, A.3] | 0.5 |
| Create or update contacts | workflow | critical | 3 | absent | 0.0 |
| Delete or archive a contact | lifecycle | important | 2 | absent | 0.0 |
| Enable, disable, or reassign a user or number | lifecycle | important | 2 | absent from the Customer API | 0.0 |
| Delete a recording or voicemail | lifecycle | optional | 1 | absent [S03 A.2 closing list] | 0.0 |

## Functional coverage map
- **Core objects:**
  - voicemail: present (important, 2)
  - messages: partial (critical, 3)
  - recordings or transcripts: partial (important, 2)
  - calls: alert-only (critical, 3)
  - analytics: report or push only (optional, 1)
  - contacts: absent (critical, 3)
  - users and numbers: absent (important, 2)
  - consent and opt-out: absent (important, 2)
- **Primary operational workflows:**
  - send SMS/MMS: present
  - read call and message history: webhook only
  - create or update contacts: absent
  - not on the checklist and not credited: bulk Time-of-Day and music-on-hold changes
- **Lifecycle actions:** all three absent. Contact delete or archive (important, 2), user or number enable/disable/reassign (important, 2), recording or voicemail delete (optional, 1).

## Category 1: Functional Coverage and Usefulness (gate 2)
- **C1.1 Object coverage: 36.1%** (6.5 / 18) [Documented S03 Appendix A, S06, A12; Live-tested T2a, T3c]
- **C1.2 Write coverage: 50.0%** (3 / 6). "Send a message" scores 1.0 [S03 op 1; S04]. "Create or update contacts" scores 0.0 [S03 A.2] [Documented]
- **C1.3 Lifecycle coverage: 0.0%** (0 / 5). The published documentation shows no contact, user, number, recording or voicemail lifecycle operation [Documented S03 A.2 closing list]
- **C1.4 Change notification: no** [Documented S03 A.3; S06]
  - Webhooks cover completed calls, sent and received SMS, and call-analysis transcripts. That is 8 / 17 of critical-plus-important weight, or 47.1%, below the 0.50 needed for partial.
  - There are no events or polling for contacts (critical), users and numbers, or consent.
  - Voicemail time-window polling cannot detect the critical changes.

Gate 2 math:
- capability coverage = 11.0 / 32 = **34.375%**
- write coverage 50.0%; C1.4 no
- critical items scored 0: Contacts; Create or update contacts
- unverified weight: 0%
- **gate 2 allows: D** (below 0.35)
- verification coverage = 4/4 = 100%

What this means for you: you can send texts from your SimpleVoIP numbers and pull voicemails with transcripts. You can also receive a push every time a call ends or a text comes in. The published documentation shows no way to:
- look up past calls or texts on demand
- manage contacts, users or phone numbers
- see texting opt-out status
- delete anything

If your server misses a webhook, the documentation shows no way to get that history back through the API.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern conventions: partial.** JSON over HTTPS with GET, PUT and POST, but the vendor itself calls it "REST-like" [S05]. Conventions are mixed:
  - action paths (`/sms/send`)
  - PUT used to enqueue bulk jobs
  - inconsistent resource paths (`/recording/{id}/{id}` vs `/accounts/{id}/voicemails`) [S03]

  [Documented]
- **C2.2 Consistent typing: partial.** The inconsistencies are confined to non-core fields:
  - Time-of-Day `_forced` strings (`"on"`/`"off"`/`""`) on read vs an `enabled` boolean on write (the help article also allows `null`), and `HH:MM` strings vs integer seconds [S03 A.4; S05; T1a]
  - `duration_seconds` integer vs number, and call-leg timestamps in Gregorian seconds and microseconds [S03 A.4]
  - The API has no money fields.

  [Documented, Live-tested]
- **C2.3 Structured errors: no.** [Documented S03; Live-tested T1b, T4a–T4f; §9.2 O1–O5]
  - There is no machine-readable error code anywhere.
  - SMS business failures return HTTP 200 with `"status":"failed"`, a success code that hides a failure.
  - Many errors have empty bodies (403 on T1b, 404 on T4c).
  - Shapes vary: `{error}`, `{status, message}` and `{status, error}`.
  - A nonexistent voicemail returned 500 instead of the documented 404 (T4d).
- **C2.4 Duplicate prevention: no.** `POST /sms/send`, the consequential write, has no idempotency key or request ID, so a retry can send a duplicate text. The Time-of-Day and music-on-hold PUTs set state, so they are naturally idempotent and are not counted [Documented S03 op 1; A01].
- **C2.5 Graceful handling under load: no.** Throttling is undocumented [A01, A02; A06 covers SIP packets only]. No `RateLimit`, `X-RateLimit` or `Retry-After` header appeared on any of the 16 responses [Live-tested §9.1 step 5].
- **C2.6 Pagination: no.** No collection is paginated. The voicemail list is bounded only by a window of at most 31 days, with no next or total signal [Documented S03 ops 2, 6; Live-tested T2a–T3d, T4b].
- **C2.7 Bulk or incremental export: partial.** Export covers only some resources:
  - voicemails, by time window, oldest first [S03 op 6; T3c]
  - Time-of-Day rules, as CSV [T1c]
  - Scheduled Reports, by webhook or CSV email [A12]

  Calls and messages cannot be extracted through the API [A17] [Documented, Live-tested].
- **C2.8 Webhook security and delivery: partial.** [Documented S03 A.1, A.3; S06]
  - CDR and CDR Analysis deliveries are queued and retried.
  - An optional bearer or query-parameter credential can be set by the account manager.
  - No webhook carries an HMAC signature.
  - SMS webhooks are not retried.
  - There is no replay or idempotency guidance for consumers.
- **C2.9 Concurrency control: no.** No ETag, If-Match, version field or stale-write rejection is documented. Writes are last-write-wins [Documented S03 A.1; A01].
- **C2.10 Versioning: partial.** There is a spec version (1.8.0) and a field-level deprecation marker [S03]. There is no path or header version, no breaking-change definition, no deprecation notice period and no sunset signal, and there are no API-specific terms [A01; S09; S10; A18] [Documented].
- **C2.11 Request traceability: no.** No request or correlation ID appeared in any header or body [Live-tested, all 16 responses, §9.1 step 5].
- **C2.12 Availability and status: yes.** [Documented S07, S08]
  - There is a public status page with an incident-history page and an Atom feed with dated incidents.
  - There is a public 99.99% monthly-availability SLA.
  - Limitation: no status component is named for the API, and the SLA covers the voice service, not the API specifically.
- Evidence parity: C2.3, C2.5, C2.6 and C2.11 were scored on observed behavior. None was capped, because none would have reached yes.

Checks earned: **3.5 of 12**; verification coverage = 12/12 = 100%

What this means for you: building on this API needs defensive code. It gives you:
- no error codes to branch on, and a failed text can come back as "200 OK"
- no rate-limit warnings
- no paging
- no duplicate-send protection
- no request IDs to quote to support
- unsigned webhooks, and text-message events that are lost if your endpoint is down

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: no.** No read-only token is documented [Documented S03 A.1; A01; A02].
- **C3.2 Scoped credentials: no.** One token covers the whole account tree, and one key works across all subaccounts. No resource or action scoping is documented [Documented S04; S03 A.1].
- **C3.3 Multiple keys: no.** Multiple distinct keys for separate integrations are not documented. Tokens are issued per account through the account manager [Documented S03 A.1; S05; A01; A02].
- **C3.4 Rotation and revocation: no.** No rotation or revocation process is documented, either self-serve or support-mediated [Documented A01; A02].
- **C3.5 Test environment: no.** There is no sandbox, test mode or test server [Documented S03 A.1; A01; A02].
- **C3.6 Delegated access: no.** There is no OAuth or delegated flow for the API. The Sprint 101 OAuth note is user single sign-on [S17], and there is no MCP server [A19] [Documented].
- Note on scoring: the admin portal is behind a login and was not attached [packet §10]. No first-party source says it holds API-token controls, and issuance is documented as vendor-mediated, so these checks are marked no, not unverified. The 2600Hz scope and API-key pages (A03, A04) are not credited.

Checks earned: **0 of 6**; verification coverage = 6/6 = 100%

What this means for you: the published documentation shows one all-powerful key per account, issued by your account manager. It shows no way to:
- limit what a key can do
- give an app or AI agent read-only access
- test without touching live data
- rotate or revoke a key yourself

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial.** [Documented S03; S04; S05; §9.2 O2, O5]
  - A public reference covers all 7 operations and 3 webhooks, with auth, parameters and schemas.
  - Worked examples are shown for SMS and Time-of-Day, but not for the recording and voicemail endpoints.
  - The documented error shapes differ from live behavior.
  - There is no documented way to discover the site account IDs that the voicemail and recording endpoints need.
- **C4.2 Machine-consumable path: yes.** A complete OpenAPI 3.1.0 document (v1.8.0) covering every operation and webhook is published in the public reference page's source [S03]. Limitation: there is no standalone spec URL [§6.2]. There are no SDKs [S22, S26, S27] and no MCP server [A19] [Documented].
- **C4.3 AI-readable documentation: no.** `llms.txt` and `llms-full.txt` returned 404 on every host, and there is no Markdown corpus or docs MCP server [§6.2]. The Zendesk `/mcp` 401 is undocumented and not credited [S24] [Documented].
- **C4.4 Kept current: partial.** [Documented S17; S06; S03]
  - The help-center release notes are irregular and stop at Sprint 108 (2025-09-02).
  - There is no API changelog, and the spec version has no change history.
  - Some API articles are recent (CDR Webhooks, updated 2026-10-28).
- AI agent path: none found (no official MCP). The OpenAPI 3.1 spec is embedded in the reference page, and there are no SDKs. MCP standard version checked: N-A [A19; S24; S25b].

Checks earned: **2.0 of 4**; verification coverage = 4/4 = 100%

What this means for you: an AI coding tool can build against the 7 endpoints from the embedded spec. There is no AI-ready docs file, the change history is thin, and live errors don't always match the docs.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: no.** Tokens are provisioned by the vendor ("contact your SimpleVoIP account manager to have a token issued" [S03 A.1]; keys come from the SimpleVoIP Engineering team "upon request" [S05]) [Documented].
- **C5.2 Not commercially gated: partial.** [Documented S11; S12; S03 A.3; S06 FAQ; A02; A14]
  - No plan, service description or terms price or gate the core API.
  - The CDR Analysis webhook, the only API path to call transcripts and summaries, fires only for users on the paid per-user SimplyAI add-on.
  - Custom webhook payloads "may require" additional cost.

Gate 1 allows: **C** (C5.1 is no); verification coverage = 2/2 = 100%

What this means for you: you can't create your own key. You have to ask your account manager. Nothing published says the basic API costs extra, but the AI transcript feed requires a paid add-on.

## Grade
- Gate 1, open access: allows **C** (C5.1 no; C5.2 partial)
- Gate 2, documented capability: allows **D** (capability coverage 34.375%; critical items Contacts and Create or update contacts scored 0)
- Letter from the gates: **D**; binding gate: **gate 2**
- Placement share: 5.5 of 22 Category 2–4 checks = 25.0% (Category 2: 3.5/12; Category 3: 0/6; Category 4: 2.0/4)
- Score math: 60 + round(9 × 0.25) = 60 + round(2.25) = **62 (D−)**, computed with code
- Official MCP server (one-step bump): **no**. The MCP Registry has 0 results [A19], and support.simplevoip.com/mcp is an undocumented Zendesk endpoint [S24]. Not applied.
- **Published numeric score: 62 / 100**
- **Letter grade: D−**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28/28). No group is Unable to verify, unverified checklist weight is 0%, and overall coverage is 80% or more.
- Partial-result flag: no.
  - Gate 2 sits 0.625 points below the C threshold.
  - Either of these would most likely change the letter: a documented way to list or look up recordings and call transcripts, or first-party SimpleVoIP documentation of customer access to its Platform API.
- Unresolved evaluator disagreements:
  - Item 5 was resolved to 0.5 against the 2–1 run majority (see "Grading runs").
  - The alternate reading, 1.0, gives **72 / 100 (C−)**, with gate 2 then allowing C and both gates binding.

## Good for / Not built for
- **Good for:**
  - sending one-to-one texts from your business numbers
  - streaming completed-call records, recording IDs and AI call summaries into your own system
  - pulling voicemails with transcripts
  - bulk-changing office-hours routing and hold music across sites
- **Not built for:**
  - looking up past calls or texts on demand
  - syncing contacts, users or numbers
  - tracking text opt-outs
  - giving an AI agent a safe, limited key

## Bottom line for a property manager
SimpleVoIP is a phone and texting provider with a real property-management offering. Its AppFolio and Buildium features (screen pops, call notes, logged texts) run through its own Connect app, not through an API you can build on. Its public Customer API is small. You can send texts, catch every completed call and AI call summary by webhook, and pull voicemails and recordings. The published documentation shows no way to look up past call or text history, manage contacts, users or numbers, or check opt-out status. Keys come only from your account manager, are all-or-nothing, and have no test environment. The API's biggest strength is its call-event and AI-summary webhooks; its biggest limitation is how little it can read back or change. This is a grade on the API, not on the phone service: you would still rely on your PMS for contact records and on SimpleVoIP's Connect product for PMS logging.
