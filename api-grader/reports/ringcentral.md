# API Report Card: RingCentral RingEX API (REST platform API and RingCentral MCP Hub servers)

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date run: 2026-11-30
- Provisional evidence-packet version or ID: RC-EVID-2026-11-30-P1
- Final evidence-packet version or ID: RC-EVID-2026-11-30-F1
- Evidence-discovery mode: supplied final packet (the three grading runs did no discovery, browsing or API calls)
- Evidence tier: baseline verified
- Credential: the operator's private REST app plus a personal JWT. The token's scopes were ReadMessages, ReadAccounts and ReadCallLog (read-only), and it was used for read calls only. **Disclosed deviation (packet section 06):** during the evidence session, the grader created the JWT in the operator's Developer Console at the tester's explicit direction. The methodology says the grader never creates keys. No mark depends on this, because every credential-control mark also rests on public documentation. It is flagged for PLM review.
- Minimum live-test battery: complete (steps 1 to 5; packet section 05)
- Live tests performed: JWT token grant; GET /restapi/v1.0; GET extension/~; call-log page 1 and page 2 via navigation.nextPage; message-store page 1 and page 2; extension list; v2 phone-numbers list; call-log-sync FSync and ISync; message-sync FSync and ISync; filtered message-store and call-log reads; deliberate errors (nonexistent message ID 404, invalid perPage 400, invalid enum 400, missing scope 403, wrong bearer token 401, nonexistent path 404). Rate-limit and RCRequestId headers were observed on responses.
- Documentation-graded checks: C1.2, C1.3, C2.4, C2.8 and C2.9 (write-path), plus C1.4, C2.7, C2.10, C2.12, C3.5, C3.6, C4.1 to C4.4, C5.1 and C5.2. C2.1, C2.2, C3.1 to C3.4 are graded from documentation and corroborated by live or console observation.
- Checks applicable: 28 of 28 (no N-A, no unverified)

## Final evidence packet manifest
- Developer site and guide pages S01 to S65 and S72 (developers.ringcentral.com/guide/...) [Documented]
- RingCentral API License Agreement and Terms of Use, S66 (www.ringcentral.com/legal/apilitos.html) [Documented]
- www.ringcentral.com/llms.txt, S67 [Documented]
- MCP hub pages S68, S69 and M01 to M14 (developers.ringcentral.com/mcp/...) [Documented]
- GitHub repo metadata and changelog folder listing, S70 and S71 (ringcentral/ringcentral-api-docs) [Documented]
- Rendered client-side pages: B01 pricing, B02 API status, B03 status.ringcentral.com, B04 API reference home, B05 Send SMS reference, B06 Create User Contact reference, B07 MCP hub home [Documented]
- OpenAPI 3.0.3 specification reference/rc-platform.yml, info.version 1.0.60-20260812-12a43af6, summarized in reference/spec-facts.md [Documented]
- live/prod-read-tests.jsonl and 05-live-tests.md [Live-tested]
- Developer Console observations, packet section 06 items 1 to 3 [first-party product-interface observation]
- Standard locations checked (packet 03, all on 2026-11-30):
  - www root: `/llms.txt` 200 (marketing only); `/llms-full.txt` 404; `/openapi.json`, `/openapi.yaml` and `/swagger.json` 404; `/sitemap.xml` 200; `/changelog` and `/release-notes` 404; `/.well-known/api-catalog` 404; `/mcp` 404; `status.ringcentral.com` 200.
  - Docs home: `/llms.txt` and `/llms-full.txt` 404; OpenAPI at standard paths 404 (the spec is at a non-standard linked path); `/sitemap.xml` 200; `/changelog` 200 shell (guide changelog is S06); `/status` 200; `/mcp/` 200 (MCP standard version not stated); `/mcp/llms.txt` 404; `/mcp/sitemap.xml` 200; `/mcp/changelog/` 200.
  - Official MCP Registry search: no listing.

## Evidence-amendment log
- Recorded in packet 04 (A1 to A13):
  - A1 C2.4 (S68, B05)
  - A2 C2.8 (no new source)
  - A3 C2.9 (spec-facts)
  - A4 C2.10 (S66)
  - A5 C2.11 (no new source)
  - A6 C2.6 (no new source)
  - A7 C3.6 (S72)
  - A8 C4.1 (B05, B06)
  - A9 C4.3 (S67, S70)
  - A10 C4.4 (S61, S62, S71)
  - A11 C5.1/C5.2 (B01, S66)
  - A12 item L2 (spec-facts)
  - A13 MCP standard version (none)
- Nothing was added during grading.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-30
- Runs 1 to 3 (PLM; methodology v1.2 and the frozen packet only; no vendor-specific guidance): all on 2026-11-30, run in parallel as three independent agents on Claude Opus 5.5 at high effort
- Run results: all three runs gave 87 (B+) before the MCP step and **90 (A−)** after it.
  - Placement shares: run 1 16.0/22; run 2 16.5/22; run 3 17.0/22.
  - Every run had gate 1 = B, gate 2 = A, binding gate = gate 1, and capability coverage 100%.
- Check-level agreement: 25 of 28 applicable checks unanimous. All 14 checklist items were scored 1.0 by all three runs.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| C2.4 Duplicate prevention | no | partial | partial | **no** | Runs 2 and 3 based partial on the MCP `send_sms` requestId and the RingEX Admin MCP confirmation tokens (run 2 also cited CMN-304). The methodology lets an official MCP server earn credit only in C3.6, C4.2 and C4.3, and the integrity check says MCP servers are credited "only ... under the checks the MCP rule assigns". The REST spec defines no idempotency key (spec-facts: 0 occurrences; B05; A1). CMN-304 "Duplicate concurrent request" appears in S03 only as a 429 error code; no documented retry-deduplication behavior sits behind it. |
| C2.9 Concurrency and conflict control | no | no | partial | **no** | Run 3's partial rested only on RingEX Admin MCP confirmation tokens, which fall under the same MCP rule. The REST spec has no `If-Match`, no 412 response, and `ETag` only for `If-None-Match` caching on SMS-consent reads. `409` is a generic unique-constraint conflict (spec-facts; A3). |
| C5.1 Self-serve API key | yes | partial | partial | **partial** | Apps and JWTs are created self-serve (S44; 06 items 1 to 3). However, restricted scopes file a support ticket for approval when the app is saved (S05 "Requesting access to restricted app scopes"; S43). The "Edit Accounts" scope, needed to create users and assign numbers, "can only be provisioned by a RingCentral administrator" via a help ticket (S38). That matches "partial when support or approval is sometimes required". |

- C1.4 note (mark unanimous): all three runs scored C1.4 partial. Their push-coverage figures differed: 66.7%, 63.3% and 59.3%. The difference is how partial event coverage of users and numbers, recordings, and number reassignment was weighted. Every figure is inside the 50–84% partial band, so the mark and gate 2 are unchanged.
- Unresolved disagreements: none. Score effect of the alternate reading: if C2.4 and C2.9 were both credited partial through the MCP servers, as in run 3, the placement share would be 17/22 = 0.7727. The score would still be 80 + round(6.95) = 87 before the MCP step and 90 (A−) after it. If C5.1 were yes, gate 1 would remain B because C5.2 is partial. **No disagreement changes the published score or letter.**

## API eligibility
- Qualifying API: yes
- Interface label: none
- API operator: RingCentral, Inc. [S66 preamble; S07 production host platform.ringcentral.com]
- Access or credential issuer: RingCentral, Inc., through the RingCentral Developer Console (app client ID and secret, personal JWT, or OAuth) [S43, S44, S13; 06 items 1 to 3]
- Eligibility basis: a documented REST API (363 paths and 520 operations in the published OpenAPI spec) exposes RingEX calls, messages, contacts, users and numbers. Access is issued through self-registered apps with JWT or OAuth credentials, and was confirmed live [reference/spec-facts.md; 05 steps 1 to 5].

## Context
- Product type: Phone or communications
- What the API is for and its core objects and workflows: RingEX is RingCentral's cloud business phone system. Through the API an operator can:
  - read and sync call logs;
  - send and read SMS/MMS;
  - manage personal contacts;
  - administer users and phone numbers;
  - retrieve recordings and voicemail;
  - manage SMS consent;
  - pull call analytics.

  Core objects are calls, messages, contacts, users and numbers.

## Provider and property-management fit
- What this product is: a general business phone, SMS, fax and team-messaging service with a developer API [S02; B01].
- Bank status, when relevant: N-A
- Who provides any bank account or regulated banking service: N-A
- What the customer actually receives: RingEX phone service. API access is included in production for RingEX plan customers [B01; S66 §3.1].
- Property-management fit: general-purpose [packet 3.4; S50]
- Documented PM-specific workflows: none found. The "Real Estate" solution page covers realtor communication with buyers and sellers, virtual tours and fax paperwork, not property-management workflows [S50].
- Trust or fiduciary workflow support, when relevant: N-A (does not hold or move funds)
- Operational role and dependencies: RingEX is the phone and texting layer. An operator still needs its PMS or CRM as the system of record for residents, owners and leases, and would have to link RingCentral contacts and messages to those records itself.

## Coverage classification (fixed before inspection)
- Checklist: Phone/communications published list, no deviation (packet 01)
- Size: 14 items, 32 total weight (objects 8 items, weight 18; workflows 3, weight 9; lifecycle actions 3, weight 5). Re-added from the rows by code; matches the packet's stated totals.
- One missing critical item = 9.375% of capability coverage (3 / 32)

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| O1 Calls and call logs | object | critical | 3 | present | 1.0 |
| O2 Messages (SMS/MMS) | object | critical | 3 | present | 1.0 |
| O3 Contacts | object | critical | 3 | present | 1.0 |
| O4 Users and phone numbers | object | important | 2 | present | 1.0 |
| O5 Recordings or transcripts | object | important | 2 | present | 1.0 |
| O6 Voicemail | object | important | 2 | present | 1.0 |
| O7 Text-message consent and opt-out status | object | important | 2 | present | 1.0 |
| O8 Analytics or reports | object | optional | 1 | present | 1.0 |
| W1 Send a message | workflow | critical | 3 | present | 1.0 |
| W2 Read call and message history | workflow (read-only; excluded from C1.2) | critical | 3 | present | 1.0 |
| W3 Create or update contacts | workflow | critical | 3 | present | 1.0 |
| L1 Delete or archive a contact | lifecycle | important | 2 | present | 1.0 |
| L2 Enable, disable, or reassign a user or number | lifecycle | important | 2 | present | 1.0 |
| L3 Delete a recording or voicemail | lifecycle | optional | 1 | present | 1.0 |

## Functional coverage map
- Core objects:
  - O1 (critical, 3) present:
    - Operations: list and get user and company call records, call-log-sync, call-log-extract-sync, and delete user call records [spec-facts O1].
    - Live: listing, paging and sync all worked [05].
    - Call records are historical logs, so reads are the operations their role requires.
  - O2 (critical, 3) present:
    - Operations: POST sms and mms; list, get, update, patch and delete in the message store; message-sync; message-threads; message-store export [spec-facts O2; S30, S31; B05].
    - Live: reads worked [05].
  - O3 (critical, 3) present:
    - Operations: list, create, get, update, patch and delete in the personal address book, plus address-book-sync and bulk upload [spec-facts O3; S36; B06].
    - Limitation: the company directory of internal contacts is read-only through the API, and external contacts are per-user personal address books [S36].
  - O4 (important, 2) present:
    - Operations: list, get, create and update extensions; list account phone numbers; assign and replace a phone number; delete numbers from inventory [spec-facts O4; S37, S38, S39].
    - Live: the extension and phone-number lists worked [05].
  - O5 (important, 2) present:
    - Operations: get call recording metadata and content, delete company call recordings, and read RingSense insights [spec-facts O5; S34, S55].
    - The older AI transcript API is deprecated [S60].
  - O6 (important, 2) present:
    - Voicemail lives in the message store, with an audio attachment and `vmTranscriptionStatus`. Read status can be updated and messages deleted, and greetings are available [S30, S57; spec-facts O6].
    - Live: VoiceMail records were returned [05].
  - O7 (important, 2) present:
    - Operations: v2 sms/consents PATCH (add/update), search, export and history. The plain GET list is marked deprecated in the spec [spec-facts O7; S27, S28].
  - O8 (optional, 1) present:
    - Operations: analytics aggregation and timeline [spec-facts O8; S40].
- Primary operational workflows: W1 send SMS/MMS [B05]; W2 read call and message history [05 live]; W3 create or update contacts [B06; spec-facts O3].
- Lifecycle actions:
  - L1 delete a contact (important, 2): present [spec-facts O3].
  - L2 enable, disable or reassign a user or number (important, 2): present. Extension status can be set to Enabled, Disabled or Frozen through Update Extension, and numbers can be assigned or replaced [spec-facts schema facts; A12].
  - L3 delete call recordings or voicemail messages (optional, 1): present [spec-facts O2, O5].

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: 100% [Documented; Live-tested] [spec-facts O1 to O8; 05]
- C1.2 Write coverage: 100% (W1, W3) [Documented] [B05 Send SMS; B06 Create User Contact; spec-facts O3 PUT/PATCH]
- C1.3 Lifecycle coverage: 100% [Documented] [spec-facts O3 DELETE contact; ExtensionUpdateRequest.status enum; PATCH Assign Phone Number; DELETE call-recordings and message-store]
- C1.4 Change notification: partial [Documented; Live-tested] [S20, S24 event filter index; S27, S28 opt-out events; spec-facts event schemas]
  - Push covers:
    - calls (telephony sessions, missed call);
    - messages and sent-message status (message-store and instant SMS events);
    - voicemail;
    - extension info and list (user status);
    - SMS opt-in and opt-out.
  - No event is documented for personal contacts (O3, W3, L1), and none signals recording availability or number reassignment directly.
  - Weighted push coverage of critical-plus-important state changes falls between 59% and 67% across the three runs. Every figure is in the 50–84% partial band.
  - Contacts, calls and messages can also be polled incrementally (address-book-sync, call-log-sync and message-sync). FSync and ISync were confirmed live [05 step 3].

Gate 2 math: capability coverage = 100% over 32 weight; write coverage 100%; C1.4 partial; critical item scored 0: none; unverified weight: 0%; gate 2 allows: A; verification coverage = 100% (4 of 4)

What this means for you: everything a property manager would want from a phone system is reachable through the API. You can send texts, pull call and message history (including voicemail), keep contacts in sync, manage users and numbers, and record opt-outs. The gap is alerts. You get instant notice of calls, texts, voicemails and opt-outs, but the published documentation shows no event for contact changes, so contact sync has to poll.

## Category 2: API Design, Reliability, and Operability (placement)
- C2.1 Modern API conventions: yes [Documented S07; Live-tested 05]. Resource-oriented REST with GET/POST/PUT/PATCH/DELETE, JSON and versioned paths.
- C2.2 Consistent typing: no [Live-tested 05 typing table; Documented S10, S11, S30].
  - The same core identifiers change type across endpoints:
    - The extension ID is an integer in `GET extension` and call-log `extension.id`, but a numeric string in message-store `extensionId` and v2 phone-number `extension.id`.
    - The message ID is an integer in the message store but a string as call-log `message.id`.
    - S10 states that `id` "can hold either an integer or a string value".
  - Billing and cost fields use binary floating point (`format: double`), which would cap this check at partial in any case. Booleans were consistent.
- C2.3 Structured errors: yes [Documented S03; Live-tested 05 step 4].
  - Every observed error was JSON with the correct HTTP status, a populated stable code (CMN-102, CMN-101, CMN-401, OAU-149, AGW-404) and a message.
  - Variation noted: the top-level `errorCode` is sometimes a word (InvalidParameter, TokenInvalid), while `errors[].errorCode` carries the documented code. The gateway 404 has an empty `errors` array.
- C2.4 Duplicate prevention: no [Documented spec-facts: 0 idempotency occurrences; B05; A1].
  - The REST API defines no idempotency key or request ID on Send SMS or contact creation.
  - CMN-304 "Duplicate concurrent request" is listed only as a 429 error code, with no documented retry-deduplication behavior.
  - The MCP `send_sms` requestId protection (M02, M05, S68) applies only to the MCP tool, and the methodology limits MCP credit to C3.6, C4.2 and C4.3. (Resolved; see "Grading runs".)
- C2.5 Graceful handling under load: yes [Documented S04, S08; Live-tested 05 step 5]. 429 with Retry-After (otherwise 30 s) is documented. X-Rate-Limit-Group, -Limit, -Remaining and -Window headers were observed on every authenticated read, matching the documented defaults. No 429 was triggered.
- C2.6 Pagination for large collections: partial [Live-tested 05 step 2; Documented S30, S37, S39, S33; A6].
  - Working: page/perPage paging with navigation.nextPage worked live.
  - Missing signals: totals appear on the message-store, extension and phone-number lists but not on call-log lists.
  - Ordering: no stable ordering guarantee is documented for paged list endpoints; ordering is documented only for call-log sync.
- C2.7 Bulk or incremental export: yes [Documented S31, S29, S33; spec-facts call-log-extract-sync; S27 consent export; Live-tested 05 step 3]. Async message-store export jobs produce zip archives. FSync/ISync sync tokens cover the call log and messages, and company-wide call-log sync is available.
- C2.8 Webhook security and delivery reliability: partial [Documented S21, S22, S23; A2].
  - Verification is only an optional, static, developer-chosen `verificationToken` echoed in a header; there is no HMAC signature.
  - No retry or redelivery policy is documented. Failing endpoints may be blacklisted and the subscription suspended permanently.
  - There is no replay or idempotency guidance for consumers.
- C2.9 Concurrency and conflict control: no [Documented spec-facts; A3].
  - The spec has no `If-Match` and no 412 response.
  - `ETag` appears only on SMS-consent reads, for `If-None-Match` caching.
  - `409` is defined as a generic unique-constraint conflict. (Resolved; see "Grading runs".)
- C2.10 Versioning and backward compatibility: partial [Documented S07, S06, S66 §4.2.1; A4].
  - Present: version identifiers exist (/restapi/v1.0, /restapi/v2), and the changelog has a "Breaking change" marker.
  - Missing:
    - a written definition of breaking vs non-breaking changes;
    - a 6-month minimum notice (the terms allow changes or deprecation "at any time" with commercially reasonable prior notice and a 30-day conformance period);
    - Deprecation or Sunset headers.
- C2.11 Request traceability: partial [Live-tested 05; A5]. A unique `RCRequestId` was on every response, including errors and the token endpoint. However, no first-party page documents it as a response header or tells developers to quote it to support.
- C2.12 Service availability and status transparency: yes [Documented B03, B02]. status.ringcentral.com shows live incidents (an SMS incident was posted at capture), a 12-month uptime-history grid with impact levels, and 30 to 365-day uptime percentages. "Connect Platform" (the API) is a listed status component, though it has no separate uptime-percentage row.

Checks earned: 7.0 of 12 applicable; verification coverage = 100% (12 of 12)

What this means for you: the API is conventional, fails with clear error codes, tells your code how close it is to the rate limit, and offers good bulk export and sync. The weak spots matter for automation:
- IDs switch between numbers and text depending on the endpoint.
- The published documentation shows no protection against double-sending a text when a request is retried.
- It shows no protection against two tools overwriting each other.
- Webhook deliveries are not signed, and no retries are documented.

## Category 3: Access Control and Safe Automation (placement)
- C3.1 Read-only credentials: yes [Documented S05; Live-tested 05; 06 item 4]. Read-only scopes exist. The test token held only ReadMessages, ReadAccounts and ReadCallLog, and an out-of-scope call returned 403 CMN-401.
- C3.2 Scoped credentials: yes [Documented S05, S44, S13; Live-tested 05]. App scopes are fine-grained per resource, JWTs can be restricted to specific apps, and the restriction was enforced live.
- C3.3 Multiple keys: yes [Documented S43, S44; 06 item 1]. An operator can register multiple apps, each with its own client ID, and hold multiple JWTs per user (two pre-existing JWTs were observed).
- C3.4 Rotation and revocation: yes [Documented S13, S14/S72, S44; 06 items 1 and 3]. JWTs can be deleted self-serve in the console and revoked by their owner or an admin. POST /restapi/oauth/revoke ends a session.
- C3.5 Test environment and isolation: yes [Documented B01; B03 "Developer Sandbox" component]. A separate watermarked sandbox lets you build and test without touching production data, and it can be bought self-serve ("Try free", "Buy now"). Its price is recorded under C5.2.
- C3.6 Delegated access: yes [Documented S16, S17, S05, S14/S72; M03, M04].
  - OAuth authorization-code and PKCE flows show the user the app's declared scopes for approval.
  - Grants end when the session is terminated or revoked.
  - The hosted MCP servers connect by RingCentral OAuth sign-in.
  - Limitation: scopes are fixed per app, and no end-user screen for revoking an app is documented.

Checks earned: 6 of 6 applicable; verification coverage = 100% (6 of 6)

What this means for you: this is a strength. You can give an automation or AI tool its own read-only or narrowly scoped key, tie it to one app, revoke it yourself, and test in a separate sandbox.

## Category 4: Documentation and AI-Agent Readiness (placement)
- C4.1 Complete self-serve reference: yes [Documented B04, B05, B06; S07 to S11 and topic guides]. The public reference is generated from OpenAPI. It has typed parameters, full response schemas, worked request and response examples, per-operation error tables, and code samples in five languages.
- C4.2 Reliable machine-consumable integration path: yes [Documented B04 and reference/spec-facts.md; S41; M01 to M10].
  - Published OpenAPI 3.0.3 specification with 520 operations.
  - Official SDKs for .NET, Java, JavaScript, PHP, Python, Ruby and Swift.
  - Operations-capable official MCP servers.
- C4.3 AI-readable documentation: partial [Documented S67, S70, S71; packet 03].
  - There is no llms.txt or llms-full.txt on the developer site or MCP hub; the root llms.txt is marketing only.
  - There is no documentation-search MCP server.
  - The Developer Guide's Markdown source is public on GitHub, but it covers the guides rather than the full endpoint reference and is not offered as an AI-retrieval resource.
- C4.4 Kept current: partial [Documented S06, S61, S71, M02; spec info.version]. The REST changelog stops at v1.0.51 (April 2022), while the live API is 1.0.60 and the spec is dated 2026-08-12. The MCP changelog is current.
- AI agent path: official MCP (read-write). Five official servers, all OAuth-hosted under mcp.labs.ringcentral.com:
  - RingEX Phone: 10 read tools plus `send_sms`;
  - RingEX Admin: 31 tools including user, role and number writes; Experimental;
  - RingEX Chat;
  - RingEX Meetings;
  - App Connect.

  Plus the OpenAPI 3.0.3 spec and seven official REST SDKs. MCP standard version checked: not stated on any MCP page [packet 03; A13; M01].

Checks earned: 3.0 of 4 applicable; verification coverage = 100% (4 of 4)

What this means for you: a developer or AI coding tool has what it needs: a full reference, a downloadable OpenAPI file, official SDKs, and ready-made MCP servers. AI-specific doc files are missing, and the REST changelog has not been kept up, so you can't rely on it to warn you of API changes.

## Category 5: Accessibility and Cost (gate 1)
- C5.1 Self-serve API key: partial [Documented S43, S44, S05, S38; 06 items 1 to 3].
  - Self-serve: apps and JWTs are created in the Developer Console with no approval, and a JWT was issued at once.
  - Needs approval:
    - Restricted scopes (DirectRingOut, EditReportingSettings, EditUserCredentials, RoleManagement) automatically file a support ticket for approval.
    - The "Edit Accounts" scope, which is needed to create users and assign numbers, can only be added by a RingCentral administrator through a help ticket.
  - So support or approval is sometimes required. (Resolved; see "Grading runs".)
- C5.2 Not commercially gated: partial [Documented B01, S66 §3.1, S52, S59].
  - Included: API access comes with RingEX plans, and the terms say the API is provided at no charge.
  - Paid extras:
    - the separate test environment ($10 to $12 per month);
    - automated or high-volume SMS;
    - SMS thread messaging, which requires a purchased Business SMS Booster license.

Gate 1 allows: B (C5.1 partial, C5.2 partial, neither no); verification coverage = 100% (2 of 2)

What this means for you: if you already pay for RingEX, you can create your own API key today at no added cost. Some powerful permissions, such as creating users, need a request to RingCentral. A safe test sandbox and high-volume texting cost extra.

## Grade
- Gate 1, open access: allows B (C5.1 partial, C5.2 partial)
- Gate 2, documented capability: allows A (capability coverage 100%, write coverage 100%, C1.4 partial, no critical item at 0)
- Letter from the gates: B; binding gate: gate 1
- Placement share: 16.0 of 22 Category 2 to 4 checks = 72.73% (0.727273)
- Score math: 80 + round(9 × 0.727273) = 80 + round(6.545) = 80 + 7 = 87 (B+)
- Official MCP server (one-step bump): yes. The RingCentral MCP Hub servers (RingEX Phone, RingEX Admin, RingEX Chat, RingEX Meetings, App Connect) read and act on RingEX data [M01, M03, M06, M13]. After the step: 90 (A−)
- Published numeric score: 90 / 100
- Letter grade: A−
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28 of 28; no group Unable to verify; unverified checklist weight 0%)
- Partial-result flag: no. PLM should review the credential-provenance deviation in packet section 06; no mark depends on it.
- Unresolved evaluator disagreements: none (three disagreements resolved against the packet; see "Grading runs"; no effect on score)

Calculation output (python3):
```
items 14 total weight 32
objects items 8 weight 18 coverage 1.0
workflows items 3 weight 9 coverage 1.0
lifecycle items 3 weight 5 coverage 1.0
capability coverage 1.0
C1.2 write coverage 1.0
one critical item share 0.09375
  resolved C2 7.0 of 12
  resolved C3 6 of 6
  resolved C4 3.0 of 4
resolved points 16.0 of 22 share 0.7272727272727273 9*share 6.545454545454546 pre-step 87 -> MCP step 90 (A-)
  alternate (C2.4 & C2.9 partial, as run 3) C2 8.0 of 12
  alternate (C2.4 & C2.9 partial, as run 3) C3 6 of 6
  alternate (C2.4 & C2.9 partial, as run 3) C4 3.0 of 4
alternate (C2.4 & C2.9 partial, as run 3) points 17.0 of 22 share 0.7727272727272727 9*share 6.954545454545454 pre-step 87 -> MCP step 90 (A-)
```

## Good for / Not built for
- Good for: texting residents and vendors, pulling call, text and voicemail history into your own systems, syncing contacts, recording SMS opt-outs, and giving an AI assistant scoped access through official MCP servers.
- Not built for: acting as a system of record for residents, leases or owners; safely retrying sends automatically (the published documentation shows no duplicate protection); or instant alerts on contact changes.

## Bottom line for a property manager
RingCentral's API lets you build almost anything you would want on top of your phone system: automated texts, call and voicemail logging into your PMS or CRM, contact sync, opt-out tracking, and user and number administration. It also ships official MCP servers, so an AI assistant can read calls and texts and send an SMS.

Its biggest strength is safe access control: read-only or narrowly scoped keys you create and revoke yourself. Its biggest limitations are reliability details:
- The published documentation shows no way to stop a retried request from sending the same text twice.
- It shows no overwrite protection.
- Webhooks are unsigned, and no retries are documented.
- IDs switch between numbers and text.

Before the MCP bump the grade is held at B because the test sandbox and high-volume texting cost extra and some admin permissions need RingCentral's approval. The API itself is not hard to reach. RingCentral is a phone and texting provider, not a property-management system: you still need your PMS as the record of residents, leases and owners.
