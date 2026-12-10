# API Report Card: AppFolio Property Manager (Database API) — Grade withheld

> **Result in one line.** All three grading runs scored every check the same way, apart from three checklist rows, but they split on one rule. Most of the evidence (the API reference, changelog and credential pages) reached the packet because the tester signed in to AppFolio's developer portal partway through the session, not by attaching that material to the launch prompt as methodology v1.2 requires (Step 9, Core rules 4 and 9). Under the rule as written that material can't be used, the verification-coverage gate fails, and **the numeric score and letter are withheld**. If the same pages are attached to the launch prompt in a rerun, every run's marks give **77 / C+**: a C (75) held there by plan gating, raised one step by AppFolio's official MCP server.

## Run metadata
- Methodology version: 1.2
- Evaluating model: Claude Opus 5.5 (`claude-opus-5-5`), high effort, for all three runs
- Date run: 2026-11-18
- Provisional evidence-packet version or ID: AF-EP-2026-11-18-P1
- Final evidence-packet version or ID: AF-EP-2026-11-18-F1 (frozen 2026-11-18)
- Evidence-discovery mode: supplied final packet (three independent grading runs; no discovery, no added sources, no links opened, no API calls)
- Assessment tier: partially verified (effective). The live battery itself is complete (steps 1–5, packet §7). The grade is withheld because the verification-coverage gate fails once the mid-session material is excluded, not because of the battery.
- Reason grade withheld: group(s) Unable to verify (Categories 1, 2, 3 and 5); gate 1 unverified (C5.1); gate 2 Unable to verify (unverified checklist weight 68.1% > 30%); overall verification coverage 39.3% < 80%
- Credential: the operator's own OAuth 2.0 client-credentials key, with developer ID and database ID. The tester used it for read calls only, plus the documented token request.
- Documentation-graded checks: C1.2, C1.3, C2.4, C2.8, C2.9 (write path), plus C1.1, C1.4, C2.7, C2.10, C2.12, C3.1–C3.6, C4.1–C4.4, C5.1, C5.2

## Final evidence packet manifest
- S-01 `https://www.appfolio.com/llms.txt` [Documented]
- S-02 `https://www.appfolio.com/stack/partners/api` ("Explore AppFolio Stack™ APIs") [Documented]
- S-03 `/stack/become-a-partner`, S-04 `/stack/partner-application`, S-05 `/services/stack`, S-06 `/pricing` [Documented]
- S-07, S-08, S-09: AppFolio press releases and blog on the Realm-X connector for Claude (June 9 and 16, 2026) [Documented]
- S-10 `https://mcp.appfolio.com/.well-known/oauth-protected-resource` and `/oauth-authorization-server` [Documented]
- S-11 `https://status.appfolio.com/`, `/history/1`, `/api/v2/summary.json` [Documented]
- S-12 `https://api.appfolio.com/.well-known/jwks.json` [Documented]
- S-13 `https://github.com/appfolio` (repo `stack-webhook-jws-examples`) [Documented]
- S-14 `https://www.appfolio.com/terms`, `/terms/max` [Documented]
- S-15 `https://www.appfolio.com/sitemap.xml` [Documented]
- S-20 `developer.appfolio.com/api_documentation/database`, the Database API (v0) reference [Discovered (supplied): login-only, read after the tester signed in mid-session. **Excluded from the gated result; see "Grading runs."**]
- S-21 `developer.appfolio.com/api_changelog/database` [same status as S-20]
- S-22 Developer-portal credential pages (Basic Auth, OAuth list, "New API Credential" form step 1, one credential's detail page) [same status as S-20]
- L-01 to L-14b: read-only live calls to `api.appfolio.com`, 2026-11-18 17:49:00–17:50:04 UTC [Live-tested]
- Gated and not supplied: G-01 (knowledge.appfolio.com "Connecting Claude to AppFolio Realm-X", HTTP 401), G-02 (`mcp.appfolio.com` endpoint, HTTP 403; MCP tool list and protocol version not determinable), G-03 (portal Getting Started, Audit Log and Webhooks Log, not opened)
- Third-party sites (packet §3.4) were used only to locate first-party addresses and are not evidence.
- Standard locations checked (packet §4.2, 2026-11-18):
  - `/llms.txt`: 200 on www only (a product and marketing index, no API content); 404 on developer and api hosts
  - `/llms-full.txt`, `/openapi.json`, `/openapi.yaml`, `/swagger.json`, `/changelog`, `/release-notes`: 404 on www, developer and api hosts (a changelog exists only behind sign-in)
  - `/sitemap.xml`: 200 on www only
  - Status page `status.appfolio.com`: 200
  - MCP server page: no public documentation page; hosted endpoint `https://mcp.appfolio.com/mcp` (from S-10); MCP protocol version not determinable
  - `/.well-known/api-catalog`: 404 on all three hosts
- Documentation-home sequence (D-01 to D-14) completed and dated 2026-11-18. The documentation home is `developer.appfolio.com` (D-03), a sign-in shell.

## Evidence-amendment log
- As recorded in packet §6 (A-1 to A-10). S-14, S-11 `/history/1`, S-10 and the S-22 form and detail pages were added during the controlled verification pass. No grading run added anything.

## Grading runs
- Evidence session (tester: discovery, verification, live battery, packet frozen): 2026-11-18
- Runs 1–3 (PLM; methodology prompt and frozen packet only; no vendor-specific guidance; run at the same time as three separate agents): 2026-11-18

| Run | Treatment of S-20 to S-22 | Result as reported by the run |
|---|---|---|
| Run 1 | Admitted as Discovered (supplied) | 77 / C+ (75 C before the MCP step); flagged that a strict reading withholds the grade |
| Run 2 | Admitted as Discovered (supplied) | 77 / C+ (75 C before the MCP step); flagged that a strict reading withholds the grade |
| Run 3 | Excluded (primary); also graded fully with them admitted | **Withheld** (primary); 77 / C+ on the admitted reading |

**Check-level agreement.** With S-20 to S-22 admitted, **26 of 28 checks are unanimous.** All 22 Category 2–4 checks, C1.2, C1.4, C5.1 and C5.2 match exactly. C1.1 and C1.3 differ because of three checklist rows. With S-20 to S-22 excluded (Run 3's primary reading), 17 checks become unverified; the 11 checks still verified carry the same marks in all three runs, apart from C1.1.

| Check / item | Run 1 | Run 2 | Run 3 | Resolved | Basis |
|---|---|---|---|---|---|
| **Admissibility of S-20 to S-22** | admit | admit | exclude (primary) | **exclude** | Step 9: "If a source is behind a login, use it only if the tester attached it to the launch prompt, and otherwise follow Core rule 4." Core rule 9: the tester's "only input is the launch prompt … plus anything they attach to it." Core rule 4 sends material not attached to the launch prompt to `unverified: could not access` and asks that it be named "so it can be supplied before the next rerun." The packet records that the tester signed in mid-session instead (§1 note 1). The no-removal rule (Steps 4–5) stops sources being pruned to move marks; it does not make inadmissible input admissible. Admitting it would be a vendor-specific exception, and Step 14 says clarifications go into the next methodology version. |
| O4 Tenants (critical, 3) | 0.5 | 0.5 | 1.0 | **0.5** | S-20: GET /tenants, PATCH /tenants/bulk, PATCH /tenants/{id} (custom fields only), notes. There is no operation to create a tenant (§5.11.1), so a move-in can't be recorded through the API. |
| O5 Lease ledgers / transactions (critical, 3) | 0.5 | 0.5 | 1.0 | **0.5** | S-20: the ledger "contains the charges, payments, and credits," but only charges can be posted (POST /charges). Payments and credits can't be written and nothing can be voided (§5.11.1). Run 3 counted payments only under O10, but credits have no other row and the ledger object itself is only partly writable. |
| L1 Change lease status through move-out (critical, 3) | 0.5 | 0.5 | 1.0 | **0.5** | S-20: tenant `MoveOutOn` "dictates whether the 'notice' or 'past' option is displayed in the status field," and lease `EndOn` can be set. The lease `Status` and `RenewalStatus` fields are not writable and no move-out operation is documented, so the evidence shows a date that drives a displayed status, not a full lease-status transition. |
| C1.1 Object coverage | 71.74% | 71.74% | 78.26% | **71.74%** | Follows from O4 and O5 |
| C1.3 Lifecycle coverage | 14.29% | 14.29% | 25.00% | **14.29%** | Follows from L1 |
| Gate 2 (admitted reading) | C | C | B | **C** | Capability coverage 59.42% resolved (Run 3: 65.94%) |
| Binding gate (admitted reading) | both | both | gate 1 | **both** | Follows from gate 2 |

**Unresolved disagreements and their score effect.**
- The admissibility ruling is resolved above but carries the whole outcome, so its effect is stated plainly. **If PLM instead rules that tester sign-in material obtained mid-session counts as Discovered (supplied), or reruns with S-20 to S-22 attached to the launch prompt, the result is 77 / C+**, the same in all three runs. Not published here.
- The three item disagreements (O4, O5, L1) have **no score effect.** Even at Run 3's values, gate 1 (C5.2 = no) holds the letter at C, the placement share is unchanged, and the score stays 75 before the MCP step and 77 after it.

**Procedural notes no mark depends on.**
- Two unauthenticated GETs (D-11, D-12) were sent during discovery under Core rule 1 step 1. The Verification section says never to call endpoints without the supplied credential. Both were read-only, and no run relied on them alone.
- The single question the session asked was for approval to read the secret store holding the credential. All three runs accepted this as the one question Core rule 9 allows for a missing credential.

## API eligibility
- Qualifying API: **yes**. AppFolio publicly lists API objects and operations (S-02, Documented) and sells API access by plan (S-06, Documented), and the operator's own credential authenticated and read properties, units and work orders at `https://api.appfolio.com/api/v0` (L-01 to L-07, Live-tested).
- Interface label: none (an API exists, so "MCP only" does not apply)
- API operator: AppFolio, Inc. [S-02; S-06; L-02 `server: appfolio`]
- Access or credential issuer: AppFolio, through its OAuth token endpoint `https://api.appfolio.com/oauth/token` [L-01]

## Provider and property-management fit
- What this product is: property-management software combining accounting, leasing, maintenance and resident tools for residential and commercial property managers [S-01 "[AppFolio Performance Platform]", Documented]
- Bank status: N-A (a software vendor; the packet holds no first-party evidence about any bank or regulated provider, and none is inferred from product names)
- Who provides any bank account or regulated banking service: unclear (not evidenced in the packet)
- What the customer actually receives: a subscription to AppFolio Property Manager, with "AppFolio API (read only)" on the Plus plan and "AppFolio API (read/write)" on the Max plan; Core lists no API [S-06, Documented]
- Property-management fit: **PM-specialized** [S-01, Documented]
- Documented PM-specific workflows: tenant ledgers, charges and recurring charges; owners and owner groups; work orders and vendors; leasing (leads, showings, rental applications); community associations [S-02, Documented; S-20 navigation, Discovered (supplied)]
- Trust or fiduciary workflow support: **limited.** Bank accounts, the general ledger, owner `HoldPayments` and owner-group `ReserveFunds` are exposed. The reference shows no security-deposit, bank-reconciliation or owner-distribution/statement endpoint [S-20 §5.11.1–5.11.2, Discovered (supplied)].
- Operational role and dependencies: AppFolio is the operator's system of record and trust-accounting tool. The API lets outside tools read it and push a subset of writes; payments, voids, deposits, reconciliation and archiving stay in the AppFolio app.

## Coverage classification and map
- Checklist: the published Accounting/PMS list, used as written; no deviation (packet §2)
- Size, re-added with code: **32 items, total weight 69.** Objects 22 items, weight 46 (critical 21, important 20, optional 5). Workflows 3 items, weight 9. Lifecycle actions 7 items, weight 14. This matches the packet's stated totals.
- One missing critical item = 3 / 69 = **4.35%** of capability coverage

Scores below are the resolved marks with S-20 to S-22 admitted (the "admitted" column). The "gated" column shows which rows can be verified without them; U = unverified: could not access.

| Item | Kind | Class | Wt | State (admitted) | Admitted | Gated | Basis |
|---|---|---|---|---|---|---|---|
| O1 Properties | object | critical | 3 | present | 1.0 | U | GET, POST bulk, PATCH [S-20]; live read L-02 |
| O2 Units | object | critical | 3 | present | 1.0 | 1.0 | "Get and update units" [S-02]; POST/PATCH bulk, PATCH [S-20]; L-07 |
| O3 Leases | object | critical | 3 | partial | 0.5 | U | GET; PATCH limited to EndOn, IsMtm, RenewedOn; no create; Status not writable [S-20] |
| O4 Tenants | object | critical | 3 | partial | 0.5 | U | GET, bulk PATCH, notes; no create [S-20] |
| O5 Lease ledgers / transactions | object | critical | 3 | partial | 0.5 | U | Ledger read; charges postable; payments and credits not [S-20] |
| O6 General ledger | object | critical | 3 | present | 1.0 | U | gl_details, gl_accounts, journal entries GET/POST/PATCH/bulk [S-20] |
| O7 Bank accounts | object | critical | 3 | present | 1.0 | 1.0 | "Returns all bank accounts" [S-02]; POST bulk [S-20] |
| O8 Owners | object | important | 2 | present | 1.0 | 1.0 | "Get, create, and update owners" [S-02, S-20] |
| O9 Bills | object | important | 2 | present | 1.0 | 1.0 | Get, create, bulk create, update [S-02, S-20] |
| O10 Payments | object | important | 2 | read-only | 0.5 | U | Inside ledger data and GET /payables; no tenant payment write [S-20] |
| O11 Applicants | object | important | 2 | present | 1.0 | U | rental_applications GET/PATCH; leads GET/POST/PATCH [S-20] |
| O12 Work orders / tasks | object | important | 2 | present | 1.0 | 1.0 | "Get, create or update work orders" [S-02]; L-06 |
| O13 Reconciliation | object | important | 2 | absent | 0.0 | U | No endpoint [S-20 §5.11.1] |
| O14 Vendors | object | important | 2 | present | 1.0 | 1.0 | "Get, create or update vendors" [S-02, S-20] |
| O15 Recurring charges | object | important | 2 | present | 1.0 | 1.0 | Get, create, update [S-02, S-20] |
| O16 Security deposits | object | important | 2 | absent | 0.0 | U | Only `Deposit` amount attributes [S-20 §5.11.1] |
| O17 Owner distributions or statements | object | important | 2 | absent | 0.0 | U | Only owner-group distribution settings [S-20] |
| O18 Files | object | optional | 1 | present | 1.0 | U | Attachments, folders [S-20] |
| O19 Communications | object | optional | 1 | absent | 0.0 | U | Internal notes only [S-20] |
| O20 Custom fields | object | optional | 1 | present | 1.0 | U | GET /custom_fields; writable CustomFields [S-20] |
| O21 Associations | object | optional | 1 | partial | 0.5 | U | Read-only except violations [S-20] |
| O22 Inventory | object | optional | 1 | present | 1.0 | U | Inventories and locations GET/POST/PATCH/DELETE [S-20] |
| W1 Read core records | workflow (read-only) | critical | 3 | present | 1.0 | 1.0 | L-02 to L-07 |
| W2 Post ledger charges and payments | workflow | critical | 3 | partial | 0.5 | U | Charges yes, payments no [S-20] |
| W3 Create and update leases | workflow | critical | 3 | partial | 0.5 | U | No create; narrow update [S-20] |
| L1 Change lease status through move-out | lifecycle | critical | 3 | partial | 0.5 | U | Tenant `MoveOutOn` drives displayed status; lease status not writable [S-20] |
| L2 Void/reverse a lease-ledger transaction | lifecycle | important | 2 | absent | 0.0 | U | No void; journal-entry reversal is GL only [S-20] |
| L3 Record a returned or refunded payment | lifecycle | important | 2 | absent | 0.0 | U | None [S-20 §5.11.1] |
| L4 Void a bill | lifecycle | important | 2 | absent | 0.0 | U | No void or status field [S-20] |
| L5 Finalize or undo a bank reconciliation | lifecycle | important | 2 | absent | 0.0 | U | None [S-20] |
| L6 Deactivate or archive a property, unit, tenant or owner | lifecycle | important | 2 | absent | 0.0 | U | `HiddenAt` read-only [S-20] |
| L7 Delete or archive optional records | lifecycle | optional | 1 | partial | 0.5 | U | Photos and work-order attachments deletable; notes not [S-20] |

(The gated column follows Run 3's strict table. Run 3 credited O5 at 1.0 from S-02 alone. On the resolved reading O5's partial mark depends on S-20, so O5 would also be unverified, raising unverified weight from 68.1% to 72.5%. Either way it is far above the 30% limit.)

## Provisional per-category findings (not a published score)

Marks are the resolved marks with S-20 to S-22 admitted, so the full picture is on record. The verification-coverage line for each group is given under the gated (as-written) reading, which is the one that decides publication.

### Category 1: Functional Coverage and Usefulness (gate 2)
- C1.1 Object coverage: **71.74%** (33 / 46) [S-02 Documented; S-20 Discovered (supplied); L-02 to L-07 Live-tested]
- C1.2 Write coverage: **50.0%** (3 / 6; W2 0.5, W3 0.5) [S-20 Create Charges, Update Lease]
- C1.3 Lifecycle coverage: **14.29%** (2 / 14) [S-20 §5.11.1–5.11.2]
- C1.4 Change notification: **partial.** Webhook topics cover properties, units, leases, tenants, charges, GL details, journal entries, owners, bills, rental applications, leads, work orders, vendors and recurring charges. There are none for tenant payments, bank accounts, deposits, reconciliation or distributions. Weighted push coverage of critical and important objects is 28.5 / 41 = 69.5%, inside the 0.50–0.84 band. Webhooks "can be enabled by reaching out to an AppFolio representative." `LastUpdatedAtFrom` polling was confirmed live (L-06 to L-08) [S-20 Webhook Topics].
- Gate 2 (admitted): capability coverage 41 / 69 = **59.42%**; write coverage 50%; C1.4 partial; no critical item at 0 → allows **C**
- Gate 2 (gated): unverified checklist weight 68.1% > 30% → **Unable to verify**. Group verification coverage 1/4 = 25% → **Unable to verify**.

### Category 2: API Design, Reliability, and Operability (placement)
| Check | Mark | Basis |
|---|---|---|
| C2.1 Modern conventions | yes | RESTful JSON with GET/POST/PATCH/PUT/DELETE [S-20 API Overview]; resource reads live (L-02) |
| C2.2 Consistent typing | partial | Most money is `string <decimal>`, but `Tenants.CurrentRent` is documented `number <float>`: float money on a core field caps this at partial. `Deposit` type varies by endpoint; `NsfFee` and Units `Deposit`/`ApplicationFee` are documented as numbers but returned as strings (L-02, L-07) [S-20] |
| C2.3 Structured errors | partial | JSON `{"code": <int>, "message"}`, but `code` only repeats the HTTP status; some endpoints use `{"errors":[{}]}`; the wrong-token 401 is plain text (L-12) [S-20 Error Codes; L-09 to L-14b] |
| C2.4 Duplicate prevention | yes | `Idempotency-Key` on POST/PATCH/PUT, replay with `Idempotent-Replayed: true`, 409/422 on conflicts, 24-hour TTL [S-20 Idempotency; S-21 7/1 and 10/12/2026] |
| C2.5 Graceful handling under load | partial | 429 with `Retry-After` and numeric limits are documented, but no rate-limit header or 429 was observed (evidence parity cap) [S-20 Rate Limits; §7 step 5] |
| C2.6 Pagination | partial | `next_page_path` traversal worked live with no overlap, but there's no ordering guarantee, no total count, page-size defaults vary, and Tenant Ledgers' `next_page_path` is "Always null" [S-20; L-02 to L-05] |
| C2.7 Bulk or incremental export | yes | Documented full-then-incremental sync via `LastUpdatedAtFrom` plus paging, honored live [S-20 Filtering and Pagination; L-05 to L-08] |
| C2.8 Webhook security and delivery | partial | JWS detached signatures (PS256, public JWKS) and duplicate guidance via `event_id`/`batch_id`, but no retry policy documented (A-1) [S-20; S-12] |
| C2.9 Concurrency control | no | No ETag, If-Match or version token; simultaneous-PATCH failure and 533 locks don't reject stale writes [S-20 Troubleshooting, Outages] |
| C2.10 Versioning | partial | `/api/v0` path version, but no breaking-change definition, no minimum notice period (immediate and two-month deprecations in S-21), no Deprecation/Sunset headers, and terms reserve the right "to modify the Services … from time to time" [S-20; S-21; S-14 Documented] |
| C2.11 Request traceability | partial | `x-request-id` on every API response including errors (L-02 to L-13), but undocumented and absent from the token response (L-01) |
| C2.12 Status transparency | yes | Public status page with an "AppFolio Database APIs" component, monthly uptime and dated incident history [S-11 Documented] |

Admitted: **7.5 of 12.** Gated verification coverage 4/12 = 33.3% → **Unable to verify**.

### Category 3: Access Control and Safe Automation (placement)
| Check | Mark | Basis |
|---|---|---|
| C3.1 Read-only credentials | yes | "Specify which endpoints and attributes this credential will have access to" [S-20 OAuth]; Plus-plan API is read-only [S-06] |
| C3.2 Scoped credentials | yes | "Scoped granular access per credential, restricting the endpoints and attributes," per-database, assignable to a user [S-20; S-22] |
| C3.3 Multiple keys | yes | "Ability to generate multiple credentials"; two OAuth credentials listed [S-20; S-22] |
| C3.4 Rotation and revocation | yes | Self-serve [Regenerate Secret] buttons; a credential shown as DELETED [S-22] |
| C3.5 Test environment | no | The sandbox is for approved software partners only [S-03 Documented]; 0 matches for sandbox or test environment in the reference |
| C3.6 Delegated access | partial | The official MCP server signs in by OAuth authorization code with PKCE [S-10 Documented], but the only data scope is a broad `af.property:any`, grant revocation isn't documented (G-01 gated), and the Database API itself offers only client credentials |

Admitted: **4.5 of 6.** Gated verification coverage 1/6 = 16.7% → **Unable to verify**.

### Category 4: Documentation and AI-Agent Readiness (placement; Documented sources only)
| Check | Mark | Basis |
|---|---|---|
| C4.1 Complete self-serve reference | no | The only public API material is S-02 (object names and one-line descriptions, no endpoints, auth or examples); the full reference is login-only |
| C4.2 Machine-consumable path | partial | No OpenAPI at any standard location, no official SDK (D-10; third-party npm packages only). AppFolio's own hosted MCP server is announced with "Read & Write capabilities" for Plus and Max [S-08, S-10], but its tool list can't be read (G-02) |
| C4.3 AI-readable documentation | no | `llms.txt` is a product/marketing index with no API content [S-01]; no `llms-full.txt` or Markdown corpus |
| C4.4 Kept current | no | The only API changelog is login-only; no public changelog or release notes (all 404) |

- AI agent path: official MCP (read-write on Plus and Max, read-only on Core, per S-08), hosted at `https://mcp.appfolio.com/mcp` behind an OAuth sign-in; no OpenAPI specification; no official SDK. MCP standard version checked: not determinable (G-02) [S-07, S-08, S-10 Documented]

**0.5 of 4** under either reading. Verification coverage 4/4 = 100%.

### Category 5: Accessibility and Cost (gate 1)
- C5.1 Self-serve API key: **yes** with S-20 to S-22 admitted ("Select New API Credential to generate your OAuth Credential"; S-21 11/12/2026 "All customers now have access"; S-22 self-serve form). **Unverified** when gated, because credential creation is documented only in those sources.
- C5.2 Not commercially gated: **no.** Core lists no API; Plus has "AppFolio API (read only)"; read/write is only on the top Max plan [S-06 Documented].
- Gate 1 (admitted): allows **C**. Gate 1 (gated): **unverified** → grade withheld. Gated verification coverage 1/2 = 50% → **Unable to verify**.

### Calculation (code: `scratchpad/final/score.py`)
```
items 32, total weight 69; objects 22/46; workflows 3/9; lifecycle 7/14
one missing critical item = 3/69 = 4.3478%
Run 1:         capability 41.0/69 = 59.4203% | C1.1 71.7391% | C1.2 50.0% | C1.3 14.2857%
Run 2:         capability 41.0/69 = 59.4203% | C1.1 71.7391% | C1.2 50.0% | C1.3 14.2857%
Run 3 (admit): capability 45.5/69 = 65.9420% | C1.1 78.2609% | C1.2 50.0% | C1.3 25.0000%
RESOLVED:      capability 41.0/69 = 59.4203% | C1.1 71.7391% | C1.2 50.0% | C1.3 14.2857%
critical items scored 0 (resolved): none
C1.4 push coverage 28.5/41 = 69.5122%
Cat2 7.5/12, Cat3 4.5/6, Cat4 0.5/4; share 12.5/22 = 0.568182
score = 70 + round(9 x 0.568182) = 70 + round(5.1136) = 75  -> MCP step C -> C+ = 77   [not published]
gated: C1 1/4 = 25.0%, C2 4/12 = 33.3%, C3 1/6 = 16.7%, C4 4/4 = 100%, C5 1/2 = 50.0%
gated overall 11/28 = 39.3%; unverified checklist weight 47/69 = 68.1% (72.5% with O5 unverified)
```

## What would resolve it
- **Rerun the grading with the login-only pages attached to the launch prompt.** Export or screenshot the Database API reference (S-20), the changelog (S-21) and the credential pages (S-22) and attach them when the evidence session starts, as Core rule 4 describes. The content is AppFolio's own documentation and already in hand, so a rerun should reproduce the resolved marks above, which give **77 / C+**.
- Or PLM can decide, in the next methodology version, that tester sign-in material obtained mid-session counts as Discovered (supplied). That would need to apply to every vendor, not just AppFolio (Step 14).
- Optional, to firm up C3.6 and C4.2: attach the "Connecting Claude to AppFolio Realm-X" help article (G-01) and the MCP server's tool list and protocol version (G-02).

## Good for / Not built for
- Good for: syncing properties, units, tenants, leases, ledgers, the GL, owners, vendors and work orders into your own reports or warehouse; posting charges, recurring charges, bills and journal entries; creating and updating work orders, leads, showings, owners and vendors; giving each tool its own narrowly scoped key.
- Not built for: recording tenant payments, creating leases or tenants, voiding or reversing transactions or bills, handling security deposits, reconciling bank accounts, producing owner distributions or statements, archiving records, or testing against a sandbox.

## Bottom line for a property manager
AppFolio has a real, property-management-specific API, and all three graders read it the same way: broad read access, documented incremental sync, safe retries on writes, signed webhooks, and keys you can scope and rotate yourself. Its limits come from cost and coverage. There's no API on the entry-level Core plan, Plus is read-only, and writing data needs the top Max plan. The published documentation shows no way to record tenant payments, create leases, void transactions or bills, reconcile bank accounts, or handle security deposits and owner distributions through the API. All developer documentation sits behind a customer sign-in, with no public OpenAPI file, SDK or test environment. AppFolio is not a bank; it stays your system of record and trust-accounting tool, and the API extends it rather than replacing any accounting workflow. No official grade is published from this session, because the key documentation came in by a mid-session sign-in rather than with the launch prompt. A rerun with those pages attached should land at **77 / C+**.
