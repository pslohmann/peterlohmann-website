# API Report Card: London Computer Systems Rent Manager (Rent Manager 12 / Rent Manager Online Web API)

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`) at high effort, for all three grading runs and the comparison
- Date run: 2026-12-07
- Provisional evidence-packet version or ID: RM-2026-12-06-P1
- Final evidence-packet version or ID: RM-2026-12-06-F1, frozen 2026-12-06. Before grading, all 11 hashed files matched 99_FROZEN_sha256.txt with no mismatch. By PLM's instruction, 06_provisional_arithmetic.json was kept from all three runs, and each run graded an unchanged copy of the other files.
- Evidence-discovery mode: supplied final packet. The grading runs did no discovery, made no API calls and opened no links. Discovery was tool-enabled in the 2026-12-06 evidence session.
- Evidence tier: baseline verified
- Credential: account user "crane", a Rent Manager user with the Read-Only and API Access flags [S-1], used for read (GET) calls only. Rent Manager has no static API key. Its documented credential is a username and password exchanged for a token [S-3 p.13; S-4 p.5–6].
- **PLM decision for this vendor (passed word for word to every grading run):** "Rent Manager has no API key. Its documented credential is a username and password exchanged for a token. Because the evidence assistant may not enter passwords, the tester signed in by hand in Rent Manager's own Test Client with a dedicated read-only API user, and the assistant then ran only read (GET) requests from that signed-in page. We accept this as supplying the credential under step 10. Treat the token as the supplied key for the minimum live-test battery. Do not treat the tester's sign-in as a breach of Core rule 9, the Verification rule against sign-ins, or the final checklist, and do not withhold the grade or lower the evidence tier because of it. Grade the username-and-password credential model on its merits under C3.1–C3.6 only. The packet also contains provisional marks and arithmetic from the evidence session: ignore them completely and form your own marks from the evidence. Everything else in the methodology applies unchanged."
- **How the live battery ran:** the tester signed in by hand in the vendor's Test Client (monterey.api.rentmanager.com/Help/TestClient, location MBPM, user "crane"). The evidence assistant then sent only GET requests from that signed-in page, using the Test Client's own header builder. It never saw the password or the token [04_live_test_log.md, deviation note]. Under the PLM decision this does not lower the evidence tier.
- Minimum live-test battery: complete (steps 1–5) [04_live_test_log.md]
- Live tests performed (2026-12-06, 18:57–19:05Z):
  1. GET /SessionInformation/SessionStatus.
  2. Paged GET /Properties (pages 1, 2 and 112) and /Tenants.
  3. GET /Tenants filtered on UpdateDate ≥ 2026-11-01, and /Properties filtered on IsActive = false.
  4. Deliberate errors: no token, a nonexistent ID, an invalid filter field, an invalid filter value, an invalid ordering option and bad parameter values.
  5. Rate-limit and request-ID headers recorded on every response.
  - Supplementary reads: GET /Charges, GET /APIInformation/EnumerationValues?name=eWebhookEventType, GET /WebhookDetails and GET /APIInformation/DeprecatedDocumentation.
- Documentation-graded checks:
  - The write-path checks: C1.2, C1.3, C2.4, C2.8, C2.9.
  - Also C2.7 (partly), C2.10, C2.12, C3.1–C3.6, C4.1–C4.4 and C5.1–C5.2.
- Checks applicable: 28 of 28 (none N-A, none unverified)

## Final evidence packet manifest
- D-1 rentmanager.com/software-customization/ (#API section) [Documented]
- D-2 info.rentmanager.com "Rent Manager 12 Web API Overview", a public conventions PDF. It covers REST conventions, pagination, response codes including 429, hourly per-company rate-limit headers, versioning and 410, and concurrency marked "Partial Support". Search shows the page is about 7.8 years old. [Documented]
- D-3 rentmanager.com/pricing/: "Open API" is an add-on included in no bundle, and Premium lists "MCP Connector" [Documented]
- D-4 rentmanager.com/accounting/ [Documented]
- D-5 rentmanager.com home page, header and footer pointers [Documented]
- D-6 rentmanager.com/ai-property-management-software/#mcp: a read-only connection to Claude, badged "coming soon", page modified 2026-11-03 [Documented]
- D-7 Official MCP Registry searches for "rentmanager" and "rent": no Rent Manager or LCS entry [Documented]
- D-8 RMUC.26 conference "Rent Manager Sandbox" pages [Documented; added in the verification pass]
- D-9 Product release-note recaps [Documented; added in the verification pass]
- D-10 API support request and support pages [Documented; added in the verification pass]
- S-1 Screenshot of Rent Manager 12 → Admin → Manage Users → crane, 2026-12-06 10:26 AM PT [Discovered (supplied by operator); product-interface observation]
- S-2 Login-only API reference export from monterey.api.rentmanager.com/Help, doc version 12.2611.9831.24929, captured 2026-12-04 [Discovered (supplied by operator)]
- S-3 "Rent Manager Web API Overview" PDF 12.2611.9831.24929, login-only, © London Computer Systems [Discovered (supplied by operator)]
- S-4 "Rent Manager API Quick Start" PDF 12.2611.9831.24929, login-only, © London Computer Systems [Discovered (supplied by operator)]
- L monterey.api.rentmanager.com, 2026-12-06 18:57–19:05Z [Live-tested]
- Standard locations checked on 2026-12-06 [00_manifest.md]:
  - /llms.txt, /llms-full.txt and /openapi.json: not found on rentmanager.com; 404 on the instance.
  - /openapi.yaml, /swagger.json and /swagger/docs/v1: 404 on the instance.
  - /sitemap.xml: 200 on rentmanager.com with no API, developer or changelog entries; 404 on the instance.
  - Changelog and release notes: no API changelog, only product recaps (D-9). /changelog and /release-notes return 404 on the instance.
  - Status page: status.rentmanager.com does not resolve.
  - MCP page: D-6, "coming soon", MCP spec version not stated.
  - /.well-known/api-catalog: 404.
  - The docs., developer., developers., api., api-docs. and dev. subdomains of rentmanager.com do not resolve.
  - Documentation homes found: the per-customer /Help on each instance (reference login-only) and the public conventions PDF D-2.

## Evidence-amendment log
From 05_amendment_log.md:
- C3.5: D-8 added. It is a conference practice database, not an API test environment.
- C4.4: D-9 added. These are product release-note recaps, not API changelogs.
- C5.2: D-10 added. It gives no pricing or entitlement detail beyond D-3 and S-4.
- C2.5: the rate-limit section of D-2 was read in full.
- C2.10 and C4.4: GET /APIInformation/DeprecatedDocumentation was read live. It is a documented operation in S-2.
- No source was removed.

## Grading runs
- Evidence session (tester: discovery, verification pass, live battery, packet frozen): 2026-12-06.
- Runs 1–3: 2026-12-07, run in parallel as separate agents, each grading once.
  - Each received only the methodology, the frozen packet without 06_provisional_arithmetic.json, and the PLM decision above. They got no other notes or hints.
  - Each run independently computed the arithmetic with code.
- Check-level agreement: **28 of 28 checks unanimous**, plus all 32 checklist-item scores. All three runs reached 74/100, C.

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| (none: no check-level mark differed) | | | | | |

- Differences in reasoning, not in marks:
  - **C1.4 push share.** The runs stated different push shares: about 17% (run 1), about 27% (run 3) and "well under 50%" (run 2). Recomputed by code here, webhook events cover 11 of 41 = 26.8% of critical-plus-important *object* weight. They cover 11 of 63 = 17.5% if critical-plus-important workflows and lifecycle actions are also counted. Either way it is below 0.50, so all three runs rest "partial" on incremental polling.
  - **C2.9 detail.** Run 3 listed Payments among the models without a concurrency key. The S-2 export shows a Concurrency Key on Payments. The mark (partial) is unaffected.
- Close calls all three runs raised independently. None was adopted, because the evidence supports the recorded mark as each check is written:
  - **MCP step.** Not applied. Applying it would give C+ 77, the only alternate that changes the letter. D-6 describes the server as "coming soon", and no Registry listing exists (D-7). No official MCP server is available to read or act on data today.
  - **C2.5.** Partial; yes was considered. The live headers do not match the documented names or window (Core rule 8).
  - **C2.6.** Partial; yes was considered. No written stable-ordering guarantee exists.
  - **C2.2.** Partial; yes was considered. Money is a bare JSON decimal number with no documented scale.
  - **C2.4.** Partial; no was considered.
  - **C2.7.** Partial; yes was considered.
  - **C2.10.** Partial; no was considered.
  - **C3.6.** Partial; no was considered.
  - **C4.4.** No; partial was considered.
  - **O16.** 0.5; 1.0 was considered.
- Unresolved disagreements: none.
- Score sensitivity (computed): 74 holds for 9.0 to 10.5 placement points. One further half-step net upward (11 points) gives 75, and three half-steps down (8.5 points) give 73. No single alternate mark in Categories 2–4 moves the score.

## API eligibility
- Qualifying API: yes
- Interface label: none
- API operator: London Computer Systems, Inc. [S-4 p.7 copyright; D-1]
- Access or credential issuer: the operator's own Rent Manager administrator creates a Rent Manager user with the API Access flag [S-1]. Tokens come from POST /Authentication/AuthorizeUser [S-3 p.13; S-4 p.5–6]. API access must first be purchased from LCS [S-4 p.1; D-3].
- Eligibility basis: a documented REST interface with read and write access to the operator's Rent Manager database [D-1; S-3 p.1–2]. It was confirmed live [L steps 1–3].

## Context
- Product type: Accounting/PMS
- What the API is for: the Rent Manager Web API ("WAPI") reads and writes the operator's Rent Manager property-management and accounting database. Core objects are properties, units, leases, tenants, tenant ledgers (charges, credits, payments), the general ledger, bank accounts and reconciliations, owners and owner distributions, bills and vendors, and service-manager work orders.

## Provider and property-management fit
- What this product is: property-management and accounting software [D-4; D-5]
- Bank status: not a bank. The software keeps the operator's bank registers and reconciliations [S-2 Banks, BankReconciliations]. No first-party evidence shows Rent Manager providing a bank account [D-4].
- Who provides any bank account or regulated banking service: none evidenced; that is the operator's own bank
- What the customer actually receives: software and a database that record the operator's banks, ledgers and transactions. API access is sold as an add-on [D-3; D-4; S-4 p.1].
- Property-management fit: PM-specialized [D-4; D-5; S-2 Leases, Tenants, Owners]
- Documented PM-specific workflows [S-2]:
  - Leases: create, update and renew (POST Leases, Leases/{id}/LeaseRenew).
  - Tenant ledger: post charges and payments (POST Charges, Tenants/{id}/MakePayments, Tenants/BatchPayments).
  - Security deposits: add, held, refund, transfer and interest (Tenants/{id}/SecurityDeposits, SecurityDepositHeld, RefundSecurityDeposit, TransferSecurityDeposits, SecurityDepositInterest).
  - Owner distributions (Owners/PayOwners, PayOwnersManually, CalculateChecks).
  - Work orders (ServiceManagerIssues), evictions (Evictions) and bank reconciliation (BankReconciliations).
- Trust or fiduciary workflow support: limited. Security-deposit and owner-distribution workflows are documented in the API [S-2]. No first-party page reviewed describes trust-accounting compliance features [D-4].
- Operational role and dependencies: Rent Manager is the operator's system of record for books and operations. The operator still needs its own bank and any payment-processing or screening providers it integrates.

## Coverage classification (fixed before inspection)
- Checklist: the Accounting/PMS published list, used as written with no deviation. It was recorded 2026-12-06T18:53:29Z, before inspection [01_coverage_classification_FROZEN.md].
- Size (weights re-added by code from the item rows; they match the frozen file): 32 items, 69 total weight.
  - Objects: 22 items, weight 46.
  - Workflows: 3 items, weight 9.
  - Lifecycle actions: 7 items, weight 14.
- One missing critical item = 3 ÷ 69 = **4.35%** of capability coverage.

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| O1 Properties | object | critical | 3 | present: GET/POST/DELETE, IsActive writable [S-2; L] | 1.0 |
| O2 Units | object | critical | 3 | present [S-2] | 1.0 |
| O3 Leases | object | critical | 3 | present: create/update/delete, LeaseRenew [S-2] | 1.0 |
| O4 Tenants | object | critical | 3 | present [S-2; L] | 1.0 |
| O5 Lease ledgers/transactions | object | critical | 3 | present: Charges, Credits, Payments; Tenants/Transactions, OpenReceivables [S-2; L GET /Charges] | 1.0 |
| O6 General ledger | object | critical | 3 | present: GLAccounts, Journals, ReverseJournal [S-2] | 1.0 |
| O7 Bank accounts | object | critical | 3 | present: Banks, Balance, ClearedBalance, BankTransactions [S-2] | 1.0 |
| O8 Owners | object | important | 2 | present [S-2] | 1.0 |
| O9 Bills | object | important | 2 | present, incl. PayBills [S-2] | 1.0 |
| O10 Payments | object | important | 2 | present [S-2] | 1.0 |
| O11 Applicants | object | important | 2 | present: Applications, Prospects, Screenings [S-2] | 1.0 |
| O12 Work orders/tasks | object | important | 2 | present: ServiceManagerIssues, Tasks [S-2] | 1.0 |
| O13 Reconciliation | object | important | 2 | present: BankReconciliations, Reconciliations [S-2] | 1.0 |
| O14 Vendors | object | important | 2 | present [S-2] | 1.0 |
| O15 Recurring charges | object | important | 2 | present, incl. PostRecurringCharges [S-2] | 1.0 |
| O16 Security deposits (hold, apply, refund) | object | important | 2 | partial: add, held, summaries, refund and transfer documented; the export documents no operation that applies a deposit to open charges [S-2; 05 log] | 0.5 |
| O17 Owner distributions or statements | object | important | 2 | present: PayOwners, PayOwnersManually, CalculateChecks, OwnerChecks [S-2] | 1.0 |
| O18 Files | object | optional | 1 | present [S-2] | 1.0 |
| O19 Communications | object | optional | 1 | present: Emails/SendEmail, OutgoingTexts, History [S-2] | 1.0 |
| O20 Custom fields | object | optional | 1 | present [S-2] | 1.0 |
| O21 Associations | object | optional | 1 | present: AssociationSettings, HomeOwnerStatuses [S-2] | 1.0 |
| O22 Inventory | object | optional | 1 | present [S-2] | 1.0 |
| W1 Read core records | workflow | critical | 3 | present [L steps 2–3] | 1.0 |
| W2 Post ledger charges and payments | workflow | critical | 3 | present: POST Charges, POST Payments, MakePayments, BatchPayments [S-2] | 1.0 |
| W3 Create and update leases | workflow | critical | 3 | present: POST Leases, LeaseRenew [S-2] | 1.0 |
| L1 Change lease status through move-out | lifecycle | critical | 3 | present: MoveOutDate, NoticeDate, IsMoveOutConfirmed writable via POST Leases [S-2] | 1.0 |
| L2 Void or reverse a posted lease-ledger transaction | lifecycle | important | 2 | present: Payments ReversalDate/ReversalType; Charges ConvertChargeToCredit and DELETE; ReverseJournal [S-2] | 1.0 |
| L3 Record a returned or refunded payment | lifecycle | important | 2 | present: Payments ReversalType/ReversalDate; Tenants/{id}/PaymentReversals [S-2] | 1.0 |
| L4 Void a bill | lifecycle | important | 2 | present: Bills ReversalDate; DELETE Bills/{id}/Reversal [S-2] | 1.0 |
| L5 Finalize or undo a bank reconciliation | lifecycle | important | 2 | present: POST BankReconciliations, SaveForLater, DELETE [S-2] | 1.0 |
| L6 Deactivate or archive a property, unit, tenant, or owner | lifecycle | important | 2 | present: Properties IsActive writable [S-2; L filter honored] | 1.0 |
| L7 Delete or archive optional records | lifecycle | optional | 1 | present: DELETE FileAttachments, HistoryNotes, UserDefinedValues [S-2] | 1.0 |

## Functional coverage map
- Core objects: all 22 are present with read and write operations. The one exception is security deposits (important, weight 2), which have no documented apply-to-charges operation and score 0.5.
- Primary operational workflows: reading core records was confirmed live. Posting charges and payments and creating, updating and renewing leases are documented.
- Lifecycle actions: all 7 are present.
  - Move-out.
  - Ledger reversals.
  - Returned payments.
  - Bill reversal.
  - Reconciliation finalize and undo.
  - Deactivating a property.
  - Deleting optional records.

## Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: **97.83%** (45 of 46) [Discovered (supplied) S-2; Live-tested L]
- C1.2 Write coverage: **100%** (W2 and W3; 6 of 6) [Discovered (supplied) S-2 POST Charges, POST Payments, POST Leases, LeaseRenew]
- C1.3 Lifecycle coverage: **100%** (14 of 14) [Discovered (supplied) S-2]
- C1.4 Change notification: **partial** [Discovered (supplied); Live-tested]
  - Webhooks exist [S-2 WebhookDetails].
  - The live enumeration lists only these event types: Tenant, TenantContact, TenantHistory, Owner, OwnerProspect, Prospect, ProspectContact, ProspectHistory, ServiceIssue, Vendor, ServiceIssueHistory, ServiceIssueTechTimes and Application [L EnumerationValues?name=eWebhookEventType].
  - Push covers 26.8% of critical-plus-important object weight, computed by code. That is below the 0.50 push threshold.
  - Partial rests on efficient incremental polling. RQL date filters are documented [S-3 p.4–7], and UpdateDate exists on core models [S-2]. A live UpdateDate filter was honored and paginated [L step 3].
- Gate 2 math:
  - Capability coverage = 68 ÷ 69 = 98.55%.
  - Write coverage is 100% and C1.4 is partial.
  - No critical item scores 0, and unverified weight is 0%.
  - Gate 2 allows: **A**.
  - Verification coverage: 4 of 4 = 100%.
- What this means for you: almost everything you run in Rent Manager can be read and changed through the API. That includes leases, tenant ledgers, the general ledger, banks, owners, bills and work orders. The one checklist gap is applying a security deposit against charges. Push alerts cover tenants, owners, prospects, vendors, service issues and applications only. To watch leases and money you have to poll for "updated since" changes.

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes.** Resource-oriented REST with GET/POST/DELETE on collection, instance and action resources [Discovered (supplied) S-3 p.1–2; Documented D-2]. JSON over HTTPS was observed [Live-tested L].
- **C2.2 Consistent typing: partial.** Per-field types are published [S-2], and live booleans, integers and dates were consistent [L]. The limitation is money: it is a .NET Decimal serialized as a bare JSON number (`"Amount": 300.00`) [L GET /Charges; S-2 Charges]. It is not integer minor units or a decimal string with a documented scale. [Discovered (supplied); Live-tested]
- **C2.3 Structured errors: partial.** An ErrorModel is documented for errors [S-3 p.11] and was seen on 401, 404 and 500. Its problems [Live-tested L step 4, supplementary reads]:
  - `ErrorCode` is a .NET HRESULT for the exception class, not a stable API code.
  - Three body shapes occur: ErrorModel, ModelState on 400, and an empty body on 404.
  - Some client mistakes returned 404 or 500.
  - A missing privilege returned 500 where the docs promise 403.
- **C2.4 Duplicate prevention: partial.** No idempotency key or equivalent is documented. The S-2 export has 0 hits for "idempot" [05 log]. The only protection is a documented 409 when a create would duplicate a record that disallows duplicates [S-3 p.12]. That covers only some resources and is not documented for charges or payments. [Discovered (supplied)]
- **C2.5 Graceful handling under load: partial.** 429 is documented [S-3 p.12; D-2]. The public PDF documents hourly per-company headers [D-2]. The live responses instead carry `x-ratelimit-limit: 500`, `x-ratelimit-remaining` and reset headers on a rolling window of about 60 seconds [L step 5]. No Retry-After is documented. Because what was observed does not match the documentation, the mark is capped at partial (Core rule 8). No 429 was triggered or attempted. [Documented; Live-tested]
- **C2.6 Pagination: partial.** pagenumber and pagesize with `Link` (first/previous/next/last) and `X-Total-Results` are documented [S-3 p.7]. They were observed across Properties pages 1, 2 and 112 and on Tenants [L step 2]. Limitations:
  - No written stable-ordering guarantee exists, and orderby is marked "Partial Support" [S-3 p.7–8].
  - The docs say pagination returns 206, but 200 was observed [S-3 p.11; L]. [Live-tested; Discovered (supplied)]
- **C2.7 Bulk or incremental export: partial.** Incremental sync works on standard list endpoints, using an UpdateDate filter plus pagination [L step 3]. There is no dedicated bulk or export job. ScheduledRequests exists with no description [S-2]. [Live-tested; Discovered (supplied)]
- **C2.8 Webhook security and delivery reliability: no.** Webhooks exist [S-2 WebhookDetails; L]. No signature, verification, retry policy or replay guidance appears in S-2, S-3 or S-4, or in the targeted first-party search [05 log]. [Discovered (supplied); Documented search record]
- **C2.9 Concurrency and conflict control: partial.** When concurrency is enabled, updates must include UpdateDate, and a 409 is returned when the concurrency information has changed [S-3 p.4, p.8, p.12]. But the vendor labels concurrency "Partial Support" [S-3 p.8; D-2]. A Concurrency Key appears only on some models: Banks, Bills, Journals, Payments, Evictions, Notes and a few others. Leases, Charges, Tenants, Properties, Units and Owners have none [S-2 model tables]. [Discovered (supplied)]
- **C2.10 Versioning and backward compatibility: partial.** What exists:
  - Breaking and non-breaking changes are defined [S-3 p.10].
  - A resource scheduled for removal sends a custom header and is then removed with 410 Gone [S-3 p.10; D-2].
  - Dated "(DEPRECATED)" markers run through the reference [S-2].
  - A deprecation feed lists 3,947 deprecations, each with end of support 150–200 days later [L DeprecatedDocumentation].

  What is missing:
  - No version identifier a client can pin. Responses carry only a build number, `x-api-version` [L].
  - No written minimum notice period of at least 6 months; some observed notices are 150 days.

  Experimental resources may change at any time [S-3 p.2]. [Discovered (supplied); Live-tested; Documented D-2]
- **C2.11 Request traceability: partial.** An `x-request-id` GUID appeared on authenticated 200, 404 and 500 responses. It was absent on 401, on both 400s and on one 404 [L step 5]. No documentation mentions it [S-2; S-3; D-2]. [Live-tested]
- **C2.12 Service availability and status transparency: no.** status.rentmanager.com does not resolve, searches found only third-party aggregators, and no SLA was found [00_manifest.md; 05 log]. [Documented search record]
- Checks earned: **5.5 of 12** applicable. Verification coverage: 12 of 12 = 100%.
- What this means for you: the API follows familiar REST patterns and lets you page and filter large lists, but it is rough in production:
  - Error codes aren't reliable for automation.
  - The published documentation shows no protection against double-posting a charge or payment on retry.
  - Webhook deliveries can't be verified.
  - The rate-limit documentation doesn't match what the API sends.
  - There is no public status page.

## Category 3: Access Control and Safe Automation (placement)
Per the PLM decision, the username-and-password credential model is graded on its merits here.
- **C3.1 Read-only credentials: yes.** The API user has a Read-Only option next to API Access [Discovered (supplied) S-1, Options block, 2026-12-06].
- **C3.2 Scoped credentials: yes.** An API user can be limited to individual properties, property groups, bank accounts and locations, with a Privileges tab and Roles [S-1]. Insufficient permission is a documented outcome [S-3 p.12]. A privilege-specific refusal was observed live ("Required privilege: Manage Webhooks") [L]. [Discovered (supplied); Live-tested]
- **C3.3 Multiple keys: yes.** Each integration can be its own Rent Manager user with API Access, and the user list shows several integration users [S-1]. [Discovered (supplied)]
- **C3.4 Rotation and revocation: yes.** An administrator can untick Active or API Access, or change the password [S-1; S-2 Users/{id}/ChangePassword]. Tokens are invalidated when permissions or the password change [S-3 p.13]. POST /Authentication/DeAuthorize invalidates a token immediately [S-2]. All of this is self-serve. [Discovered (supplied)]
- **C3.5 Test environment and isolation: no.** No API sandbox or test mode is documented [S-3; S-4; 05 log]. The "Rent Manager Sandbox" is a conference practice database, not an API test environment [Documented D-8].
- **C3.6 Delegated access: partial.** Partner authentication exists: POST /Authentication/AuthorizePartner and AuthorizeToken [S-2], and the Test Client sends a partner-token header [L]. But it is not documented for operator use, and no OAuth flow, scopes or operator-revocable grants are documented. [Discovered (supplied); Live-tested]
- Checks earned: **4.5 of 6** applicable. Verification coverage: 6 of 6 = 100%.
- What this means for you: you can give each app or AI agent its own Rent Manager user. That user can be read-only, limited to chosen properties, banks and locations, and switched off by you at any time. The published documentation shows no test environment, so you'd be building against your live database. There is also no operator "sign in and approve" connection flow.

## Category 4: Documentation and AI-Agent Readiness (placement)
Only Documented (public) sources count here. The full reference, Overview and Quick Start are login-only [S-2 header; 02 transcription A2], so they cannot earn Category 4 credit.
- **C4.1 Complete self-serve reference: no.** There is no public endpoint reference. The public material is a conventions PDF without endpoint definitions [D-2] and marketing pages [D-1], and no documentation subdomain resolves [00_manifest.md].
- **C4.2 Reliable machine-consumable integration path: no.** There is no OpenAPI or Swagger file at any standard location [00_manifest.md] and no official SDK; the only package found is a third-party PHP one. No official MCP server is available (D-6 "coming soon"; D-7 no listing).
- **C4.3 AI-readable documentation: no.** Neither host has an llms.txt or llms-full.txt, and there is no documentation-search MCP [00_manifest.md].
- **C4.4 Kept current: no.** There is no public API changelog, and the public API PDF is about 7.8 years old [D-2]. Public release-note recaps cover the product, not API changes [D-9]. The deprecation feed and markers are login-only or live only, so they are not Documented [S-2; L].
- AI agent path: none found.
  - The official MCP is described as read-only and "coming soon" [D-6] and is not listed in the official MCP Registry [D-7].
  - There is no OpenAPI specification and no official SDK.
  - MCP standard version checked: N-A.
- Checks earned: **0 of 4** applicable. Verification coverage: 4 of 4 = 100%.
- What this means for you: a developer or AI coding tool can't learn this API from public pages. Everything useful sits behind your customer login, and there is no machine-readable specification or SDK to generate code from.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** Once you are entitled, your own administrator creates a Rent Manager user and ticks API Access, with no vendor ticket [Discovered (supplied) S-1; S-4 p.1].
- **C5.2 Not commercially gated: no.** "Open API" is a separate add-on included in no bundle [Documented D-3]. The Quick Start says API access must be purchased through a sales representative [Discovered (supplied) S-4 p.1].
- Gate 1 allows: **C**, because C5.2 is no. Verification coverage: 2 of 2 = 100%.
- What this means for you: you can set up your own API users, but only after buying API access as a paid add-on.

## Grade
- Gate 1, open access: allows **C**. C5.1 is yes and C5.2 is no, because API access is a paid add-on.
- Gate 2, documented capability: allows **A**. Capability coverage is 98.55%, write coverage 100%, C1.4 partial, and no critical item scores 0.
- Letter from the gates: **C**. Binding gate: **gate 1**.
- Placement share: 10.0 of 22 Category 2–4 checks = **45.45%**. Category 2 contributes 5.5 of 12, Category 3 4.5 of 6, and Category 4 0 of 4.
- Score math: 70 + round(9 × 0.454545) = 70 + round(4.0909) = **74** (C).
- Official MCP server (one-step bump): **no**. The vendor page describes a read-only Claude connection badged "coming soon" [D-6], with no official MCP Registry listing [D-7]. Not applied.
- **Published numeric score: 74 / 100**
- **Letter grade: C**
- Evidence tier: baseline verified
- Overall verification coverage: **100%** (28 of 28). No group is Unable to verify, unverified checklist weight is 0%, and overall coverage is above 80%.
- Partial-result flag: no
- Unresolved evaluator disagreements: none. The three runs were unanimous on all 28 checks and all 32 checklist items.

Arithmetic, computed with code:
- Weights re-added from the item rows = 69 (objects 46, workflows 9, lifecycle 14).
- Capability coverage = 68 ÷ 69 = 0.985507.
- C1.1 = 45 ÷ 46 = 0.978261.
- C1.2 = 6 ÷ 6 = 1.0.
- C1.3 = 14 ÷ 14 = 1.0.
- One critical item = 3 ÷ 69 = 0.043478.
- C1.4 push share = 11 ÷ 41 = 0.268293 (objects).
- Placement share = 10 ÷ 22 = 0.454545. 9 × share = 4.0909, which rounds to 4.

## Good for / Not built for
- **Good for:** reading and writing almost all of your Rent Manager records from your own scripts or AI agents, using a locked-down, read-only or property-limited user for each integration. That covers leases, tenant ledgers, the general ledger, banks, owners, bills and work orders.
- **Not built for:** testing without live data, retry-safe posting of money, verified real-time alerts on financial or lease changes, or building from public documentation with AI coding tools.

## Bottom line for a property manager
If you run on Rent Manager and buy the API add-on, you can build tools that read and change nearly everything in your system. That includes leases, rent charges and payments, the general ledger, bank reconciliations and owner payouts.

Its biggest strength is that depth of coverage, plus API users you control yourself: read-only, limited to chosen properties, banks and locations, and switched off at will. The biggest limitations are cost and polish. API access is a paid add-on, which holds the grade to a C. The published documentation shows no test environment, no protection against duplicate postings on retry and no signed webhooks. The full reference sits behind your customer login.

Rent Manager is your property-management and accounting system, not a bank; your bank still holds the money. The documentation reviewed covers security-deposit and owner-distribution workflows but describes no trust-accounting compliance features.
