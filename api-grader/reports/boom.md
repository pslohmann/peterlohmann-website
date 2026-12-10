# API Report Card: Boom (Boom Pay, Inc.) Boom Partner API — Grade withheld

*Final report card, reconciled from three independent grading runs (methodology v1.2, step 12). Every run used only the methodology and the frozen packet BOOM-EP-2026-11-24-F1.*

## Run metadata
- Methodology version: 1.2
- Evaluating model: Claude Opus 5.5 (`claude-opus-5-5`) at high effort, the fixed grading model for v1.2. All three runs and the reconciliation used it.
- Date run: 2026-11-24
- Provisional evidence-packet version or ID: BOOM-EP-2026-11-24-P1
- Final evidence-packet version or ID: BOOM-EP-2026-11-24-F1 (frozen 2026-11-24T17:47:40Z)
- Evidence-discovery mode: supplied final packet. No run did discovery, opened links, read other files or made API calls.
- Assessment tier: **baseline verified**. The minimum live-test battery (steps 1–5) is complete (packet §8). The grade is still withheld because the verification-coverage gate fails.
- Reason grade withheld: **gate 1 unverified** (C5.2 unverified) and **group(s) Unable to verify**: Category 5 (50%) and Category 3 (66.7%).
- Credential: one production account API key pair, used for read calls only. The packet could not tell whether it is read-only or read-write.
- Live tests performed (packet §8, L01–L26):
  - Authenticate (L01, L02, L14).
  - Read and paginate applications, properties and units (L03, L04, L15–L24).
  - Incremental filters on applications and properties (L05, L06).
  - Deliberate errors: nonexistent ID (L08), invalid parameter (L09), bad bearer token (L10), wrong secret (L11).
  - Traceability echo (L12), v2 path (L13), and detail and typing reads (L25, L26).
- Documentation-graded checks: C1.2, C1.3, C1.4, C2.4, C2.8, C2.9, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1 and C5.2. C2.2 and C2.7 are graded from documentation corroborated by live reads.
- Checks applicable: 28 of 28. None is N-A. Three are unverified: C3.3, C3.4 and C5.2.

## Final evidence packet manifest
The packet's manifest (§5) is used unchanged. Every source is labeled **Documented** and was accessed 2026-11-24. There are no Discovered (supplied) sources.
- docs.boompay.app:
  - S01 Overview; S02 llms.txt; S03 llms-full.txt; S05 Authentication; S06 Quickstarts; S07 Environments.
  - S08 Pagination and ordering; S09 Rate limits; S10 Webhooks; S11 Quickstart (Screening); S12 Status dictionary.
  - S13 Errors and request IDs; S14 Versioning and deprecation; S15 API conventions; S16 BoomScreen & BoomCRM / APIs.
  - S17 BoomReport, SDK and related pages; S20 MCP; S21 Support; S22 Snippets.
  - S18 Screening API reference, a Swagger embed of S30.
  - S19 BoomReport API reference, a Swagger embed whose JSON returned 403.
- GitHub (github.com/boompay):
  - S30 BoomScreen OpenAPI 3.0.0 (85 operations) and S31 BoomReport OpenAPI 3.0.3 (26 operations).
  - S32 README; S33 extra guides; S34 GitHub copies of the guides; S35 repos and commits; S36 sdk-integration-sample; S37 npm `@boompay/screening`.
- MCP: S40 metadata for mcp.boompay.app (OAuth protected resource and authorization server); S41 MCP Registry search (no entry).
- Status and changelog: S45 boompay.statuspage.io; S53 /product-updates.
- Marketing, legal and help center: S50 homepage; S51 /boomscreen; S52 /boomcrm; S54 /integrations; S55 /rent-reporting-as-a-service; S56 talk-to-sales; S57 Terms of Use; S58 MSA; S60–S63 help-center articles.
- Live-tested: L01–L26 (packet §8).
- Standard locations checked (packet §3–4):
  - www.boompay.app:
    - `/llms.txt` is a robots-style crawler policy, not an llms index.
    - These return 404: `/llms-full.txt`, `/openapi.*`, `/swagger.json`, `/changelog`, `/release-notes`, `/pricing`, `/.well-known/api-catalog`.
    - `/sitemap.xml` returns 200. The changelog is at `/product-updates`.
  - docs.boompay.app:
    - Return 200: `/llms.txt` (31-page index), `/llms-full.txt` (174,709 bytes), `/sitemap.xml`, per-page `.md`.
    - Return 404: `/openapi.*`, `/swagger.json`, `/changelog`, `/release-notes`.
  - API host: `/`, `/.well-known/api-catalog` and `/partner/v1` return a 404 JSON envelope with no documentation pointer.
  - mcp.boompay.app: the OAuth protected-resource and authorization-server metadata return 200.
  - Status page: `status.boompay.app` has no DNS record. boompay.statuspage.io returns 200.
  - MCP protocol version: not stated.

## Evidence-amendment log
- A1: S63 (help article: "If you reject an applicant, Boom will send them an adverse action letter") was added in the controlled verification pass. It affects checklist item 9.
- The pass's other searches found no new first-party source: key lifecycle, pricing, idempotency, ETag, notes, document deletion, guarantor fields, templates, and rate-limit headers on non-429 responses (packet §7).

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-24
- Runs 1–3 (PLM; methodology v1.2 and the frozen packet only; no vendor-specific guidance): all 2026-11-24. They ran at the same time as three separate agents. Each graded once.
- Coverage map: all 19 checklist items were scored identically by all three runs. Capability coverage was 92.31% in every run.
- Check-level agreement: **23 of 28 checks unanimous**.
  - C1.4 was unanimous as partial. The runs' push-coverage estimates differed (Run 1 71.4%, Run 2 75.7%, Run 3 71.4%), but all fall in the 0.50–0.84 partial band.
  - All three runs independently withheld the grade on C5.2.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| C2.7 Bulk or incremental export | yes | partial | yes | **yes** | The check's yes definition names "documented incremental sync via updated-since plus pagination." S08 documents exactly that for applications, properties, units, leads, billing and activity logs, with a sync recipe. L05 and L06 show the filter honored, and L24 shows `per_page=1000` returning a full set in one page. Unfiltered collections can still be read in full pages, not per record. Run 2's limits (no export job, report contents fetched per verification) are noted below. |
| C2.8 Webhook security and delivery | partial | yes | partial | **partial** | The retry policy and the per-delivery `X-Boom-Idempotency-Key` are documented (S10). But verification is an optional ("can include") static shared token in `X-API-KEY`, not a payload signature. Deliveries are verifiable only if the receiver configures it, and the token gives no tamper or replay protection. That matches the check's partial example ("retries without signatures"). |
| C3.3 Multiple keys | yes | unverified | unverified | **unverified: could not access** | The docs mention read-only and scoped keys (S30, S31, S33) but never say an account can hold several key pairs at once. The page that would show it (Settings → API / Developers) is login-gated, and no screenshot was supplied (packet §9). Core rule 4 forbids inferring a yes. |
| C3.4 Rotation and revocation | unverified | unverified | partial | **unverified: could not access** | S13 shows a "revoked" token returns 401, so revocation exists. But no first-party source says whether revocation or rotation is self-serve (yes) or support-mediated (partial). The deciding source is the same login-gated settings page (packet §9). |
| C4.4 Kept current | partial | partial | yes | **partial** | Good signals: dated GitHub spec commits (latest 2026-11-24, S35) and a dated weekly changelog (S53). But the designated API channel has no entry tagged "API" despite the S14 policy, and the docs-site guides lag GitHub (no v2 on the docs-site versioning page; cursor pagination only on GitHub, S14/S34). The docs-site BoomReport reference is also broken (S19). That is "incomplete or otherwise unreliable." |

- Unresolved disagreements: **none that change the outcome**. Every alternate mark above was recomputed in code (see "Score math"):
  - The grade is withheld under every alternate, because C5.2 is unanimously unverified.
  - No alternate changes any score in the what-if table once the MCP step is applied.
  - The placement share ranges from 0.727 to 0.825 across alternates. The only pre-MCP difference is 94 vs 95 (both A) if C3.3 and C3.4 were both later found to be no. After the MCP step that is still 97 A+.
  - Run 1's C3.3 yes would lift Category 3 to 83.3% verified, so it would no longer be Unable to verify. The grade would still be withheld on Category 5 and gate 1.

## API eligibility
- Qualifying API: **yes**
- Interface label: none. A public REST API exists, so "MCP only" does not apply.
- API operator: Boom Pay, Inc. The API hosts are under boompay.app [S07, Documented]. MSA §1.1 lists "SDKs and APIs" as part of Boom's Platform [S58, Documented].
- Access or credential issuer: Boom Pay, Inc. Key pairs are generated in Boom's Partner Platform under Settings → API / Developers [S05, S06, S30 info.description, Documented].
- Eligibility basis: public OpenAPI specs describe 85 BoomScreen/BoomCRM operations and 26 BoomReport operations against `api.production.boompay.app` [S30, S31]. The production token exchange and authenticated reads worked live [L01–L26, Live-tested].

## Context
- Product type: **Screening**
- What the API is for: it lets an operator run Boom's tenant-screening process from their own software:
  - Set up properties and units that carry a screening template.
  - Generate and turn on or off application links.
  - Read applications, applicants and verification reports.
  - Decide on applications (approve, conditionally approve, reject, undo) and hand approved applicants to the PMS.

  The same API also exposes leasing-CRM leads and showings and BoomReport rent reporting. Those are not on the Screening checklist.

## Provider and property-management fit
- What this product is: a leasing platform built around tenant screening (BoomScreen), with a leasing CRM (BoomCRM) and rent reporting to the credit bureaus (BoomReport) [S50, S01, Documented].
- Bank status: **not a bank**. Boom describes itself as an FCRA-regulated consumer reporting agency for BoomScreen and a data furnisher for BoomReport [S63, S17; packet §6, Documented].
- Who provides any bank account or regulated banking service: none. The `bank_accounts` set on properties (S30) and the Plaid/ledger links used to verify rent payments (S31) are not a banking service.
- What the customer actually receives: screening software and consumer reports for rental applicants, with a decision workflow and PMS hand-off, plus a leasing CRM and rent reporting [S16, S51, S52, S55, Documented].
- Property-management fit: **PM-specialized**. Documented PM workflows are screening per property and unit, PMS push of applicants, leasing leads and showings, and rent reporting tied to PMS ledgers [S10, S16, S50, S54].
- Documented PM-specific workflows:
  - Rental applications and decisions per property and unit [S11, S30].
  - Pushing approved applicants to the PMS [S10].
  - Integrations with Yardi, AppFolio, Rent Manager and others [S50, S54].
  - Leasing leads and showings [S10, S30].
  - Resident rent reporting [S17, S31].
- Trust or fiduciary workflow support: **not documented**. No trust, escrow or security-deposit workflows were found (packet §6).
- Operational role and dependencies: Boom screens and decides, then hands approved applicants to the operator's PMS. Leases, ledgers and trust accounting stay in the PMS.

## Coverage classification (fixed before inspection)
- Checklist: the published **Screening** list, with no deviation. The lease add-on was not applied because no lease or e-sign object was found [packet §2, S16].
- Size, re-added by code: **19 items, total weight 39**. Objects: 12 items, weight 23. Workflows: 2 items, weight 6. Lifecycle actions: 5 items, weight 10. This matches the packet's stated totals.
- One missing critical item = 3 / 39 = **7.69%** of capability coverage.
- All three runs scored every row identically.

| # | Item | Kind | Class | Weight | State | Score | Basis |
|---|---|---|---|---|---|---|---|
| 1 | Applications | object | critical | 3 | present | 1.0 | List and detail GETs; approve, reject, cancel/uncancel, hold/resume, merge/split; created from leads via `POST /leads/{lead_id}/apply` [S30]; live list [L03, L15] |
| 2 | Screening reports and decisions | object | critical | 3 | present | 1.0 | Verification detail "with report"; `recommendation`; report schemas; verification `rerun`/`run`; decision endpoints [S30, S11] |
| 3 | Applicants | object | important | 2 | present | 1.0 | Applicant GET; applicant cancel/uncancel; `GET /applicants/active`; `ApplicantDetails` [S30, S33] |
| 4 | Applicant documents | object | important | 2 | present | 1.0 | `GET`/`POST /applicants/{id}/additional_documents` [S30]. Deletion is scored in item 19. |
| 5 | Application status or stages | object | important | 2 | present | 1.0 | Status enums [S12, S30]; hold, resume, merge, split, cancel and decision transitions [S30] |
| 6 | Identity verification | object | important | 2 | present | 1.0 | override_identity, request_retry/cancel_request_retry, rerun/cancel_rerun identity; lead identity_verifications [S30] |
| 7 | Income or employment verification | object | important | 2 | present | 1.0 | IncomeVerificationReport and VerifiedIncomeVerificationReport, read through verification detail; verification rerun and run [S30] |
| 8 | Co-applicants / guarantors / households | object | important | 2 | partial | 0.5 | `role` [applicant, co_signer] and `is_primary` are readable, and merge/split exist [S30]. There is no guarantor or household field, role changes are Portal-only [S61], and no endpoint adds a co-applicant. |
| 9 | Adverse action notices | object | important | 2 | present | 1.0 | Reject takes `reasons`, `email_message` and `skip_sending_email`; `adverse_action_reasons[]` is readable [S30]; Boom sends the adverse action letter on rejection [S63] |
| 10 | Screening criteria or templates | object | optional | 1 | partial | 0.5 | Templates can be created and edited only in the Portal [S11]. `verification_template_id` and `evaluated_rule_set(s)` are readable, but no path returns or edits templates [S30]. |
| 11 | Application links or listings | object | optional | 1 | present | 1.0 | magic_links GET/PATCH (activate or deactivate); `GET /partner/v1/listings` [S30, S11] |
| 12 | Notes | object | optional | 1 | partial | 0.5 | Notes are readable in application activity_logs, and decisions accept `note_message`. There is no endpoint to create or delete a note [S30]. |
| 13 | Initiate or submit an application | workflow | critical | 3 | present | 1.0 | `POST /leads` then `POST /leads/{lead_id}/apply`; application links are created with properties and units [S30, S11] |
| 14 | Obtain a screening decision | workflow | critical | 3 | present | 1.0 | Run or rerun verifications; read `recommendation`, `screening_status` and reports; approve, reject or conditionally approve [S30, S11] |
| 15 | Approve or reject an application | lifecycle | critical | 3 | present | 1.0 | `/approve`, `/reject`, `/conditionally_approve` [S30] |
| 16 | Reverse a decision | lifecycle | important | 2 | present | 1.0 | `POST /applications/{id}/undo_decision` (30-day default window, configurable) [S30] |
| 17 | Cancel or withdraw an application | lifecycle | important | 2 | present | 1.0 | Application cancel/uncancel; applicant cancel/uncancel [S30] |
| 18 | Request additional documents or re-run a verification | lifecycle | important | 2 | present | 1.0 | Verification `rerun` and `run`; `rerun_identity_verification`; `request_retry_identity_verification` [S30] |
| 19 | Delete or void a document | lifecycle | optional | 1 | absent | 0.0 | additional_documents has GET and POST only, with no DELETE [S30] |

## Functional coverage map
- Core objects:
  - Present: Applications (critical, 3); Screening reports and decisions (critical, 3); Applicants (2); Applicant documents (2); Status/stages (2); Identity verification (2); Income verification (2); Adverse action notices (2); Application links/listings (1).
  - Partial: Co-applicants/guarantors/households (2); Criteria/templates (1, read-only); Notes (1, read-only).
- Primary operational workflows:
  - Start an application from a lead, or send an application link.
  - Run or rerun verifications, and read reports and the recommendation.
  - Decide: approve, conditionally approve, reject or undo.
  - Push approved applicants to the PMS.
- Lifecycle actions:
  - Present: approve/reject (3); reverse a decision (2); cancel or withdraw (2); request docs or re-run (2).
  - Absent: delete or void a document (1).

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: **91.30%** (21.0 / 23) [Documented: S30, S11, S12, S33, S61, S63; Live-tested: L03, L15]
- C1.2 Write coverage: **100.00%** (6 / 6). Both workflow rows act: `POST /leads/{lead_id}/apply`; verification `run`/`rerun` plus the decision endpoints [Documented: S30]
- C1.3 Lifecycle coverage: **90.00%** (9 / 10). The only gap is that no document DELETE exists [Documented: S30]
- C1.4 Change notification: **partial** [Documented: S10, S33, S08; Live-tested: L05, L06]. Webhooks cover roughly 71–76% of the critical-plus-important weight; the runs' estimates were 71.4%, 75.7% and 71.4%. All fall in the 0.50–0.84 band.
  - Covered events: application started, submitted, updated, approved, conditionally approved, declined, canceled, merged, under review and decision reverted; applicant started, submitted, active and inactive; identity verification finished and expired.
  - No events: individual credit, income, criminal or eviction report completion; document upload; on-hold or resume [S10, last bullet].
  - Incremental polling via `last_updated_from_date` is documented [S08] and was honored live [L05].

Gate 2 math: capability coverage = **92.31%** over 39 weight (36.0 earned); write coverage 100%; C1.4 partial; critical item scored 0: none; unverified checklist weight: 0%; **gate 2 allows: A**; verification coverage = 4/4 = 100%.

What this means for you: almost every screening step you do by hand in the Boom Portal can be run from your own software. That includes reading applications and reports, approving, rejecting, undoing a decision, cancelling and re-running checks. The gaps are small:
- The published documentation shows no way to delete an uploaded document, add a note, change a co-signer's role, or edit screening templates.
- Webhooks tell you about decisions and identity checks, but not when an individual credit, income or background report finishes. For those you poll.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes.** REST, resource-oriented paths, standard verbs, JSON [Documented: S01, S30; Live-tested: L03–L26].
- **C2.2 Consistent typing: partial.** IDs are strings, booleans are booleans, and live unit rent is `{"cents": <int>, "currency": "USD"}` [Live-tested: L20–L26]. Documented inconsistencies [S30, S31, S14, S12]:
  - `Money.cents` is `number` while `MoneyInput.cents` is `integer`.
  - The application money fields are typed as a generic `object`.
  - The deprecated BoomReport `monthly_rent_amount` is a floating-point `double` in dollars. Floating-point money caps this check at partial.
  - The `screening_status` enum in the spec differs from the status dictionary.
- **C2.3 Structured errors: yes.** One envelope `{"error":{message,status,code,request_id}}` with stable codes that are never renamed in v1 [Documented: S13]. Live: 404 `not_found`, 400 `validation_error` with `errors[]`, and 401 `unauthenticated`, all in the envelope [Live-tested: L08–L11]. Limitation: a few legacy business-rule errors return only `message`, with a documented `bad_request` fallback.
- **C2.4 Duplicate prevention: partial.**
  - Protection that exists: decisions are naturally protected (409 `invalid_state_transition`) [S13], customers need a unique email and phone [S06], and owner-lead create documents a 409 [S30].
  - The gap: S13 says rental-payment reports and application decisions "have real-world side effects, and the API does not yet accept an idempotency key." The spec has 0 idempotency hits [S30] [Documented].
- **C2.5 Graceful handling under load: partial.** 429 behavior with `Retry-After`, `X-RateLimit-*` and a backoff recipe is documented [S09, S30]. But no rate-limit header appeared on any of 26 ordinary responses, and no 429 was met [Live-tested: §8 obs. 6]. Evidence parity caps this at partial.
- **C2.6 Pagination: yes.** `page`/`per_page` (max 1000) with `has_more`, `total_count`, `page_count`, and a documented stable total order [Documented: S08]. Live: properties and units paged 1–4 with distinct IDs, and `per_page=1000` returned the full set [Live-tested: L16–L24].
- **C2.7 Bulk or incremental export: yes** (resolved; Run 2 said partial). Documented incremental sync via updated-since filters plus pagination, with a sync recipe, covers applications, properties, units, leads, billing and activity logs [Documented: S08]. It was honored live [L05, L06], and a full collection came back in one page [L24]. Limitations:
  - There is no dedicated export job.
  - Customers, enrollments, listings, users and magic links have no change filter and must be re-read in full.
  - Report contents are fetched one verification at a time [S30].
- **C2.8 Webhook security and delivery reliability: partial** (resolved; Run 2 said yes). What is documented [S10]:
  - A retry policy: 2 retries at 1-minute intervals, with listed triggers.
  - A unique `X-Boom-Idempotency-Key` per delivery, plus out-of-order guidance for property and unit webhooks [S33].

  The limitation: verification is only an optional static shared token in `X-API-KEY`. There is no HMAC or payload signature [Documented].
- **C2.9 Concurrency and conflict control: partial.** ETag/If-Match with 412 `precondition_failed` exists only on leads and owner leads [S30]. Applications, properties, units and users have none. The 409 `lock_failed` covers in-flight locking, not stale writes [S13] [Documented].
- **C2.10 Versioning and backward compatibility: yes.** Every element is present [Documented: S14, S34, S57, S58; Live-tested: L13 (v2 live)]:
  - Path versions `/partner/v1/` and `/partner/v2/`.
  - A written list of breaking vs non-breaking changes.
  - At least 6 months of deprecation support.
  - Deprecation signals (`deprecated: true` in the spec, "(Deprecated)" labels, changelog and email notices).
  - No "with or without notice" clause about API changes in the first-party terms.
- **C2.11 Request traceability: yes.** `X-Request-Id` on every response, documented for use with support, and client-supplied IDs are echoed [Documented: S13]. Seen on 26 of 26 responses, the echo worked, and the body ID matched the header [Live-tested: L12, §8 obs. 4–5].
- **C2.12 Service availability and status transparency: yes.** boompay.statuspage.io has an API component, incident history (9 incidents, RSS) and 90-day uptime bars. No SLA is published [Documented: S45].

Checks earned: **9.5 of 12** applicable; verification coverage = 12/12 = **100%**.

What this means for you: the API behaves like a modern, well-run service. Errors are clear, every call can be traced with support, paging is predictable, versions are explicit, and there is a public status page. The weak spots matter for automations that change data:
- No retry-safety key is documented for decisions or rent-payment reports.
- Only leads are protected against two people overwriting each other.
- Webhooks carry an optional shared password, not a cryptographic signature.
- No usage-limit signal appears on normal responses.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: yes.** "Read-only keys may call only GET endpoints", and writes return 403 `forbidden` [Documented: S30, S31 info.description, S13].
- **C3.2 Scoped credentials: yes.** Keys can be scoped to owners or property groups. Records outside the scope answer 404 [Documented: S30, S31, S13, S33].
- **C3.3 Multiple keys: unverified (could not access)** (resolved; Run 1 said yes). The docs refer to read-only and scoped keys but never say several key pairs can exist at once. The login-gated Settings → API / Developers page would show it (packet §9).
- **C3.4 Rotation and revocation: unverified (could not access)** (resolved; Run 3 said partial). Revocation exists, since a "revoked" token returns 401 [S13]. No source says whether it is self-serve or support-mediated. The deciding source is the same login-gated page (packet §9).
- **C3.5 Test environment and isolation: yes.** A separate Sandbox platform, API host and keys, and sandbox does not touch the credit bureaus [Documented: S01, S05, S07, S55].
- **C3.6 Delegated access: yes.** The hosted, official MCP server at `mcp.boompay.app/mcp` uses OAuth authorization code with PKCE. The user approves scopes (`leads:read`, `leads:create`, `showings:read`, …) and can disconnect at any time [Documented: S20, S40]. Limitation: the scopes cover CRM data. There is no OAuth flow for the REST API itself.

Checks earned: **4 of 4** scored (2 unverified); verification coverage = 4/6 = **66.7%, Unable to verify**.

What this means for you: you can give an app or AI tool a read-only key, or one limited to certain owners or property groups, and you can test in a separate sandbox. Boom's AI connector signs in without sharing a master key. The public documentation does not say whether you can hold several keys at once, or how to revoke or rotate one yourself. Those answers sit on a login-only settings page that was not supplied.

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial** [Documented: S18, S30, S31, S11, S06, S19].
  - The public OpenAPI references cover every endpoint, with authentication and parameters.
  - The BoomScreen spec has request examples on only 4 of 24 operations with bodies, and a 2xx response example on only 1 of 85.
  - The quickstarts show no responses.
  - The docs-site BoomReport reference's JSON returns 403.
- **C4.2 Machine-consumable integration path: yes.** Published, maintained OpenAPI 3.0 specs (85 and 26 operations), kept in step with the API and checked in CI with oasdiff [Documented: S30, S31, S32]. Also found: the official MCP server (reads plus create/update lead and add note) [S20], and npm `@boompay/screening` (UI components, not an API client) [S37].
- **C4.3 AI-readable documentation: partial.** `llms.txt`, `llms-full.txt` and per-page `.md` cover the guides (authentication, errors, pagination, limits, webhooks, versioning) [Documented: S02, S03]. But both API-reference pages appear only as Swagger embed directives, so per-endpoint detail is not AI-retrievable [S03].
- **C4.4 Kept current: partial** (resolved; Run 3 said yes) [Documented: S14, S34, S35, S53, S19].
  - Good signals: dated spec commits and a weekly changelog.
  - Gaps: no changelog entry is tagged "API", despite the policy. The docs-site guides lag GitHub (no v2, no cursor pagination). The BoomReport reference is broken.
- AI agent path: **official MCP (read-write)**. It reads leads, showings and reports and writes lead and note actions, but returns no screening results [S20, S40]. The OpenAPI specs are S30 and S31. No API client SDK was found. MCP standard version checked: **not stated** [packet §4, S20].

Checks earned: **2.5 of 4**; verification coverage = 4/4 = **100%**.

What this means for you: a developer or AI coding tool can build from Boom's public OpenAPI files, which stay in sync with the live API. The reference has few complete examples, and the AI-friendly text docs leave out the endpoint-by-endpoint detail. Expect some trial and error on response shapes.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** Once you have Partner Platform access, keys are generated self-serve under Settings → API / Developers [Documented: S30 info.description, S05 steps 3–5, S06]. Neither of these reduces the mark:
  - The initial request and review is account onboarding, which C5.1 excludes.
  - The optional "enhanced security" mode that needs Boom's help is extra hardening, not key issuance [S05].
- **C5.2 Not commercially gated: unverified (could not access)** (unanimous).
  - No public material confirms that API access is included, or shows that it is a paid add-on or a top-tier feature.
  - BoomScreen is pay-per-use, with no published price list [S51].
  - BoomCRM Pro is a paid upgrade, but its listed features are not API capabilities [S52].
  - The MSA places "SDKs and APIs" in the Platform "as set out in an Order" [S58], and pricing is sales-only [S21, S56].
  - The deciding material (the Order and price list) exists but is not public [packet §7, §9].

Gate 1 allows: **unverified** (C5.1 yes; C5.2 unverified); verification coverage = 1/2 = **50%, Unable to verify**.

What this means for you: once you have a Boom account, you can make your own API keys without a ticket. Whether API access costs extra, or depends on your plan, is not published anywhere public. Boom handles pricing through sales.

## Provisional gate results (not a published score)
- Gate 1, open access: **unverified**. If resolved: C5.2 yes allows A; partial allows B; no allows C.
- Gate 2, documented capability: **allows A** (capability coverage 92.31%, write coverage 100%, C1.4 partial, no critical item at 0, 0% unverified weight).
- Letter from the gates: **cannot be set** while gate 1 is unverified.
- Placement share (computed): (9.5 + 4 + 2.5) / 20 = **0.800**, with C3.3, C3.4 and C5.2 excluded as unverified.
- MCP step: an official, vendor-maintained MCP server that reads and acts on Boom data exists [S20, S40]. It would apply once a grade can be published. It is not applied now.
- Verification-coverage gate:

  | Group | Verified / applicable | Coverage | Result |
  |---|---|---|---|
  | Category 1 | 4 / 4 | 100% | OK |
  | Category 2 | 12 / 12 | 100% | OK |
  | Category 3 | 4 / 6 | 66.7% | **Unable to verify** |
  | Category 4 | 4 / 4 | 100% | OK |
  | Category 5 | 1 / 2 | 50% | **Unable to verify** |

  Unverified checklist weight is 0%. Overall coverage is 25/28 = **89.3%**, which passes the 80% bar. The gate still **fails**, because two groups are Unable to verify and gate 1 is unverified.
- Published numeric score: **withheld**. Letter grade: **withheld**. This is a withheld grade, not an F.

## Score math (computed in code; for audit only, not a published score)
- Checklist weights re-added from rows: 39 total (objects 23, workflows 6, lifecycle 10). Earned 36.0, so capability coverage is 0.923077. C1.1 0.913043, C1.2 1.000000, C1.3 0.900000.
- Placement share: Category 2 9.5/12, Category 3 4/4 scored, Category 4 2.5/4, so 16.0/20 = 0.800000.
- What the grade would be once C5.2 is settled (rounding half up):

  | C5.2 | Gate 1 | Score before MCP step | After MCP step |
  |---|---|---|---|
  | yes | A | 90 + round(6 × 0.80) = 95 (A) | **97 (A+)** |
  | partial | B | 80 + round(9 × 0.80) = 87 (B+) | **90 (A−)** |
  | no | C | 70 + round(9 × 0.80) = 77 (C+) | **80 (B−)** |

- Sensitivity: every split mark from the three runs, and every combination of C3.3 and C3.4 as yes or no, gives a share between 0.727 and 0.825. That leaves every after-MCP score above unchanged. The only pre-MCP difference is 94 vs 95 (both A) if C3.3 and C3.4 were both no.

## What would resolve it
- **For C5.2 (gate 1 and Category 5):** first-party evidence of whether API access is included in standard BoomScreen accounts or costs extra (a plan or add-on charge). Any of these would work: a public pricing or plan page, a published Order form, or an operator-attached copy of the Order or entitlement terms (labeled Discovered (supplied)).
- **For C3.3 and C3.4 (Category 3):** an operator-attached, dated screenshot of the Partner Platform **Settings → API / Developers** page. It should show whether several key pairs can exist at once, and whether keys can be revoked or regenerated self-serve.
- **Optional:** the MCP protocol version (not needed for the grade).
- No further live API access is needed, since the battery is complete. Attach the items above to the launch prompt and rerun.

## Good for / Not built for
- Good for: running your rental screening from your own software. That covers creating properties, units and application links; starting applications from leads; reading applications and reports; approving, rejecting, undoing and cancelling; re-running checks; and getting decision webhooks.
- Not built for: editing screening templates or criteria, deleting documents, adding application notes, or changing co-signer roles (the published documentation shows no way to do these). It is also not built for retry-safe automated decisions, or for leases and accounting, which stay in your PMS.

## Bottom line for a property manager
Boom's API is a strong, well-documented way to run tenant screening from your own tools. It covers about 92% of the screening checklist, including full decision control and undo, and its design is mostly modern and predictable. The biggest limitations come from the documentation, not from observed failures:
- The published documentation shows no retry-safety key for decisions.
- Webhooks exist for decisions but not for each report finishing, and they carry no cryptographic signature.
- The reference is thin on complete examples.

Boom is a screening company and consumer reporting agency, not a bank and not a PMS. Approved applicants are handed to your PMS, and leases, ledgers and trust accounting stay there.

No grade is published yet. Boom does not publicly say whether API access costs extra, and its key-management settings are behind a login. Both can be settled with supplied evidence. Once they are, the grade would land between 80 (B−) and 97 (A+), depending only on how API access is priced.
