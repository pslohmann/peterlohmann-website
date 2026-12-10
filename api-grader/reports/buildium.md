# API Report Card: Buildium Open API (powered by Buildium, v1)

**Published score: 76 / 100 — Letter grade: C**
Binding gate: gate 1 (the API requires the top-tier Premium plan). No official MCP server, so no MCP step.

## Run metadata
- Methodology version: 1.2
- Grading model (fixed for this version): Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date run: 2026-11-30
- Provisional evidence-packet version or ID: BLD-EVP-2026-11-27-P1
- Final evidence-packet version or ID: BLD-EVP-2026-11-27-F1 (frozen 2026-11-27)
- Evidence-discovery mode: supplied final packet. The grading runs repeated no discovery, added no sources, opened no links, and made no API calls.
- Evidence tier: baseline verified
- Credential: one production account API key (client ID + secret), used for read (GET) calls only in the evidence session. The packet does not record whether the key is read-only or read/write.
- Minimum live-test battery: complete (steps 1–5, 2026-11-27; packet §7a)
- Live tests performed:
  - T1: authenticate and read GL accounts
  - T2a/T2b: page through rentals with `limit`/`offset` and `orderby=Id asc`
  - T3a–T3c: filter leases with `lastupdatedfrom`
  - T4a–T4e: deliberate errors (nonexistent ID, invalid date, invalid limit, wrong secret, wrong-case path)
  - D1/D2: API root and `/.well-known/api-catalog`
  - Rate-limit and request-ID headers recorded on every response
- Documentation-graded checks:
  - Write-path checks: C1.2, C1.3, C2.4, C2.8, C2.9
  - Webhook coverage in C1.4 (its polling part was live-tested)
  - C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1–C5.2
- Checks applicable: 28 of 28 (none N-A, none unverified)

## Final evidence packet manifest
- S-01 Buildium homepage, `https://www.buildium.com/` [Documented]
- S-02 Developer portal, `https://developer.buildium.com/` [Documented]
  - Sections: Getting Started, API Overview (versioning, auth, rate limiting, pagination, response codes, support), API Sandbox, Webhooks, Changelog
- S-03 OpenAPI 3.0.4 specification [Documented]
  - Embedded in the portal and downloadable as `openapi.json`
  - 298 paths, 462 operations
- S-04 Open API feature page, `/features/open-api/` [Documented]
- S-05 Pricing page, `/pricing/` [Documented]
- S-06 Terms of Use, updated Oct 5, 2026 (§18 "Buildium APIs") [Documented]
- S-07 Status page, `https://status.buildium.com/` (components, history, `/uptime`) [Documented]
- S-08 Lumina AI page [Documented]
- S-09 Blog post on the Open API [Documented]
- S-10 GitHub org `buildium`: no API SDK or MCP server [Documented]
- S-11 npm user `buildium`: no API client or MCP server [Documented]
- S-12 Official MCP Registry search: no Buildium or RealPage namespace (location checked)
- S-13 Web searches: located resources only; third-party results excluded
- S-14 Targeted buildium.com domain search [Documented]
- S-15 Help article "Reconciling a bank or credit card account manually" [Documented; added in verification]
- S-16 Buildium Marketplace [Documented]
- S-17 Sitemaps and robots.txt [Documented]
- S-18 Other first-party pages checked [Documented]
- S-19 Help article "Alliance Association Bank" (Marketplace consent flow) [Documented; added in verification]
- T1–T4e, D1–D2 [Live-tested, 2026-11-27]
- Standard locations checked (packet §5):

| Location | www.buildium.com | developer.buildium.com |
|---|---|---|
| `/llms.txt`, `/llms-full.txt` | 404 | 403 |
| `/openapi.json`, `/openapi.yaml`, `/swagger.json` | 404 | 403 |
| `/sitemap.xml` | 200 (sitemap index) | 403 |
| `/changelog`, `/release-notes` | 404 | Return the portal page; the real changelog is a section inside S-02 |
| MCP pages | 404 | No MCP server page |
| Status page | `status.buildium.com`, 200 | — |

## Evidence-amendment log
Recorded in packet §6 during the evidence session. No sources were removed.
- A-1, C2.4: nothing found
- A-2, C3.6: S-19 added
- A-3, O17/L4/L5: S-15 added
- A-4, C4.2/C4.3/MCP: nothing found
- A-5, C3.1–C3.4: nothing new
- A-6, C4.1/C4.2: notes confirmed
- A-7, C2.12: S-07 completed
- A-8: live battery T1–T4e, D1–D2

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-27
- Runs 1–3 (PLM): 2026-11-30, run at the same time as three separate agents
  - Each run received only the methodology and the frozen packet, with no vendor-specific guidance.
  - Each was told which run it was and to grade once.
- **Check-level agreement: 28 of 28 checks unanimous, and all 32 checklist rows unanimous**
- All three runs produced the same gates, the same placement share (15/22), and the same score (76, C).

| Check | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| (no check differed) | | | | | |

- Minor non-mark difference:
  - C1.4 push coverage was reported as about 84%, 84.3%, and 84.2%, depending on how each run counted the state changes.
  - All three readings are below the 0.85 line, so all three runs marked C1.4 partial.
- Unresolved disagreements: none
- Close calls the runs flagged, with their effect if read the other way. None changes the published score.
  - **C1.4, partial vs yes:** gate 1 binds, so there is no effect.
  - **C4.1, C2.3, or C2.7, one half-step either way:** the score stays 76. Placement points from 13.5 to 15.5 of 22 all give 76. The score reaches 77 only at 16 or more points, and drops to 75 only at 13 or fewer.
  - **L5 and L6 at 1.0 instead of 0.5:** this is a literal "or" reading of "finalize *or* undo" and "property, unit, tenant, *or* owner." Capability coverage would rise from 89.13% to 92.03%. Gate 2 already allows an A, so there is no effect.

## API eligibility
- Qualifying API: yes
- Interface label: none
- API operator: Buildium, LLC ("A RealPage Company") [S-06 preamble and §18; S-01 footer]
- Access or credential issuer: Buildium. An account administrator enables the API and creates keys at Settings > Developer Tools [S-02 Getting Started]
- Eligibility basis: a documented REST API at `https://api.buildium.com/v1` with 462 operations exposing Buildium's own records [S-02 API Overview; S-03]. Authenticated live reads returned 200 [T1–T3].

## Context
- Product type: Accounting/PMS
- What the API is for: reading and writing an operator's Buildium data.
  - Core objects: properties, units, leases, tenants, lease ledgers, the general ledger, bank accounts, bills, vendors, work orders and tasks, applicants, owners, and associations.
  - Core workflows: reading records, posting charges and payments, and creating and updating leases.

## Provider and property-management fit
- What this product is: cloud property management and property accounting software for residential, association, and mixed portfolios [S-01 navigation; S-04]
- Bank status: N-A. This is software, not a bank.
- Who provides any bank account or regulated banking service: N-A. Bank accounts in the API are ledger records. Partner banks connect through the Marketplace [S-03 bank accounts; S-19]
- What the customer actually receives: a property management software subscription. Open API access is included only on the Premium plan [S-05]
- Property-management fit: PM-specialized [S-01; S-02; S-04]
- Documented PM-specific workflows:
  - Lease creation with tenants, rent, and security deposit [S-03 `POST /v1/leases`]
  - Move-outs [S-03 `/v1/leases/{leaseId}/moveouts`]
  - Security-deposit withholding and refunds [S-03 `/applieddeposits`, `/refunds`]
  - Payment reversal with NSF charge [S-03 `/reversepayments`]
  - Bank reconciliation [S-03 `/reconciliations`]
  - Rental owner contribution requests [S-03 `/v1/tasks/rentalownerrequests`]
  - Association ownership accounts [S-03 Associations]
- Trust or fiduciary workflow support: limited
  - Documented: security deposits can be held, withheld into income, and refunded; property bank accounts and reconciliations are documented [S-03].
  - Not documented: no owner-distribution or owner-statement resource [packet §2a O17].
- Operational role and dependencies: Buildium is the operator's system of record. Payment processing (ePay) and screening are separate Buildium paid add-ons [S-05].

## Coverage classification (fixed before inspection)
- Checklist: the Accounting/PMS published list, with no deviation [packet §2]
- Size:
  - All items: 32 items, total weight 69
  - Objects: 22 items, weight 46
  - Workflows: 3 items, weight 9
  - Lifecycle actions: 7 items, weight 14
  - These totals were re-added from the rows in code and match the packet.
- One missing critical item (weight 3) = 4.35% of capability coverage

| Item | Kind | Class | Weight | State | Score |
|---|---|---|---|---|---|
| O1 Properties | object | critical | 3 | present (GET/POST/PUT, inactivate/reactivate) | 1.0 |
| O2 Units | object | critical | 3 | present | 1.0 |
| O3 Leases | object | critical | 3 | present (CRUD, renewals, rent schedules, move-outs) | 1.0 |
| O4 Tenants | object | critical | 3 | present | 1.0 |
| O5 Lease ledgers / transactions | object | critical | 3 | present (charges, payments, credits, refunds, reversals) | 1.0 |
| O6 General ledger | object | critical | 3 | present (accounts, entries, journal entries, balances) | 1.0 |
| O7 Bank accounts | object | critical | 3 | present | 1.0 |
| O8 Owners | object | important | 2 | present | 1.0 |
| O9 Bills | object | important | 2 | present | 1.0 |
| O10 Payments | object | important | 2 | present | 1.0 |
| O11 Applicants | object | important | 2 | present | 1.0 |
| O12 Work orders / tasks | object | important | 2 | present | 1.0 |
| O13 Reconciliation | object | important | 2 | present | 1.0 |
| O14 Vendors | object | important | 2 | present | 1.0 |
| O15 Recurring charges | object | important | 2 | partial: create and read only; no update or delete | 0.5 |
| O16 Security deposits | object | important | 2 | present (set on lease, withhold, refund) | 1.0 |
| O17 Owner distributions or statements | object | important | 2 | partial: only a generic check to a `RentalOwner` payee; no distribution or statement resource | 0.5 |
| O18 Files | object | optional | 1 | present | 1.0 |
| O19 Communications | object | optional | 1 | present | 1.0 |
| O20 Custom fields | object | optional | 1 | present | 1.0 |
| O21 Associations | object | optional | 1 | present | 1.0 |
| O22 Inventory | object | optional | 1 | present | 1.0 |
| W1 Read core records | workflow | critical | 3 | present (live T1–T3) | 1.0 |
| W2 Post ledger charges and payments | workflow | critical | 3 | present | 1.0 |
| W3 Create and update leases | workflow | critical | 3 | present | 1.0 |
| L1 Change lease status through move-out | lifecycle | critical | 3 | present (move-outs POST/DELETE) | 1.0 |
| L2 Void or reverse a lease-ledger transaction | lifecycle | important | 2 | partial: payments can be reversed; no void or reverse for charges or credits | 0.5 |
| L3 Record a returned or refunded payment | lifecycle | important | 2 | present (reversal with NSF charge; refunds) | 1.0 |
| L4 Void a bill | lifecycle | important | 2 | absent | 0.0 |
| L5 Finalize or undo a bank reconciliation | lifecycle | important | 2 | partial: finalize only (manual reconciliations); undo is web-app only [S-15] | 0.5 |
| L6 Deactivate or archive a property, unit, tenant, or owner | lifecycle | important | 2 | partial: property and association only; units and owners only by cascade; no tenant operation | 0.5 |
| L7 Delete or archive optional records | lifecycle | optional | 1 | partial: some file and definition deletes; none for general files, notes, or custom-field values | 0.5 |

## Functional coverage map
- Core objects:
  - All 7 critical objects are present with read and write.
  - Important objects are all present except two partials: O15 (create and read only) and O17 (generic owner check only).
  - All optional objects are present.
- Primary operational workflows: read core records, post charges and payments, create and update leases. All are present.
- Lifecycle actions:
  - Present: L1 move-out, L3 returned or refunded payment
  - Partial: L2, L5, L6, L7
  - Absent: L4 void a bill

## Category 1: Functional Coverage and Usefulness (gate 2)
- **C1.1 Object coverage: 95.65%** (44 / 46) [Documented S-03; packet §2a]
- **C1.2 Write coverage: 100%** (6 / 6, rows W2 and W3) [Documented S-03 `POST /v1/leases/{leaseId}/charges`, `/payments`, `POST /v1/leases`, `PUT /v1/leases/{leaseId}`]
- **C1.3 Lifecycle coverage: 60.71%** (8.5 / 14) [Documented S-03 moveouts, reversepayments, refunds, finalizerequest, inactivationrequest; S-15]
- **C1.4 Change notification: partial** [Documented S-02 §Webhook Events; packet §2b; Live-tested T3b/T3c]
  - Webhooks cover about 84% of the weighted critical and important state changes, just under the 85% needed for yes.
  - Not covered by webhooks: rental owners (association owners only), reconciliations, recurring transactions, and journal entries as a separate event.
  - The `lastupdatedfrom` filter on 23 list endpoints was observed working live.

Gate 2 math:
- Capability coverage: 89.13% (61.5 / 69)
- Write coverage: 100%
- C1.4: partial
- Critical items scored 0: none
- Unverified weight: 0%
- **Gate 2 allows: A**
- Verification coverage: 100%

**What this means for you:** almost every record you run the business on can be read and written through the API, including leases, tenants, ledgers, deposits, bills, vendors, work orders, and the general ledger. The gaps are cleanup actions. The published documentation shows no way to:
- void a bill
- void a tenant charge or credit
- undo a reconciliation
- edit or stop a recurring charge
- deactivate an individual tenant, unit, or owner
- produce an owner statement or distribution

## Category 2: API Design, Reliability, and Operability (placement)
- **C2.1 Modern API conventions: yes.** Resource-oriented REST with JSON and standard verbs [Documented S-02 API Overview; Live-tested T1–T4].
- **C2.2 Consistent typing: partial.** IDs are always int32 and booleans are always boolean. However, 153 money fields are `number/double` (binary floating point), which caps this check at partial [Documented S-03 Typing]. Live values matched the spec [Live-tested §7a].
- **C2.3 Structured errors: partial.** Errors return a JSON `ApiErrorResponse` with correct status codes and readable messages, but:
  - `ErrorCode` was `null` in every observed error [Live-tested T4a, T4c, T4d, T4e, D1]
  - an invalid date filter returned 200 with the filter silently ignored [Live-tested T4b]
- **C2.4 Duplicate prevention: no.** No idempotency key or other duplicate protection is documented [Documented S-03 full-text search; packet §6 A-1].
- **C2.5 Graceful handling under load: partial.** A 429 with a retry after about 200 ms and exponential backoff is documented [Documented S-02 Rate Limiting, Response Codes]. No rate-limit headers were observed on any live response, so evidence parity caps this at partial [Live-tested §7a step 5].
- **C2.6 Pagination: yes.** Documented `limit`/`offset` (max 1000), an `X-Total-Count` header, and guidance to sort on a unique `Id` [Documented S-02]. Observed live: stable order, no overlap between pages, and a consistent total of 1646 [Live-tested T2a/T2b].
- **C2.7 Bulk or incremental export: partial.** There is no dedicated bulk or export path. `lastupdatedfrom` works on 23 list operations but is missing on bills, bank-account transactions, and per-lease transactions [Documented S-02 Bulk Request Options; packet §2b; Live-tested T3].
- **C2.8 Webhook security and delivery: yes.** All three parts are documented [Documented S-02 Webhooks]:
  - HMAC-SHA256 signature with a timestamp header
  - retries at 1 minute, 10 minutes, and 1 hour
  - guidance on duplicate events and idempotent processing
- **C2.9 Concurrency and conflict control: no.** No ETag, If-Match, or version field. `PUT` replaces the whole record, and omitted fields are wiped [Documented S-03; `PUT /v1/leases/{leaseId}` description].
- **C2.10 Versioning: partial.** There is a `/v1` path version and a written definition of breaking vs non-breaking changes [Documented S-02 API Versioning]. Missing:
  - No minimum deprecation notice period is stated; the appliance endpoints got about 3 months' notice before returning `410` [S-02 Changelog 2026-07-21].
  - The Terms of Use (§18) allow API changes with no stated notice period [S-06].
- **C2.11 Request traceability: partial.** `x-amzn-RequestId` appeared on every live response, but Buildium does not document it and the support form does not ask for it [Live-tested §7a; Documented S-02 Support].
- **C2.12 Service availability and status transparency: yes.** A public status page with Open API and Webhooks components, incident history and feeds, and monthly uptime [Documented S-07].

Checks earned: 7 of 12 applicable; verification coverage 100%. Evidence parity capped C2.5. C2.3 and C2.11 were scored on observed behavior.

**What this means for you:** the API is standard, pages cleanly, and its webhooks are well secured. The risks are:
- A retried request could create a duplicate charge or payment.
- Two tools editing the same lease can silently overwrite each other.
- Error codes come back blank, so automations have to read the message text.

## Category 3: Access Control and Safe Automation (placement)
- **C3.1 Read-only credentials: yes.** A key can be restricted to read-only (GET only) access [Documented S-02 Keeping API Keys Safe].
- **C3.2 Scoped credentials: yes.** Each key has per-data-area checkboxes and can be restricted to particular entities. Each operation lists the View or Edit permission it requires [Documented S-02 Creating API Keys; S-03 "Required permission(s)"].
- **C3.3 Multiple keys: yes.** Named keys are created self-serve, and the docs recommend separate restricted keys for staff [Documented S-02; S-04].
- **C3.4 Rotation and revocation: yes.** Keys can be deleted and recreated self-serve; a deleted key returns 401 [Documented S-02 API Keys, Creating API Keys].
- **C3.5 Test environment: yes.** A free, self-serve, isolated sandbox with its own base URL and keys. Production keys cannot reach it [Documented S-02 API Sandbox].
- **C3.6 Delegated access: partial.** A consent flow (permission list, "Allow access," uninstall) exists only for Marketplace partners. No OAuth or other delegated sign-in is documented for an operator's own apps or AI tools [Documented S-19; S-02 Authentication; packet §6 A-2].

Checks earned: 5.5 of 6; verification coverage 100%.

**What this means for you:** you can give each tool or AI agent its own narrowly scoped or read-only key, and test safely in a sandbox. To connect your own outside app, you still paste in a key; there is no "sign in with Buildium."

## Category 4: Documentation and AI-Agent Readiness (placement)
- **C4.1 Complete self-serve reference: partial.** The public reference covers all 462 operations, and authentication is explained in prose. However:
  - the request and response samples are generated from schemas
  - there are no hand-written worked examples for the core endpoints
  - the only worked call is `GET /v1/rentals` in Getting Started

  [Documented S-02; S-03 Examples; packet §6 A-6]
- **C4.2 Machine-consumable integration path: yes.** A complete, downloadable OpenAPI 3.0.4 specification. Its one gap is that it has no `securitySchemes` [Documented S-02 Download link; S-03].
- **C4.3 AI-readable documentation: no.** No `llms.txt`, `llms-full.txt`, Markdown corpus, or documentation MCP server [Documented packet §4, §5; S-17; packet §6 A-4].
- **C4.4 Kept current: yes.** A dated monthly changelog from 2021-11 through 2026-10-27, including dated deprecations [Documented S-02 Changelog].
- AI agent path: none found (no official MCP server). The OpenAPI specification is available; there are no official SDKs. MCP standard version checked: N-A [S-10, S-11, S-12, S-13].

Checks earned: 2.5 of 4; verification coverage 100%.

**What this means for you:** an AI coding tool can load Buildium's OpenAPI file and build against it. Buildium publishes no AI-ready documentation and no official MCP server, and its examples are generic.

## Category 5: Accessibility and Cost (gate 1)
- **C5.1 Self-serve API key: yes.** An administrator turns on the Open API toggle and creates keys in Settings > Developer Tools, with no ticket or approval [Documented S-02 Getting Started; S-04].
- **C5.2 Not commercially gated: no.** The Open API is included only on Premium, the top tier ("starting at $420/month"). It is not available on Essential or Growth [Documented S-05 plan comparison; S-02 Premium note; S-06 §18 "API license fee"].

Gate 1 allows: **C** (C5.2 is no); verification coverage 100%.

**What this means for you:** once you are on Premium, you can make keys yourself in minutes. Below Premium, there is no API access at all.

## Grade
- Gate 1, open access: allows **C** (the API requires the top-tier Premium plan)
- Gate 2, documented capability: allows **A** (capability coverage 89.13%, write coverage 100%, C1.4 partial, no critical item at 0)
- Letter from the gates: **C**; binding gate: **gate 1**
- Placement share: 15 of 22 Category 2–4 checks = 68.18%
  - Category 2: 7 of 12
  - Category 3: 5.5 of 6
  - Category 4: 2.5 of 4
- Score math: 70 + round(9 × 0.681818) = 70 + round(6.136) = **76 (C)**
- Official MCP server (one-step bump): no. None is published under a Buildium or RealPage namespace, and none is on a first-party domain [S-12; packet §5]. Not applied.
- **Published numeric score: 76 / 100**
- **Letter grade: C**
- Evidence tier: baseline verified
- Overall verification coverage: 100% (28 / 28)
  - No group is Unable to verify.
  - Unverified checklist weight is 0%.
  - Overall coverage is above the 80% minimum.
- Partial-result flag: no
- Unresolved evaluator disagreements: none (see "Grading runs")

Arithmetic check: computed in Python from the row weights and the agreed marks (weights 69, capability coverage 0.891304, share 15/22, score 76). This matches all three runs.

## Good for / Not built for
- **Good for:**
  - Syncing and reporting on properties, units, leases, tenants, and ledgers
  - Posting charges, payments, refunds, and NSF reversals
  - Creating leases and move-outs
  - Running work-order and task automations from signed webhooks
  - Giving AI agents narrowly scoped, read-only keys
- **Not built for:**
  - Voiding bills or charges
  - Undoing reconciliations
  - Editing or stopping recurring charges
  - Owner statements or distributions
  - Retry-safe financial writes
  - "Sign in with Buildium" connections for your own tools

## Bottom line for a property manager
Buildium's Open API covers almost everything a property manager runs day to day, from properties and leases to tenant ledgers, the general ledger, bills, and work orders. It lets you write to those records, not just read them. Its biggest strengths are scoped and read-only keys, a free self-serve sandbox, a complete OpenAPI file, and signed webhooks. The grade is held to a C mainly because the API is only included on the top-tier Premium plan. On capability alone, the gates would have allowed an A.

The biggest technical limits are documentation findings:
- The published documentation shows no protection against duplicate writes when a request is retried.
- It shows no protection against one tool silently overwriting another's update.
- It shows no way to void a bill or a charge, undo a reconciliation, or produce owner statements through the API.
- There is no official MCP server or AI-ready documentation.

Buildium is property management and accounting software, not a bank. Trust-related support through the API covers security deposits, property bank accounts, and reconciliations. It does not cover owner distributions or statements.
