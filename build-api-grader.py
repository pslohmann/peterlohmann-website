#!/usr/bin/env python3
"""
Builds the results table, the category jump pills, and the per-company detail
modals on api-grader/index.html, plus one page per platform in api-grader/.
LIVE SITE: pages are served at https://www.peterlohmann.com/api-grader/.
Run it from anywhere; paths are relative to this file.

WHY THIS EXISTS
    The scores appear in two places: the table cells and the pop-open modal.
    Hand-editing both is how they drift apart. This file is the single source of
    truth: edit DATA below, run `python3 build-api-grader.py`, and both are
    rewritten from the same numbers.

TO PUBLISH A PLATFORM REGRADED UNDER METHODOLOGY v1.2 (the current method)
    Drop its JSON in data/api-grader-v12/<slug>.json (format: SCHEMA.md in that
    folder) and re-run this script. It checks the v1.2 math (check_math_v12),
    copies the report Markdown to api-grader/reports/<slug>.md, and rebuilds the
    table row, the platform page (build_v12_page), the share card and the SEO.
    The platform's old v1.1 RESULTS entry, if any, stays below as history.

TO ADD A v1.1 GRADED COMPANY (older method, kept for platforms not yet regraded)
    Find it in CATEGORIES (the name must match exactly), then add an entry to
    RESULTS keyed by that same name. Re-run this script.

    Each RESULTS entry needs:
      score / grade   the published 0-100 number and its letter
      cats            five (points, max, plain-English note) tuples, in order
      strengths       short bullets, the good news
      watch           short bullets, the things that cost you work
      bottom          one paragraph, the verdict a PM should read
      meta            run date, methodology version, model, evidence tier

HOUSE RULE
    No em dashes or en dashes anywhere in the copy. Commas, parens, hyphens,
    or split the sentence instead.
"""

import json, re, pathlib
from datetime import datetime
from pathlib import Path
from site_common import finalize

HERE = pathlib.Path(__file__).parent
OUTDIR = HERE / "api-grader"                 # served at /api-grader/
PAGE = OUTDIR / "index.html"
SITE = "https://www.peterlohmann.com"
ASSET_V = "32"                               # keep in step with styles.css?v= on every page
OG_DIR = HERE / "images" / "api-grader"      # per-platform share cards

# The five scoring categories, in table-column order, with their v1.1 maxima.
CAT_LABELS = [
    ("Functional Coverage",  15),
    ("Design &amp; Reliability", 10),
    ("Access Control",        5),
    ("Docs &amp; AI-Ready",       5),
    ("Access &amp; Cost",        15),
]

# ---------------------------------------------------------------------------
# THE LIST. Slug, display heading, and the companies in it.
# Source: Andrew's "PM Software List for API Grader" sheet.
# ---------------------------------------------------------------------------
CATEGORIES = [
    ("pm-software",  "PM Software",
        ["AppFolio", "Buildium", "Rentvine", "Propertyware", "Rent Manager",
         "DoorLoop", "Revela", "Rentec Direct", "Yardi Breeze", "Magic Door",
         "TurboTenant"]),
    # Split into "Showings & Leasing" and "Applications & Tenant Screening" on Dec 8,
    # then recombined the same day (Peter didn't like the split). Removed Dec 8:
    # KeyPleaz, RenterVibe, Rentler, Rentable, ShowingHero, CodeBox, LetHub,
    # TransUnion SmartMove, AmRent, PetScreening, OurPetPolicy, Zillow, and
    # Apartments.com (Andrew and Peter).
    ("listings",     "Listings, Applications &amp; Tenant Screening",
        ["Boom", "ShowMojo", "Tenant Turner", "RentEngine", "Rently",
         "Showdigs", "RentSpree", "Rent Butter", "Leasey.AI", "Nolan",
         "Findigs"]),
    ("workflow",     "Workflow &amp; CRM",
        ["LeadSimple", "Aptly", "Process Street", "Follow Up Boss", "Monday.com", "Justa CRM",
         "Blanket"]),  # Blanket added Dec 29 (Andrew), graded under v1.2
    # Removed Dec 10 (Andrew): BrickwiseAI (a no-API row).
    ("maintenance",  "Maintenance",
        ["Property Meld", "Vendoroo", "Mason", "Latchel", "FixGrid", "Lula"]),
    ("banks",        "Banks",
        ["Column", "Columbia Bank", "Enterprise Bank", "Live Oak Bank", "Baselane",
         "Kastl"]),  # Kastl added Dec 10 (Andrew); no public API found on 1kastl.com
    # Removed Dec 9 (Andrew): microPM, LDGR Systems, and Rentive (no-API rows).
    ("accounting",   "Corporate Accounting",
        ["Xero", "QuickBooks Online"]),
    ("phone",        "Phone",
        ["RingCentral", "SimpleVOIP", "Zoom", "Quo", "JustCall", "Dialpad", "8x8"]),
]

# Platforms with no API to grade at all. The row says so across the score columns
# rather than showing dashes, which would imply "not graded yet".
# Preview only (Peter, Dec 2026: "mark them as No API/MCP with a grade of N/A and put
# them at the bottom of each list ... not to release it yet"). From the Dec 7 CRM audit
# (API Report Card Review/no-api-audit-2026-12-07.md, group A, approved by Andrew).
NO_API = {
    "TurboTenant",
    "Findigs",
    "Lula",
    "Enterprise Bank", "Live Oak Bank", "Baselane", "Kastl",
}
# No-API rows are alphabetical within their category, except these, which go first
# (Andrew, 2026-12-09: Enterprise Bank to the top of the banks' no-API rows).
NO_API_FIRST = {"Enterprise Bank"}

# Honored grades (Andrew, 2026-12-10). Platforms whose grade dropped under methodology
# v1.2 keep the grade the live site showed under v1.1, as a show of good faith: vendors
# weren't told in advance that the new methodology could lower a grade. The board, the
# grade box, the share card, and the SEO data show the honored grade. Everything else on
# the page (gates, checks, checklist, runs, the report) stays the v1.2 grading, and a note
# at the bottom of the company page (and only there) explains it. Keys must match
# CATEGORIES exactly. Values: the live v1.1 score and letter as of Dec 9, 2026.
# LeadSimple left this list Dec 10: its Dec 10 v1.2 run scored 87 (B+).
HONORED = {
    "Buildium":    (78, "C+"),
    "RingCentral": (93, "A"),
    "SimpleVOIP":  (67, "D+"),
}
# Summary paragraphs that state the v1.2 score, reworded for the honored page so the
# top of the page doesn't contradict the grade box.
HONORED_BOTTOM = {
    "RingCentral": (
        "RingCentral's API lets you build almost anything you would want on top of your "
        "phone system: automated texts, call and voicemail logging into your PMS or CRM, "
        "contact sync, opt-out tracking, and user and number administration. Its biggest "
        "strength is safe access control, with read-only or narrowly scoped keys you create "
        "and revoke yourself. Its biggest limitations are reliability details: the published "
        "documentation shows no way to stop a retried request from sending the same text twice "
        "and no overwrite protection, webhooks are unsigned with no documented retries, and IDs "
        "switch between numbers and text. Under methodology v1.2 the gates hold it at a B before "
        "the MCP step because the test sandbox and high-volume texting cost extra and some admin "
        "permissions need RingCentral's approval, not because the API is hard to reach."),
}


def kept_footnote_html():
    """The footnote at the very bottom of the main page that the top bar's asterisk
    points to (Andrew, 2026-12-10)."""
    names = sorted(HONORED, key=str.lower)
    words = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six"}
    lst = (names[0] if len(names) == 1 else
           ", ".join(names[:-1]) + (", and " if len(names) > 2 else " and ") + names[-1])
    verb = "grade was" if len(names) == 1 else "grades were"
    return (f'<p class="sub" id="kept-grades" style="margin:0;font-size:14px;">'
            f'*{words.get(len(names), str(len(names)))} {verb} kept from methodology v1.1: '
            f'{lst}.</p>')


def honored_note(co, d):
    """The note at the bottom of an honored platform's page."""
    hs, hg = HONORED[co]
    return (f'<strong>A note on this grade:</strong> Under methodology v1.2, {co}&rsquo;s API '
            f'scored {d["score"]} ({d["grade"]}), lower than the {hs} ({hg}) it earned under '
            f'methodology v1.1. For companies whose grade dropped with the new methodology, I kept '
            f'their original grade as a show of good faith, and to thank them for taking part in '
            f'good faith. The checks and details on this page show the v1.2 grading.')

# Platforms we cannot grade until an operator who uses one runs the file against
# their own account. Distinct from "scoring in progress", which means the run is
# under way: these are waiting on a customer, and saying so is how we get one.
LOOKING = {"Revela", "Rentec Direct", "Yardi Breeze",
           "RentSpree", "Rent Butter", "Columbia Bank"}

GUIDE_URL = "/api-grader-guide"

# Short labels for the pills (the headings above are too long for a pill row).
PILL_LABELS = {
    "pm-software": "PM Software", "listings": "Listings &amp; Screening",
    "workflow": "Workflow &amp; CRM", "maintenance": "Maintenance",
    "banks": "Banks", "accounting": "Corp Accounting", "phone": "Phone",
}

# ---------------------------------------------------------------------------
# THE RESULTS. Only companies that have actually been graded appear here.
# ---------------------------------------------------------------------------
RESULTS = {

"AppFolio": {
  "score": 48, "grade": "F",
  "meta": {"run": "Sep 1, 2026", "method": "1.1", "model": "Claude Fable 5",
           "tier": "Baseline verified", "raw": "24.17 / 50"},
  # The first F, and the largest vendor on the list, so the note has to be
  # scrupulous about what the score does and does not say. The report is explicit
  # that the grade reflects access and control, not engineering quality.
  "note": "Graded three independent times against the same frozen evidence, with "
          "unreconciled totals of 50, 45 and 48. 21 of the 27 checks were "
          "unanimous, and the published 48 is recomputed from the reconciled marks "
          "rather than averaged. Across every defensible reading of the remaining "
          "ambiguities the score stays between 45 and 56, so the letter grade is F "
          "under all of them. Worth being precise about what that means: this is "
          "not a verdict on engineering quality. On design and reliability alone "
          "AppFolio scores 7.9 out of 10, among the stronger marks here. The F comes from the other half of the question, which is what "
          "an operator is actually allowed to build.",
  "cats": [
    (5.6, 15, "You can read everything and be notified about nearly everything, and "
              "you can automate maintenance, billing, and application decisions. "
              "But the leasing money cycle stays in the AppFolio interface. There "
              "is no lease creation, no move-out, no payment posting, no voiding or "
              "reversing a ledger transaction, and no reconciliation through the "
              "API. Leases can only be updated on three fields."),
    (7.9, 10, "The strongest part of the card, and a well engineered API by any "
              "measure. Typed schemas, real idempotency keys with replay headers, "
              "exact rate-limit semantics, cryptographically signed webhooks across "
              "20 topics, documented conflict behaviour, and a public status page. "
              "The gaps are minor: error codes mirror the HTTP status rather than "
              "naming the cause, there is no ordering guarantee on lists, the "
              "request id is undocumented, and there is no webhook retry contract."),
    (1.9, 5, "One all-or-nothing production key per database. You can rotate it "
             "yourself, but you cannot mint a read-only key for a reporting tool, a "
             "scoped key for an AI agent, or a second key you can revoke "
             "independently. Which endpoints and even which fields your key can see "
             "is negotiated with AppFolio rather than set by you. And there is no "
             "sandbox, so you test against production with that one key."),
    (1.3, 5, "A human developer with your login gets excellent documentation: 162 "
             "operations, typed schemas, worked examples, and a monthly changelog. "
             "Your AI tools get almost nothing. There is no OpenAPI spec published "
             "anywhere, no SDK, no MCP server, and the reference is a "
             "JavaScript-rendered page that returns an empty shell to anything "
             "without a browser. It is also login-gated, so it is not public."),
    (7.5, 15, "The API is a premium plan feature. There is no API at all on Core, "
              "read-only on Plus, and read-write only on the top Max plan. Even "
              "once you are entitled, generating the credential is self-serve but "
              "usable access is not: endpoint and field permissions are agreed with "
              "AppFolio case by case, and webhooks and batching need a "
              "representative."),
  ],
  "strengths": [
    "Strong Design and Reliability, 7.9 out of 10",
    "Real idempotency keys, with replay headers and documented error codes",
    "Signed webhooks across 20 topics, with a public key set",
    "A Reports API exposing trust account, deposit, ledger and 1099 data",
    "Changelog with 104 dated entries and a monthly cadence",
  ],
  "watch": [
    "No lease creation, move-out, payment posting, voids or reconciliation via API",
    "One all-powerful key per database, with no read-only or scoped option",
    "No operator sandbox, so you test against production",
    "No OpenAPI spec, no SDK, and docs an AI tool cannot retrieve",
    "Endpoint and field access is negotiated with AppFolio, not self-serve",
  ],
  "bottom": "AppFolio's Database API is a well engineered read-and-notify platform "
            "with a genuinely strong operational core. Every object your business "
            "runs on is readable with typed schemas, incremental sync is the "
            "documented design, webhooks are cryptographically signed, and "
            "idempotency and rate limits are properly specified. The score is "
            "dragged down by what an operator is allowed to build. The API is "
            "locked to premium plans, endpoint and field access is negotiated with "
            "AppFolio rather than self-serve, there is one all-powerful key per "
            "database with no sandbox, AI tooling gets no spec or retrievable docs, "
            "and the leasing money cycle is absent entirely. The F reflects this "
            "rubric's heavy weighting of access, control and workflow completeness, "
            "not engineering quality. Practical read: on the Max plan this is an "
            "excellent system of record to sync from and to automate maintenance, "
            "billing and application decisions against, and the Reports API pulls "
            "trust account and 1099 data programmatically. It is not a platform you "
            "can run your whole business through, because managing trust accounts, "
            "posting payments and reconciliation stay in the interface.",
},

"Aptly": {
  "score": 58, "grade": "F",
  "meta": {"run": "Sep 3, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Fully verified, controlled live", "raw": "29.09 / 50"},
  # Second Fully verified run on the board. Perfect scores in Documentation and
  # Access Control sitting next to an F, because half of the heaviest category
  # is lost to a premium gate with no published price.
  "note": "Graded Fully verified, with writes exercised for real: a labelled fixture card was "
          "created, updated, moved through a stage transition and archived on a "
          "production board, with containment checked across every API-enabled "
          "board and the card count restored to its baseline afterward. Two "
          "checks could not be observed and both are disclosed rather than "
          "guessed. There is no idempotency mechanism to test, so that check was "
          "graded from documented absence. And webhooks could not be established "
          "either way: Aptly's developer portal contains no webhook content at "
          "all across its 250,953-byte documentation corpus, while its customer "
          "help centre "
          "carries one row that reads like an outbound event. The report "
          "computed the score both ways and it is 58 either way, so the "
          "unresolved check changes nothing.",
  "cats": [
    (7.5, 15, "You can read everything on an Aptly board and create and change "
              "cards reliably, all of it verified live. What you cannot do is "
              "manage the automation layer through the API, and you cannot be "
              "notified when something changes. Every integration has to poll on "
              "a timer and ask what changed since last time. That works, and the "
              "updated-since filter is honest at hour granularity, but two things "
              "need care: send a malformed timestamp and Aptly quietly hands back "
              "every record instead of erroring, and the built-in text search did "
              "not reliably find cards that plainly existed. There is also no way "
              "to delete a card through the API, only archive, so a mistaken "
              "record has to be cleaned up by hand."),
    (4.1, 10, "The weakest part of the API, and weak in a specific way: the "
              "everyday experience is good, and the guarantees you would want "
              "before trusting it with unattended automation are missing. Errors "
              "come back clean and machine-readable, paging through cards is "
              "solid, and pulling a full dataset or just what changed is easy. "
              "What is missing matters. If a write times out and your code "
              "retries, you can get a duplicate card, because there is no way to "
              "say this is the same request. If two automations touch the same "
              "card at once, the second silently wins: the run proved it by "
              "sending a deliberately out-of-date update and watching Aptly "
              "accept it. There is no version number on the API and no published "
              "breaking-change policy, and no working status page. One practical "
              "quirk: after a write, reading the card back immediately can still "
              "show the old value for a minute or two."),
    (5, 5, "Full marks, and the part that matters most for handing access to an "
           "AI agent. You can issue a key that can only read, only on the boards "
           "you name, and nothing else, and you can kill it yourself in seconds "
           "without emailing anyone. Requests outside a key's boards or "
           "permissions come back as a 403. The one gap is that there is no "
           "practice environment, only your live account, which is why the write "
           "testing in this run was confined to a single labelled fixture that "
           "was created and then archived."),
    (5, 5, "Full marks, and not a close call. The documentation is complete, "
           "public, and specifically built so an AI assistant can read it and "
           "write correct code: a real OpenAPI file, a per-endpoint reference, "
           "every page retrievable as Markdown, and a single file containing the "
           "entire API that you can paste into a chat. Aptly also runs its own "
           "MCP server with real write tools. Two things to know: one link Aptly "
           "advertises as an OpenAPI file actually serves an unrelated sample "
           "document, and the customer help centre is months out of date and "
           "contradicts the developer docs in three places, so trust the "
           "developer portal."),
    (7.5, 15, "Half marks on the heaviest category in the rubric, and the single "
              "biggest reason for the grade. Creating a key is genuinely "
              "self-serve, with no sales call and no approval step. But API "
              "access requires Aptly's Premium plan. The pricing page publishes "
              "three tiers with prices and lists API access as a Premium feature, "
              "so the gate is visible and priced before you commit. Worth knowing for "
              "a practical reason too: if a subscription is ever downgraded, the "
              "API and every automation built on it stop working, and nothing in "
              "the developer documentation warns of that dependency."),
  ],
  "strengths": [
    "Fully verified: a fixture card was created, updated, stage-changed and archived on a live board",
    "Documentation built for AI retrieval, including one file containing the entire API",
    "A real OpenAPI 3.0.3 spec plus a first-party MCP server with write tools",
    "A dated changelog current to ten days before the run, with per-endpoint entries",
    "Keys scoped to named boards and to read, insert or update, enforced with a 403",
    "Self-serve keys with optional expiration, revocable by you in seconds",
    "Published numeric rate limits with a worked backoff example",
    "Exemplary card pagination: stable ordering verified across repeat and adjacent pages",
  ],
  "watch": [
    "API access requires a Premium plan, so the entry-level tier cannot use it",
    "No webhooks, so every integration polls on a timer",
    "No idempotency: a timeout followed by a retry can create a duplicate card",
    "No concurrency control: a deliberately stale update was accepted and applied",
    "No delete anywhere in the API; cards can only be archived",
    "A malformed updated-since value returns 200 and every record instead of an error",
    "No version identifier on any endpoint, and no breaking-change policy",
    "No working status page: status.getaptly.com serves a redirect loop",
    "Reads immediately after a write can show the old value for a minute or two",
    "No sandbox, so every test happens in the live account",
  ],
  "bottom": "Aptly's API is unusually well documented and unusually lightly "
            "guaranteed: a genuinely useful tool with almost none of the safety "
            "rails you would want around unattended automation. You can read "
            "every board, card, contact and task, create and update cards, fire "
            "your board workflows by changing a card's stage, and pull either a "
            "full dataset or just what changed since last night. All of it was "
            "verified against a live account, including creating, updating and "
            "archiving a card on a production board. The documentation is "
            "outstanding and the access controls are excellent, letting you hand "
            "an AI agent a key that can only read, only on the boards you choose, "
            "revocable in seconds. What you cannot build is anything that needs "
            "to react the moment something happens, or anything that must not be "
            "allowed to go wrong quietly. There are no webhooks, so every "
            "integration polls. There is no way to mark a write as a retry, so a "
            "timeout can produce a duplicate. There is no protection against two "
            "automations overwriting each other, proven live with a deliberately "
            "stale update. No version number, no breaking-change policy, no "
            "working status page, and no practice environment. The F lands there "
            "for two concrete reasons: those write and reliability guarantees, "
            "and the fact that the API sits behind an unpublished Premium plan. "
            "None of that makes Aptly the wrong tool. It is a "
            "property-management-specialized workflow and communication layer and "
            "that is the job it does. But it is not a system of record and not a "
            "bank: it holds no funds, has no ledger, and documents no trust, "
            "escrow or security-deposit accounting. Use it to read and write "
            "workflow state on a schedule, with a read-only key wherever one will "
            "do, and pause before verifying a write.",
},

"Boom": {
  "score": 71, "grade": "C-",
  "meta": {"run": "Sep 3, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Baseline verified", "raw": "35.63 / 50"},
  # The largest run-1 bias recorded on this board: the discovering evaluator
  # published 80 (B-) and the two cold-start graders, who never saw each other's
  # work, landed at 64 and 63. Run 1 was the outlier on four of six splits and
  # was corrected on all four in the same direction, by grading against what
  # Boom has rather than against the classification fixed before inspection.
  "note": "Graded three independent times, and the three runs disagreed sharply. "
          "The discovering evaluator published 80 (B-). The two cold-start "
          "graders, who never saw run 1's marks or each other's, landed at 64 and "
          "63. The reconciled result is 71. Run 1 was the outlier on four of the "
          "six splits and was corrected on three of them in the same direction: it "
          "graded against the capabilities Boom happens to have rather than "
          "against the classification fixed before inspection, which is the "
          "adjust-to-fit error the methodology exists to prevent. It also carried "
          "one plain factual error the independents caught, listing decision "
          "reversal as present when no endpoint in either specification performs "
          "it. Four disagreements are recorded rather than averaged away, and one "
          "of them moves the grade: scoring lease lifecycle 0.0 instead of 0.5 "
          "would give 64 (D). The report flags that question as the one deserving "
          "a methodology ruling, namely what lease lifecycle should demand of a "
          "screening tool that deliberately hands the lease to a system of "
          "record. The honest band is 64 to 72. Four checks were "
          "documentation-graded because live write testing was not authorized and "
          "no sandbox credential was available.",
  "cats": [
    (7.5, 15, "You can run the whole screening funnel from your own code: create "
              "a lead, turn it into an application, pull the credit, criminal, "
              "eviction and income reports, read Boom's recommendation, approve "
              "or reject with your own reasons, and have Boom push the approved "
              "applicant into your PMS. You can also enroll residents in rent "
              "reporting, keep lease terms current, and close them out at "
              "move-out. Leases are not part of this API by design: Boom hands "
              "the approved applicant to your PMS, and the lease lives there. "
              "What you cannot do through the API is configure the screening "
              "rules, upload a document, or undo a decision, even though a person "
              "can undo one in the portal. Plan on a person in the Boom "
              "portal for setup and reversals, and your code for everything in "
              "between."),
    (5.0, 10, "The API works, and the parts you touch first are pleasant: clean "
              "REST, real pagination with totals that survived a repeat-and-"
              "overlap test, validation errors that name the offending field, and "
              "a status page with genuine incident history. The weakness is "
              "everything you need when an integration runs unattended. No "
              "request id to quote when something goes wrong, no ETag to stop two "
              "jobs overwriting each other, no Retry-After to back off against, "
              "and no idempotency key on the call that files rent payments to the "
              "credit bureaus. Budget for defensive code: log your own "
              "correlation ids, serialize your writes, deduplicate webhooks "
              "yourself, and parse what the API actually returns rather than "
              "trusting the published rent-reporting schema."),
    (5, 5, "The best part of the API and the reason it is safe to automate "
           "against at all. You can mint a key that is read-only and limited to a "
           "single owner's property group, hand it to an agent, a reporting tool "
           "or a third party, watch it in a list with the date and the person who "
           "made it, and kill it with one toggle. There is also a real sandbox "
           "with its own credentials that cannot reach the credit bureaus. One "
           "boundary worth knowing: owner scoping does not reach Boom's own "
           "billing objects, so a read-only key can still see your Boom invoices "
           "and your payout account details. Scope by what the key is for, and do "
           "not treat read-only as harmless."),
    (3.1, 5, "Point your developer, or your coding assistant, at the OpenAPI file "
             "on GitHub rather than the documentation site's endpoint pages. The "
             "screening spec is accurate, current and complete enough to generate "
             "a working client. The rent-reporting half will cost you a day of "
             "trial and error: its spec points at the sandbox host, describes "
             "form-encoded bodies the live API does not use, and calls numbers "
             "and booleans strings. All thirteen endpoint pages in the docs "
             "navigation have pointed at a developer's dead tunnel since March "
             "2024. The same warning applies to AI tools, because the AI-readable "
             "corpus looks authoritative and will quietly hand an agent an "
             "endpoint list that does not exist. The redeeming feature is that "
             "Boom clearly maintains this: the changelog is weekly and the spec "
             "repo was updated a week before the run."),
    (15, 15, "If you are already a Boom customer you are minutes from a working "
             "key: Settings, API, name it, pick read-only if that is all you "
             "need, save. Nobody to ask and no ticket to file. API access is not "
             "behind a premium tier and is not separately charged. The gap is "
             "transparency rather than cost: there is no pricing page anywhere "
             "and every pricing question routes to a sales form, so you cannot "
             "see the terms before you ask. Expect to email Boom if you want a "
             "sandbox to develop against."),
  ],
  "strengths": [
    "Read-only keys scoped to specific owners or property groups, which is unusual in this category",
    "Multiple named keys with creator and date, each revocable by you with one toggle",
    "A real sandbox with separate credentials that cannot reach the credit bureaus",
    "The whole screening funnel is scriptable, from lead to decision to PMS push",
    "A public status page with 11 components and nine resolved incidents",
    "A weekly changelog current to the day before the run, plus a spec repo with dated commits",
    "The screening OpenAPI spec is accurate and complete enough to generate a working client",
    "Pagination with real total counts, verified repeatable and non-overlapping live",
  ],
  "watch": [
    "No pricing published anywhere, so you cannot see terms before contacting sales",
    "The rent-reporting spec disagrees with the live API on rent amounts, booleans and arrays",
    "All thirteen endpoint pages in the docs point at a developer's dead tunnel from March 2024",
    "No idempotency on the call that files rent payments to three credit bureaus",
    "No concurrency control, so two jobs can silently overwrite each other",
    "No request id on any successful response, so there is nothing to quote to support",
    "No Retry-After on any response, even though a 429 is documented",
    "Documents can be read but not uploaded through the API",
    "No endpoint reverses a decision, though a person can undo one in the portal",
    "Owner scoping does not cover billing, so a read-only key can still read payout account details",
  ],
  "bottom": "You can build real automation on the screening half today: pull "
            "applications with their credit, criminal, eviction and income "
            "reports, decide with your own criteria, and push approved applicants "
            "into your PMS. You can enroll residents in rent reporting too. But "
            "there is no lease record, no document upload and no e-signature "
            "anywhere in this API, so approval is where Boom stops and your "
            "system of record begins. Its biggest strength is access control: "
            "read-only keys scoped to a single owner's property group, plus a "
            "sandbox that cannot touch the credit bureaus, make this genuinely "
            "safe to hand to an AI agent or an outside vendor. Its biggest "
            "limitation is that the rent-reporting half is unreliable to build "
            "against. The published schema disagrees with what the endpoint "
            "actually returns on rent amounts and booleans, the documentation's "
            "endpoint pages have pointed at a dead developer tunnel since March "
            "2024, and there is no request id, concurrency control, retry "
            "guidance or idempotency key for unattended jobs. Boom is not a bank, "
            "no first-party material names any bank, processor or money "
            "transmitter behind it, and it documents no trust-accounting, "
            "client-fund, security-deposit or escrow workflow. Its financial "
            "endpoints concern Boom's own billing to you, not money you hold for "
            "owners. The score reflects a narrow API with unreliable "
            "documentation rather than a weak product: treat Boom as a screening "
            "and credit-reporting layer beside your PMS, your trust accounting "
            "and your bank rather than a replacement for any of them.",
},

"Buildium": {
  "score": 78, "grade": "C+",
  "meta": {"run": "Sep 1, 2026", "method": "1.1", "model": "Claude Opus 4.8",
           "tier": "Baseline verified", "raw": "38.75 / 50"},
  # Re-graded 2026-09-01 as a clean-room run plus a 3-grader reconciliation.
  # Every category landed on the identical points as the 2026-08-27 run, and the
  # two checks that diverged resolved to the same marks, so the per-category
  # prose below still holds. What is new is the provenance and one real caveat.
  "note": "Re-graded on 2026-09-01 as a clean-room run, then checked by three "
          "independent graders against the same frozen evidence. 25 of the 27 "
          "checks were unanimous, and the published 78 is recomputed from the "
          "reconciled marks rather than averaged. One honest caveat, and it is the "
          "whole spread between the runs: it rests on a single check, core "
          "operational actions. Graded strictly from the frozen evidence packet as "
          "written, the reproducible result is 74 (C). Graded against Buildium's "
          "full first-party reference, which lists create and update operations "
          "for every core object, it is 78 (C+). The difference is how complete "
          "the evidence packet was, not Buildium's actual capability. The 3-run "
          "process earned its keep here: it also forced a correction on bulk "
          "export, from yes down to partial.",
  "cats": [
    (15, 15, "Reads and writes nearly everything the business runs on: properties, "
             "units, leases, tenants, ledgers, bank accounts, bills, tasks, and work "
             "orders. Nothing critical is missing, and 91 webhook event types push "
             "changes to you in near real time."),
    (7.5, 10, "Modern, well typed, paginated, versioned, and openly monitored. Four "
              "gaps need code on your side: error responses carry no stable machine "
              "code, there are no idempotency keys (so a retried payment can double "
              "post), there is no lock stopping two writes from overwriting each "
              "other, and the only per-request trace id is an AWS header rather than "
              "a Buildium one."),
    (5, 5, "A perfect score. Issue a "
           "read-only key for a reporting agent, scope a key to just the data an app "
           "needs, make one key per integration, and rotate or delete any of them "
           "yourself. A real sandbox exists and its keys cannot touch production."),
    (3.75, 5, "A developer or an AI tool can build against Buildium without "
              "reverse-engineering it. The reference is public and complete, the "
              "OpenAPI file drives code generation, and the changelog was current to "
              "nine days before the run. The gap is AI-native docs: no llms.txt, so "
              "an agent has to consume the OpenAPI file itself."),
    (7.5, 15, "One real barrier, and it is cost. Key creation is fully self-serve "
              "with no sales call, but the API is exclusive to the Premium plan at "
              "$400 a month, above Essential at $62 and Growth at $192. On those two "
              "plans the run found no API access."),
  ],
  "strengths": [
    "The most complete object coverage of any API graded so far",
    "A real sandbox, with keys that cannot reach production data",
    "Read-only and per-resource scoped keys, self-serve",
    "91 webhook event types across 32 entities",
    "Changelog running monthly since 2020",
  ],
  "watch": [
    "Buildium's pricing page lists the API as Premium-plan only, $400/month",
    "No idempotency keys, so a retried payment can post twice",
    "Error responses never populate a machine-readable code",
    "No optimistic concurrency, so two writers can silently overwrite",
  ],
  "bottom": "Buildium's Open API is one of the most complete property management "
            "APIs you can build on today. It is a modern, well typed, versioned REST "
            "API with clear docs, a downloadable OpenAPI file, a sandbox, safe "
            "read-only keys, and a public status page. Its weak spots are all in "
            "money-safe automation: guard against double-posting a retried payment "
            "yourself, because the API will not. The biggest practical barrier is "
            "cost rather than capability, since the API is Premium-plan only. "
            "Buildium is not a bank, and moving money still depends on its ePay "
            "add-on and the underlying banks.",
},

"Column": {
  "score": 94, "grade": "A",
  "meta": {"run": "Sep 9, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Fully verified, sandbox", "raw": "46.88 / 50"},
  # The only run on the board where three independent graders agreed on all 27
  # checks. Every battery step ran, none N-A, against a sandbox that behaves like
  # production, so nothing here rests on documentation alone except one HMAC
  # signature that needed a receiving endpoint nobody had.
  "note": "Graded three independent times against the same frozen evidence, and "
          "the three runs agreed on all 27 checks, all five category scores and "
          "the published number. Nothing needed resolving, because nothing "
          "diverged. The full live battery ran, all eight steps with none marked "
          "N-A, including real writes, lifecycle transitions, an idempotency "
          "double-send and webhook registration with delivery observed. One "
          "disclosure: within webhook security, the HMAC payload signature was "
          "graded from documentation rather than observed, because the "
          "subscription deliberately pointed at a non-routable host so no data "
          "left Column. The two blind graders also corrected the first run's "
          "type-consistency count, which had undercounted conflicting field types "
          "by filtering out array-versus-object clashes, and surfaced two "
          "conflicts it had missed entirely. The mark did not move; the evidence "
          "behind it got stronger. One sensitivity is worth knowing: reading "
          "Column's per-platform feature enablement as tier gating would take "
          "Accessibility to a partial and the score to 90, still an A minus. All "
          "three runs weighed that reading and rejected it, because nothing in "
          "the evidence ties any enablement to a price, a plan or a tier.",
  "cats": [
    (15.0, 15, "The strongest part of Column's API, and genuinely rare. You can "
               "open bank accounts, read exact balances broken into available, "
               "pending, locked and holding, pull every transaction, send money "
               "on any rail, and then cancel, clear, return, reverse or stop-pay "
               "it. All of it from code, and all of it confirmed working live "
               "rather than promised in documentation. If you can describe a "
               "money movement, you can almost certainly automate it here."),
    (7.5, 10, "The parts that protect your money are excellent. Double-clicking "
              "send cannot double-send, and that was proven live rather than "
              "just documented: two identical calls with the same idempotency "
              "key produced one transfer. Retries, pagination, bulk export and "
              "webhook security are all handled properly, and Column publishes "
              "real uptime numbers. The soft spots are the ones you hit while "
              "building and maintaining. Error responses do not use the right "
              "HTTP status codes, so your code has to read the body rather than "
              "trust the status, and a failed login returns a completely empty "
              "response. There is no API version you can pin, so a future change "
              "could alter behaviour under you with only a changelog post as "
              "warning. And although every response carries a trace id that "
              "would be perfect for a support ticket, Column never documents it, "
              "so you cannot count on it being honoured."),
    (5, 5, "Exactly what you want before pointing an AI agent or a new automation "
           "at your bank account. You can mint a key that can only read, or one "
           "that can send ACH credits but not wires, or one that touches a single "
           "account, and you can require a human to approve every transfer that "
           "key initiates. No amount of clever prompting gets around that, "
           "because keys are structurally forbidden from approving transfers at "
           "all, including their own. You get a full free sandbox with its own "
           "keys that cannot reach live money, and you can revoke any key "
           "yourself the moment something looks wrong."),
    (4.4, 5, "If you or an AI coding assistant sit down to build against Column, "
             "you have what you need: a complete machine-readable spec that tools "
             "can generate working code from, and the entire documentation set "
             "published in clean formats built for AI retrieval. Documentation "
             "quality is not a barrier here. The one soft spot is knowing when "
             "something changes. The changelog is genuinely detailed when it "
             "appears, but it appears in irregular batches with gaps of several "
             "months, and since there is no API version you can pin, that "
             "changelog is your only early warning."),
    (15, 15, "You can be building today. Sign up, create a sandbox key yourself, "
             "and the entire API, every rail and every endpoint, works "
             "immediately against realistic simulated money, at no cost and with "
             "nobody to ask. Nothing is held back for an enterprise tier. The "
             "only thing standing between the sandbox and moving real dollars is "
             "the bank compliance review any real bank must run on you, which is "
             "the law rather than an upsell."),
  ],
  "strengths": [
    "Every category live-tested: all eight battery steps run, none N-A",
    "Idempotency proven live, two identical sends produced one transfer rather than two",
    "Read-only keys, and per-rail scoping so a key can send ACH credits but not wires",
    "Keys are structurally forbidden from approving transfers, so a human gate cannot be prompted around",
    "A free, fully featured sandbox with simulation endpoints for incoming transfers, settlement and returns",
    "175 documented event types across every rail, with delivery records readable through the API",
    "A complete OpenAPI 3.0.3 spec: 180 of 180 operations carry an id, a summary and a response schema, with no dangling references",
    "The whole documentation corpus published for AI retrieval, plus every page as clean Markdown",
    "A public status page with per-component 90-day uptime and a dated incident history",
    "Cursor pagination with a published stable-ordering guarantee, verified across a full traversal",
  ],
  "watch": [
    "No API version you can pin, and no published backward-compatibility or deprecation policy",
    "Errors carry the wrong HTTP status: a missing bank account returned 400, not 404",
    "An invalid key returns 401 with an empty body, so there is no structured error at all",
    "13 field names carry conflicting types across schemas, including one written as an array that reads back as a string",
    "The request id on every response is undocumented, so support cannot be relied on to honour it",
    "No optimistic concurrency: no ETag, no If-Match and no version field on the object",
    "The changelog publishes in irregular batches, including a seven-month gap",
    "No official SDKs and no MCP server",
    "No updated-since filter anywhere, so detecting changed records means using the events feed",
    "Some capabilities need per-platform enablement, which the live run hit on the balance-history endpoint",
  ],
  "bottom": "Column is a real bank, nationally chartered, OCC-regulated and "
            "FDIC-insured, holding the accounts itself rather than renting them "
            "from a sponsor bank behind the scenes, and its API is one of the "
            "most genuinely buildable on this board, with every category "
            "live-tested rather than taken on faith. In practice you can open "
            "accounts, read balances and transactions, send and receive money on "
            "every rail, and cancel, return, reverse or stop-pay anything, all "
            "from your own code, with the safety features that matter for "
            "automation: read-only and narrowly scoped keys, mandatory human "
            "approval on transfers a key initiates, proven protection against "
            "accidental double-payments, and a free sandbox you can build against "
            "today without talking to anyone. The real limitations are for the "
            "people maintaining the integration rather than for the money. Error "
            "responses use the wrong HTTP status codes and an invalid key returns "
            "a blank response, there is no API version you can pin, and the "
            "changelog that would warn you about changes publishes in irregular "
            "batches with multi-month gaps. Understand clearly what Column is and "
            "is not. It is the bank and the payment rails, not a property "
            "management system. It documents FBO and sub-account structures, "
            "holds and escrow, and consolidated statements that make trust and "
            "operating separation workable, and its property-management page "
            "names trust accounts, security deposits, rent, owner distributions "
            "and vendor payments. But the API itself has no concept of a lease, a "
            "tenant, a unit or an owner statement, and the property-management "
            "framing lives largely on the marketing page rather than in the API "
            "reference. You would still run a PMS or trust-accounting system on "
            "top. A high API score here means Column would be an unusually "
            "programmable bank underneath it, not a replacement for it.",
},

"Latchel": {
  "score": 66, "grade": "D",
  "meta": {"run": "Sep 10, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Baseline verified, sandbox", "raw": "32.83 / 50"},
  # The clearest case yet for grading three times. Run 2 withheld the score
  # outright, having spotted that the answer to "is the API included in your
  # plan" was published as an image the discovering run had filtered out of its
  # retrieval and never read. Retrieving it settled the check and saved the
  # number: had it stayed unread, Category 5 would have been Unable to verify
  # and no score would have been published at all.
  "note": "Graded three independent times against the same frozen evidence, and "
          "the runs did not agree. Run 1 published 62 (D-), run 3 published 62 "
          "(D-) by a different route, and run 2 withheld the score entirely. 19 "
          "of the 27 checks were unanimous. All eight disagreements were resolved "
          "against the evidence rather than averaged, and the discovering run was "
          "overruled on six of them, in both directions: two resolved in "
          "Latchel's favour and four against it. The decisive one was run 2's catch "
          "that Latchel's plan comparison is published as an image, which run 1 "
          "had filtered out of its retrieval and graded around. The image was "
          "then retrieved and read, and it settled the question. One part of the "
          "run is flagged rather than finished: Latchel's API has no "
          "webhook-registration endpoint, subscriptions are created only in the "
          "dashboard, and this run had API access but no dashboard, so webhook "
          "delivery and retry behaviour were graded from documentation. Resolving "
          "that could raise the score to 67 (D+).",
  "cats": [
    (9.4, 15, "You can push work orders into Latchel from your own systems, "
              "approve or deny their budgets, cancel them, and read almost "
              "everything back out. All of that was confirmed against a live "
              "sandbox. What you cannot do is drive a work order to completion, "
              "reassign it to a different vendor once it exists, or reschedule "
              "it. Latchel runs those steps itself, through its own coordinators "
              "and vendor flow. So the API is a strong intake and reporting "
              "surface and a partial control surface: you can start jobs, steer "
              "their budget, kill them, and watch them, but you cannot finish "
              "them or move them to a different vendor."),
    (3.3, 10, "This is the weakest technical area and it is where an integration "
              "will actually hurt. Some things are fine: it is a clean REST API, "
              "the rate limits are published and the headers are honest, and "
              "paging and date-filtering both work. But four problems compound. "
              "If your automation retries a work-order creation because a request "
              "timed out, you get two work orders and there is no way to prevent "
              "it. If you send an update the API will not apply, it returns 200 "
              "OK and silently throws your change away, so your code cannot tell "
              "success from failure. If something goes wrong there is no request "
              "id to give support, and no status page to check. And the "
              "specification mistypes dollar amounts and booleans, so tools that "
              "generate code from it will get those fields wrong."),
    (2, 5, "This is the weakest area and it matters most if you plan to point an "
           "AI agent at Latchel. There is one key per company, it can do "
           "everything you can do, and you cannot make a read-only one or "
           "restrict it to a single property. If you hand it to a contractor, a "
           "Zapier zap and an AI assistant, all three hold the same unlimited "
           "credential, and cutting off any one of them means regenerating the "
           "key and re-entering it everywhere. The two things Latchel does get "
           "right here are real: you can rotate the key yourself in seconds, and "
           "the sandbox is genuinely separate, confirmed by trying the demo key "
           "against production and being refused. If you want a "
           "limited-permission agent, use the Latchel MCP connector instead, "
           "which signs in as a specific user and is scoped to what that user can "
           "see."),
    (3.1, 5, "The basics are here and the front door is genuinely good: the "
             "reference is public with no login, there is a real downloadable "
             "specification, and Latchel ships an MCP connector that can create "
             "and resolve work orders conversationally, which is unusual in this "
             "category. What holds the score down is that the documentation stops "
             "short in several places at once. The specification does not tell "
             "you which fields are required, never mentions that most lists "
             "paginate, never explains what the work-order status numbers mean, "
             "and mistypes money and boolean fields. The AI-readable "
             "documentation is excellent for the help centre but covers the API "
             "in only three pages. And while the release notes are current to the "
             "week of the run, API changes appear in them only occasionally, "
             "buried in a general product newsletter, so you cannot rely on that "
             "channel to catch a behaviour change."),
    (15, 15, "There is no door to get through. If you are a Latchel customer, you "
             "click Generate in Account Settings and you have a key, today, "
             "without talking to anyone or upgrading anything. There is a real "
             "sandbox to develop against, and a free trial if you want to try "
             "before committing. Latchel does not publish a pricing page, so you "
             "will have a sales conversation to become a customer, but that is "
             "the cost of the product, not a toll on the API."),
  ],
  "strengths": [
    "A key in about thirty seconds from Account Settings, with no sales call and no upgrade",
    "A real documented sandbox, proven separate when the demo key was refused by production",
    "A first-party MCP connector that creates and resolves work orders conversationally",
    "A public OpenAPI specification with no login, 73 operations, updated the day of the run",
    "Work-order create, update, budget approve and cancel all verified live",
    "Incremental sync works: an updated-since filter returned exactly the right records",
    "Published rate limits, with honest headers on every response including errors",
    "Documented webhooks for created and updated across seven object types",
    "Self-serve key rotation that invalidates the previous key immediately",
    "A 334-page help centre, every page retrievable as clean Markdown for AI tools",
  ],
  "watch": [
    "No way to mark a work order complete through the API, confirmed live",
    "A vendor cannot be reassigned once a job exists: the write returns 200 and is ignored",
    "Updates the API will not apply return 200 OK and silently drop the field",
    "No idempotency: a retried create produced two work orders, on two separate probes",
    "Exactly one API key per company, full access, with no read-only or scoped option",
    "Regenerating the key to cut off one integration breaks every other one",
    "Page size is fixed at 10, and pagination is undocumented on every collection but one",
    "No request id on any response, so a support ticket has to be described in prose",
    "No status page: status.latchel.com resolves to Atlassian's own marketing site",
    "The specification mistypes money fields and declares booleans that return as integers",
  ],
  "bottom": "Latchel's API is easy to get into and pleasant to read, and then it "
            "stops short of the thing you would most want to automate. Getting a "
            "key takes about thirty seconds in Account Settings with no sales call "
            "and no upgrade, the reference is public, there is a real sandbox, and "
            "there is even an MCP connector that lets Claude or ChatGPT create "
            "work orders conversationally. Using it, you can push maintenance "
            "requests in from your own systems, assign a vendor at the moment you "
            "create the job, approve or deny budgets, cancel jobs, and pull work "
            "orders, residents, properties, vendors and invoices back out with "
            "working date filters. What you cannot do is mark a work order "
            "complete, move it to a different vendor after it exists, or "
            "reschedule it, and all three were confirmed against the live sandbox "
            "rather than inferred from the documentation. That is a deliberate "
            "product boundary as much as an API gap, because Latchel's whole "
            "proposition is that its coordinators run the job to completion for "
            "you, but it means the API cannot be the control plane for your "
            "maintenance operation, only its front door and its reporting window. "
            "Three other things to plan around. There is exactly one API key per "
            "company and it can do everything, so you cannot hand a limited or "
            "read-only credential to an AI agent or a contractor. A retried write "
            "creates a duplicate work order, because there is no idempotency of "
            "any kind. And when the API will not apply a change you asked for, it "
            "does not tell you: it returns 200 OK and quietly drops the field, "
            "which means your automation cannot distinguish a real success from a "
            "silent no-op without reading the record back every time. Build that "
            "read-back in from day one. Latchel is not a bank and not a PMS, and "
            "says so itself, so you will still need your accounting and "
            "trust-accounting system underneath it; nothing in this API changes "
            "that.",
},

"LeadSimple": {
  "score": 87, "grade": "B+",
  "meta": {"run": "Aug 28, 2026", "method": "1.1", "model": "Claude Opus 4.8",
           "tier": "Baseline verified", "raw": "43.33 / 50"},
  # The first row that moved because the VENDOR changed the product, not because
  # the evidence or the rubric changed. Worth saying out loud: it is the clearest
  # evidence the report card is doing what it is for.
  "note": "Graded three times against the same frozen evidence and "
          "reconciled rather than averaged. Categories 2, 3 and 5 were "
          "unanimous across the runs.",
  "cats": [
    (15, 15, "You can build real tools on this. Read and change your main "
             "records, contacts, deals, and processes, and receive change events "
             "by webhook. Two gaps: you cannot create or complete a task through "
             "the API, and you cannot delete records through it."),
    (5.8, 10, "The weakest of the technical categories, and it shows. "
              "Good in places: live rate-limit counters on every response, a "
              "request id on each one, and page totals so you can plan a full "
              "sync. Weaker elsewhere. Money "
              "fields come back as text rather than numbers, errors give a "
              "message but no fixed code, webhooks have no signature and no "
              "stated retry rule, and there is no version in the path and no "
              "deprecation policy."),
    (4.4, 5, "One of the stronger areas on this card. LeadSimple offers "
             "read-only keys, multiple named keys and per-key revoke. You can hand a reporting "
             "agent a key that cannot change anything, give every integration its "
             "own key, and cut one off without breaking the rest. The gap left is "
             "fine-grained scoping: the create-key dialog offers only read-only or "
             "full read and write, so a key still cannot be limited to particular "
             "data."),
    (3.1, 5, "The reference is now public, which was the big fix. A complete "
             "no-login reference, a downloadable OpenAPI 3.0 file, and request "
             "samples in five languages, so a developer or an AI tool can build "
             "against it without an account. Two gaps remain: no llms.txt for AI "
             "retrieval, and no API-specific changelog, only a product-wide one."),
    (15, 15, "Full marks. You enable the API and create keys yourself with no "
             "sales call. On the gating question the run relied on the operator "
             "confirming the REST surface they use is available on their own plan, "
             "plus LeadSimple's pricing page gating no API rows by plan. LeadSimple "
             "does market an Enhanced API access tier for higher rate limits, so "
             "confirm your own plan rather than assuming this one."),
  ],
  "strengths": [
    "Gained 9 points by shipping fixes to its two weakest categories",
    "Read-only keys, multiple named keys, and per-key revoke, all self-serve",
    "Public OpenAPI 3.0 spec and reference, no login required",
    "Full coverage of contacts, deals, and processes, with webhooks",
    "The operator confirmed the REST surface they use is on their plan",
  ],
  "watch": [
    "Money fields come back as text, not numbers",
    "Webhooks have no signature and no documented retry policy",
    "Errors carry no stable machine-readable code",
    "Keys are read-only or full access; still no per-resource scoping",
    "No version in the path, and no deprecation policy",
  ],
  "bottom": "LeadSimple's REST API is strongest exactly where it matters most for "
            "safe automation. You can create multiple "
            "labeled keys, make a key read-only, and revoke any key on its own, so "
            "you can hand a reporting agent something safe and cut off one "
            "integration without breaking the rest. The documentation is public, "
            "with a downloadable OpenAPI 3.0 file and request samples in five "
            "languages, so a developer or an AI tool can build against it without "
            "a login. The remaining weaknesses are in reliability rather than "
            "access: money fields come back as text, errors carry no stable code, "
            "webhooks have no signature or retry policy, and there is no clear "
            "version policy. LeadSimple is not a bank and not your system of "
            "record. It sits on top of your PMS, so you still need that PMS for "
            "property, lease, ledger and money data.",
},


"Property Meld": {
  "score": 49, "grade": "F",
  "meta": {"run": "Sep 1, 2026", "method": "1.1", "model": "Claude Fable 5.1",
           "tier": "Fully verified, controlled live", "raw": "24.38 / 50"},
  # The re-run that replaces the superseded v2.0 result. Keep the note's second
  # half: it is the record of why re-scoring an old run arithmetically was the
  # wrong call, and the page should carry that rather than only the commit log.
  "note": "This replaces the 2026-08-25 run, which was graded on a superseded "
          "scoring model and published 76 (C). This is a fresh clean-room run: no "
          "prior material was read or reused, and it is graded Fully verified, "
          "with real writes performed on labelled "
          "fixtures under recorded authorisation and cleanup confirmed "
          "afterwards. The re-run scores well below the old one because it found "
          "things the first run never looked for: no way to cancel a work order, "
          "an assignment field that is undocumented and untyped, field types that "
          "disagree with the published schema, and an idempotency guide naming a "
          "header the API does not honour.",
  "cats": [
    (5.6, 15, "You can read everything about your maintenance operation, and you "
              "can create work orders, complete them, and manage units, "
              "properties, residents, owners, vendors and tags. Creating, "
              "updating and deactivating a property and a unit worked exactly as "
              "documented under live test. What you cannot do is cancel a work "
              "order, and assigning a vendor or technician is possible only "
              "through a field that is undocumented and untyped. Scheduling, "
              "estimate approval and invoice approval all belong to the vendor's "
              "side of this API. There are no webhooks, so automations must poll."),
    (5.0, 10, "A clean, predictable REST design with a real status page, but your "
              "code has to defend itself. Field types do not always match the "
              "published schema, error bodies come in three shapes with no "
              "machine-readable code, posting a duplicate tag name crashes with a "
              "500 rather than a 400, page size is silently capped at 500, and "
              "there is no way to detect a concurrent edit. Idempotency keys do "
              "work, but only with the header spelling used in the recipe, not "
              "the one in the guide."),
    (2.5, 5, "You can make separate keys for separate tools and revoke any of "
             "them yourself, both self-serve. But every key carries full read and "
             "write power over the whole account. You cannot hand an AI agent a "
             "read-only or limited key, and there is no sandbox, which is why "
             "this run had to work on labelled fixtures inside the live account."),
    (3.8, 5, "A coding assistant can load this API well: a public OpenAPI file, "
             "an llms.txt index, and a Markdown version of every documentation "
             "page. What is missing is human explanation. 93 of the 94 operations "
             "carry no worked example, most have no description at all, one guide "
             "documents an idempotency header that does not work, and the "
             "changelog has two entries in five years."),
    (7.5, 15, "A split decision. If you are on the Ops plan you can create a key "
              "in seconds without talking to anyone. Property Meld's pricing page "
              "lists API access under Miscellaneous as Ops only, and prices Ops "
              "at $2.00 per unit per month against Core at $1.60. What that "
              "difference costs a Core customer in practice was not established "
              "by the run."),
  ],
  "strengths": [
    "Verified with real live writes on labelled fixtures, cleaned up afterwards",
    "Public OpenAPI 3.0.3 schema plus an llms.txt index built for AI tools",
    "Working idempotency keys, proven live on repeated creates",
    "Multiple self-serve keys, each revocable on its own",
    "Public status page with per-component uptime and incident history",
  ],
  "watch": [
    "No way to cancel a work order through the API",
    "Vendor assignment works only through an undocumented, untyped field",
    "No webhooks at all, so everything has to poll",
    "Every key has full read and write over the account, and there is no sandbox",
    "The idempotency guide names a header the API does not honour",
  ],
  "bottom": "Property Meld is a maintenance-only tool and its API reflects that. "
            "You can build reporting, reminders, dashboards and intake automations "
            "on top of your work orders, units, residents and vendors today, you "
            "can create work orders and mark them complete, and live testing "
            "confirmed that creating, updating and deactivating properties, units "
            "and tags works cleanly. You cannot cancel a work order, you cannot "
            "reliably assign a vendor because the only field for it is "
            "undocumented, and scheduling, estimate and invoice approvals belong "
            "to the vendor's side of the API. The strengths are a public OpenAPI "
            "file, an llms.txt index AI tools can read, working idempotency keys, "
            "and self-serve keys you can revoke. The limitations are missing "
            "webhooks, full-access-only keys with no sandbox, loose typing, a "
            "guide documenting the wrong idempotency header, and an API sold only "
            "with the top plan. It holds no funds, so you still need your PMS for "
            "ledgers, owner statements and payments.",
},

"Propertyware": {
  "score": 71, "grade": "C-",
  "meta": {"run": "Sep 14, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Baseline verified", "raw": "35.41 / 50"},
  # Final reconciled report on packet PW-2026-09-14-final (three independent runs).
  # The downloadable report carries a dated correction (2026-09-15) fixing a stale
  # pre-reconciliation figure in its coverage map; no mark or score changed.
  "note": "Graded three independent times against the same frozen evidence, with "
          "unreconciled totals of 66, 70 and 68. 22 of the 27 checks were "
          "unanimous, and each of the five disagreements was a one-step, 2 to 1 "
          "split resolved against the evidence rather than averaged. The report "
          "is candid that the result has real spread: across every contested "
          "reading it puts the defensible range at 63 to 72. The most important "
          "open question is a gap in the rubric itself rather than a fact about "
          "Propertyware: the three graders agreed on every underlying fact for "
          "core write actions and still landed on either side of the pass line, "
          "because the methodology does not spell out exactly what that check "
          "covers. Read the other way it gives 67 (D+). Writes were tested live on "
          "labelled test contacts, but deleting anything requires Propertyware's "
          "opt-in beta, so delete and close actions were graded from documentation.",
  "cats": [
    (11.3, 15, "Almost everything your business runs on is reachable, and you can "
               "write to it, not just read it: leases, charges, payments, bills, "
               "work orders, owners and tenants. Two real gaps: there is no "
               "reconciliation object at all, so bank reconciliation stays a manual "
               "job in the product, and there is no way to be told when something "
               "changes. Every integration you build will be a scheduled poll, and "
               "it will silently miss deletions. The bigger practical brake is that "
               "deleting or closing anything requires Propertyware to enrol you in a "
               "beta program first. Both test keys demonstrated it: without that "
               "enrolment, your automation can create and update but can never "
               "clean up after itself."),
    (5.9, 10, "The shape of the API is fine. It is proper REST, it pages "
              "predictably, the version contract is clear, and there is a real "
              "status page that calls out the API separately. The operability "
              "layer underneath is where it loses most of its points, and the "
              "misses compound. Nothing stops a retried payment from posting "
              "twice. Nothing stops two integrations from overwriting each other on "
              "the same lease. And when something does go wrong there is no request "
              "id to give support. For a read-and-report integration none of that "
              "matters much; for anything that writes money into your ledger, you "
              "have to build the safety rails yourself: your own de-duplication "
              "keys, your own write serialisation, your own logging."),
    (4.5, 5, "This is the strongest part of the API and the part that matters most "
             "if you are going to point an AI agent at your data. You can create a "
             "key that can only read, or only touch certain records, hand it to a "
             "vendor or an agent, and delete it the moment you want the access "
             "gone, all yourself, in the product, without calling anyone. The one "
             "soft spot is testing: a sandbox exists, but you have to email Sales "
             "Ops Support to get one, and no developer document explains how it is "
             "kept apart from live data, so prove that for yourself before you "
             "trust it."),
    (2.5, 5, "A developer can sit down with this documentation and build, and the "
             "OpenAPI file means your tooling can generate most of the client code "
             "for you. Two things will cost you time. The reference under-declares "
             "what the API actually requires, so expect a round of trial and error "
             "on every create endpoint; the graders hit it immediately on contacts. "
             "And if you plan to point an AI coding assistant at these docs, it "
             "cannot read them: the whole documentation site is blocked to crawlers "
             "and the specification has no fetchable address, so you will have to "
             "download the file by hand and give it to the tool yourself."),
    (11.3, 15, "Getting a key is genuinely easy: you make it yourself in the "
               "product in about a minute, and you can make several. The catch is "
               "cost. The API is a paid add-on at a dollar per unit per month on top "
               "of whatever you already pay, which on the Basic package doubles your "
               "per-unit price. And having API access does not include being able to "
               "delete or close anything; that needs a separate conversation with "
               "support to join a beta. Budget for the add-on, and ask about beta "
               "enrolment in the same conversation."),
  ],
  "strengths": [
    "Read-only and narrowly scoped keys, limited by resource and by action, created self-serve",
    "Several separately named keys per account, each revocable yourself in the product",
    "Write access across leases, tenants, charges, payments, bills, owners and work orders",
    "Create and update verified live: a test contact was created and then updated",
    "Lease status, notice and move-out dates are all writable through the API",
    "Predictable pagination with total counts and sorting, verified live",
    "An updated-since filter on all 34 collections, honoured exactly in live tests",
    "A written versioning policy that defines breaking changes and promises advance notice",
    "A public status page with its own Open API component and monthly uptime figures",
    "A complete public OpenAPI 3.0 specification, 177 operations, no login required",
  ],
  "watch": [
    "API access is a paid add-on: $1 per unit per month on top of any package",
    "Every delete, and closing a work order, requires joining an opt-in beta; both test keys were refused",
    "No idempotency: an identical create sent twice produced two records live",
    "No webhooks, and polling cannot see records that were deleted",
    "No concurrency control, so two integrations can silently overwrite each other",
    "No request id on any response, so support gets nothing but a timestamp",
    "Every error observed carried the same code, and some came back empty or as an HTML page",
    "Creating a building failed with a server error on five payloads copied from existing records",
    "No reconciliation object, and bank accounts exist only as general-ledger account types",
    "General-ledger reads reject date windows over 30 days, a limit documented nowhere",
  ],
  "bottom": "Propertyware's API reaches nearly everything your business actually runs "
            "on and lets you write to it: leases, tenants, charges, payments, bills, "
            "owners and work orders. Its access controls are strong: you can mint a "
            "read-only or narrowly scoped key yourself, hand it to a vendor or an AI "
            "agent, and revoke it just as fast. The documentation is solid enough to "
            "build from, the versioning contract is clear, and a real status page "
            "tracks the Open API separately from the platform. What holds the score "
            "to a low C- is the operational plumbing underneath. There are no "
            "webhooks, so every integration is a scheduled poll that quietly misses "
            "deletions. There is no idempotency, so a retried request can post a "
            "charge or a payment twice. There is no concurrency control, so two "
            "integrations editing the same lease overwrite each other. And there is "
            "no request id, so when something breaks you have nothing but a "
            "timestamp to give support. Two access facts belong in your budgeting: "
            "the API is a paid add-on at $1 per unit per month, which doubles the "
            "per-unit cost on the Basic package, and API access does not include "
            "deleting or closing records, which sits behind an opt-in beta you have "
            "to ask support to join. Propertyware is a property-management-"
            "specialized system of record, not a bank: its bank accounts are "
            "general-ledger accounts inside the accounting system. Security-deposit "
            "segregation is configurable, but no first-party documentation "
            "describes trust accounting or reconciliation as an API workflow, so "
            "bank reconciliation stays a manual job inside the product. Workable for "
            "syncing and reporting, but it needs your own safety rails before you "
            "let it write money.",
},

"QuickBooks Online": {
  "score": 64, "grade": "D",
  "meta": {"run": "Sep 2, 2026", "method": "1.1", "model": "Claude Fable 5",
           "tier": "Baseline verified", "raw": "32.04 / 50"},
  # Sits under Xero in the same category, which is the comparison that matters:
  # 64 against 80 for two general-ledger platforms on the same rubric.
  "note": "Graded three independent times against the same frozen evidence, with "
          "every disagreement resolved against that evidence before scoring and "
          "none left open. Worth knowing how coverage was judged here, because it "
          "was generous rather than harsh: the run scored property-management "
          "objects by their accounting equivalents, counting tenants as "
          "Customers, properties as Classes or Departments, and the lease ledger "
          "as AR transactions. That mapping is why objects a PMS would have "
          "natively are marked present or partial here rather than absent. Writes "
          "were "
          "exercised in an Intuit sandbox company; only the webhook delivery step "
          "could not be run, because subscriptions are configured in the portal "
          "and need a public endpoint.",
  "cats": [
    (7.5, 15, "Everything the ledger runs on is fully readable and writable, and "
              "the write path was exercised live in a sandbox company. The "
              "problem is fit. Property-management concepts exist only as "
              "accounting workarounds: units are sub-classes or sub-customers, a "
              "lease is a recurring-transaction proxy, and work orders have no "
              "equivalent at all. Reconciliation status is invisible to the API, "
              "so you cannot tell from code whether an account has been "
              "reconciled."),
    (9.2, 10, "The highest Design and Reliability score on this board, and by a "
              "clear margin. Automations get signed webhooks with a documented "
              "retry ladder, duplicate suppression that was proven live, "
              "optimistic locking that actually rejected a stale write, trace ids "
              "on every response, and a real status page with a status API. The "
              "rough edges are legacy conventions, with create, update, delete "
              "and void all going through POST, and a thin version-compatibility "
              "contract."),
    (3.5, 5, "The weak point for anyone automating. The Accounting API has "
             "exactly one scope, and it grants read and write together, so you "
             "cannot hand an integration or an AI agent a key that reads your "
             "books without also being able to post journal entries to them. You "
             "do get multiple apps with separate credentials, self-serve "
             "revocation, and genuinely isolated sandbox companies."),
    (4.4, 5, "A developer or an AI coding tool can build against this from public "
             "documentation alone: a complete per-entity reference with worked "
             "request and response samples, maintained SDKs for Java, .NET and "
             "PHP, and four dated release-note streams. The gap is AI retrieval. "
             "There is no llms.txt and no downloadable corpus, so an AI tool has "
             "to scrape page by page rather than ingest the whole thing."),
    (7.5, 15, "You can build against a sandbox today for free, and the core "
              "Accounting API is included with any QuickBooks Online "
              "subscription. Two things hold it back. Development keys are "
              "instant, but production credentials go through an Intuit "
              "questionnaire and its approval. And Intuit's premium-APIs page "
              "lists Projects, the 12-field Custom Fields API, Sales Tax, "
              "Dimensions and Payroll Compensation as requiring Silver, Gold or "
              "Platinum partner tiers."),
  ],
  "strengths": [
    "The highest Design and Reliability score on the board, 9.2 out of 10",
    "Optimistic locking that works: a stale-token write was rejected live",
    "Duplicate suppression proven live, two identical creates returned one record",
    "Signed webhooks with a documented retry ladder from 10 seconds to 6 hours",
    "Public status page with per-service 90-day uptime and a status API",
  ],
  "watch": [
    "One scope for the whole Accounting API: any key you issue can post entries",
    "No property, unit, lease, work-order or reconciliation objects",
    "Production credentials need Intuit to approve a questionnaire",
    "Minor versions 1 to 74 were retired at once, and old pins are now ignored",
    "No llms.txt or downloadable corpus, so AI tools scrape page by page",
  ],
  "bottom": "You can build real automations on this API today: read and post "
            "anything on the ledger, get signed webhooks when data changes, sync "
            "full datasets incrementally, and retry writes safely thanks to "
            "duplicate suppression that was proven live. The engineering "
            "fundamentals are genuinely strong, and the Design and Reliability "
            "score is the best on this board. What drags the grade down is fit "
            "and access. There are no property, unit, lease, work-order or "
            "reconciliation objects, so QuickBooks Online can only ever be the "
            "general-ledger layer behind a PMS, and the all-or-nothing read and "
            "write scope means any integration or AI agent you connect can write "
            "to your books. It is not a substitute for a PMS or a trust-"
            "accounting system, and nothing in the API evidences trust or "
            "fiduciary workflows.",
},

"RentEngine": {
  "score": 75, "grade": "C",
  "meta": {"run": "Sep 3, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Baseline verified", "raw": "37.54 / 50"},
  # Third RentEngine run: 74 (Aug 27) -> 78 (Sep 1) -> 75 (Sep 3). Three of the
  # five categories went UP this time and the total still fell, because this run
  # adopted the methodology's default leasing classification verbatim and fixed
  # it in writing before looking at the API. Under that classification the
  # critical objects are applications, screening and lease lifecycle, and all
  # three are read-only. The write surface RentEngine does have sits outside the
  # classified core, so it cannot be counted toward it.
  "note": "Graded against the methodology's default leasing-and-screening "
          "classification, adopted word for word and committed to a file "
          "before the API was examined. Under it the critical objects are "
          "applications, screening decisions and the lease lifecycle, and all "
          "three are read-only. RentEngine's substantial write surface, units, "
          "prospects, showings, lockboxes and notes, sits outside that "
          "classified core, so the rubric cannot count it there. Four checks "
          "were documentation-graded because live write testing was not "
          "authorized and no sandbox credential was available.",
  "cats": [
    (5.6, 15, "You can see everything and change almost nothing that matters most "
              "in a leasing tool. Reading is excellent: applications, screening "
              "status, the whole funnel, and rich webhooks that tell you the "
              "moment an application is approved or a lease is signed. But you "
              "cannot submit an application, record a screening decision, approve "
              "or reject an applicant, or move a prospect through a lease stage "
              "from your own code. RentEngine says this is deliberate and "
              "compliance-driven for screening, which is a fair reason, but the "
              "effect on what you can build is the same: your automations can "
              "watch and report, not decide and act."),
    (7.9, 10, "The strongest part of the API and genuinely well built. Errors are "
              "machine-readable, rate limiting degrades cleanly with a Retry-After "
              "you can obey, every response is traceable to a log id you can quote "
              "to support, and the versioning promise is written down with 30 days "
              "notice before a breaking change. Three gaps will cost you "
              "engineering time: no documented ordering on paged lists, so a long "
              "sync while records change can miss or repeat rows; no bulk export, "
              "so a full extract means paging everything; and webhooks that are "
              "not cryptographically signed, so you cannot prove a payload is "
              "genuine, only that the caller knew a static secret."),
    (4.0, 5, "The basics are covered. You can mint several keys, hand an "
             "integration a read-only one, and kill any of them yourself in "
             "seconds. Two things to plan around. A key is only ever as narrow as "
             "the user who made it, so create API keys from a purpose-built "
             "limited user rather than from your own admin login. And staging "
             "exists on paper but is not documented well enough to trust as a "
             "rehearsal space, and it is running behind production, so treat "
             "production as your only real environment and test carefully."),
    (5.0, 5, "Full marks, and the reason a project here is predictable to scope. "
             "Everything a developer or an AI coding tool needs is public, "
             "current, and machine-readable: a real OpenAPI 3.1 file you can "
             "generate a client from, an llms.txt, and a live documentation server "
             "an AI agent can query directly. The changelog was updated the "
             "morning this was run. If you hand this API to a contractor or to an "
             "AI coding assistant, they will not be guessing."),
    (15, 15, "No barrier at the door. If you are a RentEngine customer the API is "
             "part of what you already pay for, and you can issue yourself a key "
             "in under a minute without asking anyone. This is the cleanest "
             "possible result on access, and it is worth noting that this category "
             "carries the same 15-point weight as functional coverage."),
  ],
  "strengths": [
    "A perfect documentation score: public OpenAPI 3.1, an llms.txt, and a first-party docs server an AI agent can query",
    "Changelog updated the morning of the run, with the served spec version matching",
    "A written promise of 30 days notice before any breaking change",
    "Read-only keys, multiple named keys, and self-serve revoke",
    "Machine-readable error codes, verified live on four separate error classes",
    "Rate limiting that degrades cleanly: a real Retry-After plus remaining and reset headers",
    "API access included in the standard plan, with a self-serve key in under a minute",
  ],
  "watch": [
    "Applications and screening are read-only: no submit, no approve, no reject",
    "Lease stage advance is unit status only; the events endpoint accepts 2 of 45 event types",
    "No DELETE verb exists anywhere in the API",
    "Webhooks are unsigned; verification is an optional static shared secret",
    "No bulk export, and the updated-since filter reaches only three of roughly twenty list endpoints",
    "No documented ordering on paged lists, so a long sync can skip or repeat rows",
    "No concurrency control: two writers to the same unit are last-write-wins",
    "Keys inherit the creating user's permissions, with no per-resource scoping",
    "One endpoint bills you: the market comps call is metered at $0.50 per successful request",
  ],
  "bottom": "Today you can build reliable read-and-report automation on RentEngine "
            "and very little else. Pull your units, prospects, showings, "
            "applications and screening outcomes, receive webhooks the moment an "
            "application is approved or a lease is signed, and push units, "
            "prospects, showings, lockbox codes and notes back in. What you cannot "
            "do from your own code is the part that decides anything: submit an "
            "application, obtain or record a screening decision, or approve, "
            "reject or advance an applicant. RentEngine says the screening path is "
            "deliberately closed for compliance, which is a legitimate reason, but "
            "the practical result is that your automations can watch and report "
            "while a human still clicks the buttons that matter. The API's biggest "
            "strength is craftsmanship everywhere except coverage: genuinely "
            "excellent documentation, a current OpenAPI spec, machine-readable "
            "errors, honest rate limiting, request ids you can quote to support, a "
            "written 30-day breaking-change promise, and no cost or sales barrier "
            "to getting a key. Its biggest limitation is that it is observational "
            "at its core, compounded by unsigned webhooks and no bulk export.",
},

"Magic Door": {
  "score": 73, "grade": "C",
  "meta": {"run": "Sep 10, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Fully verified, sandbox", "raw": "36.47 / 50"},
  # A large, capable API with no published documentation at all. The run had to
  # decode a minified service registry out of the company portal's JavaScript
  # bundle to find it. Two checks in Access Control were downgraded to no after
  # the verification pass tested scope enforcement and found the business API
  # ignores it entirely.
  "note": "Graded three independent times against the same frozen evidence, with "
          "unreconciled totals of 70, 72 and 73. 22 of the 27 checks were "
          "unanimous, and each of the five disagreements was resolved against the "
          "evidence before the published 73 was calculated. The run is Fully "
          "verified in MagicDoor's own staging environment, proven isolated by "
          "testing the staging credential against the production host and having "
          "it rejected. One check is left flagged rather than settled: nobody "
          "observed how an operator obtains their first credential, because the "
          "company portal's web interface was never opened, and a single "
          "screenshot of that screen would resolve it. The run also records its "
          "own departure from the method: MagicDoor publishes nothing about this "
          "API, so the evaluator generated two keys, later revoked, and located "
          "the interface by decoding a first-party JavaScript bundle. Three "
          "checks rest on that evidence and each one says so.",
  "cats": [
    (13.1, 15, "Almost anything you can do in the MagicDoor screens you can do "
               "from code. You can create and update properties, units, leases "
               "and tenants, post rent charges and payments to a lease ledger, "
               "run renewals and move-outs, and drive maintenance from request "
               "through work order to vendor bill. The weak spot is being told "
               "when something changes. There are no webhooks and no "
               "what-changed-since-yesterday filter on any list, so an "
               "integration cannot subscribe to events. There is an audit-log "
               "endpoint that on paper can be paged as a change feed with "
               "before-and-after values, which is the one thing standing between "
               "this and a failing mark here, but it is undocumented outside the "
               "specification file and the run did not exercise it. Plan on "
               "polling, and treat that audit feed as something to prototype "
               "before you depend on it."),
    (4.1, 10, "It is a clean modern REST API that behaves well when you push it "
              "too hard, returning a proper 429 that tells you exactly how long "
              "to wait. Where it will hurt you is production hardening. If a "
              "payment-posting call times out and your script retries it, you get "
              "a duplicate, which the run proved by creating the same property "
              "twice. There is no versioning, so MagicDoor can change the API "
              "underneath you with no notice and no policy saying they will not. "
              "Two people or two automations editing the same record overwrite "
              "each other with no conflict warning. There is no status page, so "
              "when something breaks you cannot tell whether it is you or them. "
              "And the published schemas disagree with themselves about whether a "
              "property id is a number or a string, which is the kind of thing "
              "that generates a client library that quietly corrupts your "
              "identifiers."),
    (3, 5, "Key management itself is good. You can mint as many credentials as "
           "you want, name them, revoke them instantly yourself, and there is a "
           "real staging environment so you can build without risking live data. "
           "But the part that matters most for safe automation does not work. "
           "MagicDoor lets you create a key labelled read-only, and the API "
           "holding your portfolio does not honour that label. The run created a "
           "key restricted to reading audit records and it went on to create a "
           "property and read every tenant. You cannot safely hand a MagicDoor "
           "key to a contractor, a third-party app or an AI agent on the "
           "assumption it can only look. Treat every key you issue as a "
           "full-access admin credential."),
    (1.3, 5, "This is the weakest part of MagicDoor's API, and it is a "
             "documentation problem rather than a capability problem. The API "
             "underneath is large and well built, but MagicDoor publishes nothing "
             "about it: no developer site, no reference, no examples, no "
             "changelog, and no mention of the API in any of their 79 help "
             "articles. Three-quarters of the endpoint descriptions are just the "
             "function name repeated. The one genuinely valuable asset is a "
             "complete machine-readable specification covering every endpoint, "
             "which is what a coding tool needs to generate a client, but nothing "
             "tells you it exists, it never describes what an error looks like, "
             "and its own server addresses are wrong for most of the services. "
             "Anyone building here should expect to ask MagicDoor directly for "
             "the specification files and base URLs, and to get no warning when "
             "something changes."),
    (15, 15, "Nothing stands between you and the API. It is included on every "
             "plan including the cheapest, MagicDoor explicitly advertises no "
             "gated features, and you can create and revoke your own keys without "
             "talking to anyone. This is the best-scoring category in the "
             "report."),
  ],
  "strengths": [
    "Fully verified in a real sandbox: a property was created, renamed and deleted live",
    "Roughly 1,500 company-facing operations covering essentially the whole product",
    "API access included on every plan, from $1.50 per unit per month on an annual contract",
    "Self-serve key creation and instant self-serve revocation, both verified live",
    "A real staging environment, proven isolated when its key was rejected by production",
    "Rate limiting done properly: a real 429 carrying a machine-readable retry-after",
    "Complete OpenAPI 3.0.4 specifications for 19 services, fetchable without a login",
    "Every response carries a unique trace id, echoed back into error bodies",
    "Full lease lifecycle in the API: activate draft, renewals, move-outs with accept and reject",
    "Validation errors return a proper RFC 9457 body with per-field messages",
  ],
  "watch": [
    "A key created as read-only was not enforced: it created a property and read every tenant",
    "Scopes are ignored by the API holding your portfolio, so every key is effectively full admin",
    "No idempotency: the identical property-create payload sent twice produced two records",
    "No webhooks and no updated-since filter anywhere, so every integration polls",
    "No versioning at all, and no backward-compatibility or deprecation policy",
    "No concurrency control, so two writers silently overwrite each other",
    "No public status page: status.magicdoor.com serves nothing",
    "No published API documentation, and none of the 79 help articles mention it",
    "76% of endpoint descriptions are the function name repeated, with zero worked examples",
    "The specifications' own server addresses are wrong for 14 of the 19 services",
  ],
  "bottom": "MagicDoor has a genuinely capable API hiding behind almost no "
            "documentation. Nearly everything the product does is reachable from "
            "code across roughly 1,500 operations, and it is not just readable: "
            "the run created, renamed and deleted a property live, and you can "
            "post rent charges and payments to a lease ledger, run renewals and "
            "move-outs, and drive maintenance from request through work order to "
            "vendor bill. Access is the easiest of any platform in this category, "
            "included on every plan from $1.50 per unit per month on an annual "
            "contract, with self-serve keys and a real staging environment to "
            "build against. The two things you cannot rely on today are "
            "event-driven automation and safe delegation. There are no webhooks "
            "and no what-changed-since filter, so integrations must poll, and the "
            "audit feed that looks like it could fill the gap is undocumented and "
            "untested. There is no idempotency protection, so a retried payment "
            "call will duplicate. Most seriously, the run created an API key "
            "scoped to read-only and it created a property and read every tenant, "
            "so treat every key you issue as a full-access admin credential and "
            "do not hand one to a third-party app or an AI agent expecting it to "
            "be limited. MagicDoor is not evidenced as a bank and does not hold "
            "your money. It is the software and the ledger of record; your funds "
            "sit in your own trust and operating bank accounts, connected through "
            "Plaid, with card and ACH processing run by Payabli and Stripe. Its "
            "trust accounting is unusually well specified for a platform at this "
            "price, and the API exposes the matching reconciliation, "
            "journal-entry and owner-distribution workflows, though this run "
            "verified the object surface rather than the accounting behaviour "
            "itself. The 73 reflects a strong, buildable product surface held "
            "back by an operability and documentation gap rather than by missing "
            "features: enforce the key scopes that already exist, add webhooks "
            "and idempotency, publish a developer reference, and this would be "
            "among the better property management APIs available. Until then, "
            "plan on asking MagicDoor directly for the specification files and "
            "base URLs, budget for polling, and keep your keys tightly held.",
},

"Process Street": {
  "score": 73, "grade": "C",
  "meta": {"run": "Aug 31, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Fully verified, controlled live", "raw": "36.25 / 50"},
  # Four entries are Fully verified (Column, Property Meld, Aptly, this one) and
  # several were graded three times, so neither is a distinguishing claim. What
  # IS unique: all eight battery steps run against a LIVE account. Column also
  # ran all eight, but in a sandbox.
  # The note below is not optional colour: the report leaves one disagreement
  # unresolved that moves the letter grade, so publishing 73 without it would
  # present a contested number as settled.
  "note": "Graded three independent times against the same frozen evidence. The "
          "three unreconciled totals were 75, 72 and 70, and the published 73 is "
          "not their average: it is recomputed from the check-level marks after "
          "each disagreement was resolved against the evidence. 21 of 26 "
          "applicable checks were unanimous. One disagreement is left unresolved "
          "and it moves the grade: on change notification, a strict reading of the "
          "scoring band gives 69 (D+) instead of 73 (C). This is also the only "
          "result here graded Fully verified on all eight live-test steps against a "
          "live account, including "
          "real writes and an observed webhook delivery, with nothing graded from "
          "documentation alone.",
  "cats": [
    (13.1, 15, "The strongest part of the API. Everything the product does, the "
               "API can do: start a checklist, tick tasks off, write form answers, "
               "assign people, build and publish templates, manage data sets. The "
               "writes were proven on a live account rather than taken from the "
               "docs. The weak spot is being told when things change. You get an "
               "event when a run starts, when a task is ticked, and when a run "
               "finishes, and nothing else. There is no changed-since filter "
               "anywhere, so anything outside those events means re-reading the "
               "whole list and comparing it yourself."),
    (5.0, 10, "The weakest half of the API, and the reason the grade sits where it "
              "does. The shape is fine: clean REST, sensible pagination with a "
              "documented sort order, and rate-limit headers that tell you exactly "
              "when to back off. Three things will cost you real engineering time. "
              "Retry safety is broken: the documentation promises that sending the "
              "same start-this-checklist request twice will not duplicate it, and "
              "in live testing it created two runs. The form-field data is loosely "
              "typed in both directions, and the docs describe the read format "
              "incorrectly. And there is no version check, so two systems writing "
              "the same run will silently overwrite each other."),
    (3.1, 5, "The category with real operational risk. Outside Enterprise, every "
             "API key is a full organization administrator. There is no read-only "
             "key and no way to limit a key to one workflow or folder, so any key "
             "you issue could delete every workflow in the account. You do get two "
             "real controls: you can hold several separate keys, and you can revoke "
             "any one of them instantly yourself. Treat every key as a master "
             "password and give each integration its own."),
    (3.8, 5, "A genuine strength. The full machine-readable spec is public and "
             "free, no login and no sales call, so an AI coding tool can consume "
             "the whole API in one file. Process Street also runs its own MCP "
             "server, which means Claude can drive the account directly without you "
             "writing an integration at all. That is unusual and genuinely "
             "valuable. Cautions: many write endpoints have no worked example, the "
             "AI-specific files are only link indexes, and the overview contains at "
             "least two statements that live testing disproved."),
    (11.3, 15, "Getting in the door is easy and free. You create keys yourself, and "
               "the whole API works on the entry plan. The published plan matrix lists "
               "50 API calls a month on Startup, which would not support real "
               "automation. During this run about 90 calls went through on a "
               "Startup account with no payment-required error, so that cap was "
               "not enforced on that one organization; the run does not establish "
               "how it is applied generally. Confirm your own quota before building "
               "anything business critical, and note that scoped keys are "
               "Enterprise only."),
  ],
  "strengths": [
    "All eight live-test steps run against a live account, writes and a real webhook delivery included",
    "Graded three independent times, every disagreement resolved against the evidence",
    "Full OpenAPI 3.1 spec, public and free, no login required",
    "A first-party MCP server, so Claude can drive the account directly",
    "API access included on every plan, with self-serve keys",
  ],
  "watch": [
    "Documented duplicate prevention does not work: the same request created two runs",
    "Every API key is a full organization admin outside Enterprise",
    "Form-field data is loosely typed, and the docs describe the read format wrongly",
    "No changed-since filter anywhere, so no incremental sync",
    "Webhooks carry no payload signature of any kind",
  ],
  "bottom": "Process Street's API can do essentially everything the product can do, "
            "and the writes were proven on a live account rather than taken on "
            "trust. The documentation is a real strength: the complete "
            "machine-readable spec is public and free, and Process Street runs its "
            "own MCP server, so Claude can drive an account with very little custom "
            "code. Three things should shape how you use it. Retry safety is broken, "
            "so build your own duplicate guard. The documentation is wrong in places "
            "that matter, so build against observed behaviour and test each endpoint "
            "yourself. And outside Enterprise every key is a full organization "
            "administrator, so give each integration its own key and revoke "
            "precisely. It is not a PMS, a bank, or a trust accounting system. It is "
            "the procedure layer that runs on top of whatever holds your properties, "
            "leases and money, and it does have a genuine property management "
            "offering, though that comes from templates rather than any "
            "property-specific objects in the API.",
},

"Rent Manager": {
  "score": 64, "grade": "D",
  "meta": {"run": "Sep 7, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Baseline verified", "raw": "32.00 / 50"},
  # Carries two integrity disclosures the graders volunteered. Both are about
  # the process rather than about Rent Manager, and both are published because
  # a run that hides its own near-misses is worth less than one that does not.
  "note": "Graded three independent times, scoring 66, 64 and 60, unanimous on "
          "20 of the 27 checks and reconciled to 64. Every contested variant "
          "lands between 63 and 66, and all of them are a D: the letter is the "
          "robust finding, the exact integer is not. Two disclosures the graders "
          "made on their own initiative belong on the record. First, a withdrawn "
          "citation: the first run marked service-status transparency a pass and "
          "cited a vendor status page with specific contents, but that page was "
          "never actually retrieved. The URL had surfaced in a search result and "
          "was carried into the evidence in error. The two independent graders "
          "caught it, the source was withdrawn, and the check now stands as "
          "unverified rather than credited. Second, a contaminated packet: the "
          "evidence handed to the two independent graders ended with the first "
          "run's own score. Both spotted it unprompted, said they were treating "
          "it as non-evidence, and then scored four and six points below that "
          "run anyway. The line was removed and the incident disclosed rather "
          "than quietly fixed.",
  "cats": [
    (13.1, 15, "The strongest part of the API by a wide margin, and genuinely "
               "strong. Everything a property management business runs on is "
               "reachable: properties, units, leases, tenants, the lease ledger, "
               "the general ledger, owners, work orders, prospects, even HOA "
               "violations and utility billing. It is not a read-only window "
               "either. The documentation is consistent that you can create and "
               "update records and drive real workflows like lease renewals. The "
               "one gap is knowing when something changed. Webhooks exist, but "
               "nothing in the available documentation says which events they "
               "cover, so in practice you poll. That works well here, because "
               "date filters are honoured and you can pull 5,000 records a call."),
    (5.0, 10, "The plumbing is decent but leaky in ways that cost developer time. "
              "Pagination and rate limiting are handled well: you can pull a "
              "whole database efficiently and the server tells you exactly how "
              "much budget is left. But you cannot sort results at all. One sort "
              "parameter is silently ignored and the other throws an error for "
              "every value tried. Errors come back in four different formats with "
              "no stable error code, and no response carries a request id, so a "
              "support call about a failed request has no reference number to "
              "quote. Webhooks have no way to sign payloads, so whatever receives "
              "them cannot verify the message genuinely came from Rent Manager."),
    (4.5, 5, "The API's best category and a real strength for anyone nervous "
             "about handing access to an outside developer or an AI agent. You "
             "can create a dedicated user, tick read-only, restrict it to "
             "specific properties, property groups, locations and bank accounts, "
             "and hand that over knowing it cannot write anything. The run proved "
             "it live: the read-only user was refused on reconciliations and "
             "webhooks, exactly as intended. You can revoke it yourself in "
             "seconds by changing the password or unticking Active, with no call "
             "to Rent Manager. The one real gap is that a proper test environment "
             "costs money every month, so most operators develop against live "
             "data."),
    (1.9, 5, "Where Rent Manager scores worst, and it has a direct cash cost. The "
             "good reference material is locked behind a customer login, so a "
             "developer you hire cannot read the documentation until you have "
             "given them a login, and AI coding tools cannot read it at all. That "
             "matters a great deal if you plan to build with an AI assistant. "
             "Worse, the two guides you can download are wrong about things that "
             "will silently break working code: following the published example "
             "for pulling a tenant's addresses returns an empty list rather than "
             "an error, which looks exactly like 'this tenant has no address'. "
             "That was found by testing, not by reading. Budget for a developer "
             "discovering these by trial and error."),
    (7.5, 15, "Two very different answers. Once you are paying for API access, "
              "getting a credential is genuinely easy and entirely in your hands, "
              "with no ticket, no waiting and no Rent Manager involvement, which "
              "is better than many competitors. But getting to that point means "
              "buying the API as an add-on at a price you can only learn by "
              "calling a salesperson. For a hundred-property operator deciding "
              "whether to build automation, that unpriced gate is a real barrier, "
              "and it is why this category, worth the same 15 points as "
              "functional coverage, costs the overall score so heavily."),
  ],
  "strengths": [
    "Reaches essentially everything the business runs on, down to HOA violations and utility billing",
    "Writes as well as reads, including real workflows like lease renewals",
    "Read-only users restricted to named properties, property groups, locations and bank accounts",
    "That restriction proven live: the read-only user was refused on reconciliations and webhooks",
    "Revocable by you in seconds, with no call to the vendor",
    "Pagination and rate limiting done properly, 5,000 records a call with the remaining budget reported",
    "Date filters are honoured, so polling for changes works well",
  ],
  "watch": [
    "API access is a separately purchased add-on at a price only a salesperson will quote",
    "The good reference sits behind a customer login, so AI coding tools cannot read it at all",
    "Two downloadable guides are wrong in ways that break working code silently, not loudly",
    "Sorting does not work through either documented parameter",
    "No request id on any response, so a support call has no reference number",
    "Webhooks cannot be cryptographically verified",
    "No documented list of webhook events, so you poll rather than subscribe",
    "Errors arrive in four different formats with no stable machine code",
    "A real test environment costs money monthly, so most operators develop against live data",
    "Service-status transparency could not be verified either way",
  ],
  "bottom": "Rent Manager's API reaches essentially everything a property "
            "management business runs on, and the live test pulled hundreds of "
            "properties, units and leases plus twenty thousand charges cleanly. "
            "It lets you write as well as read, so real automation is genuinely "
            "buildable on it. Its standout strength is safety: you can create a "
            "read-only user locked to specific properties, locations and bank "
            "accounts, hand it to a developer or an AI agent, and switch it off "
            "yourself in seconds, which is exactly what happened during this "
            "evaluation. The score is dragged down by two things that have "
            "nothing to do with what the API can do. First, documentation: the "
            "good reference is behind a customer login where no AI coding tool "
            "can reach it, and the two guides you can actually download are wrong "
            "about details that break working code silently rather than loudly. "
            "Second, cost: API access is a separately purchased add-on at a price "
            "only a salesperson will tell you, and that single fact costs 7.5 of "
            "the 15 points in the accessibility category. Add the smaller "
            "operational gaps, no working sort, no request id to quote to "
            "support, and webhooks that cannot be cryptographically verified, and "
            "a solid, capable API lands at 64. Practically: if you are already "
            "paying for API access, build on it, plan to poll for changes rather "
            "than rely on webhooks, and budget developer hours for discovering "
            "documentation errors by testing. If you are not yet paying for it, "
            "the number to weigh against the quote is not this score but what the "
            "automation would save you. Rent Manager is not a bank and holds none "
            "of your funds. It does document real trust and security-deposit "
            "constructs, which is more than most software in this category, but "
            "you still need your own bank, your own payment processor, and your "
            "own hosting for anything you build. This grades the API's "
            "buildability, not Rent Manager as a product.",
},

"Quo": {
  "score": 83, "grade": "B",
  "meta": {"run": "Sep 8, 2026", "method": "1.1", "model": "Claude Opus 4.8",
           "tier": "Baseline verified, controlled live", "raw": "41.67 / 50"},
  # Listed as OpenPhone until the Sep 2026 rebrand. The API moved with it:
  # api.quo.com, a Quo-Api-Version header, docs on quo.com. The S3 bucket the
  # spec is served from is still openphone-public-api-prod, which is how the
  # two are tied together in the evidence.
  "note": "Listed here as OpenPhone until the September 2026 rebrand to Quo. "
          "The API moved with the name: the host is api.quo.com, the required "
          "version header is Quo-Api-Version, and the documentation now sits on "
          "quo.com. Graded three independent times, one orchestrator and two "
          "blind graders, landing at 84, 82 and 81 before reconciliation with 23 "
          "of the 26 applicable marks identical. The published 83 is recomputed "
          "from the reconciled marks rather than averaged. One residual "
          "sensitivity is worth knowing because it is large and all three runs "
          "flagged it independently: AI call summaries and transcripts sit behind "
          "the Business and Scale plans. Read literally, that is commercial "
          "gating of API capability and the check is a partial, which is what is "
          "published. Read instead as ordinary product-feature pricing that "
          "happens to be visible through the API, the check becomes a pass, "
          "Accessibility goes to 15 out of 15, and the score is 91 (A-). The "
          "published result holds the stricter reading.",
  "cats": [
    (15.0, 15, "For its domain, business phone and SMS, this API is genuinely "
               "complete. You can sync tenant, owner and vendor contacts both "
               "ways, send and receive texts, pull call logs with AI transcripts "
               "and summaries, manage conversations and tasks, and get real-time "
               "events. Contact and task writes were exercised live, created and "
               "then deleted, with cleanup verified. The main gaps are richness "
               "rather than reach: no outbound call initiation through the API, "
               "and no MMS in the current version."),
    (7.9, 10, "A modern, well-instrumented API that code and AI agents can run in "
              "production: predictable types, actionable errors carrying a trace "
              "id you can quote to support, real rate-limit headers, clean cursor "
              "pagination, a genuine versioning contract with a retirement "
              "window, and strong webhook security with HMAC signatures and a "
              "documented eight-attempt retry schedule. Two things to engineer "
              "around. There is no idempotency key, and the vendor's own error "
              "guide warns that a retried message send can repeat its effect, so "
              "you must dedupe consequential retries yourself. And there is no "
              "bulk export path, with message and call lists scoped to a single "
              "conversation rather than the whole dataset."),
    (2.5, 5, "The weakest area by a distance. Every key is an admin-equivalent, "
             "full-access credential, described in the vendor's own documentation "
             "as having the same reach as an admin. You cannot mint a read-only "
             "key or scope one to particular resources or actions, which matters "
             "a great deal if you are handing a key to an AI agent or an outside "
             "tool. Your only real controls are issuing a separate key per "
             "integration and revoking fast, both of which are self-serve and "
             "take effect immediately. Treat every key like an admin password."),
    (5.0, 5, "Full marks, and about as good as this gets for building, including "
             "with AI. The public reference is complete and needs no "
             "reverse-engineering, there are published OpenAPI 3.1 specs for both "
             "versions, an official MCP server, an llms.txt and llms-full.txt "
             "plus per-endpoint markdown and a downloadable docs bundle, and a "
             "dated changelog running through September 2026 with an RSS feed. "
             "Hand a coding agent the spec and the llms file and it can build "
             "against this correctly."),
    (11.3, 15, "You can get in the door on the cheapest paid plan and turn the API "
               "on yourself in about a minute, with no sales call, ticket or "
               "approval step. The core API and the MCP connector are included on "
               "all three plans. Two things to budget for: SMS is billed per "
               "segment from a prepaid credit balance, and AI call summaries and "
               "transcripts require a Business or Scale plan. An active paid "
               "subscription is required for any API access at all."),
  ],
  "strengths": [
    "Complete coverage of its own domain: contacts, messages, calls, conversations, tasks, webhooks",
    "Contact and task writes exercised live, created then deleted, with cleanup verified",
    "Webhooks with HMAC signatures, a documented 8-attempt retry schedule and replay protection",
    "A real versioning contract: dated version header, breaking-change policy, retirement window",
    "Published OpenAPI 3.1 specs, an official MCP server, llms.txt and a downloadable docs bundle",
    "Rate limiting that tells you where you stand, with machine-readable headers verified live",
    "A trace id on errors that the documentation says support can look up directly",
    "Self-serve keys on the entry-level paid plan, with revocation that takes effect immediately",
  ],
  "watch": [
    "Every key is full workspace access: no read-only option and no scoping of any kind",
    "No idempotency key, and the vendor's own guide warns a retried send can repeat its effect",
    "No bulk export, and message and call lists are scoped to one conversation at a time",
    "Contacts have no updated-since filter, so incremental sync does not reach them",
    "No optimistic concurrency: tasks carry a revision field but nothing accepts it on write",
    "Error codes vary across endpoints, so there is no single stable machine code to match on",
    "AI call summaries and transcripts need a Business or Scale plan",
    "An active paid subscription is required before any API access at all",
    "No sandbox or separate test environment",
    "No outbound call initiation and no MMS in the current version",
  ],
  "bottom": "Quo, formerly OpenPhone, is a general-purpose business phone system "
            "with an unusually good, modern API. It is not a property management "
            "platform, not a bank, and it holds no funds. Today you can build a "
            "lot on it: two-way contact sync for tenants, owners and vendors, "
            "automated SMS with receipt through signed webhooks, call logs with "
            "AI transcripts and summaries, conversation triage, and task "
            "tracking. All of that was verified live here except message send, "
            "which was excluded from testing because it would text real people. "
            "The API's real strengths are developer and agent readiness: clean "
            "REST, strong typing, actionable errors with trace ids, real "
            "versioning, first-class webhooks, and an OpenAPI spec alongside an "
            "MCP server. Its real weaknesses are access control, where every key "
            "is full-access with no read-only or scoped option, which matters if "
            "you hand a key to an AI agent, and the absence of both idempotency "
            "keys and a bulk export path. Read the score for what it measures. "
            "This grades the API, not the product. As a tool, Quo is the "
            "communications layer of a property management stack, and you would "
            "still run a separate PMS, accounting system and trust accounting "
            "alongside it.",
},

"Zoom": {
  "score": 83, "grade": "B",
  "meta": {"run": "Sep 8, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Baseline verified", "raw": "41.25 / 50"},
  # Listed on the board as "Zoom Phone" before this run. The report grades the
  # whole Zoom REST API v2, not the Phone product, and states that all Phone
  # testing was read-only. Publishing it under the old name would have said the
  # Phone API scored 83 when that is not what was measured.
  "note": "Graded as the Zoom REST API v2 as a whole, not as the Phone product "
          "alone, which is why this row is named Zoom rather than Zoom Phone. "
          "The run is honest about how much of that surface it actually touched. "
          "Live observation covers Meetings, Users, Cloud Recording and Zoom "
          "Phone; Team Chat, Rooms, Calendar, Whiteboard, Contact Center "
          "operations, Mail, Events and the remaining catalog groups are graded "
          "from documentation. All Phone testing was read-only, with no Phone "
          "write, update or delete performed, even after the credential was "
          "expanded to 497 scopes including destructive ones, because call logs "
          "and recordings are business records and call-queue and device objects "
          "affect live call routing. One battery step was not run: registering a "
          "webhook and observing signed delivery needs an HTTPS receiver the "
          "operator controls, so webhook security is documentation-graded. The "
          "report records no unresolved disagreements but flags one close call "
          "that moves the letter. Structured errors were marked partial; a "
          "second evaluator applying the check's literal wording could "
          "reasonably mark it no, which would give 82 and a B minus. The "
          "published mark holds partial, and the evidence for both readings is "
          "set out in the report so a re-grader can decide without re-running "
          "anything.",
  "cats": [
    (15.0, 15, "Within Zoom's own domain there is essentially nothing you can do "
               "in the web interface that you cannot also do through the API. You "
               "can schedule meetings, change them, cancel them, pull the "
               "attendance list, and fetch the recording and transcript. The "
               "create, update and delete path was confirmed working on a live "
               "account rather than just claimed in a manual. Change notification "
               "is excellent: the meetings event catalogue alone defines 105 "
               "events, so you can be pushed an event the moment a meeting ends "
               "or a recording finishes instead of polling for it."),
    (5.0, 10, "This is where Zoom's API costs you engineering time, and the two "
              "hard failures matter in opposite ways. There is no idempotency, "
              "proven by sending the same schedule-a-meeting call three times and "
              "getting three separate meetings, so any automation that retries "
              "after a timeout must track what it already created or it will "
              "litter your calendar with duplicates. And there is no concurrency "
              "control, so if two automations edit the same meeting the later one "
              "silently wins with no conflict raised. Add a habit of accepting "
              "bad input with a 200, where a mistyped filter value returns a "
              "normal-looking result set rather than an error, and bugs in your "
              "code surface as quietly wrong data rather than loud failures. None "
              "of it is fatal. All of it means more defensive code than a "
              "top-tier API would need."),
    (5, 5, "The strongest part of the API, and exactly the part that matters for "
           "handing work to an AI agent. You can mint a credential that reads "
           "meetings but cannot touch phone, cannot delete users and cannot see "
           "recordings, and Zoom enforces it, which the run confirmed by watching "
           "a call get refused for a missing scope and then succeed once the "
           "scope was granted. The granularity is unusual: Zoom Phone alone "
           "decomposes into 405 separately grantable scopes. You can issue a "
           "separate key per integration and kill any one of them yourself in "
           "seconds. The one gap is that there is no sandbox, which is why the "
           "write testing here had to run against live production data under a "
           "controlled protocol."),
    (5, 5, "An AI coding tool can build against this without you babysitting it. "
           "Zoom publishes a machine-readable Markdown copy of its entire "
           "reference, every endpoint, every field, every example, and an "
           "llms.txt index pointing at it, which is exactly what a coding agent "
           "needs to stop guessing. It also runs its own MCP servers that create, "
           "update and delete meetings directly, verified live rather than "
           "inferred from a server card. The changelog runs to 102 pages on a "
           "weekly cadence with breaking changes tagged as such."),
    (11.3, 15, "You can be building today, with no gatekeeper and no procurement "
               "call: the operator created a server-to-server app, picked scopes "
               "and had working credentials inside the session. The catch is not "
               "the API, it is the licence behind it. The endpoints a property "
               "manager would want most, cloud recordings and their transcripts, "
               "return nothing unless you are paying for cloud recording, and "
               "Phone endpoints do nothing without Phone licences assigned. "
               "Webinar endpoints need Pro or higher with the add-on. Check what "
               "you are licensed for before you scope a build."),
  ],
  "strengths": [
    "Everything the product does, the API does: create, update, delete and read confirmed on a live account",
    "105 documented meeting events, so you are pushed changes rather than polling for them",
    "Scopes that separate read from write per operation, and are actually enforced",
    "Unusually fine granularity: Zoom Phone alone is 405 separately grantable scopes",
    "A machine-readable Markdown twin of the entire reference, indexed by llms.txt",
    "First-party MCP servers that create, update and delete meetings, probed live",
    "Self-serve credentials with 30-day secret overlap and an immediate-revocation endpoint",
    "A 102-page changelog on a weekly cadence, with breaking changes tagged",
  ],
  "watch": [
    "No idempotency: three identical scheduling calls produced three separate meetings",
    "No concurrency control, so two automations editing one meeting silently overwrite each other",
    "Invalid input is accepted with a 200 on five endpoints, including a malformed date filter",
    "The machine error code is not stable: one endpoint returns the HTTP status echoed back",
    "No Retry-After header on rate limiting, and no remaining or limit headers",
    "Pagination signals vary by endpoint, and one returns neither a total nor a page count",
    "No published uptime percentage or SLA, only an incident history",
    "No sandbox, so testing happens against live production data",
    "Cloud recordings, transcripts, webinars and Phone all need the right paid licence",
    "The request id on every response is undocumented as a response header",
  ],
  "bottom": "Zoom's API is a solid, genuinely buildable B, and its strengths sit "
            "exactly where an operator automating with AI would want them: you "
            "can create a scoped, read-only key in minutes without talking to "
            "anyone, Zoom enforces those scopes properly, and the entire "
            "reference is published in a machine-readable form an AI coding tool "
            "can consume without guessing. Zoom even runs its own MCP servers "
            "that create and update meetings directly. Everything the product "
            "does, the API does too. What holds it to a B is production plumbing "
            "rather than features. There is no idempotency, proven by sending the "
            "identical scheduling request three times and getting three meetings, "
            "and no concurrency control, so retry-safe multi-writer automation is "
            "your job rather than Zoom's. The API also tends to accept bad input "
            "with a cheerful 200 instead of an error, which turns your bugs into "
            "quietly wrong data. Budget for defensive code and a record of what "
            "you have already created. The more important caveat is fit rather "
            "than quality. Zoom is general-purpose, not a property management "
            "system, and nothing in its 64 API groups knows what a property, "
            "unit, lease, tenant or owner is. It is not a bank, holds no client "
            "funds, and documents no trust, security-deposit or escrow workflow, "
            "so a high API score here says nothing about its suitability for any "
            "of that. Its real role is the conversation layer: owner calls, "
            "tenant meetings and recorded walkthroughs, with the attendance "
            "record and transcript pulled out automatically and filed against the "
            "right property in the PMS or CRM you still need alongside it.",
},

"Rentvine": {
  "score": 69, "grade": "D+",
  "meta": {"run": "Sep 2, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Baseline verified", "raw": "34.38 / 50"},
  # The widest category split on the board: 15/15 on access and 5/5 on access
  # control, against 2.5/10 on design and reliability. The report is explicit
  # that the grade measures engineering discipline, not the product.
  "note": "Graded three independent times. The runs scored 70, 70 and 69 and "
          "agreed on 24 of the 27 checks, including every check in four of the "
          "five categories. All three disagreements sat in Design and "
          "Reliability, all three were resolved against the frozen evidence "
          "rather than averaged, and all three moved the score down. The "
          "reconciled 69 matches the strictest run exactly. Two things about the "
          "evidence. Writes were tested live but only on one throwaway inventory "
          "record, created, updated and deleted with cleanup verified; the "
          "money-moving writes, posting a charge or a payment to a real trust "
          "ledger, were graded from documentation because the protocol forbids "
          "running them. And two checks in Functional Coverage cleared their "
          "threshold by about a point: object coverage scored 85.5% against an "
          "85% bar. The report records that a defensible stricter reading lands "
          "near 65 (D), and that one evaluator's alternative view of the ledger "
          "void question lands near 76 (C). The honest band is roughly 65 to 76.",
  "cats": [
    (9.4, 15, "The strongest part of the API and the reason it is worth building "
              "on. Essentially everything your business runs on is reachable: "
              "properties, units, leases, tenants, owners, work orders, bills, "
              "screening, and the full trust ledger, and most of it can be "
              "created and changed, not just read. Three gaps matter. The API can "
              "post money to a lease but cannot take it back: there is no way to "
              "void or reverse a charge or payment, even though Rentvine can void "
              "a bill or a deposit. You cannot post a journal entry or add a "
              "general-ledger account, so accounting corrections stay manual. And "
              "change notifications are lopsided, firing for properties, units, "
              "leases and work orders but never when money moves."),
    (2.5, 10, "This is where the API is weakest, and it is the part that decides "
              "how much maintenance your automations need. Paging through big "
              "lists works properly, and four export endpoints let you pull "
              "leases, properties, units and applications and then fetch only "
              "what changed. The problems are the unglamorous kind that cause 2am "
              "failures. Every number and yes-or-no value arrives as text, and "
              "Rentvine's own published blueprint says some of them are numbers, "
              "so code generated from it misreads your core records. Failures "
              "come back in five different formats, one of them a bare sentence "
              "and one a blank server error, and a missing property returns the "
              "wrong kind of error. No rate limit is published. Nothing stops a "
              "retried charge from posting twice, or two of your tools from "
              "silently overwriting each other on the same lease. There is no "
              "version contract and no status page."),
    (5, 5, "Full marks, and genuinely good news for anyone pointing an AI agent at "
           "their data. You can create a separate key for every tool you connect, "
           "give each one only the permissions it actually needs including "
           "view-only, and restrict it to part of your portfolio. The permissions "
           "are specific enough that Rentvine's own documentation names which one "
           "each operation needs, right down to Add Charge. If a vendor "
           "relationship ends or a key leaks, you regenerate the secret or delete "
           "the key yourself in seconds. The one real absence is a practice "
           "environment: there is no sandbox, so any testing happens in your live "
           "account."),
    (2.5, 5, "The documentation is better than most property management software "
             "offers and it is completely public, with no login and no sales "
             "call, and each endpoint explains what it is for and which "
             "permission it needs. But it is not something to hand an AI coding "
             "tool and trust blindly. Parts of the API are missing from it "
             "entirely: bank accounts work but are undocumented, and webhooks are "
             "described only in the customer help articles. Some of what it says "
             "is wrong, including 26 endpoints it points developers at that do "
             "not exist. Expect a developer or an AI assistant to get roughly 80% "
             "of the way from the docs and to discover the rest by testing "
             "against your live account."),
    (15, 15, "Full marks, and this is the check most property management vendors "
             "fail. You are already paying for the API. It is in the one plan at "
             "no extra cost, with no premium tier to unlock and no integration "
             "fee, and you can issue your own key in about two minutes without "
             "asking anyone. For an operator who wants to build their own tools, "
             "getting in the door immediately and at no marginal cost is worth a "
             "great deal."),
  ],
  "strengths": [
    "One plan with the API included, and a self-serve key in about two minutes",
    "Action-level key permissions, including view-only, restrictable to part of your portfolio",
    "The full trust ledger is reachable, alongside properties, units, leases, tenants, owners and work orders",
    "A public OpenAPI 3.1 spec with no login, naming the permission each operation requires",
    "Pagination that works, with eight populated headers and live-verified page traversal",
    "Four export endpoints with an updated-since filter, live-verified",
    "A first-party MCP server included in the plan, though still in beta and read-only",
  ],
  "watch": [
    "The API can post a charge or payment to a lease but cannot void or reverse one",
    "No journal-entry posting and no chart-of-accounts writes, so corrections stay manual",
    "No idempotency anywhere, so a retried charge can post twice to a real trust ledger",
    "Numbers and booleans return as text, and the published spec declares some of them numbers",
    "Five error formats, including one unparseable and one empty server error",
    "No published rate limit and no rate-limit headers of any kind",
    "No concurrency control, so two tools can silently overwrite each other on the same lease",
    "No API version contract, and the terms allow changes at any time without notice",
    "No status page: status.rentvine.com is an application portal, not an availability signal",
    "Webhooks cover four object types and nothing on the money side",
  ],
  "bottom": "Rentvine's API is genuinely open in the way that matters most: it is "
            "included in the one plan at no extra cost, you can issue your own key "
            "in two minutes without a sales call, and the permission controls are "
            "excellent, with a separate least-privilege key for every tool or AI "
            "agent, revocable in seconds. Its functional reach is real too. "
            "Properties, units, leases, tenants, owners, work orders, bills, "
            "screening and the full trust ledger are all reachable, and most of it "
            "is changeable. What you can build today is substantial: nightly "
            "portfolio syncs, custom dashboards and reporting, renewal and "
            "delinquency tracking, maintenance automation, and AI assistants that "
            "read your live data. What you cannot build safely today is anything "
            "that posts money unattended. The API will post a charge or payment to "
            "a lease but offers no way to void or reverse one, no protection "
            "against a retried request posting twice, and no journal-entry posting "
            "for corrections. That work belongs in the web application with a "
            "human. The score is held down not by what the API can do but by the "
            "guarantees it does not make: text-typed numbers that contradict the "
            "published schema, five error formats including two that cannot be "
            "parsed, no published rate limit, no way to stop two tools overwriting "
            "each other, no export or change filter for work orders and bills, no "
            "version contract, and no status page. Integrations here need more "
            "babysitting than the feature list suggests. Rentvine is a "
            "property-management system of record with documented trust-accounting "
            "workflows, and it is not a bank: it accounts for money held in trust "
            "accounts you open in your own name at your own institution, so you "
            "still need that bank, a payment processor, and the web application "
            "for corrections the API cannot make. A D+ is a grade for API "
            "engineering discipline, not a verdict on the product. On openness and "
            "cost of entry, where most competitors fail outright, Rentvine scores "
            "full marks.",
},

"RingCentral": {
  "score": 93, "grade": "A",
  "meta": {"run": "Sep 1, 2026", "method": "1.1", "model": "Claude Opus 4.8",
           "tier": "Baseline verified", "raw": "46.67 / 50"},
  # No cross-category caveat here. The table groups by software type, so this is
  # read against the other phone systems, which is the whole reason the grouping
  # exists. A note explaining that would only undercut the score.
  "note": "Graded three "
          "independent times, and all three runs landed on 93. 25 of the 27 "
          "checks were unanimous, and the two that split sat in the same category "
          "and offset each other exactly, so the total is 93 under either "
          "resolution. Read paths were tested live on a production account with a "
          "read-only key; the write paths are graded from documentation, because "
          "the key supplied could not write. A sandbox key would lift those to "
          "fully verified.",
  "cats": [
    (15, 15, "A perfect score. You can pull essentially all of your "
             "communications data, calls, texts, voicemail and the directory, "
             "and act on it programmatically by sending texts and placing or "
             "controlling calls. Real-time events arrive by webhook, and there is "
             "dedicated incremental sync for call logs and messages. The write "
             "actions are well documented but were not exercised live here, "
             "because the key supplied was read-only."),
    (7.9, 10, "Predictable and production-grade: clean REST, structured errors "
              "carrying a stable machine code, clear rate-limit and request-id "
              "headers, real pagination, and proper incremental sync. Two gaps "
              "matter if you automate messaging. There are no idempotency keys, "
              "so guard your own retries or a text can send twice. And there is "
              "no optimistic concurrency: the API does return a conflict on "
              "competing writes, but nothing stops a lost update."),
    (5, 5, "A perfect score, and about as safe as it gets to hand to an app or an "
           "AI agent. You can issue a read-only, narrowly scoped key, which is "
           "exactly what this run used, run a separate key per integration, test "
           "against a real sandbox with its own isolated data, and revoke access "
           "instantly."),
    (3.8, 5, "Strong and build-ready, with a published OpenAPI spec and "
             "maintained SDKs in every common language. Two weak spots: there is "
             "no llms.txt for AI retrieval, so an AI tool consumes the spec "
             "instead, and the central changelog's newest entry is from April "
             "2022. Confirm current behaviour against the live reference rather "
             "than the changelog."),
    (15, 15, "Full marks. A free developer account, self-issued keys, a sandbox "
             "included, and API access bundled with a normal subscription. No "
             "premium tier to unlock and no sales call."),
  ],
  "strengths": [
    "An A grade, on 25 of 27 checks unanimous across three independent runs",
    "Read-only and finely scoped keys, proven on the key used for this run",
    "A real sandbox with its own accounts and isolated data",
    "OpenAPI spec plus maintained SDKs in eight languages",
    "Dedicated incremental sync for call logs and messages",
  ],
  "watch": [
    "No idempotency keys, so a retried text or call can send twice",
    "No optimistic concurrency, so two writers can overwrite each other",
    "The central changelog has not been updated since April 2022",
    "No llms.txt, so AI tools fall back to the OpenAPI spec",
    "High-volume SMS needs separate A2P registration and entitlement",
  ],
  "bottom": "RingCentral's API is excellent to build on: modern REST with an "
            "OpenAPI spec and SDKs in every common language, granular read-only "
            "and scoped keys, a real sandbox, structured errors, rate-limit and "
            "request-id headers, proper pagination and incremental sync, and "
            "self-serve free access. For a property manager this is the "
            "communications layer. You can log every tenant, owner and vendor "
            "call and text, send SMS reminders, build click-to-call and "
            "screen-pop, and get real-time webhooks. It is not a PMS, an "
            "accounting system, or a trust-accounting system, and it holds no "
            "funds. Property management is not a documented use case, only a "
            "general fit. The main engineering cautions are the missing "
            "idempotency keys and the lack of lost-update protection, so protect "
            "your own retries of anything that sends a message or moves money, "
            "and the stale changelog, so verify against the live reference.",
},

"Showdigs": {
  "score": 54, "grade": "F",
  "meta": {"run": "Sep 10, 2026", "method": "1.1", "model": "Claude Opus 4.8",
           "tier": "Baseline verified", "raw": "27.08 / 50"},
  # No marks at all in Access Control, which is what carries the F. That whole
  # category rests on the operator describing a login-gated settings page rather
  # than on a screenshot, and the report says so plainly and offers to revise if
  # a control was missed.
  "note": "Graded three independent times against the same frozen evidence, with "
          "unreconciled totals of 60, 55 and 54. 23 of the 26 applicable checks "
          "were unanimous, and the three that were contested were resolved "
          "against the evidence rather than averaged. The grade is F on the "
          "reconciled marks and on every strict reading; only if all three boundary "
          "calls broke the most generous way at once would it reach a ceiling of "
          "about 61, a D-. Two limits on this run are worth knowing. There "
          "is no sandbox, and the write endpoints either contact real prospects "
          "or publish real listings, so no write was performed and those checks "
          "were graded from documentation. And Access Control was scored from the "
          "operator's own first-party description of a login-gated settings page, "
          "not from a screenshot. The report flags that itself and states it will "
          "be revised if any control was missed, since a single regenerate button "
          "would move one of those four checks.",
  "cats": [
    (7.5, 15, "You can list and read your units and listings, push properties and "
              "listings in, drop prospects into Showdigs' scheduling funnel, "
              "order inspections, and receive webhooks for the prospect, tour and "
              "inspection journey. The real gaps: there is no way to read, book or "
              "cancel a tour through the API, because tours exist only as webhook "
              "events. Inquiries and condition reports are write-only, so you "
              "cannot query them back. There is no endpoint for scheduling or "
              "screening templates. And change notification runs one way only: no "
              "webhook fires when a listing or property changes, which can happen "
              "through a PMS sync rather than your own action, and there is no "
              "updated-since filter to catch it."),
    (3.3, 10, "The API is a clean, modern REST interface with usable errors and "
              "genuinely good pagination, and it does emit rate-limit headers. But "
              "building production automation on it takes defensive engineering. "
              "You have to coerce inconsistently typed fields, since bedrooms "
              "comes back as a string while bathrooms comes back as a number. You "
              "get no request id to hand support. There is no protection against "
              "two writers overwriting each other. Idempotency is not documented, "
              "so a retried write can duplicate. Webhook deliveries carry no "
              "signature and no retry contract. And there is no status page to "
              "watch. Fine for internal tooling, below the bar you would want for "
              "mission-critical, high-volume sync."),
    (0, 5, "This is the weakest area and it carries a real security implication. "
           "You get one powerful token that can do everything the API allows. You "
           "cannot hand a limited or read-only slice to a third-party app or an AI "
           "agent, you cannot issue separate keys per integration, and, most "
           "importantly, if that token leaks there is no self-serve way to revoke "
           "or rotate it. Treat the token as a high-value secret, and if it is "
           "ever exposed, contact Showdigs support immediately. This rests on the "
           "operator's own observation of the settings page rather than a "
           "screenshot, and the report commits to revising it if a control was "
           "missed."),
    (1.3, 5, "A developer can build from the reference, but not smoothly. Every "
             "documented example uses localhost as the base URL, so the real host "
             "is never actually stated and has to be inferred. Both of the "
             "machine-readable files Showdigs advertises are broken: the OpenAPI "
             "spec returns a server error and the Postman collection is missing. "
             "There is no SDK, no MCP server, and no AI-readable documentation "
             "corpus, so there is nothing to generate a client from or feed to a "
             "coding tool. Expect more hand-coding and reverse-engineering than a "
             "well-tooled API requires, and no reliable changelog to watch for "
             "breaking changes."),
    (15, 15, "This is the API's strongest area. If you already have a Showdigs "
             "account, the API is right there: a self-serve token, no upsell, no "
             "gatekeeping. Showdigs sells a single plan at $1.20 per unit per "
             "month with a $120 minimum, and API access is not a paid add-on and "
             "not reserved for a higher tier. Nothing about cost or access stops "
             "you from building today."),
  ],
  "strengths": [
    "A self-serve token from Business Settings, with no sales call and no approval step",
    "One plan at $1.20 per unit per month, with no API upsell and no add-on",
    "A clean REST API with standard verbs and JSON, confirmed live",
    "Genuinely good pagination: a full paginator with totals, verified across pages live",
    "Machine-readable rate-limit headers on every response",
    "Webhooks across the whole inquiry, tour and inspection lifecycle",
    "An example-rich reference covering the core endpoints with worked requests and responses",
    "Full create, read, update and delete on listings, the object the product is built around",
    "Properties and units can be pushed in and kept in sync from your own systems",
    "Condition-report inspections can be ordered and cancelled through the API",
  ],
  "watch": [
    "One all-powerful token, with no read-only or scoped option",
    "No way to issue separate credentials for separate integrations",
    "No self-serve way to rotate or revoke the token if it leaks",
    "Tours are webhook events only: you cannot read, book or cancel one through the API",
    "Inquiries and condition reports are write-only, with no way to query them back",
    "No webhook fires when a listing or property changes, and no updated-since filter catches it",
    "No idempotency, so a retried inquiry can contact a real prospect twice",
    "Both advertised machine-readable files are broken: the spec 500s, the Postman collection 404s",
    "Every documented example uses localhost, so the real base URL is never stated",
    "No request id on any response, and no status page to check when something breaks",
  ],
  "bottom": "Showdigs has a real, first-party REST API that is easy to get into, "
            "with a self-serve token, a single plan and no upsell, and it covers "
            "its core leasing-showing job well. You can sync properties and "
            "listings, push prospects into its self-scheduling funnel, order "
            "condition-report inspections, and receive webhooks across the "
            "inquiry, tour and inspection lifecycle. What you can build today is "
            "solid listing sync and lead and inspection automation with "
            "event-driven notifications. What you cannot build well is anything "
            "that needs to read or manage tours through the API, since they are "
            "webhook-only, anything that needs to query inquiries or inspections "
            "back, or anything running at mission-critical scale. The API lacks "
            "consistent typing, request ids, concurrency control, documented "
            "idempotency, signed and retried webhooks, a status page, and any "
            "working spec or SDK. The most serious limitation is access control: "
            "a single all-powerful token with no read-only or scoped keys and no "
            "self-serve rotation or revocation, so guard it carefully. Showdigs "
            "is not a bank, not a PMS and not a trust-accounting system, and it "
            "does not handle applications, leases or funds. It is a leasing and "
            "showing layer that sits on top of your PMS, which you still need for "
            "the rest. Net: a genuinely useful integration surface for leasing "
            "automation, held to a failing grade by production-hardening and "
            "credential-security gaps. One non-scopable, non-revocable token, thin "
            "operability, one-directional change notification, and no working "
            "specification or SDK.",
},

"ShowMojo": {
  "score": 51, "grade": "F",
  "meta": {"run": "Sep 2, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Baseline verified", "raw": "25.63 / 50"},
  # Widest three-run spread on the board so far: 62 / 51 / 54. The discovering
  # evaluator was the outlier on five of the six splits and generous on every
  # one of them, which the report calls out as its own systematic bias rather
  # than averaging it away.
  "note": "Graded three independent times. The runs scored 62, 51 and 54 before "
          "reconciliation and agreed on 21 of the 27 checks; the six splits were "
          "each resolved against the frozen evidence rather than averaged, "
          "landing on 51. The report records that the discovering evaluator was "
          "the outlier on five of those six and generous in every case. The F "
          "holds across every combination of the unresolved positions, which "
          "move the score only within roughly 50 to 55. Two caveats worth "
          "knowing. The account owner declined live write testing in advance, so "
          "four checks were graded from ShowMojo's documentation rather than "
          "observed, and no write, import or webhook-registration call was made "
          "at any point. And one check is unverified: whether an account can "
          "hold several separately revocable tokens, because that page is behind "
          "a login. Resolved either way, the grade stays F.",
  "cats": [
    (1.9, 15, "You can push listings into ShowMojo from your PMS and pull leasing "
              "activity back out in bulk. Beyond that the API does not let you "
              "operate the product. Every showing action your staff performs all "
              "day, confirm, cancel, reschedule, mark a no-show, is something the "
              "API will tell you happened and will not let you cause. There is "
              "also no way to create or update a lead. And because listings have "
              "no updated-since filter and no webhook of their own, detecting "
              "that a listing changed means re-pulling the whole collection."),
    (6.7, 10, "The strongest category, and the parts that exist are mostly well "
              "built: clean typing that matched live responses field for field, "
              "an honest status page, a request id on every response, and an "
              "export that genuinely honors date ranges. The operational gaps are "
              "what bite in production. No rate limit is documented and 60 rapid "
              "requests returned no rate-limit headers at all, so you cannot tell "
              "what the ceiling is or what happens when you hit it. The main "
              "listings call returns everything in one unbounded response. A "
              "failed authentication hands your code an empty body instead of an "
              "error."),
    (0.8, 5, "The weakest area and the one with real risk attached. There is "
             "exactly one kind of key, it can do everything the API can do "
             "including overwriting your entire listing portfolio, and the "
             "account owner confirmed there is no read-only option. So if you "
             "want to give a contractor, a vendor or an AI agent access to read "
             "your showing data, the only credential you can hand over is one "
             "that can also rewrite your listings. You can generate a fresh token "
             "yourself, but nothing documents that doing so kills the old one."),
    (1.3, 5, "A developer can read the listings and properties documentation and "
             "build against it. Pointing an AI coding assistant at it is another "
             "matter: no OpenAPI spec, no SDK in any language, no MCP server, and "
             "no llms.txt. The endpoint details are client-rendered, so fetching "
             "a documentation page returns prose with the parameter and schema "
             "tables missing, which is exactly how a coding tool reads a page. "
             "The report export, the highest-value data path, publishes no column "
             "documentation at all."),
    (15, 15, "Full marks. Credential creation is self-serve, with no sales call, "
             "support ticket or approval step. The pricing page itemizes every "
             "other add-on, down to per-device hardware fees, and never lists the "
             "API as a tier feature or upsell. This single category accounts for "
             "nearly two-thirds of the points ShowMojo earned."),
  ],
  "strengths": [
    "Self-serve token in settings, on any plan, with no API add-on or upsell",
    "Eight named bulk exports in JSON or CSV, with date filtering that works",
    "A webhook enumerating 120-plus lead and showing events, with a documented retry ladder",
    "Precisely typed listing schema that matched live responses field for field",
    "Public status page with uptime percentages and a real dated incident history",
  ],
  "watch": [
    "One all-powerful token: no read-only option, no scoping, no documented revocation",
    "No API endpoint confirms, cancels, reschedules or no-shows a showing",
    "No way to create or update a lead through the API",
    "Listings ignore page, per_page and every updated-since parameter tested",
    "Webhooks authenticate with a replayable static bearer token, not a signature",
    "No rate limit documented anywhere, and no rate-limit headers returned under load",
    "No OpenAPI spec, no SDK, no MCP server, and no AI-readable documentation",
    "The support knowledge base ShowMojo's own links point to is dead, returning HTTP 402",
  ],
  "bottom": "ShowMojo's API is a one-way street, and you should plan around that. "
            "You can push your listings in and pull your leasing activity back "
            "out, leads, showings, no-shows, pre-screening answers, lockbox "
            "access and performance metrics, all date-filterable in JSON or CSV. "
            "What you cannot do is make ShowMojo act. There is no way to confirm, "
            "cancel or reschedule a showing through the API, and no way to create "
            "or update a lead, so the automations most operators actually want "
            "are not buildable today. What you can build is good reporting, a "
            "warehouse sync, and real-time reaction to leasing events, because "
            "the webhook coverage of showing and prospect activity is genuinely "
            "thorough and the export path works exactly as documented. Two "
            "limitations do most of the damage. Access control: one kind of key, "
            "not scopable, not read-only, able to overwrite your whole listing "
            "portfolio. And listing sync: no updated-since filter, no listing "
            "webhook, no pagination on the listings call, so noticing that a "
            "listing changed means re-pulling everything. Against that, the thing "
            "ShowMojo gets clearly right is access. No sales call, no upgrade, no "
            "approval, and that alone accounts for nearly two-thirds of the "
            "points it earned. Read the score for what it measures. This grades "
            "how buildable the API is for an operator, not whether the product "
            "does its job.",
},

"SimpleVOIP": {
  "score": 67, "grade": "D+",
  "meta": {"run": "Sep 10, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Baseline verified", "raw": "33.33 / 50"},
  # An unusual case: most of the graded API is someone else's engineering.
  # The platform surface is 2600Hz's Kazoo Crossbar API, which
  # SimpleVoIP operates and credentials, so it qualifies as a vendor API, but
  # the design, the reference and the release cadence are 2600Hz's. The report
  # says so at the top and flags it again at each check it touches.
  "note": "Graded three independent times against the same frozen evidence, and "
          "all three runs independently landed on 65 (D). The published number is "
          "67 anyway, because the methodology resolves disagreements against the "
          "evidence rather than averaging totals, and four marks moved once the "
          "packet was rechecked. The runs agreed outright on 17 of the 27 checks. "
          "Six splits remain open and the report publishes each one with its "
          "score effect, the largest being change notification, where the "
          "dissenting reading would give 63 (D). The report also corrects two of "
          "its own first-pass factual errors, on key rotation and on where an "
          "error message actually appears. One structural point shapes the whole "
          "result: the main API here is the 2600Hz Kazoo platform, which "
          "SimpleVoIP runs and issues keys for, so it counts as SimpleVoIP's API, "
          "but the design and documentation belong to 2600Hz. Writes were graded "
          "from documentation because the operator declined live-write testing.",
  "cats": [
    (13.1, 15, "This is the strongest part of the API by a wide margin. "
               "Everything a property manager would want to automate about a "
               "phone system is reachable: you can read who has an extension and "
               "what phone they are on, change where calls go, adjust office "
               "hours, and pull complete call history. Two gaps are worth knowing "
               "before you plan work. Call queues are not enabled on this "
               "cluster, so queue and agent statistics are not available, and the "
               "platform's SMS listing endpoint returns a server error, so text "
               "history has to come from the webhook feed rather than a query. A "
               "third sits on the retention side: nothing lets you delete an "
               "individual voicemail message or call recording through the API, "
               "so a retention policy has to be run by hand."),
    (5.8, 10, "The platform API behaves predictably in the ways that matter most "
              "for unattended automation. Paging through call history works "
              "exactly as documented, you can pull a full dataset as CSV in one "
              "request, incremental sync works, and when something fails you get "
              "a stable error code and a request id you can quote. Three things "
              "will cost you real engineering time. Field types are not "
              "dependable: the same call-record timestamp comes back as text in a "
              "list and as a number when you fetch that record on its own, so "
              "your code has to coerce types rather than trust them. Nothing "
              "prevents a duplicate if a create or an SMS send is retried after a "
              "timeout. And the vendor's own layer is materially weaker than the "
              "platform underneath it: its failures return empty bodies, its "
              "responses carry no request id, and the call-record webhooks it "
              "sets up for customers are unsigned, meaning anyone who learns your "
              "endpoint URL can post fabricated call data to it."),
    (1.3, 5, "This is the weakest category and the one that should shape how you "
             "use the API. You cannot get a read-only key. The credential you "
             "hold can change call routing, delete users and delete devices, so "
             "any script, contractor or AI agent you hand it to has the power to "
             "take your phones down, and nothing in the platform will stop it. "
             "There is one key per account, so you cannot give a vendor its own "
             "revocable credential, and rotating the key to cut off one "
             "integration breaks all of them at once. There is no test "
             "environment, so anything you build is developed against live "
             "phones. The practical mitigations are yours to build: hold the key "
             "in a secret store rather than in code, use a child account's key "
             "rather than the parent's so the blast radius stops at one account, "
             "and put a read-only wrapper of your own in front of anything you do "
             "not fully trust."),
    (1.9, 5, "A developer can build against this, but not quickly and not with an "
             "AI coding assistant doing much of the work. The reference is "
             "detailed and free to read, which is more than many vendors offer, "
             "and pointing a coding tool at the endpoint pages does work. What "
             "you will not get is a specification a tool can consume to generate "
             "a working client, a maintained SDK in any language, or any "
             "AI-oriented documentation format. Budget for reading the reference "
             "by hand, and expect to discover by experiment which documented "
             "endpoints your particular cluster actually serves. The most "
             "consequential gap is that call detail records, the thing you would "
             "most want to pull into reporting, are the least documented object "
             "in the API, so the field list has to be derived from live "
             "responses."),
    (11.3, 15, "You can get in, and there is no evidence you have to buy up a tier "
               "to do it, but you cannot get in today. Both credentials in this "
               "assessment took a named human on the vendor's side and about a "
               "week each. Plan API work around a lead time measured in weeks "
               "rather than an afternoon, and get the credential requested before "
               "you need it. Because pricing is not published at all, confirm in "
               "writing with your account manager that API use carries no charge "
               "on your contract before you build anything that depends on it."),
  ],
  "strengths": [
    "A public status page with incident history and 90-day uptime, plus a published 99.99% SLA",
    "Full call history as CSV in a single request, 501 rows pulled live",
    "Cursor pagination verified live across pages with no overlap and a documented stability rule",
    "Incremental sync works: a modified-since filter narrowed a full user listing live",
    "A request id on every response, in both header and body, including on every deliberate error",
    "Stable machine-readable error codes on the platform API, observed across five failure classes",
    "29 webhook types covering essentially every state change the phone system makes",
    "HMAC-SHA256 webhook signing with a published construction and bounded retries",
    "Extensions, phones, routing, office hours and call history are all reachable from code",
    "No plan tier gates API access, confirmed against the operator's own account",
  ],
  "watch": [
    "No read-only credential: the documented scope mechanism returns 404 on this cluster",
    "One key per account, so two integrations share it and neither can be revoked alone",
    "No sandbox or test environment, so everything is built against live phones",
    "The same call-record timestamp is a string in a list and a number when fetched on its own",
    "No idempotency anywhere, so a retried create or SMS send duplicates",
    "The vendor's own call-record webhooks are unsigned, by its own admission in a help article",
    "The vendor's customer API returns empty error bodies and carries no request id",
    "Both credentials took a project manager and about a week each to obtain",
    "API documentation last updated between 2022 and 2025, while the live cluster is a version ahead",
    "Call detail records, the most useful object here, have no published schema anywhere",
  ],
  "bottom": "You can build real automation on this today, and the useful half of it "
            "is not SimpleVoIP's engineering, it is the 2600Hz platform "
            "underneath, which SimpleVoIP operates and points you at. Through it "
            "you can read your full call history, page and export it reliably, "
            "keep extensions and phones in step with staffing, change call "
            "routing and office hours in code, and subscribe to webhooks covering "
            "essentially every change the phone system makes. SimpleVoIP's own "
            "thin layer on top adds bulk hours changes across many sites and "
            "outbound texting, but is noticeably rougher: empty error bodies, no "
            "request identifiers, and call-record webhooks the vendor confirms "
            "are unauthenticated, so treat anything arriving on that endpoint as "
            "unverified input. The two things that should govern your plans are "
            "access control and lead time. There is no read-only key, no way to "
            "scope a credential to a single action, one key per account, and no "
            "test environment, which together mean any credential you issue can "
            "delete users and re-route calls against live phones. Keep the key in "
            "a secret store, prefer a lower account's key over the parent's, and "
            "put your own read-only wrapper in front of anything you would not "
            "trust with the phone system. Separately, both credentials in this "
            "assessment took a project manager and about a week, so request "
            "access well before you need it and confirm in writing that it "
            "carries no charge, since no pricing is published. This is a phone "
            "system with a usable API, not a system of record. It does not touch "
            "tenant ledgers, deposits or trust accounting. Its "
            "property-management value is as a data source and a control surface "
            "alongside your property management system: call history for "
            "response-time reporting and staff accountability, and routing "
            "changes driven by your own calendar or staffing data rather than by "
            "hand. The 67 reflects excellent functional reach dragged down hard by "
            "weak credential controls, thin machine-readable documentation, and "
            "API documentation that has gone a year or more without an update "
            "while the platform it describes has moved on a full minor version. "
            "Three independent graders working from the same frozen evidence each "
            "arrived at 65 before reconciliation, so treat the grade band rather "
            "than the exact number as the finding.",
},

"Tenant Turner": {
  "score": 51, "grade": "F",
  "meta": {"run": "Sep 1, 2026", "method": "1.1", "model": "Claude Opus 5",
           "tier": "Baseline verified", "raw": "25.42 / 50"},
  # Sits directly under RentEngine in the same category, which is the comparison
  # that matters: 51 against 75 for two leasing tools graded on the same rubric.
  "note": "Graded three independent times. The runs scored 56, 50 and 51 before "
          "reconciliation and agreed on 23 of the 26 applicable checks; the three "
          "splits were each resolved against the evidence rather than averaged, "
          "landing on 51. The F held in all three runs and under every "
          "single-check alternative either independent grader considered. One "
          "detail worth knowing if you are grading a platform yourself: Tenant "
          "Turner's API reference and OpenAPI file sit behind a customer login, "
          "and the run only proceeded because the operator supplied authenticated "
          "access. Without it most of three categories would have been unverified "
          "and the run would have failed the coverage gate outright.",
  "cats": [
    (3.8, 15, "You can read almost everything Tenant Turner knows about your "
              "listings, leads and showings, and you can publish and activate a "
              "listing end to end. What you largely cannot do is change things. "
              "There is no cancelling or rescheduling a showing, no updating a "
              "lead, no writing back showing feedback, and no turning self-access "
              "viewing on or off. Event coverage is genuinely strong, with 21 "
              "signed triggers, but for anything beyond listings you will be "
              "reading Tenant Turner and acting somewhere else."),
    (4.2, 10, "The shape of the API is fine, and the pagination and incremental "
              "filters are well behaved. The problems are the ones that bite in "
              "production. Money-adjacent numbers arrive as strings even though "
              "you write them as numbers, so every rent and deposit needs parsing "
              "and your types will not round-trip. Retrying a failed showing "
              "creation can double-book a prospect, because nothing prevents "
              "duplicates. Nothing tells you what the rate limit is or when you "
              "hit it. And you cannot quote a request id to support."),
    (1.3, 5, "The area with real operational risk. There is one key, it can do "
             "everything your account can do, and you cannot give a contractor, a "
             "vendor or an AI agent a narrower slice. If you hand that key to an "
             "automation and it misbehaves, your only lever is to refresh the key, "
             "which instantly breaks every other integration using it. With no "
             "sandbox either, there is nowhere safe to develop."),
    (1.3, 5, "For the REST endpoints, a developer or coding agent handed the "
             "OpenAPI file can build quickly. Everything around it is thin. The "
             "docs sit behind a login, so a coding tool cannot reach them unaided. "
             "Webhooks, the most useful capability here, have no documentation at "
             "all, so payload shapes must be reverse-engineered. And there is no "
             "changelog, so the first sign something changed will be your "
             "integration breaking."),
    (15, 15, "Full marks. Nothing "
             "stands between you and the API. If you are a customer on any plan "
             "the key is already sitting in your portal, it costs nothing extra, "
             "and you can start building this afternoon."),
  ],
  "strengths": [
    "Free on every plan, with the key already sitting in your portal",
    "21 signed webhook events, enough to keep a CRM current in near real time",
    "Cursor pagination and incremental filters that behave well under test",
    "Full write control over listings, including activate and deactivate",
    "Public status page showing 100% uptime over 90 days",
  ],
  "watch": [
    "One all-powerful key: no read-only option, no scoping, no second key",
    "A showing cannot be cancelled or rescheduled, and a lead cannot be updated",
    "Rent and deposit amounts write as numbers and read back as strings",
    "No documented rate limit, and no idempotency, so a retry can double-book",
    "Webhooks are undocumented, so payload shapes must be reverse-engineered",
  ],
  "bottom": "Tenant Turner has done the hard part of access exactly right: the API "
            "is free, on every plan, and the key is already in your portal. What "
            "you get for that is a solid read surface over your listings, leads "
            "and showings, full write control over listings themselves, and 21 "
            "signed webhook triggers. If your goal is getting your leasing data "
            "out and into something else, you can build that today, though you "
            "will be reverse-engineering the event payloads and correcting the "
            "generated client as you go. What you cannot build is write-back "
            "automation for the things that move fastest: any workflow ending in "
            "'and then change it in Tenant Turner' ends with a person in the "
            "portal instead. Read the score for what it measures. This rates API "
            "buildability, not the product, and Tenant Turner is a leasing tool "
            "that clearly does its job. Treat the API as a very good read-and-"
            "notify feed with a narrow write path for listings.",
},

"Xero": {
  "score": 80, "grade": "B-",
  "meta": {"run": "Aug 27, 2026", "method": "1.1", "model": "Claude Opus 4.8",
           "tier": "Baseline verified", "raw": "39.92 / 50"},
  # C2.8 has now flipped twice on the same run. Both flips were about what the
  # grader could READ, never about Xero. Worth stating, because this is the second
  # report (after RentEngine) marked down for evidence that existed on a page the
  # fetch tool could not render.
  "note": "Three runs scored 80, 80 and 78 and agreed on 25 of the 27 checks. The "
          "check that split was webhook delivery, marked down because no retry "
          "policy could be cited from the frozen evidence. It turns out the policy "
          "is documented: it sits on a JavaScript-rendered page the discovery tool "
          "could not load. Rendering that page in a browser confirmed all three "
          "legs, HMAC signatures, a retry schedule of immediate then every 15 "
          "minutes for 24 hours, and consumer replay guidance. So the check is "
          "finalised yes and the score is 80 (B-). Nothing about Xero changed at "
          "any point; what changed was what the grader could read. One "
          "disagreement stays open, on AI-readable documentation, and it is now "
          "the only check that moves the letter: 80 (B-) if partial, 79 (C+) if "
          "no.",
  "cats": [
    (13.1, 15, "You can read and change the accounting data your business runs on, "
               "post invoices and payments, and update contacts and accounts. What "
               "you cannot do is import bank statements or reconcile through the "
               "API; a partner bank feed or another tool does that. Plan to poll "
               "with the modified-since filter, because webhooks only cover a few "
               "record types."),
    (6.7, 10, "Stable and predictable to run in production. Rate limits, "
              "pagination, request tracing, and idempotency are all solid, and you "
              "can trace any request with support. Watch three things: dates arrive "
              "in two different formats, error shapes are not uniform, and there is "
              "no lost-update protection, so two writers can overwrite each other."),
    (4.5, 5, "A strong point. You can safely give an app or an AI agent a limited, "
             "read-only key, and cut off access at any time. The one gap is testing: "
             "there is no true sandbox, you develop against a Demo Company, which is "
             "a separate data set but not a separate environment or key."),
    (4.4, 5, "Among the best documentation in this group. A developer or an AI "
             "coding tool can build against Xero without reverse-engineering. The "
             "reference is complete, the OpenAPI spec and six official SDKs are "
             "current, and Xero ships an official MCP server for AI agents. The only "
             "soft spot is no llms.txt-style bundle."),
    (11.3, 15, "You can get in the door today for free and connect your own "
               "organization at no cost beyond your Xero subscription. Costs appear "
               "only when you scale: higher call volumes, more connections, or the "
               "hands-off machine-to-machine key all move you to a paid tier."),
  ],
  "strengths": [
    "A changelog kept current, with a dated deprecation window out to Sept 2027",
    "Granular read/write scopes, verified enforced in live testing",
    "Six official SDKs plus an official MCP server for AI agents",
    "First-class idempotency keys on writes",
    "A correlation id on every response that support can actually use",
  ],
  "watch": [
    "Not property management software: no properties, units, leases, or work orders",
    "No bank statement import or reconciliation through the API",
    "Webhooks cover only four record types, so you poll for the rest",
    "Dates come back in two different formats",
    "No true sandbox, only a Demo Company",
  ],
  "bottom": "Xero has a strong, mature accounting API. You can build your own tools "
            "and AI agents on top of your general ledger, with good rate limits, "
            "pagination, tracing, and read-only keys you can revoke. The biggest API "
            "limits are no bank statement import or reconciliation, webhooks for "
            "only a few record types, and no lost-update protection. The biggest fit "
            "limit is that Xero is general accounting, not property management: no "
            "native properties, units, leases, or work orders, and no first-party "
            "trust or security deposit workflows. Treat Xero as an excellent "
            "accounting backend to connect to, not a replacement for a PMS, a bank, "
            "or a trust accounting system.",
},

"Mason": {
  "score": 40, "grade": "F",
  "meta": {"run": "Sep 21, 2026", "method": "1.1", "model": "Claude Fable 5.1",
           "tier": "Fully verified, controlled live", "raw": "19.93 / 50"},
  "note": "The read path was exercised live end to end: authentication, three "
          "cursor pages, incremental and invalid filters, seven deliberate errors, "
          "a 40-request burst, and a live-against-schema typing check of 126 fields "
          "across 250 records. The write checks were graded from documentation "
          "because there is no write surface to observe: every one of the 25 "
          "published operations is a GET. Four evaluator disagreements were "
          "recorded and disclosed in the report, over tags, two string-typed "
          "percentage fields, and whether an uptime target inside the terms counts "
          "as an availability commitment. Their full range is 38 to 45, an F in "
          "every case.",
  "cats": [
    (1.9, 15, "You can see everything Mason knows about a work order, but you "
              "cannot do anything to it through the API. All 25 published "
              "operations are GET requests, so there is no creating, assigning, "
              "approving, or closing, and Mason's own guide says so in as many "
              "words: use only the documented read-only endpoints, and do not "
              "infer write capabilities from response fields. Ten of the eleven "
              "core objects are there to read, work orders, status, assignment, "
              "vendors, scheduling, residents, units and properties, estimates, "
              "invoices and owner approval, with tags the one absentee. To catch "
              "changes you poll an updated-since filter or read the activity log, "
              "both confirmed live. There is no push."),
    (5.6, 10, "The technical build is clean and predictable. A live check of 126 "
              "fields across 250 records found zero type mismatches and zero "
              "undeclared fields, money arrives as integer cents rather than "
              "floating point, and cursor pagination held its documented ordering "
              "across three pages with no duplicates and no surprises at the last "
              "page. What is missing is everything you would want when something "
              "goes wrong. Forty requests in a row produced no rate-limit headers "
              "and the docs mention no limits at all, so throttling is a mystery "
              "until you hit it. Errors return one human-readable sentence with no "
              "machine-readable code to branch on. The version sits in the path "
              "with no compatibility policy behind it, the only request id on a "
              "response belongs to the hosting platform rather than to Mason, and "
              "there is no status page to check when it is down."),
    (1.3, 5,  "One all-or-nothing token for your whole account, issued by Mason "
              "over e-mail. There is no scoping by resource, action or role, no "
              "documented way to hold a second key, and no self-serve rotation, so "
              "anything you hand the token to sees every call, text, e-mail, "
              "invoice and contact Mason has. Revocation does exist, just not in "
              "your hands: the documented 401 covers an inactive or expired token, "
              "which means shutting one off is a support request. A separate test "
              "workspace exists inside the product, but no test credential is "
              "documented and nothing says whether a production token can reach "
              "it."),
    (3.8, 5,  "This is the API's strongest area. The whole contract is published "
              "as an OpenAPI 3.1 specification that serves without a token and "
              "matched live responses exactly, alongside a single Markdown guide "
              "of the entire API written with AI agents in mind, right down to a "
              "copy-the-docs-as-Markdown affordance and an agent guidance section. "
              "Point a coding tool at either one and it should build correctly the "
              "first time. Two gaps keep it from full marks: there is not one "
              "worked response example anywhere, and there is no changelog or "
              "release note, so you can tell that the contract changed but not "
              "what changed."),
    (7.5, 15, "Nothing about the API is gated or billed. The token came with the "
              "operator's existing subscription, no tier change and no charge, the "
              "plan tiers say nothing about API access, and the specification is "
              "public with no token required. What you cannot do is get the key "
              "yourself. There is no API or developer section in the product, so "
              "you ask Mason and wait for a person to send you one."),
  ],
  "strengths": [
    "A public OpenAPI 3.1 specification, complete for all 25 operations and served without a token",
    "Zero type or field drift: 126 fields across 250 live records matched the schema exactly",
    "Money is integer cents, and nulls are declared explicitly rather than implied",
    "Cursor pagination with a documented ordering guarantee, verified across three pages",
    "A single Markdown guide of the whole API, published for AI agents to read",
    "Incremental polling works: updated-since and created-since filters honoured live",
    "Correct status codes on every deliberate error, including 400, 401 and 404",
    "An activity log endpoint that reads as an event stream of work-order changes",
    "No tier gate: the token came with the existing subscription at no extra charge",
  ],
  "watch": [
    "Read-only: all 25 operations are GET, so nothing can be created, assigned, approved or closed",
    "No webhooks, so every change has to be found by polling",
    "Mason's own docs warn that incremental filters miss complete historical changes",
    "One vendor-issued token per account, with no scoping and no second key",
    "No self-serve key: you e-mail Mason and wait for a person to send one",
    "No self-serve rotation either, so cutting off access is a support request",
    "No rate limits documented, and 40 requests in a row returned no limit headers",
    "Errors carry a sentence but no machine-readable code to branch on",
    "No changelog or release notes, so you cannot see what changed between revisions",
    "No status page: neither status subdomain resolves",
    "No worked response examples in the docs or the specification",
    "Two percentage fields are typed as decimal strings while all money is integer cents",
  ],
  "bottom": "You can build read-only tools on Mason today, dashboards, KPI pulls, a "
            "nightly sync into your own database, an agent that answers what "
            "happened on this work order, and the documentation is good enough that "
            "an AI coding tool will get it right the first time. You cannot build "
            "anything that acts: no creating, assigning, approving, or closing work "
            "orders through the API, and no webhook to tell you when something "
            "changed, so everything is polling. The biggest strength is a clean, "
            "fully typed, well-paginated contract with a public OpenAPI spec and a "
            "Markdown guide written for agents. The biggest limitations are the "
            "read-only surface, which alone costs most of Category 1, a single "
            "vendor-issued all-access token you cannot scope, rotate, or duplicate "
            "yourself, and no rate-limit, error-code, changelog, or status-page "
            "signals. Mason is not a bank, holds no client funds, and documents no "
            "trust or deposit workflows; it is a maintenance layer that still needs "
            "your PMS as the system of record for properties, leases, residents, "
            "and money. The F is a grade for buildability, not for the product.",
},


"FixGrid": {
  "score": 70, "grade": "C-",
  "meta": {"run": "Sep 28, 2026", "method": "1.1", "model": "Claude Fable 5.1 and Claude Opus 5.5",
           "tier": "Fully verified, controlled live", "raw": "34.79 / 50"},
  "note": "Graded three independent times at maximum effort on one frozen evidence "
          "packet, with the full live test battery run end to end: authentication, "
          "paging all 398 tickets, filters, deliberate errors, a tripped rate limit, "
          "a fixture work order created and walked through its statuses, an "
          "idempotency replay, and one signed webhook delivery. 23 of the 26 "
          "applicable checks were unanimous, and the three that split were resolved "
          "against the evidence. Each dissenting reading on its own would give 66 "
          "(D), 73 (C) or 69 (D+), so the published 70 sits just above the line and "
          "C- is the resolved result. Two move-in and notice writes were left "
          "untested on purpose, because the API cannot reverse them, and were graded "
          "from documentation.",
  "cats": [
    (3.8, 15, "You can pull the whole maintenance record into your own tools, "
              "create work orders, and move them through their status lifecycle, "
              "including a clean close that requires a note and a cancel that "
              "requires a reason code. You can also feed move-ins and notices to "
              "vacate in from your PMS. What you cannot do is assign or dispatch "
              "work to a technician or vendor, edit a work order after it is "
              "filed, or manage vendors, appointments, estimates, invoices, owner "
              "approvals or tags; those stay inside the FixGrid app. Assignment is "
              "what costs the most, because create, assign and complete are the "
              "three critical maintenance workflows and one of them is missing. "
              "Webhooks tell you about new and changed tickets and unit turns, but "
              "not about assignment changes."),
    (7.9, 10, "The engineering is solid for automation and AI agents. Every one of "
              "1,158 captured records matched its published type, errors carry one "
              "shape with stable codes, an idempotency key really did stop a "
              "duplicate ticket live, throttling tells you exactly how long to "
              "wait, keyset paging walked all 398 tickets with no duplicates, the "
              "version contract promises 90 days' notice of breaking changes, and "
              "webhooks are signed and retried on a published schedule. The gaps: "
              "nothing stops two tools from silently overwriting each other's "
              "status change, there is no documented request ID to quote to "
              "support, there is no public status page (a written SLA comes only "
              "with Enterprise), and there is no bulk export or changed-since "
              "filter for units, properties, vendors or inspections."),
    (4.4, 5,  "You can give each integration or AI agent its own labelled key, make "
              "it read-only, and revoke it yourself in the app, and each key gets "
              "its own rate-limit budget, so one tool cannot starve another. You "
              "cannot narrow a key to one property or one kind of record: a write "
              "key can create tickets, change statuses and record move-ins across "
              "the whole company. There is no sandbox, so testing happens in a "
              "real or demo company."),
    (3.8, 5,  "A developer or an AI coding tool can generate a working client "
              "straight from the public OpenAPI 3.1 file, which matched the live "
              "API with zero deviations, and the changelog is dated and current. "
              "The reference lacks realistic request and response examples for the "
              "everyday calls, and its write examples are placeholders the API "
              "would refuse. There is no full-text llms file for AI tools, only an "
              "index of links, and a few documented error sentences do not match "
              "what the API actually returns, so build against the error codes, "
              "not the words."),
    (15.0, 15, "Every plan, including the $49 a month Starter plan, includes the "
               "API and webhooks with no add-on or partner fee, and your own "
               "Company Admin creates keys in the app without a sales call."),
  ],
  "strengths": [
    "Every captured record matched its published schema: 1,158 rows across nine object types, zero deviations",
    "Idempotency keys required on every consequential write, and a replayed create made one ticket, not two",
    "One error shape with nineteen stable codes, confirmed across 30 live error responses",
    "A documented 429 with Retry-After and per-key budgets, tripped and recovered live",
    "Keyset pagination walked all 398 tickets with no duplicates",
    "Signed webhooks with a published retry ladder, and a signed delivery received live",
    "Versioned path with a written promise of 90 days' notice before breaking changes",
    "Read-only keys, multiple labelled keys, and self-serve revocation",
    "A public OpenAPI 3.1 file that matched live data, plus a dated changelog",
    "API and webhooks on every plan with no partner fee, and keys minted by your own admin",
  ],
  "watch": [
    "No way to assign or dispatch a work order to a technician or vendor",
    "Work orders cannot be edited after creation: only status, closing note and cancellation fields are writable",
    "Vendors, appointments and inspections are read-only; estimates, invoices, owner approvals and tags are absent",
    "No webhook event for assignment changes",
    "No ETag or version check, so two tools can overwrite each other's status change",
    "No changed-since filter on units, properties, vendors or inspections, and no bulk export",
    "No documented request ID to quote to support",
    "No public status page; a written SLA only on Enterprise",
    "Keys are company-wide: none can be limited to one property or one record type",
    "No sandbox or test environment",
    "Write examples in the reference are placeholders, and there are no response examples",
    "A few live error sentences differ from the documented ones",
  ],
  "bottom": "FixGrid's API lets you pull your whole maintenance record, work orders, "
            "units with occupancy and make-ready status, turns, assets, vendors with "
            "insurance compliance, inspections and meters, create work orders and "
            "move them to done or cancelled, feed move-ins and notices from your "
            "PMS, and get signed alerts when tickets or unit turns change. Its "
            "biggest strength is build quality: accurately published schemas, "
            "stable error codes, duplicate-proof writes, clear throttling, a written "
            "versioning promise, and full access on every plan with keys your own "
            "admin creates. Its biggest limitation is reach: you cannot assign or "
            "dispatch work, edit a work order after filing, manage vendors or "
            "appointments, or handle estimates, invoices, approvals or tags through "
            "the API, and there is no sandbox, status page or fine-grained key "
            "scoping. FixGrid is a maintenance system, not a PMS or a bank; it holds "
            "no funds, so you still need your PMS for leasing, residents and "
            "accounting.",
},

"Follow Up Boss": {
  "score": 79, "grade": "C+",
  "meta": {"run": "Sep 22, 2026", "method": "1.1", "model": "Claude Fable 5.1",
           "tier": "Baseline verified", "raw": "39.33 / 50"},
  "note": "Graded three times on one frozen evidence packet. The first run did "
          "discovery and a live read-only test battery against the operator's "
          "production account, and two independent graders then worked only from "
          "the frozen packet. 23 of the 27 checks agreed across all three runs, and "
          "the four disagreements were resolved against the evidence. The write "
          "checks were graded from Follow Up Boss's documentation, because there is "
          "no sandbox and live write testing was not authorized for the session. "
          "The two judgment calls left open after reconciliation would give 77 or "
          "78, still a C+.",
  "cats": [
    (11.3, 15, "Nearly everything a CRM holds is readable and writable through the "
               "API: contacts, deals, pipelines, stages and custom fields, "
               "including deletes and stage moves. You can drop leads in, start or "
               "pause an action plan or automation for a contact, and move deals "
               "between stages. Two limits shape what you can build. The automation "
               "rules themselves can only be built and edited in the Follow Up Boss "
               "screens, and the newer Automations 2.0 endpoints answer only to a "
               "registered system, so the operator's own key got a 403 until one is "
               "registered. There is also no event when an automation starts or "
               "finishes, so you watch for its side effects or poll."),
    (7.1, 10, "The API behaves like a normal modern REST API: clean JSON, cursor "
              "paging verified live, rate-limit headers on every response with a "
              "documented 429 and Retry-After, and a real status page with an API "
              "component and incident history, so an AI agent or a no-code tool "
              "will not be surprised by its shape. The rough edges are on the "
              "operations side. Errors come back as messages rather than codes, "
              "bad query parameters are silently ignored instead of rejected, only "
              "contacts can be synced by changed-since, nothing protects you from "
              "double-creating notes or tasks on a retry, and there is no "
              "documented way to detect that someone else edited a contact between "
              "your read and your write."),
    (3.5, 5,  "You can mint a separate, named key for every tool or agent and kill "
              "any one of them instantly, and Follow Up Boss documents a separate "
              "trial or dev account to test in. What you cannot do is hand an agent "
              "a read-only or narrowly scoped key: every key carries the full "
              "rights of the user who made it, so a key made by the owner can do "
              "anything the owner can, including deleting contacts. Give an AI "
              "agent a key from a low-privilege user rather than the owner."),
    (2.5, 5,  "An AI coding tool can pull the whole reference as Markdown from one "
              "index file and read every endpoint's parameters from the OpenAPI "
              "file, which is better than most vendors in this space. Expect to "
              "fill gaps yourself: the OpenAPI file gives no typed responses for "
              "contacts or deals and needs path fixes before you generate a client "
              "from it, many write endpoints show no example response, about one "
              "page in ten would not render as Markdown, there is no SDK, and there "
              "is no place to watch for API changes other than deprecation banners "
              "and emails to registered systems."),
    (15.0, 15, "You can start building today on the plan you already have, with no "
               "sales call and no upgrade: keys are created in the account at "
               "Admin, API. Register a free system with Follow Up Boss before you "
               "need webhooks or the newer automation endpoints."),
  ],
  "strengths": [
    "Read and write access to contacts, deals, pipelines, stages, tasks, notes and custom fields",
    "Lead intake through one events endpoint that de-duplicates by phone or email and triggers automations",
    "Signed webhooks with a published retry schedule and a way to re-request missed events",
    "Rate-limit headers on every response and a documented 429 with Retry-After",
    "Cursor pagination with a total count, verified live across pages",
    "A public status page with an API component, incident history and 90-day uptime",
    "Any number of named keys per user, each revocable instantly",
    "A separate trial or dev account documented for testing",
    "An llms.txt index with Markdown versions of the documentation",
    "Self-serve keys on every plan, with no API fee",
  ],
  "watch": [
    "No read-only or scoped keys: every key carries the full rights of the user who made it",
    "Automation rules can only be built in the app, and Automations 2.0 endpoints require a registered system",
    "No webhook event when an automation or action plan starts or finishes",
    "Errors carry a message but no machine-readable code, and bad query parameters are silently ignored",
    "No idempotency keys, so a retried note, task, deal or call can be created twice",
    "Changed-since sync works for contacts only, not deals, and there is no bulk export",
    "No documented conflict control on ordinary updates",
    "The OpenAPI file has no typed responses for 67 of 156 operations, including contacts and deals",
    "No SDK, and the only sample repository is archived",
    "No API changelog; deprecations are announced as undated banners",
    "Writes were graded from documentation, not tested live",
  ],
  "bottom": "Follow Up Boss has a genuinely open, self-serve REST API: with a key "
            "you make yourself on any plan, you or an AI agent can read and write "
            "contacts, deals, pipelines, stages, tasks, notes and custom fields, "
            "push leads in, start or pause follow-up automations for a contact, and "
            "receive signed webhooks when records change. Its biggest strengths are "
            "accessibility and the shape of the API itself. Its biggest limitations "
            "are safety and depth: every key carries the full rights of its user, "
            "automation rules can only be built in the app, the OpenAPI file gives "
            "no typed responses for contacts or deals, retries can double-create "
            "activity records, and only contacts can be synced by change date. "
            "Follow Up Boss is a real-estate sales CRM with no property-management "
            "workflows, so a property manager would use it for owner, tenant and "
            "prospect relationships while keeping the PMS, trust accounting and "
            "maintenance tooling elsewhere.",
},

"Dialpad": {
  "score": 77, "grade": "C+",
  "meta": {"run": "Oct 11, 2026", "method": "1.1", "model": "Claude Opus 4.8",
           "tier": "Baseline verified", "raw": "38.50 / 50"},
  "note": "The read path was tested live against the operator's own account: "
          "authentication, cursor paging from page one to page two, filtered "
          "queries, deliberate 404 and 401 errors, and a look at every response "
          "header. The write checks (creating and updating records, duplicate "
          "prevention, and webhook delivery) were graded from Dialpad's OpenAPI "
          "file and documentation, because nothing was written to the live "
          "account. Three independent runs on the frozen evidence agreed on 24 of "
          "the 27 checks. The open judgment calls would give 73 (C) if object "
          "coverage were partial, or 70 (C-) if API access were treated as fully "
          "plan-gated.",
  "cats": [
    (15.0, 15, "Dialpad's API exposes essentially the whole communications "
               "platform. You can read users and calls, send texts, place, transfer "
               "and end calls, provision and assign phone numbers, manage call "
               "routing, and subscribe to real-time events for calls, texts, "
               "contacts and agent status. For automations and AI agents built "
               "around phone and text workflows, the surface is broad and mature. "
               "The one gap: inbound texts arrive through event webhooks, because "
               "there is no message-history endpoint to read them back."),
    (5.0, 10,  "The API is a clean, predictable REST interface, errors come back "
               "structured with a machine-readable reason, and uptime is public on "
               "a status page with its own API component. The weak spots are the "
               "reliability guarantees. There are no idempotency keys, so retrying "
               "a failed send can text someone twice. There is no concurrency "
               "control, so the last write wins. There is no documented rate-limit "
               "contract, with no 429, no Retry-After and no limit headers. And "
               "webhooks are signed but come with no documented retry or ordering "
               "promise. Plan to build your own dedup, backoff and webhook "
               "reconciliation."),
    (3.5, 5,   "You can issue multiple named keys, scope them somewhat, set them to "
               "expire or revoke them yourself, and test in a separate sandbox "
               "with its own credentials. What you cannot do is mint a read-only "
               "key, so handing a limited key to an AI agent or a third party "
               "carries more risk than it should. A dedicated, narrowly scoped "
               "OAuth app and close monitoring are the workaround."),
    (3.8, 5,   "An AI coding tool can work with this API well: there is an OpenAPI "
               "file, a maintained official Python SDK, a first-party MCP server, "
               "an llms.txt index, and a Markdown version of every reference page. "
               "The reference has no copy-and-paste request examples, it documents "
               "none of the error responses your code will actually hit, and the "
               "public changelog has not been updated since July 2025."),
    (11.3, 15, "Once you are on a plan that includes the API, getting a key is "
               "instant and self-serve: a company admin creates it in the product, "
               "with no sales call. The catch is the plan. API access is not on "
               "the cheapest tier, and Dialpad's own pages disagree on exactly "
               "which tier includes it, so confirm yours does before you build."),
  ],
  "strengths": [
    "Near-complete coverage of calls, texts, users, phone numbers, routing and contacts",
    "Place, transfer and end calls and send texts straight from the API",
    "Real-time event subscriptions for calls, texts, contacts and agent status",
    "Structured errors with a machine-readable reason, confirmed live",
    "A separate sandbox with its own credentials",
    "Multiple named keys with expiry dates, and self-serve revocation",
    "An OpenAPI file, a maintained Python SDK and a first-party MCP server",
    "An llms.txt index and a Markdown version of every reference page",
    "A public status page with a dedicated API component and published uptime",
    "Self-serve keys created by your own admin, with no sales call",
  ],
  "watch": [
    "No idempotency keys, so a retried text or call can go out twice",
    "No concurrency control: the last write wins",
    "No documented 429 or Retry-After, and no rate-limit headers on live responses",
    "Webhooks are signed but have no documented retry or ordering guarantees",
    "No read-only key, so every credential can act, not just look",
    "Inbound texts come only through webhooks; there is no message-history endpoint",
    "No changed-since sync; the bulk export covers call records only",
    "Error responses work at runtime but are not documented anywhere",
    "The public changelog has not been updated since July 2025",
    "API access is not on the cheapest plan, and Dialpad's pages disagree on which tier includes it",
    "Writes were graded from documentation, not tested live",
  ],
  "bottom": "Dialpad has a genuinely strong, buildable communications API: "
            "near-complete coverage of calls, texts, users, numbers, routing and "
            "real-time events, a maintained OpenAPI file and Python SDK, clean "
            "AI-readable docs and transparent uptime, so you or an AI agent can "
            "automate prospect, tenant and vendor calling and texting today. The "
            "drag is reliability engineering: no idempotency, no concurrency "
            "control, no documented rate-limit recovery, webhook delivery without "
            "retry or ordering guarantees, no read-only credential, and errors "
            "that work at runtime but are not documented. Dialpad is a "
            "communications layer, not a property-management system, so it sits "
            "alongside your PMS, accounting and payments rather than replacing "
            "them. Confirm your plan includes API access before you build.",
},

"DoorLoop": {
  "score": 72, "grade": "C-",
  "meta": {"run": "Oct 16, 2026", "method": "1.1", "model": "Claude Opus 5.5",
           "tier": "Baseline verified", "raw": "36.08 / 50"},
  "note": "The read path was tested live against the operator's own account: "
          "authentication, two pages of properties, filtered and sorted queries on "
          "tasks, leases and lease charges, seven deliberate errors, and the "
          "rate-limit and trace headers on every response. Every live call was a "
          "read; the write checks were graded from DoorLoop's documentation, "
          "because there is no sandbox. DoorLoop also runs an MCP server for its "
          "docs, but it needs a key only DoorLoop can issue, so it earned no "
          "credit; access to it could move the score to 73. The largest open "
          "judgment call is self-serve access, where a stricter reading of "
          "DoorLoop's partner page would give 65 (D).",
  "cats": [
    (7.5, 15, "You can read nearly everything and do the day-to-day ledger work: "
              "create leases, move tenants in and out, post charges and payments, "
              "record bounced payments, and manage tasks, owners, vendors and "
              "bills. You cannot create properties or units, edit or renew an "
              "existing lease, read journal entries, reconcile, or handle rental "
              "applications through the API. Nothing pushes changes to you, so "
              "your tools have to poll on a schedule."),
    (5.5, 10, "The API is plain REST and easy to call. Rate limits are documented "
              "with a 429 and Retry-After, and a public status page publishes the "
              "API's uptime. Production automations still need defensive code: "
              "error formats vary, a retried request can create a duplicate "
              "payment or charge, updates overwrite the whole record with no "
              "conflict protection, there is no bulk export, and the published "
              "field names and types do not always match what the API returns."),
    (5.0, 5,  "With the newer OAuth (v2) path you can give an app or AI agent "
              "narrow, read-only or per-resource access and cut it off instantly. "
              "The catch is practical: v2 apps must be registered with DoorLoop "
              "and currently cover fewer endpoints, the everyday v1 key you create "
              "yourself can do whatever its user can do, and there is no sandbox, "
              "so every test touches live data."),
    (3.1, 5,  "AI coding tools can read DoorLoop's docs page by page in Markdown, "
              "which helps. But the downloadable spec link is broken, there are no "
              "SDKs, worked examples are sparse, and there is no API changelog. "
              "Expect to correct some field names and types by hand, and to find "
              "changes by testing rather than reading release notes."),
    (15.0, 15, "On any current plan you can generate your own API key in settings "
               "today, with no sales call or upgrade. If you are on a legacy "
               "Starter or Pro plan, confirm that your plan includes the API."),
  ],
  "strengths": [
    "Create a full lease, move tenants in and out, and post charges, credits and payments",
    "Record returned payments and manage tasks, work orders, owners, vendors and bills",
    "Rent roll, P&L, balance sheet and cash-flow reports through the API",
    "Documented rate limits with a 429 and Retry-After, and limit headers on every response",
    "A public status page with a dedicated API component and published monthly uptime",
    "Scoped, read-only OAuth tokens on v2, revocable instantly",
    "Multiple named keys you create yourself in settings",
    "Every reference page available as clean Markdown with its OpenAPI fragment",
    "Full API access on the base DoorLoop One plan, with no sales call",
  ],
  "watch": [
    "No webhooks, so every change has to be found by polling",
    "No creating properties or units, and no editing or renewing an existing lease",
    "No journal entries, reconciliation or rental applications through the API",
    "No idempotency keys, so a retried payment or charge can post twice",
    "Updates replace the whole record, with no conflict protection",
    "Error formats vary and carry no stable machine-readable code",
    "Some published field names and types do not match live responses",
    "The published OpenAPI link returns a 404, and there is no SDK",
    "No API changelog, and no versioning or deprecation policy",
    "No sandbox, so every test touches live data",
    "The everyday v1 key can do whatever its user can do; scoped access needs a DoorLoop-registered v2 app",
    "Writes were graded from documentation, not tested live",
  ],
  "bottom": "You can generate a DoorLoop API key yourself on any current plan and "
            "build working tools today: rent-roll and delinquency dashboards, "
            "lease and tenant syncs, posting charges and payments, recording "
            "returned payments, and creating or updating work orders, all on plain "
            "documented REST with published rate limits and a status page. The "
            "biggest strength is easy, ungated access plus scoped OAuth for safely "
            "connecting apps or AI agents. The biggest limitations are no webhooks, "
            "no property or unit creation, no lease edits or renewals, no "
            "reconciliation or journal entries, and no protection against duplicate "
            "payments on a retry. DoorLoop is property-management software, not a "
            "bank; payments run through Stripe and bank feeds through Plaid, and "
            "trust-accounting compliance still rests on your own bank accounts and "
            "processes.",
},
}


# ---------------------------------------------------------------------------
# METHODOLOGY v1.2 PLATFORMS (added 2026-11-17)
#
# A platform regraded under v1.2 has one JSON file in data/api-grader-v12/
# (format: data/api-grader-v12/SCHEMA.md). If the file exists, the platform is
# shown from it: its row on /api-grader/, its own page, its share card and its
# SEO. Its old v1.1 entry in RESULTS above stays as history and is not shown.
# To publish the next regraded platform, drop its JSON in that folder and rerun
# this script (it also copies the report Markdown, see publish_v12_reports()).
# ---------------------------------------------------------------------------
V12_DIR = HERE / "data" / "api-grader-v12"


def load_v12():
    """Every data/api-grader-v12/*.json, keyed by platform name."""
    out = {}
    names = {co for _, _, cos in CATEGORIES for co in cos}
    for p in sorted(V12_DIR.glob("*.json")):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except ValueError as e:
            raise SystemExit(f"{p.name}: not valid JSON ({e})")
        for k in ("name", "slug", "score", "grade", "pre_mcp", "meta", "gate1", "gate2",
                  "letter", "binding_gate", "placement", "mcp", "reads", "checklist",
                  "checks", "runs", "strengths", "watch", "bottom"):
            if k not in d:
                raise SystemExit(f"{p.name}: missing the field \"{k}\" (see SCHEMA.md)")
        if d["name"] not in names:
            raise SystemExit(f"{p.name}: \"{d['name']}\" is not a company in CATEGORIES "
                             f"(the name must match exactly)")
        if d["slug"] != slug(d["name"]) or p.stem != d["slug"]:
            raise SystemExit(f"{p.name}: slug should be \"{slug(d['name'])}\" and the file "
                             f"should be named {slug(d['name'])}.json")
        out[d["name"]] = d
    return out


FINAL_V12 = True

# Withheld with no provisional number at all (too much unverified to compute one).
# Shown as a placeholder row with the "Grade withheld" tag and this reason.
WITHHELD_NO_GRADE = {}   # Rent Manager now shows its provisional 77 C+ (Andrew, 2026-11-30)


def shown_results():
    """What the board actually shows: the v1.1 RESULTS entries, with every platform
    that has a v1.2 file replaced by (or, if new, added from) that file. Each v1.2
    entry carries the whole JSON under "v12"."""
    # Finalized v1.2 board (Andrew, 2026-11-30): v1.1 grades are no longer shown.
    # A platform without a v1.2 grade is a placeholder row until its run lands.
    shown = {} if FINAL_V12 else {co: r for co, r in RESULTS.items() if co not in V12}
    for co, d in V12.items():
        sc, gr = HONORED.get(co, (d["score"], d["grade"]))
        shown[co] = {"score": sc, "grade": gr, "meta": d["meta"],
                     "strengths": d["strengths"], "watch": d["watch"],
                     "bottom": HONORED_BOTTOM.get(co, d["bottom"]), "v12": d,
                     "honored": co in HONORED}
    return shown


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


V12 = load_v12()
SHOWN = shown_results()


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------

def tier(points, maximum):
    """Colour band for a category score, as a share of that category's maximum.

    40% and under is red, 41 to 74 is orange, 75 and up is blue.

    These are deliberately NOT the methodology's letter-grade boundaries. Tying
    them to the rubric would paint 75% orange, which reads as a warning about a
    score that is actually respectable, and it would spend red on so many cells
    that red stops meaning anything. Set here so red stays rare and genuinely
    signals a problem worth looking at.
    """
    pct = float(points) / maximum * 100
    return "lo" if pct <= 40 else ("mid" if pct < 75 else "hi")


def grade_class(g):
    return "grade-" + g[0].lower() if g else "grade-none"

def fmt_pts(v):
    """15.0 -> 15, 7.5 -> 7.5. Keeps the table from reading like a spreadsheet."""
    return str(int(v)) if float(v) == int(v) else str(v)


# ---- The five result columns ------------------------------------------------
# Same order as "What gets graded" on /api-grader/ (Andrew, 2026-11-17):
#   1 Gates (coverage + cost)  2 Design & Reliability  3 Access Control
#   4 Docs & AI-Ready          5 Official MCP
# v1.2 platforms show gate results and checks earned; v1.1 platforms show their
# old points. Every cell names its own unit, so points and checks never mix.
TABLE_COLS = [
    ("Base grade", "lower of access and coverage"),
    ("Design &amp; Reliability", ""),
    ("Access Control", ""),
    ("Docs &amp; AI-Ready", ""),
    ("Official MCP", ""),
]
# The "?" on the Base grade header (Andrew, 2026-11-17): a short plain-English
# explanation of the v1.2 ladder. Same tooltip mechanics as the Score header's "i".
BASE_TIP = ('<button class="info info-q info-left" type="button" '
            'aria-label="How the base grade works. Methodology v1.2: two gates set the base '
            'grade, and the lower one wins. Access and coverage each allow a highest letter. '
            'The other three columns set the score inside that letter, and an official MCP '
            'server adds one step.">'
            '<span aria-hidden="true">?</span>'
            # Real HTML (not a data-tip string) so it can carry bold labels and line
            # breaks; shown on hover or focus by report.css (.tip-pop).
            '<span class="tip-pop" aria-hidden="true">'
            '<span class="tp-l"><b>Methodology v1.2:</b> two gates set the base grade, and the '
            'lower one wins.</span>'
            '<span class="tp-l"><b>Access:</b> free with a self-serve key allows an A, partly '
            'paid a B, a paid add-on or sales call a C.</span>'
            '<span class="tp-l"><b>Coverage:</b> how much of the product type&#x27;s checklist '
            'the API documents. 85% or more for an A (an A also needs change alerts, like '
            'webhooks or a changed-since filter, plus most write actions), 60% a B, 35% a C, '
            'below that a D.</span>'
            '<span class="tp-l">The other three columns then set the score inside that letter, '
            'and an official MCP server adds one step.</span>'
            '<span class="tp-l tp-muted">Rows not yet regraded show their v1.1 points instead. '
            'Full diagram under See the grading ladder, below.</span>'
            '</span></button>')
V12_GROUP_KEYS = [("c2", "Design &amp; Reliability"), ("c3", "Access Control"),
                  ("c4", "Docs &amp; AI-Ready")]
# v1.1 RESULTS "cats" order: 0 Functional Coverage, 1 Design, 2 Access Control,
# 3 Docs, 4 Access & Cost.


def letter_tier(g):
    """Colour for a letter from the gates: A and B blue, C orange, D red."""
    return {"A": "hi", "B": "hi", "C": "mid"}.get((g or "D")[0], "lo")


def fmt_pct(v):
    """83.3 -> "83.3%", 100.0 -> "100%". One rule for every coverage figure."""
    v = round(float(v), 1)
    return (f"{v:.0f}%" if v == int(v) else f"{v:.1f}%")


def mark_pct(mark):
    """C1.1-C1.3 marks arrive as "87.0%", "100%" or "81.8%". Parse and reformat so
    every page shows them the same way; anything else (e.g. "na") passes through."""
    m = re.fullmatch(r"\s*([0-9]+(?:\.[0-9]+)?)\s*%?\s*", str(mark))
    return fmt_pct(m.group(1)) if m else None


def base_chip(d):
    """The base grade (the letter the two gates allow) as an OUTLINED chip, so it
    reads as a starting point next to the filled final-grade chip."""
    return (f'<span class="grade grade-ol {grade_class(d["letter"])}" '
            f'title="Base grade from the two gates">{d["letter"]}</span>')


def gate2_reason(d):
    """What actually set the gate 2 letter, for the table's "Coverage: X (...)" line
    (Andrew, 2026-11-17). Methodology v1.2, gate 2: 85%+ coverage allows an A only
    with write coverage (C1.2) at least 70% AND change alerts (C1.4) yes or partial;
    any critical item at 0 caps it at B. When one of those conditions, not the
    percentage, held the letter down, show that reason instead of a percentage that
    would otherwise read as "99% = B". The exact figure stays on the platform page."""
    g2 = d["gate2"]
    pct = float(g2["coverage_pct"])
    if FINAL_V12:
        return f"{round(pct)}%"   # no "(no change alerts)"-style notes (Andrew, 2026-11-30)
    by_pct = "A" if pct >= 85 else "B" if pct >= 60 else "C" if pct >= 35 else "D"
    if g2["allows"] != by_pct and by_pct == "A":
        if g2.get("critical_zero"):
            return "missing a critical item"
        if str(g2.get("c1_4", "")).lower() == "no":
            return "no change alerts"
        if float(g2.get("write_pct", 100)) < 70:
            return "limited writes"
    return f"{round(pct)}%"


def gate_lines(d, sep):
    """"Access: A" and "Coverage: B (83%)", access first (gate 1, gate 2). The gate
    that set the letter is emphasized; when neither binds, both stay plain."""
    b = d.get("binding_gate", "none")
    acc = f'Access: {d["gate1"]["allows"]}'
    # Keep the reason in one piece ("no change alerts"), so a narrow cell wraps it
    # onto its own line after the letter instead of breaking mid-phrase.
    cov = (f'Coverage: {d["gate2"]["allows"]} '
           f'({gate2_reason(d).replace(" ", "&nbsp;")})')
    acc = f'<b class="g-bind">{acc}</b>' if b in ("gate1", "both") else acc
    cov = f'<b class="g-bind">{cov}</b>' if b in ("gate2", "both") else cov
    return f'{acc}{sep}{cov}'


def base_grade_html(d):
    return (f'<span class="base-chip">{base_chip(d)}</span>'
            f'<span class="g-lines">{gate_lines(d, "<br>")}</span>')


MCP_CHECK = ('<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" '
             'stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
             '<path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')


def mcp_html(d):
    """The MCP column: a green check, with "+1 step B → B+" in small type under it,
    or "No" (Andrew, 2026-12-08: less text, more of a visual cue)."""
    if d["mcp"]["has"] and d["name"] in HONORED:
        # Honored grade: keep the check, drop the v1.2 step line so it can't
        # contradict the grade card in the same row.
        return (f'<span class="mcp-yes" role="img" aria-label="Official MCP server">'
                f'{MCP_CHECK}</span>')
    if d["mcp"]["has"]:
        pre, post = d["pre_mcp"]["grade"], d["grade"]
        return (f'<span class="mcp-yes" role="img" aria-label="Official MCP server: '
                f'plus one step, {pre} to {post}">{MCP_CHECK}</span>'
                f'<span class="mcp-step">+1 step {pre}&rarr;{post}</span>')
    return '<span class="cat-score none">No</span>'


def table_cells(r):
    """The five result cells (inner HTML) for one graded row, in TABLE_COLS order."""
    d = r.get("v12")
    if d:
        out = [base_grade_html(d)]
        for key, _ in V12_GROUP_KEYS:
            earned, appl = d["placement"][key]
            out.append(f'<span class="cat-score {tier(earned, appl) if appl else "none"}">'
                       f'{fmt_pts(earned)}</span><span class="u">/ {appl} checks</span>')
        out.append(mcp_html(d))
        return out
    c = r["cats"]
    def pts(i, label=None):
        p = c[i][0]
        mx = CAT_LABELS[i][1]
        lab = f'<span class="u-k">{label}</span>' if label else ""
        return (f'{lab}<span class="cat-score {tier(p, mx)}">{fmt_pts(p)}</span>'
                f'<span class="u">/ {mx} pts</span>')
    return [
        f'<span class="cell-2">{pts(4, "Access &amp; Cost")}</span>'
        f'<span class="cell-2">{pts(0, "Coverage")}</span>',
        pts(1), pts(2), pts(3),
        '<span class="cell-na">Not scored in v1.1</span>',
    ]


def card_rows(r):
    """The phone card's result rows, in the same order as the table columns."""
    def row(label, value, bar=None, t="hi", sub=""):
        b = (f'<span class="mc-bar"><b class="{t}" style="width:{bar:.0f}%"></b></span>'
             if bar is not None else "")
        if sub:
            b += f'<span class="mc-sub">{sub}</span>'
        return (f'<div class="mc-cat"><span class="mc-k">{label}</span>'
                f'<span class="mc-v">{value}</span>{b}</div>')
    d = r.get("v12")
    out = []
    if d:
        out.append(row("Base grade", base_chip(d), sub=gate_lines(d, " &middot; ")))
        for key, label in V12_GROUP_KEYS:
            earned, appl = d["placement"][key]
            pct = float(earned) / appl * 100 if appl else 0
            t = tier(earned, appl) if appl else "lo"
            out.append(row(label, f'<span class="cat-score {t}">{fmt_pts(earned)}</span>'
                                  f'<i> / {appl} checks</i>', pct, t))
        out.append(row("Official MCP", mcp_html(d)))
        return "".join(out)
    for i, label in ((4, "Access &amp; Cost"), (0, "Coverage"), (1, "Design &amp; Reliability"),
                     (2, "Access Control"), (3, "Docs &amp; AI-Ready")):
        p, mx = r["cats"][i][0], CAT_LABELS[i][1]
        t = tier(p, mx)
        out.append(row(label, f'<span class="cat-score {t}">{fmt_pts(p)}</span>'
                              f'<i> / {mx} pts</i>',
                       max(0.0, min(100.0, float(p) / mx * 100)), t))
    out.append(row("Official MCP", '<span class="cell-na">Not scored in v1.1</span>'))
    return "".join(out)


def build_pills(prefix="cat", extra=" pills-desk"):
    """Category jump pills. Built twice: one row targets the desktop table's group
    rows (#cat-...), the other the phone cards' group headings (#mcat-...). Only
    one row is visible at a time, so each always jumps to something on screen."""
    out = [f'<div class="pill-row{extra}" aria-label="Jump to a category">']
    for s, _, _ in CATEGORIES:
        out.append(f'<a class="jump-pill" href="#{prefix}-{s}">{PILL_LABELS[s]}</a>')
    out.append("</div>")
    return "\n        ".join(out)


# Ties on the overall score break alphabetically, except these, which go first in their
# tie (Andrew, 2026-12-10: Xero over QuickBooks Online, both 90, because Xero had the
# higher Functional Coverage score).
TIE_FIRST = {"Xero"}


def order_by_grade(companies):
    """Best score first, then platforms still being graded, then the ones waiting
    on a customer, then anything with no API. Sorting by grade rather than
    alphabetically is the whole point of a ranking table."""
    def key(co):
        r = SHOWN.get(co)
        if r:
            return (0, -r["score"], 0 if co in TIE_FIRST else 1, co.lower())
        if co in WITHHELD_NO_GRADE and not FINAL_V12:
            return (0.5, 0, co.lower())
        if co in NO_API:
            return (3, 0 if co in NO_API_FIRST else 1, co.lower())
        if co in LOOKING:
            return (2, 0, co.lower())
        return (1, 0, co.lower())
    return sorted(companies, key=key)


def article(name):
    """"a" or "an" for the name that follows ("an AmRent customer", "a DoorLoop customer",
    "an 8x8 customer", since 8 is said "eight")."""
    return "an" if name[:1].lower() in "aeiou8" else "a"


# Platforms that already had a published grade before their v1.2 run, beyond the v1.1
# entries in RESULTS. Leasey.AI is on the live board with its Nov 17 v1.2 grade.
GRADED_BEFORE_EXTRA = {"Leasey.AI"}


def graded_before(co):
    """True if the platform had a published grade before this one, so its v1.2 page
    says "Regraded"; a platform new to the board says "Graded" (Andrew, 2026-11-30)."""
    return co in RESULTS or co in GRADED_BEFORE_EXTRA


WITHHELD_PILL = '<span class="rg-wrap"><span class="rg-pill rg-prog"><i></i>Grade withheld</span></span>'


def regrade_pill(r):
    """Regrade status pill for a graded platform (Andrew, 2026-11-17). Driven by the
    methodology version in its meta: anything graded before v1.2 shows the orange
    "Regrading in progress" pill; a v1.2 (or later) grade shows green "Regraded".
    Publishing a v1.2 report and setting meta "method" to "1.2" flips it."""
    if FINAL_V12:
        return ""   # finalized board: no status pills at all, withheld included (Andrew, 2026-11-30)
    if (r.get("v12") or {}).get("withheld"):
        return WITHHELD_PILL   # finalized board: no Regraded / Regrading pills (Andrew, 2026-11-30)
    method = str((r.get("meta") or {}).get("method", "1.1"))
    try:
        done = tuple(int(x) for x in method.split(".")[:2]) >= (1, 2)
    except ValueError:
        done = False
    if done:
        # A platform new to the board under v1.2 (no v1.1 entry in RESULTS) was never
        # graded before, so it says "Graded", not "Regraded" (Andrew, 2026-11-30).
        word = "Regraded" if graded_before((r.get("v12") or {}).get("name")) else "Graded"
        return f'<span class="rg-wrap"><span class="rg-pill rg-done"><i></i>{word}</span></span>'
    return '<span class="rg-wrap"><span class="rg-pill rg-prog"><i></i>Regrading in progress</span></span>'


def grade_card(co, r, flag=""):
    """The left-hand grade card on each results row (Andrew, 2026-11-30): company
    name, then the letter and score emphasised in the grade's colours, the same
    look as the grade panel at the top of each platform page.

    Slimmed the same day to save row height: no "Preliminary grade" label and no
    Regraded/Graded pill (neither will matter once v1.2 is live), a bigger name,
    and "Full report" on the same line as the letter and score. Only a status that
    still means something is shown, as a small tag beside the name: "Grade
    withheld" (dashed outline too) or, for a v1.1 row, "Regrading in progress"."""
    d = r.get("v12") or {}
    withheld = bool(d.get("withheld")) and not FINAL_V12
    cls = grade_letter_class(r["grade"]) + (" is-withheld" if withheld else "")
    tag = regrade_pill(r) if (withheld or not d) else ""
    return (f'<a class="gcard {cls}" href="{slug(co)}.html">'
            f'<span class="gc-top"><span class="gc-name">{co}{flag}</span>{tag}</span>'
            f'<span class="gc-row"><span class="gc-letter">{r["grade"]}</span>'
            f'<span class="gc-num">{r["score"]}<i>/100</i></span>'
            f'<span class="co-hint">Full report &rarr;</span></span></a>')


def build_rows():
    rows = []
    for s, heading, companies in CATEGORIES:
        companies = order_by_grade(companies)
        rows.append(
            f'<tr class="grp" id="cat-{s}"><td colspan="6">{heading}'
            f'<span class="grp-n">{len(companies)} listed</span></td></tr>'
        )
        for co in companies:
            r = SHOWN.get(co)
            if co in NO_API:
                rows.append(
                    f'<tr class="no-api"><td class="plat">'
                    f'<span class="gcard is-muted"><span class="gc-name">{co}'
                    f'<span class="gc-na"> &ndash; N/A</span></span></span></td>'
                    f'<td class="num" colspan="5">'
                    f'<span class="cat-legacy">No known API/MCP</span></td></tr>'
                )
                continue
            if co in LOOKING:
                # These are blocked on finding an operator, so every link in the
                # row goes straight to the guide rather than to a page that can
                # only repeat the same ask.
                rows.append(
                    f'<tr class="pending looking" data-co="{slug(co)}">'
                    f'<td class="plat">'
                    f'<a class="gcard is-muted" href="{GUIDE_URL}">'
                    f'<span class="gc-name">{co}<span class="gc-na"> &ndash; </span><span class="gc-lab gc-lab-in">Not graded yet</span></span>'
                    f'</a></td>'
                    f'<td class="num" colspan="5">'
                    f'<a class="look-cta" href="{GUIDE_URL}">'
                    f'Are you {article(co)} {co} customer? Click here to grade &rarr;</a>'
                    f'</td></tr>'
                )
                continue
            if not r and co in WITHHELD_NO_GRADE and not FINAL_V12:
                rows.append(
                    f'<tr class="pending withheld-ng" data-co="{slug(co)}">'
                    f'<td class="plat">'
                    f'<a class="gcard is-muted is-withheld" href="{slug(co)}.html">'
                    f'<span class="gc-top"><span class="gc-name">{co}</span>{WITHHELD_PILL}</span>'
                    f'<span class="co-hint">Why &rarr;</span></a></td>'
                    f'<td class="num ng-note" colspan="5">{WITHHELD_NO_GRADE[co]}</td></tr>'
                )
                continue
            if not r:
                # Pending, not absent. A row of dashes read as "nothing here";
                # this says what is actually true, and links to the platform's
                # own page so the state is explained rather than implied.
                # Same customer ask as the "looking" rows, and the whole row goes
                # to the guide (Andrew, 2026-12-10: no more "What I grade").
                rows.append(
                    f'<tr class="pending" data-co="{slug(co)}">'
                    f'<td class="plat">'
                    f'<a class="gcard is-muted" href="{GUIDE_URL}">'
                    f'<span class="gc-name">{co}<span class="gc-na"> &ndash; </span><span class="gc-lab gc-lab-in">Not graded yet</span></span>'
                    f'</a></td>'
                    f'<td class="num" colspan="5">'
                    f'<a class="look-cta" href="{GUIDE_URL}">'
                    f'Are you {article(co)} {co} customer? Click here to grade &rarr;</a></td></tr>'
                )
                continue

            if r.get("legacy"):
                # Subscores are on a different scale, so showing them in these
                # columns would invite a false comparison. Flag instead.
                cells = ('<td class="num" colspan="5"><span class="cat-legacy">'
                         'graded on the older v2.0 scale, see details</span></td>')
            else:
                cells = "".join(f'<td class="num">{c}</td>' for c in table_cells(r))
            flag = ' <span class="row-flag">v2.0</span>' if r.get("legacy") else ""
            rows.append(
                f'<tr class="has-detail" data-co="{slug(co)}">'
                f'<td class="plat">{grade_card(co, r, flag)}</td>'
                f'{cells}</tr>'
            )
        rows.append(
            f'<tr class="add-row"><td colspan="6">'
            f'<a href="{GUIDE_URL}">Add a platform to {re.sub("&amp;", "&", heading)}'
            f'<span>&rarr;</span></a></td></tr>'
        )
    return "\n            ".join(rows)


def build_cards():
    """The same results as build_rows(), laid out as one card per platform for
    phones (the table is hidden below 760px). Built from the same RESULTS in the
    same order, so the two views can never disagree."""
    maxes = [m for _, m in CAT_LABELS]
    out = ['<div class="mcards" aria-label="Results by category">']
    for s, heading, companies in CATEGORIES:
        companies = order_by_grade(companies)
        out.append(f'<h3 class="mc-grp" id="mcat-{s}">{heading}'
                   f'<span class="grp-n">{len(companies)} listed</span></h3>')
        for co in companies:
            r = SHOWN.get(co)
            if co in NO_API:
                out.append(f'<div class="mcard is-muted"><div class="mc-head">'
                           f'<span class="mc-name">{co}<span class="gc-na"> &ndash; N/A</span></span></div>'
                           f'<p class="mc-note">No known API/MCP</p></div>')
                continue
            if co in LOOKING:
                out.append(f'<a class="mcard is-muted" href="{GUIDE_URL}"><div class="mc-head">'
                           f'<span class="mc-name">{co}</span>'
                           f'<span class="pend-tag look"><i></i>Looking for a customer</span></div>'
                           f'<span class="mc-link">Are you {article(co)} {co} customer? Click here to grade &rarr;</span></a>')
                continue
            if not r and co in WITHHELD_NO_GRADE and not FINAL_V12:
                out.append(f'<a class="mcard is-muted" href="{slug(co)}.html"><div class="mc-head">'
                           f'<span class="mc-name">{co}</span></div>{WITHHELD_PILL}'
                           f'<p class="mc-note">{WITHHELD_NO_GRADE[co]}</p>'
                           f'<span class="mc-link">Why &rarr;</span></a>')
                continue
            if not r:
                out.append(f'<a class="mcard is-muted" href="{GUIDE_URL}"><div class="mc-head">'
                           f'<span class="mc-name">{co}<span class="gc-na"> &ndash; </span>'
                           f'<span class="mc-note mc-note-in">Not graded yet</span></span></div>'
                           f'<span class="mc-link">Are you {article(co)} {co} customer? Click here to grade &rarr;</span></a>')
                continue
            flag = ' <span class="row-flag">v2.0</span>' if r.get("legacy") else ""
            if r.get("legacy"):
                cats = ('<p class="mc-note">Category scores were graded on the older v2.0 scale, '
                        'see details</p>')
            else:
                cats = '<div class="mc-cats">' + card_rows(r) + '</div>'
            # Coloured grade band across the top of the card, the phone and tablet
            # version of the table's grade card (Andrew, 2026-11-30).
            gcls = grade_letter_class(r["grade"])
            wh = " is-withheld" if ((r.get("v12") or {}).get("withheld") and not FINAL_V12) else ""
            out.append(
                f'<a class="mcard has-band mc-{gcls}{wh}" href="{slug(co)}.html">'
                f'<div class="mc-band {gcls}">'
                f'<span class="mc-bname"><span class="mc-name">{co}{flag}</span>{regrade_pill(r)}</span>'
                f'<span class="mc-grade"><span class="gc-num">{r["score"]}<i>/100</i></span>'
                f'<span class="gc-letter">{r["grade"]}</span></span></div>'
                f'{cats}<span class="mc-link">Full report &rarr;</span></a>')
        out.append(f'<a class="mc-add" href="{GUIDE_URL}">Add a platform to '
                   f'{re.sub("&amp;", "&", heading)}<span>&rarr;</span></a>')
    out.append("</div>")
    return "\n        ".join(out)


def build_stats():
    graded = [r for r in SHOWN.values()]
    listed = sum(len(c) for _, _, c in CATEGORIES)
    # Round half up, matching the methodology's own rule for scores.
    # Python's round() is banker's rounding: it would turn 72.5 into 72.
    avg = (int(sum(r["score"] for r in graded) / len(graded) + 0.5)
           if graded else "&ndash;")
    best = max(graded, key=lambda r: r["score"]) if graded else None
    best_txt = f'{best["grade"]}' if best else "&ndash;"
    best_who = next((n for n, r in SHOWN.items() if r is best), "")
    return (
        '<div class="stats stats-color g4" aria-label="At a glance">'
        f'<div class="stat"><div class="v">{listed}</div><div class="k">Platforms listed</div></div>'
        f'<div class="stat"><div class="v">{len(graded)}</div><div class="k">Graded so far</div></div>'
        f'<div class="stat"><div class="v">{avg}</div><div class="k">Average score</div></div>'
        f'<div class="stat"><div class="v">{best_txt}</div><div class="k">Highest grade ({best_who})</div></div>'
        '</div>'
    )


def build_data():
    """The JSON the modal renders from. Same numbers as the table, by construction."""
    out = {}
    for name, r in RESULTS.items():
        maxima = r["legacy"]["maxima"] if r.get("legacy") else [m for _, m in CAT_LABELS]
        cat = next(h for _, h, cos in CATEGORIES if name in cos)
        out[slug(name)] = {
            "n": name, "cat": re.sub("&amp;", "&", cat),
            "s": r["score"], "g": r["grade"], "gc": grade_class(r["grade"]),
            "m": r["meta"],
            "c": [{"l": re.sub("&amp;", "&", CAT_LABELS[i][0]),
                   "p": fmt_pts(p), "x": maxima[i],
                   "pct": round(float(p) / maxima[i] * 100),
                   "tier": tier(p, maxima[i]),
                   "t": t}
                  for i, (p, _, t) in enumerate(r["cats"])],
            "st": r["strengths"], "w": r["watch"], "b": r["bottom"],
            "lg": r["legacy"]["note"] if r.get("legacy") else None,
            "rs": r.get("note") or r.get("rescored"),
        }
    return json.dumps(out, separators=(",", ":"), ensure_ascii=False)


# =============================================================================
# SHARED COPY  -  edit here, it changes everywhere
#
# The preview banner, the correction callout and the rerun disclosure appear on
# the index and on all 15 vendor pages. Andrew said the wording is not locked, so
# every page renders from these strings rather than carrying its own copy. Change
# a line here, rerun the build, and all 16 pages move together.
# =============================================================================

CONTACT = "/contact"

COPY = {
    # Thin bar across the top of every page.
    # "These are final scores" as the orange pill (Andrew, 2026-12-10).
    "banner_tag":  "These are final scores",
    # Launch wording (Andrew, 2026-12-09): final scores, next regrade summer 2027.
    "banner":      ('<a class="pre-jump" href="/api-grader/#what-gets-graded"><b>Regraded '
                    'under methodology v1.2</b></a>'
                    # Asterisk to the kept-grades footnote at the very bottom of the main
                    # page (Andrew, 2026-12-10).
                    '<a class="kept-star" href="/api-grader/#kept-grades" '
                    'aria-label="Footnote: grades kept from methodology v1.1" '
                    'style="text-decoration:none;font-weight:700;">*</a>. '
                    "The next regrade is planned for summer 2027."),
    "banner_link": "Found a factual error?",

    # Long form. Used at the foot of the index and on every vendor page.
    "fix_head": "Found a factual error in your grade?",
    "fix_body": [
        "Tell me and I&#x27;ll fix it. Every mark on this page traces back to the "
        "vendor&#x27;s own documentation or a live API call, and the full report is "
        "posted so you can see exactly what was checked.",
        "<strong>Confirmed factual errors are corrected right away.</strong>",
        "Everything else waits. Rescoring one vendor at a time wouldn&#x27;t be fair "
        "to everyone else, so shipped improvements, updated docs, and disagreements "
        "about judgment all go into the next full regrade.",
    ],
    "fix_cta":  "Contact me with a factual error",

    # The rerun policy, stated once.
    "rerun_head": "Final scores, and what happens next.",
    "rerun_body": [
        "Every graded platform&#x27;s final score is posted with the full report "
        "behind it, so vendors can see exactly how they got their score.",
        "These scores are final. The preview before them had two goals:",
        "<b>1.</b> Get the community&#x27;s feedback on how the grading works, both the "
        "overall weighting and the details of each category.",
        "<b>2.</b> Give vendors time to fix the easy stuff: simple technical fixes "
        "that can raise their score.",
        "<strong>Every graded platform was regraded under methodology v1.2 for the "
        "December update.</strong> The scores are now final, and I won&#x27;t "
        "update this page again until the next regrade, planned for summer 2027.",
    ],
    # Short list closing the rerun section (Andrew, 2026-11-17).
    "rerun_changes_head": "What changed in v1.2, based on feedback",
    "rerun_changes": [
        "An API that&#x27;s free and works well now lands at A or B: two gates set the "
        "letter, so minor technical items can no longer cost a whole letter.",
        "Free stays central: a paid API add-on caps a platform at C; partly paid caps "
        "it at B.",
        "Coverage is graded against fixed, published checklists for each product type, "
        "checked against every graded platform&#x27;s docs.",
        "Testing only reads data, testers supply one API key, and I grade every "
        "platform three times on one fixed model.",
        "An official MCP server, the connection AI assistants use, moves any grade up "
        "one step.",
    ],
}


def banner_html(here=""):
    tag = (f'<span class="pre-tag">{COPY["banner_tag"]}</span>' if COPY["banner_tag"] else "")
    return (
        '<div class="pre-bar">\n  <div class="wrap">\n'
        f'    <p>{tag}{COPY["banner"]} '
        f'<a href="#correct">{COPY["banner_link"]}</a></p>\n'
        '  </div>\n</div>'
    )


def fix_html():
    ps = "\n        ".join(f'<p>{p}</p>' for p in COPY["fix_body"])
    return (
        f'<div class="fix-note" id="correct">\n'
        f'        <h3>{COPY["fix_head"]}</h3>\n'
        f'        {ps}\n'
        f'        <a class="btn btn-primary" href="{CONTACT}">{COPY["fix_cta"]}</a>\n'
        f'      </div>'
    )


def rerun_html():
    ps = "\n        ".join(
        f'<p class="sub" style="margin-top:{14 if i else 12}px;">{p}</p>'
        for i, p in enumerate(COPY["rerun_body"]))
    li = "".join(f'<li>{c}</li>' for c in COPY["rerun_changes"])
    return (f'<h2 class="h-lead">{COPY["rerun_head"]}</h2>\n        {ps}\n'
            f'        <h3 style="margin:26px 0 0;font-size:19px;">{COPY["rerun_changes_head"]}</h3>\n'
            f'        <ul class="feat">{li}</ul>')


# =============================================================================
# PER-VENDOR PAGES
# =============================================================================

CHECKS_JSON = HERE / "data" / "api-grader-checks.json"

# Category accent squares, matching the order of CAT_LABELS.
CAT_SQ = ["#2C7CB0", "#3f97cc", "#4bab8f", "#E0703C", "#e0a83c"]

MARK_LABEL = {"yes": "Yes", "partial": "Partial", "no": "No",
              "na": "N-A", "unverified": "Unverified"}


def load_checks():
    if not CHECKS_JSON.exists():
        raise SystemExit(
            "data/api-grader-checks.json is missing. Run:  python3 extract-api-grader-checks.py")
    return json.loads(CHECKS_JSON.read_text(encoding="utf-8"))


def code_up(s):
    """`foo` -> <code>foo</code>, after escaping. The reports use backticks
    heavily for endpoints and headers and they carry real meaning."""
    s = html_escape(s)
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", s)


def html_escape(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def grade_letter_class(g):
    return "g-" + g[0].lower()


def build_switcher(current):
    """Every graded vendor, in board order, as a one-click strip. This is the
    thing the modal was actually good at, so it has to survive the move to pages."""
    out = ['<div class="rc-switch" aria-label="Other platforms">']
    for _, _, companies in CATEGORIES:
        for co in companies:
            if co in NO_API:
                continue
            r = SHOWN.get(co)
            cur = ' aria-current="page"' if co == current else ""
            if r:
                chip = f'<span class="grade {grade_class(r["grade"])}">{r["grade"]}</span>'
                cls = ""
            else:
                chip = '<span class="grade grade-none">&middot;&middot;&middot;</span>'
                cls = ' class="is-pending"'
            out.append(f'<a href="{slug(co)}.html"{cls}{cur}>{chip}{co}</a>')
    out.append("</div>")
    return "\n        ".join(out)


def build_nextprev(current):
    order = [co for _, _, cos in CATEGORIES for co in cos if co not in NO_API]
    i = order.index(current)
    prev = order[i - 1] if i > 0 else order[-1]
    nxt = order[i + 1] if i < len(order) - 1 else order[0]
    return (
        '<div class="rc-nextprev">'
        f'<a href="{slug(prev)}.html">&larr; {prev}</a>'
        f'<a href="{slug(nxt)}.html">{nxt} &rarr;</a>'
        '</div>')


SUB_PAGE = """<!--
  PM API REPORT CARD - vendor detail page. GENERATED by build-report-card.py.
  Do not hand-edit: your changes are overwritten on the next build. Change the
  RESULTS entry, data/checks.json, or the SUB_PAGE template instead.
-->
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
{robots}<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="preconnect" href="https://use.typekit.net" crossorigin />
<title>{name} API Report Card &middot; Peter Lohmann</title>
<meta name="description" content="{name} scored {score}/100 ({grade}) on the PM API Report Card. All 27 checks, the evidence behind each mark, and the full report." />
{seo}
<link rel="icon" type="image/svg+xml" href="/favicon.svg" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="manifest" href="/site.webmanifest" />
<link rel="stylesheet" href="https://use.typekit.net/dik1zcl.css" media="print" onload="this.media='all'" />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" media="print" onload="this.media='all'" /><noscript><link rel="stylesheet" href="https://use.typekit.net/dik1zcl.css" /><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" /></noscript>
<link rel="stylesheet" href="/styles.css?v={asset_v}" />
<link rel="stylesheet" href="/api-grader/report.css?v=33" />
<style>
  .grade{{ display:inline-flex; align-items:center; justify-content:center; min-width:44px;
          padding:5px 10px; border-radius:8px; font-weight:800; font-size:14px;
          font-variant-numeric:tabular-nums; }}
  .grade-a{{ background:#e7f5ee; color:#248a5c; }}
  .grade-b{{ background:var(--wash); color:var(--primary-dark); }}
  .grade-c{{ background:#fdf3e0; color:#9a6a1c; }}
  .grade-d{{ background:#fdeade; color:#a95a24; }}
  .grade-f{{ background:#fdeaea; color:#a63b3b; }}
  .band.wash .panel, .band.wash .card,
  .band.wash .rc-checks, .band.wash .fix-note{{ background:var(--card); box-shadow:var(--shadow); }}
</style>
<!-- Analytics and RB2B are injected by site_common.finalize(), same as every other page. -->
</head>
<body>

<a class="skip" href="#main">Skip to content</a>

<nav class="top" aria-label="Primary">
  <div class="bar">
    <a class="brand" href="/">Peter <span>Lohmann</span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="navlinks">Menu</button>
    <div class="links" id="navlinks">
      <a href="/newsletter">Newsletter</a>
      <a href="/podcast">Podcast</a>
      <a href="/largest-pm-companies">Largest PM Companies</a>
      <a href="/api-grader/" class="active">API Grader</a>
      <div class="nav-group">
        <a href="/blog" class="nav-group-btn" aria-haspopup="true" aria-expanded="false">Resources</a>
        <div class="nav-menu" id="nav-resources">
          <a href="/blog">Blog</a>
          <a href="/courses/">Free Courses</a>
          <a href="/blog/ai-property-management-timeline/">AI Timeline</a>
          <a href="/peterbot">PeterBot</a>
        </div>
      </div>
      <a href="/report/">M&amp;A Report</a>
      <a href="/products">Products</a>
    </div>
    <a class="btn btn-navy btn-sm cta" href="/contact">Contact</a>
  </div>
</nav>

{banner}

<main id="main">

  <section class="band tight">
    <div class="wrap">
      <a class="rc-back" href="index.html#results">&larr; All platforms</a>
      <p class="rc-eyebrow">API Report Card &middot; {cat} &middot; Methodology v1.1</p>
      <h1 class="rc-title">{name}</h1>

      <div class="rc-slab">
        <div class="rc-score {gcls}">
          <div class="lab">Grade</div>
          <div class="rc-gnum">
            <span class="letter">{grade}</span>
            <span class="num">{score}<i>/100</i></span>
          </div>
          <div class="raw">{raw} raw</div>
        </div>
        <div class="rc-meta">
          <div><div class="k">Evidence tier</div><div class="v">{tier}</div></div>
          <div><div class="k">Date run</div><div class="v">{run}</div></div>
          <div><div class="k">Evaluating model</div><div class="v">{model}</div></div>
          <div><div class="k">Verification coverage</div><div class="v">{cov}</div></div>
          <div><div class="k">Live-test battery</div><div class="v">{battery}</div></div>
          <div><div class="k">Checks</div><div class="v">{nchecks} of 27 scored</div></div>
        </div>
      </div>

      <p class="disclosure-note" style="margin:18px 0 0;"><strong>NOTE:</strong> This grade is produced by an AI analysis run against the same published grading file, which you can <a href="{methfile}" download>download and check here</a>. The scope is deliberately narrow: API and data access. It is not Peter Lohmann&#x27;s opinion of {name} as a software platform, and it says nothing about {name}&#x27;s features, reliability, interface, support, or standing in the industry.</p>
      {v11note}
    </div>
  </section>

  <!-- CATEGORY SCORES -->
  <section class="band tight wash">
    <div class="wrap">
      <h2 class="h-lead">Where the points came from.</h2>
      <p class="sub" style="margin:10px 0 22px;">Five categories, each worth a fixed share of the 100 points. A category earns the fraction of its checks it passes, times its maximum.</p>
      <div class="rc-where">
        <div class="rc-cats">
          {catcards}
        </div>
        <div class="rc-rule" aria-hidden="true"></div>
        <div class="rc-scale">
          <h3>Letter grades are absolute, never curved.</h3>
          <p>The same numeric bands apply to every platform. Nothing here is scored relative to the rest of the board.</p>
          {bands}
        </div>
      </div>
    </div>
  </section>

  <!-- PLAIN-LANGUAGE READ -->
  <section class="band tight">
    <div class="wrap">
      <h2 class="h-lead">What this means for you.</h2>
      <p class="sub" style="margin:10px 0 26px;">One paragraph per category, in plain language.</p>
      {reads}
    </div>
  </section>

  <!-- ALL 27 CHECKS -->
  <section class="band tight wash" id="checks">
    <div class="wrap">
      <h2 class="h-lead">Every check, and why it scored that way.</h2>
      <p class="sub" style="margin:10px 0 24px;">The same 27 checks are applied to every platform. What changes is which are N-A and what the core objects mean for that kind of software. Each mark below is quoted from the run's own report. Marks are AI-generated and cover API access only.</p>
      {checkblocks}

      <div class="rc-pair" style="margin-top:26px;">
        <div class="panel">
          <h2>What works</h2>
          <ul class="rc-list">{strengths}</ul>
        </div>
        <div class="panel">
          <h2>What to watch</h2>
          <ul class="rc-list">{watch}</ul>
        </div>
      </div>
    </div>
  </section>

  <!-- DOWNLOADS -->
  <section class="band tight">
    <div class="wrap">
      <h2 class="h-lead">Check it yourself.</h2>
      <p class="sub" style="margin:10px 0 10px;">Both files behind this page, in full.</p>
      <p class="disclosure-note" style="margin:0 0 22px;"><strong>NOTE:</strong> Grades are AI-generated from the published grading file, and cover API access only.</p>
      <div class="rc-dl">
        <div class="card">
          <h3>{name}&rsquo;s full report</h3>
          <p>The complete markdown report this page is built from, including the evidence packet, the run metadata and every check in full.</p>
          {dlbtn}
        </div>
        <div class="card">
          <h3>The grading file</h3>
          <p>Methodology v{methver}, the exact rubric behind the score on this page. Same file, every platform graded on v{methver}. Run it yourself and compare.</p>
          <a class="btn btn-ghost" href="{methfile}" download>Download the methodology (v{methver})</a>
        </div>
      </div>
    </div>
  </section>

  <!-- CORRECTIONS -->
  <section class="band tight wash">
    <div class="wrap">
      {fixnote}
    </div>
  </section>

  <section class="band tight">
    <div class="wrap center">
      <p class="sponsor-note" style="justify-content:center;">
        Methodology inspired by <a href="https://saastr.ai/api-report-card" target="_blank" rel="noopener">SaaStr&rsquo;s AI Agent API Report Card</a>.
      </p>
    </div>
  </section>

</main>

<footer class="site">
  <div class="wrap">
    <div class="foot-grid">
      <div class="brand" style="font-weight:700;color:var(--navy);">Peter <span style="color:var(--primary);">Lohmann</span></div>
      <nav class="foot-links" aria-label="Footer">
        <a href="/">About</a>
        <a href="/newsletter">Newsletter</a>
        <a href="/podcast">Podcast</a>
        <a href="/largest-pm-companies">Largest PM Companies</a>
        <a href="/api-grader/">API Grader</a>
        <a href="/blog">Blog</a>
        <a href="/courses/">Free Courses</a>
        <a href="/report/">M&amp;A Report</a>
        <a href="/products">Products</a>
        <a href="/featured">Featured</a><a href="/sponsor/">Sponsor</a>
        <a href="/contact">Contact</a>
        <a href="https://www.linkedin.com/in/pslohmann/" target="_blank" rel="noopener">LinkedIn</a>
        <a href="/faq">FAQ</a>
      </nav>
    </div>
    <div class="foot-social" aria-label="Peter Lohmann on social media">
      <a href="https://www.youtube.com/@peterlohmann" target="_blank" rel="noopener" aria-label="YouTube"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.4.6A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.6 9.4.6 9.4.6s7.5 0 9.4-.6a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.5 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg></a>
      <a href="https://www.linkedin.com/in/pslohmann/" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.5 2h-17A1.5 1.5 0 0 0 2 3.5v17A1.5 1.5 0 0 0 3.5 22h17a1.5 1.5 0 0 0 1.5-1.5v-17A1.5 1.5 0 0 0 20.5 2zM8 19H5v-9h3zM6.5 8.3a1.7 1.7 0 1 1 0-3.5 1.7 1.7 0 0 1 0 3.5zM19 19h-3v-4.4c0-1 0-2.4-1.5-2.4S13 13.4 13 14.5V19h-3v-9h2.9v1.2h.04a3.2 3.2 0 0 1 2.9-1.6c3.1 0 3.7 2 3.7 4.7z"/></svg></a>
      <a href="https://x.com/pslohmann" target="_blank" rel="noopener" aria-label="X (formerly Twitter)"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.9 2H22l-7.6 8.7L23.3 22h-6.9l-5.4-7-6.2 7H1.7l8.1-9.3L.9 2h7.1l4.9 6.5zM17.7 20h1.9L7.1 4H5.1z"/></svg></a>
      <a href="https://www.facebook.com/lohmann" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M24 12a12 12 0 1 0-13.9 11.9v-8.4H7v-3.5h3.1V9.4c0-3 1.8-4.7 4.5-4.7 1.3 0 2.7.24 2.7.24v3H15.8c-1.5 0-2 .93-2 1.9v2.2h3.4l-.54 3.5h-2.9v8.4A12 12 0 0 0 24 12z"/></svg></a>
      <a href="https://www.instagram.com/peterlohmann_media/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.9.07 1.2.05 1.8.25 2.2.42.56.2.96.48 1.38.9.42.42.7.82.9 1.38.17.4.37 1 .42 2.2.06 1.3.07 1.7.07 4.9s0 3.6-.07 4.9c-.05 1.2-.25 1.8-.42 2.2a3.7 3.7 0 0 1-.9 1.38 3.7 3.7 0 0 1-1.38.9c-.4.17-1 .37-2.2.42-1.3.06-1.7.07-4.9.07s-3.6 0-4.9-.07c-1.2-.05-1.8-.25-2.2-.42a3.7 3.7 0 0 1-1.38-.9 3.7 3.7 0 0 1-.9-1.38c-.17-.4-.37-1-.42-2.2-.06-1.3-.07-1.7-.07-4.9s0-3.6.07-4.9c.05-1.2.25-1.8.42-2.2.2-.56.48-.96.9-1.38.42-.42.82-.7 1.38-.9.4-.17 1-.37 2.2-.42C8.4 2.2 8.8 2.2 12 2.2zm0 3.14A6.66 6.66 0 1 0 18.66 12 6.66 6.66 0 0 0 12 5.34zm0 10.98A4.32 4.32 0 1 1 16.32 12 4.32 4.32 0 0 1 12 16.32zm6.9-11.24a1.56 1.56 0 1 1-1.56-1.56 1.56 1.56 0 0 1 1.56 1.56z"/></svg></a>
      <a href="https://www.tiktok.com/@peterlohmann" target="_blank" rel="noopener" aria-label="TikTok"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.6 5.82A4.28 4.28 0 0 1 15.54 3h-3.09v12.4a2.59 2.59 0 0 1-2.59 2.5 2.59 2.59 0 0 1 0-5.18c.27 0 .52.04.76.12v-3.2a5.78 5.78 0 0 0-.76-.05A5.78 5.78 0 0 0 4.08 15.4a5.78 5.78 0 0 0 5.78 5.78 5.78 5.78 0 0 0 5.78-5.78V9.01a7.35 7.35 0 0 0 4.3 1.38V7.3a4.3 4.3 0 0 1-3.34-1.48z"/></svg></a>
    </div>
    <p class="disc">The content of this website is for informational purposes only and does not constitute professional advice. I may have <a href="/financial-interest-disclosure">consulting agreements with, or financial interests in</a>, companies mentioned on this website. Additionally, some of the links across this site may be affiliate links, meaning I may earn a commission if you make a purchase through those links. Always perform your own due diligence before making any financial or business decisions. <a href="/privacy-policy">Privacy Policy</a> &middot; <a href="/terms">Terms and Conditions</a></p>
  </div>
</footer>

<script>
(function(){{
  var t=document.querySelector('.nav-toggle'),l=document.getElementById('navlinks');
  if(t&&l){{t.addEventListener('click',function(){{
    var o=t.getAttribute('aria-expanded')==='true';
    t.setAttribute('aria-expanded',String(!o)); l.classList.toggle('open',!o);
  }});}}
  /* Measure what is pinned to the top of the screen: the nav, plus the preview
     bar when it is pinned (on phones it scrolls away instead). Both feed the
     jump targets' scroll-margin, so a heading never lands under the bar. */
  var nav=document.querySelector('nav.top'), bar=document.querySelector('.pre-bar');
  if(nav){{
    var sync=function(){{
      var stuck = bar && getComputedStyle(bar).position === 'sticky';
      var root=document.documentElement.style;
      root.setProperty('--nav-h', nav.offsetHeight+'px');
      root.setProperty('--prebar-h', (stuck ? bar.offsetHeight : 0)+'px');
    }};
    sync();
    window.addEventListener('resize', sync);
    window.addEventListener('orientationchange', sync);
    window.addEventListener('load', sync);
    if(window.ResizeObserver){{
      var ro=new ResizeObserver(sync); ro.observe(nav); if(bar) ro.observe(bar);
    }}
  }}
}})();
</script>
</body>
</html>
"""



def short(s, limit=46):
    """Trim a metadata line to its headline fact, on a word or clause boundary.

    The reports write these as full sentences ("100% (26 of 26 applicable checks
    verified; gate satisfied...)"). The slab wants the fact, not the sentence, and
    a blind character slice cuts words in half."""
    s = (s or "").strip()
    if not s:
        return "&ndash;"
    # Tidy what the reports write inconsistently: leftover bold markers, a space
    # before a percent sign, and a leading capital that varies run to run.
    s = s.replace("*", "").replace(" %", "%").strip()
    s = s[:1].upper() + s[1:]
    # Cut at the EARLIEST clause boundary, not the first one in list order:
    # "Steps 1-6 complete. Step 7 (idempotency)..." has a full stop before its
    # parenthesis, and checking "(" first kept the dangling "Step 7".
    cuts = [i for i in (s.find(sep) for sep in (". ", "; ", ";", "(", " - ", " \u2014 "))
            if 0 < i <= limit]
    if cuts:
        return s[:min(cuts)].strip(" .,;:")
    if len(s) <= limit:
        return s
    cut = s[:limit].rsplit(" ", 1)[0]
    return cut.rstrip(" .,;:") + "&hellip;"



# Letter bands, laid out three to a row so each letter family shares one, with F
# spanning the full width because it is a single open-ended band. Straight from
# the methodology; these are absolute and are never curved to the board.
GRADE_BANDS = [
    ("A+", "97-100"), ("A", "93-96"),  ("A-", "90-92"),
    ("B+", "87-89"),  ("B", "83-86"),  ("B-", "80-82"),
    ("C+", "77-79"),  ("C", "73-76"),  ("C-", "70-72"),
    ("D+", "67-69"),  ("D", "63-66"),  ("D-", "60-62"),
    ("F",  "below 60"),
]


def build_bands(grade):
    out = ['<div class="rc-bands" aria-label="Letter grade bands">']
    for g, rng in GRADE_BANDS:
        fam = "b-" + g[0].lower()
        wide = " f" if g == "F" else ""
        now = ' data-now="1"' if g == grade else ""
        lab = ' aria-current="true"' if g == grade else ""
        out.append(
            f'<div class="rc-band {fam}{wide}"{now}{lab}>'
            f'<span class="g">{g.replace("-", "&minus;")}</span>'
            f'<span class="r">{rng}</span></div>')
    out.append("</div>")
    return "\n        ".join(out)


PENDING_PAGE = """<!--
  PM API REPORT CARD - platform not yet graded. GENERATED by build-report-card.py.
  When a report lands, add the RESULTS entry and rerun; this file is replaced by
  the full vendor page automatically.
-->
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
{robots}<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="preconnect" href="https://use.typekit.net" crossorigin />
<title>{name} API Report Card &middot; Peter Lohmann</title>
<meta name="description" content="{name} has not been graded yet on the PM API Report Card. Here is what will be checked, and how to get it graded sooner." />
{seo}
<link rel="icon" type="image/svg+xml" href="/favicon.svg" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="manifest" href="/site.webmanifest" />
<link rel="stylesheet" href="https://use.typekit.net/dik1zcl.css" media="print" onload="this.media='all'" />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" media="print" onload="this.media='all'" /><noscript><link rel="stylesheet" href="https://use.typekit.net/dik1zcl.css" /><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" /></noscript>
<link rel="stylesheet" href="/styles.css?v={asset_v}" />
<link rel="stylesheet" href="/api-grader/report.css?v=33" />
<style>
  .grade{{ display:inline-flex; align-items:center; justify-content:center; min-width:44px;
          padding:5px 10px; border-radius:8px; font-weight:800; font-size:14px;
          font-variant-numeric:tabular-nums; }}
  .grade-a{{ background:#e7f5ee; color:#248a5c; }}
  .grade-b{{ background:var(--wash); color:var(--primary-dark); }}
  .grade-c{{ background:#fdf3e0; color:#9a6a1c; }}
  .grade-d{{ background:#fdeade; color:#a95a24; }}
  .grade-f{{ background:#fdeaea; color:#a63b3b; }}
  .grade-none{{ background:var(--wash-soft); color:#9aa8b4; }}
  .band.wash .panel, .band.wash .card,
  .band.wash .rc-checks, .band.wash .fix-note{{ background:var(--card); box-shadow:var(--shadow); }}
</style>
<!-- Analytics and RB2B are injected by site_common.finalize(), same as every other page. -->
</head>
<body>

<a class="skip" href="#main">Skip to content</a>

<nav class="top" aria-label="Primary">
  <div class="bar">
    <a class="brand" href="/">Peter <span>Lohmann</span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="navlinks">Menu</button>
    <div class="links" id="navlinks">
      <a href="/newsletter">Newsletter</a>
      <a href="/podcast">Podcast</a>
      <a href="/largest-pm-companies">Largest PM Companies</a>
      <a href="/api-grader/" class="active">API Grader</a>
      <div class="nav-group">
        <a href="/blog" class="nav-group-btn" aria-haspopup="true" aria-expanded="false">Resources</a>
        <div class="nav-menu" id="nav-resources">
          <a href="/blog">Blog</a>
          <a href="/courses/">Free Courses</a>
          <a href="/blog/ai-property-management-timeline/">AI Timeline</a>
          <a href="/peterbot">PeterBot</a>
        </div>
      </div>
      <a href="/report/">M&amp;A Report</a>
      <a href="/products">Products</a>
    </div>
    <a class="btn btn-navy btn-sm cta" href="/contact">Contact</a>
  </div>
</nav>

{banner}

<main id="main">

  <section class="band tight">
    <div class="wrap">
      <a class="rc-back" href="index.html#results">&larr; All platforms</a>
      <p class="rc-eyebrow">API Report Card &middot; {cat} &middot; Methodology v1.2</p>
      <h1 class="rc-title">{name}</h1>

      <div class="rc-slab">
        <div class="rc-score is-pending">
          <div class="lab">Status</div>
          <div class="rc-gnum">
            <span class="pend-dot" aria-hidden="true"></span>
            <span class="pend-word">{status}</span>
          </div>
          <div class="raw">{raw}</div>
        </div>
        <div class="rc-meta">
          <div><div class="k">Grade</div><div class="v">&ndash;</div></div>
          <div><div class="k">Date run</div><div class="v">&ndash;</div></div>
          <div><div class="k">Evidence tier</div><div class="v">&ndash;</div></div>
          <div><div class="k">Methodology</div><div class="v">v1.2</div></div>
          <div><div class="k">Checks</div><div class="v">28</div></div>
          <div><div class="k">Category</div><div class="v">{cat}</div></div>
        </div>
      </div>

      <p class="disclosure-note" style="margin:18px 0 0;"><strong>NOTE:</strong> Grades on this site are produced by an AI analysis run against the same published grading file, and cover API access only. They are not Peter Lohmann&#x27;s opinion of a platform, its features, reliability, interface, support, or standing in the industry.</p>

      <p class="sub" style="margin-top:24px;max-width:70ch;">{intro}</p>
    </div>
  </section>

  <!-- WHAT WILL BE GRADED -->
  <section class="band tight wash">
    <div class="wrap">
      <h2 class="h-lead">What {name} will be graded on.</h2>
      <p class="sub" style="margin:10px 0 0;max-width:70ch;">The same grading file as every platform on the board, methodology v1.2. Two gates set the letter: open access (can you get a key, and does API access cost extra) and documented coverage (how much of the work a platform like this one does is available through the API). Twenty-two design, access-control, and documentation checks set the score inside that letter, and an official MCP server adds one step. Nothing is tuned per vendor, and grades are never curved against the rest of the board.</p>
      <p class="sub" style="margin:14px 0 0;"><a href="/api-grader/#what-gets-graded">How v1.2 grades</a> &middot; <a href="/files/methodology-v1.2.md" download>Download the methodology (v1.2)</a></p>
    </div>
  </section>

  <!-- GET IT GRADED -->
  <section class="band tight">
    <div class="wrap">
      <div class="rc-pair">
        <div class="panel t-blue">
          <h2>Work at {name}?</h2>
          <p>The fastest way onto the board is to run the grading file against your own API and send the result. It is the same file used for every platform here, it is public, and there is nothing in it that grades anyone favourably.</p>
          <p style="margin-top:16px;"><a class="btn btn-primary" href="/files/methodology-v1.2.md" download>Download the grading file</a></p>
        </div>
        <div class="panel t-orange">
          <h2>Use {name} and want it graded?</h2>
          <p>Say so. The order platforms get graded in is driven by what property managers actually ask about, and a request from an operator moves a platform up the list faster than anything else.</p>
          <p style="margin-top:16px;"><a class="btn btn-ghost" href="{contact}">Ask for {name} next</a></p>
        </div>
      </div>
    </div>
  </section>

  <!-- CORRECTIONS -->
  <section class="band tight wash">
    <div class="wrap">
      {fixnote}
    </div>
  </section>

  <section class="band tight">
    <div class="wrap center">
      <p class="sponsor-note" style="justify-content:center;">
        Methodology inspired by <a href="https://saastr.ai/api-report-card" target="_blank" rel="noopener">SaaStr&rsquo;s AI Agent API Report Card</a>.
      </p>
    </div>
  </section>

</main>

<footer class="site">
  <div class="wrap">
    <div class="foot-grid">
      <div class="brand" style="font-weight:700;color:var(--navy);">Peter <span style="color:var(--primary);">Lohmann</span></div>
      <nav class="foot-links" aria-label="Footer">
        <a href="/">About</a>
        <a href="/newsletter">Newsletter</a>
        <a href="/podcast">Podcast</a>
        <a href="/largest-pm-companies">Largest PM Companies</a>
        <a href="/api-grader/">API Grader</a>
        <a href="/blog">Blog</a>
        <a href="/courses/">Free Courses</a>
        <a href="/report/">M&amp;A Report</a>
        <a href="/products">Products</a>
        <a href="/featured">Featured</a><a href="/sponsor/">Sponsor</a>
        <a href="/contact">Contact</a>
        <a href="https://www.linkedin.com/in/pslohmann/" target="_blank" rel="noopener">LinkedIn</a>
        <a href="/faq">FAQ</a>
      </nav>
    </div>
    <div class="foot-social" aria-label="Peter Lohmann on social media">
      <a href="https://www.youtube.com/@peterlohmann" target="_blank" rel="noopener" aria-label="YouTube"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.4.6A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.6 9.4.6 9.4.6s7.5 0 9.4-.6a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.5 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg></a>
      <a href="https://www.linkedin.com/in/pslohmann/" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.5 2h-17A1.5 1.5 0 0 0 2 3.5v17A1.5 1.5 0 0 0 3.5 22h17a1.5 1.5 0 0 0 1.5-1.5v-17A1.5 1.5 0 0 0 20.5 2zM8 19H5v-9h3zM6.5 8.3a1.7 1.7 0 1 1 0-3.5 1.7 1.7 0 0 1 0 3.5zM19 19h-3v-4.4c0-1 0-2.4-1.5-2.4S13 13.4 13 14.5V19h-3v-9h2.9v1.2h.04a3.2 3.2 0 0 1 2.9-1.6c3.1 0 3.7 2 3.7 4.7z"/></svg></a>
      <a href="https://x.com/pslohmann" target="_blank" rel="noopener" aria-label="X (formerly Twitter)"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.9 2H22l-7.6 8.7L23.3 22h-6.9l-5.4-7-6.2 7H1.7l8.1-9.3L.9 2h7.1l4.9 6.5zM17.7 20h1.9L7.1 4H5.1z"/></svg></a>
      <a href="https://www.facebook.com/lohmann" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M24 12a12 12 0 1 0-13.9 11.9v-8.4H7v-3.5h3.1V9.4c0-3 1.8-4.7 4.5-4.7 1.3 0 2.7.24 2.7.24v3H15.8c-1.5 0-2 .93-2 1.9v2.2h3.4l-.54 3.5h-2.9v8.4A12 12 0 0 0 24 12z"/></svg></a>
      <a href="https://www.instagram.com/peterlohmann_media/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.9.07 1.2.05 1.8.25 2.2.42.56.2.96.48 1.38.9.42.42.7.82.9 1.38.17.4.37 1 .42 2.2.06 1.3.07 1.7.07 4.9s0 3.6-.07 4.9c-.05 1.2-.25 1.8-.42 2.2a3.7 3.7 0 0 1-.9 1.38 3.7 3.7 0 0 1-1.38.9c-.4.17-1 .37-2.2.42-1.3.06-1.7.07-4.9.07s-3.6 0-4.9-.07c-1.2-.05-1.8-.25-2.2-.42a3.7 3.7 0 0 1-1.38-.9 3.7 3.7 0 0 1-.9-1.38c-.17-.4-.37-1-.42-2.2-.06-1.3-.07-1.7-.07-4.9s0-3.6.07-4.9c.05-1.2.25-1.8.42-2.2.2-.56.48-.96.9-1.38.42-.42.82-.7 1.38-.9.4-.17 1-.37 2.2-.42C8.4 2.2 8.8 2.2 12 2.2zm0 3.14A6.66 6.66 0 1 0 18.66 12 6.66 6.66 0 0 0 12 5.34zm0 10.98A4.32 4.32 0 1 1 16.32 12 4.32 4.32 0 0 1 12 16.32zm6.9-11.24a1.56 1.56 0 1 1-1.56-1.56 1.56 1.56 0 0 1 1.56 1.56z"/></svg></a>
      <a href="https://www.tiktok.com/@peterlohmann" target="_blank" rel="noopener" aria-label="TikTok"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.6 5.82A4.28 4.28 0 0 1 15.54 3h-3.09v12.4a2.59 2.59 0 0 1-2.59 2.5 2.59 2.59 0 0 1 0-5.18c.27 0 .52.04.76.12v-3.2a5.78 5.78 0 0 0-.76-.05A5.78 5.78 0 0 0 4.08 15.4a5.78 5.78 0 0 0 5.78 5.78 5.78 5.78 0 0 0 5.78-5.78V9.01a7.35 7.35 0 0 0 4.3 1.38V7.3a4.3 4.3 0 0 1-3.34-1.48z"/></svg></a>
    </div>
    <p class="disc">The content of this website is for informational purposes only and does not constitute professional advice. I may have <a href="/financial-interest-disclosure">consulting agreements with, or financial interests in</a>, companies mentioned on this website. Additionally, some of the links across this site may be affiliate links, meaning I may earn a commission if you make a purchase through those links. Always perform your own due diligence before making any financial or business decisions. <a href="/privacy-policy">Privacy Policy</a> &middot; <a href="/terms">Terms and Conditions</a></p>
  </div>
</footer>

<script>
(function(){{
  var t=document.querySelector('.nav-toggle'),l=document.getElementById('navlinks');
  if(t&&l){{t.addEventListener('click',function(){{
    var o=t.getAttribute('aria-expanded')==='true';
    t.setAttribute('aria-expanded',String(!o)); l.classList.toggle('open',!o);
  }});}}
  /* Measure what is pinned to the top of the screen: the nav, plus the preview
     bar when it is pinned (on phones it scrolls away instead). Both feed the
     jump targets' scroll-margin, so a heading never lands under the bar. */
  var nav=document.querySelector('nav.top'), bar=document.querySelector('.pre-bar');
  if(nav){{
    var sync=function(){{
      var stuck = bar && getComputedStyle(bar).position === 'sticky';
      var root=document.documentElement.style;
      root.setProperty('--nav-h', nav.offsetHeight+'px');
      root.setProperty('--prebar-h', (stuck ? bar.offsetHeight : 0)+'px');
    }};
    sync();
    window.addEventListener('resize', sync);
    window.addEventListener('orientationchange', sync);
    window.addEventListener('load', sync);
    if(window.ResizeObserver){{
      var ro=new ResizeObserver(sync); ro.observe(nav); if(bar) ro.observe(bar);
    }}
  }}
}})();
</script>
</body>
</html>
"""


def build_pending_page(co, cat_heading):
    """A platform on the list that has not been graded yet. Says so plainly, shows
    what the run will cover, and gives both a vendor and an operator a way in."""
    from urllib.parse import quote
    cards = []
    for i, (label, mx) in enumerate(CAT_LABELS):
        cards.append(
            f'<div class="rc-cat is-pending">'
            f'<div class="rc-cat-top">'
            f'<div><div class="n">Category {i+1}</div><h3>{label}</h3></div>'
            f'<div class="p"><span class="pend-pts">&ndash;</span><i> / {mx}</i></div>'
            f'</div>'
            f'<div class="rc-bar"><span style="width:0"></span></div>'
            f'</div>')
    looking = co in LOOKING
    if co in WITHHELD_NO_GRADE:
        status = "Not graded<br />yet"
        intro = (f"{co} is on the list but does not have a grade yet. Note: a first run "
                 f"under methodology v1.2 could not produce one. "
                 + WITHHELD_NO_GRADE[co].split(": ", 1)[1][:1].upper()
                 + WITHHELD_NO_GRADE[co].split(": ", 1)[1][1:]
                 + " Nothing here is a judgement about the product or its API.")
    elif looking:
        status = "Looking for<br />a customer"
        intro = (f"{co} is on the list but has not been graded yet, and it needs "
                 f"someone who actually uses it. Grading runs against a real "
                 f"account, so a platform stays here until an operator runs the "
                 f"file against their own. Nothing on this page is a judgement "
                 f"about the product or its API.")
    else:
        status = "Not graded<br />yet"
        intro = (f"{co} is on the list but has not been graded yet. Nothing here "
                 f"is a judgement about the product or its API: it means the run "
                 f"has not happened. When it does, this page fills in with the "
                 f"score, every check and the full report, exactly like every "
                 f"platform already graded.")
    raw = "Not yet graded"
    return PENDING_PAGE.format(
        raw=raw,
        name=co,
        name_url=quote(co),
        status=status,
        intro=intro,
        contact=CONTACT,
        cat=re.sub("&amp;", "&", cat_heading),
        catcards="\n        ".join(cards),
        bands=build_bands(None),
        fixnote=fix_html(),
        banner=banner_html(co),
        asset_v=ASSET_V,
        robots='<meta name="robots" content="noindex, follow" />\n',
        seo=seo_pending(co),
    )


# =============================================================================
# v1.2 PLATFORM PAGE (methodology v1.2, added 2026-11-17)
#
# Same chrome as SUB_PAGE (head, nav, banner, footer, scripts): the template is
# SUB_PAGE with its <main> swapped for V12_MAIN, so a change to the shared parts
# of SUB_PAGE reaches both. The body follows the "What gets graded" structure on
# /api-grader/: the two gates that set the letter, the three groups that set
# placement, and the MCP step. Styles live in api-grader/report.css ("v1.2
# platform page" section).
# =============================================================================

V12_MAIN = """<main id="main">

  <section class="band tight">
    <div class="wrap">
      <a class="rc-back" href="index.html#results">&larr; All platforms</a>
      <p class="rc-eyebrow">API Report Card &middot; {cat} &middot; Methodology v1.2</p>
      <h1 class="rc-title">{name}</h1>
      <p class="rc-status">{pill}<span>{graded_word} under methodology v1.2, run {run}</span></p>

      <div class="rc-slab">
        <div class="rc-score {gcls}">
          <div class="lab">Grade</div>
          <div class="rc-gnum">
            <span class="letter">{grade}</span>
            <span class="num">{score}<i>/100</i></span>
          </div>
          <div class="raw">{rawline}</div>
        </div>
        <div class="rc-meta">
          <div><div class="k">Evidence tier</div><div class="v">{tier}</div></div>
          <div><div class="k">Date run</div><div class="v">{run}</div></div>
          <div><div class="k">Evaluating model</div><div class="v">{model}</div></div>
          <div><div class="k">Product type</div><div class="v">{ptype}</div></div>
          <div><div class="k">Methodology</div><div class="v">v1.2, graded 3 times</div></div>
          <div><div class="k">Checks</div><div class="v">{checkcount}</div></div>
        </div>
      </div>

      <p class="disclosure-note" style="margin:18px 0 0;"><strong>NOTE:</strong> This grade is produced by an AI analysis run against the same published grading file, which you can <a href="/files/methodology-v1.2.md" download>download and check here</a>. The scope is deliberately narrow: API and data access. It is not Peter Lohmann&#x27;s opinion of {name} as a software platform, and it says nothing about {name}&#x27;s features, reliability, interface, support, or standing in the industry.</p>
    </div>
  </section>

  <!-- HOW THE GRADE WAS REACHED -->
  <section class="band tight wash" id="grade">
    <div class="wrap">
      <h2 class="h-lead">How {name} got its grade.</h2>
      <p class="sub" style="margin:10px 0 22px;">Two gates set the letter, and the lower one wins. The other checks set the score inside that letter&#x27;s range, and an official MCP server can add one step.</p>
      {ladder}
      <p class="lad-more"><a href="/api-grader/#what-gets-graded">How grading works &rarr;</a></p>
    </div>
  </section>

  <!-- VERDICT -->
  <section class="band tight">
    <div class="wrap">
      <h2 class="h-lead">Summary.</h2>
      <div class="panel t-blue v12-bottom">
        <p>{bottom}</p>
        {fit}
      </div>
      <div class="rc-pair" style="margin-top:18px;">
        <div class="panel">
          <h2>What works</h2>
          <ul class="rc-list">{strengths}</ul>
        </div>
        <div class="panel">
          <h2>What to watch</h2>
          <ul class="rc-list">{watch}</ul>
        </div>
      </div>
    </div>
  </section>

  <!-- THE FIVE GROUPS: result, plain-English read and checks for each -->
  <section class="band tight wash sec-band" id="checks">
    <div class="wrap">
      <p class="tech-note">Dig into the technical details. Tap a section to open it.</p>
      <details class="sec-acc">
      <summary><h2 class="h-lead">What gets graded, and how {name} did.</h2></summary>
      <div class="sec-acc-body">
      <p class="sub" style="margin:10px 0 22px;">The same 28 checks in five groups as <a href="/api-grader/#what-gets-graded">What gets graded</a>, applied to every platform. Each mark below is from the run&#x27;s own report. Marks are AI-generated and cover API access only.</p>
      <div class="acc-list v12-groups">
        {groups}
      </div>
      </div>
      </details>
    </div>
  </section>

  <!-- COVERAGE CHECKLIST (gate 2) -->
  <section class="band tight sec-band" id="checklist">
    <div class="wrap">
      <details class="sec-acc">
      <summary><h2 class="h-lead">The coverage checklist.</h2></summary>
      <div class="sec-acc-body">
      <p class="sub" style="margin:10px 0 8px;">Gate 2 is scored against the published checklist for {ptype_lc} software, fixed before the API was inspected and the same for every platform of that type. Critical items weigh 3, important items 2, and optional items 1. An item scores 1 when it is present with the operations it needs, 0.5 when it is partial, read-only where writes are expected, or only announced by an alert, and 0 when the published documentation shows no way to do it.</p>
      <p class="sub" style="margin:0 0 22px;"><strong>{name} earned {ck_earned} of {ck_weight} weight points: {ck_cov} coverage.</strong></p>
      {checklist}
      </div>
      </details>
    </div>
  </section>

  <!-- THREE RUNS -->
  <section class="band tight wash sec-band" id="runs">
    <div class="wrap">
      <details class="sec-acc">
      <summary><h2 class="h-lead">Three independent grading runs.</h2></summary>
      <div class="sec-acc-body">
      <p class="sub" style="margin:10px 0 22px;">PLM graded the same frozen evidence three separate times on the same model. Disagreements are settled against the evidence, not averaged.</p>
      {runs}
      </div>
      </details>
    </div>
  </section>

  <!-- DOWNLOADS -->
  <section class="band tight">
    <div class="wrap">
      <h2 class="h-lead">Check it yourself.</h2>
      <p class="sub" style="margin:10px 0 10px;">Both files behind this page, in full.</p>
      <p class="disclosure-note" style="margin:0 0 22px;"><strong>NOTE:</strong> Grades are AI-generated from the published grading file, and cover API access only.</p>
      <div class="rc-dl">
        <div class="card">
          <h3>{name}&rsquo;s full report</h3>
          <p>The complete Markdown report this page is built from, including the evidence packet, the three grading runs, and every check in full.</p>
          {dlbtn}
        </div>
        <div class="card">
          <h3>The grading file</h3>
          <p>Methodology v1.2, the exact rubric behind this grade. Same file, every platform. Run it yourself and compare.</p>
          <a class="btn btn-ghost" href="/files/methodology-v1.2.md" download>Download the methodology</a>
        </div>
      </div>
      <div class="v12-method">
        <h3>How methodology v1.2 grades</h3>
        <p>Two gates, open access and documented capability, each allow a highest letter, and the lower one becomes the letter. The share of design, access-control, and documentation checks a platform passes sets its score inside that letter&#x27;s range, and an official MCP server moves the grade up one step. <a href="/api-grader/#what-gets-graded">See what gets graded</a></p>
      </div>
    </div>
  </section>

  <!-- CORRECTIONS -->
  <section class="band tight wash">
    <div class="wrap">
      {fixnote}
    </div>
  </section>

  <section class="band tight">
    <div class="wrap center">
      <p class="sponsor-note" style="justify-content:center;">
        Methodology inspired by <a href="https://saastr.ai/api-report-card" target="_blank" rel="noopener">SaaStr&rsquo;s AI Agent API Report Card</a>.
      </p>
    </div>
  </section>

<script>
/* The technical sections start closed. A link to one (or to anything inside one)
   opens it first, so in-page links still land on what they point at. */
(function(){{
  function reveal(id){{
    var t = id && document.getElementById(id); if(!t) return;
    var inner = t.querySelector && t.querySelector('details.sec-acc'); if(inner) inner.open = true;
    for(var e=t; e; e=e.parentElement){{ if(e.tagName==='DETAILS') e.open = true; }}
  }}
  document.addEventListener('click', function(ev){{
    var a = ev.target.closest && ev.target.closest('a[href^="#"]');
    if(a) reveal(a.getAttribute('href').slice(1));
  }}, true);
  window.addEventListener('hashchange', function(){{ reveal(location.hash.slice(1)); }});
  if(location.hash){{ reveal(location.hash.slice(1)); var t=document.getElementById(location.hash.slice(1)); if(t) t.scrollIntoView(); }}
}})();
</script>
</main>"""

_SP_HEAD, _SP_REST = SUB_PAGE.split('<main id="main">', 1)
_SP_FOOT = _SP_REST.split('</main>', 1)[1]
_V11_DESC = ("{name} scored {score}/100 ({grade}) on the PM API Report Card. "
             "All 27 checks, the evidence behind each mark, and the full report.")
assert _V11_DESC in _SP_HEAD, "SUB_PAGE description changed: update _V11_DESC"
SUB_PAGE_V12 = (_SP_HEAD.replace(_V11_DESC, "{desc}") + V12_MAIN + _SP_FOOT)

GROUP_INFO = [
    # number, title (as on /api-grader/ "What gets graded"), tag
    (1, "Accessibility and Cost + Functional Coverage and Usefulness", "sets the letter"),
    (2, "API Design, Reliability, and Operability", "sets placement"),
    (3, "Access Control and Safe Automation", "sets placement"),
    (4, "Documentation and AI-Agent Readiness", "sets placement"),
    (5, "Official MCP Server", "+1 step"),
]
KIND_LABEL = {"object": "Object", "workflow": "Workflow", "lifecycle": "Lifecycle action"}
STATE_LABEL = {"present": ("Present", "m-yes"), "partial": ("Partial", "m-partial"),
               "alert-only": ("Alert only", "m-partial"), "absent": ("Absent", "m-no"),
               "read-only": ("Read only", "m-partial"),
               "na": ("N-A", "m-na"), "n-a": ("N-A", "m-na"),
               "unverified": ("Unverified", "m-unverified")}
GATE2_RULE = {
    "A": "85% or more, with writes at 70% or more and change alerts: allows an A",
    "B": "60% or more allows a B",
    "C": "35% to 59% allows a C",
    "D": "Below 35% allows a D",
}
SEGS = [("D", 60, 69, "s-d"), ("C", 70, 79, "s-c"), ("B", 80, 89, "s-b"),
        ("A", 90, 96, "s-a"), ("A+", 97, 100, "s-ap")]
ARROW_UP = ('<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="currentColor" '
            'stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            '<path d="M12 19V5M5 12l7-7 7 7"/></svg>')


def _g(letter, extra=""):
    """A letter chip, using the page's .grade colours."""
    return f'<b class="grade grade-{letter[0].lower()}{extra}">{letter}</b>'


def _mark(m):
    m = str(m).strip().lower()
    pct = mark_pct(m)
    if pct:
        return f'<span class="mark m-pct">{pct}</span>'
    return f'<span class="mark m-{m}">{MARK_LABEL.get(m, m)}</span>'


def _seg_pos(score):
    """Where a score sits on the five equal D / C / B / A / A+ segments, in %."""
    for i, (_, lo, hi, _) in enumerate(SEGS):
        if lo <= score <= hi:
            return (i + (score - lo + 0.5) / (hi - lo + 1)) / len(SEGS) * 100
    return 0.0


def _seg_index(score):
    return next((i for i, (_, lo, hi, _) in enumerate(SEGS) if lo <= score <= hi), None)


def v12_binding_text(d):
    return {"none": "Both gates allow an A, so neither held it back.",
            "gate1": "Gate 1, open access, set the letter.",
            "gate2": "Gate 2, documented capability, set the letter.",
            "both": f"Both gates allow a {d['letter']}."}[d["binding_gate"]]


def v12_gate2_reason(g2):
    """Plain-English reason for the letter gate 2 allows."""
    if g2["allows"] == "B" and g2["critical_zero"]:
        return "A critical item at zero rules out an A"
    if g2["allows"] == "B" and float(g2["coverage_pct"]) >= 85:
        return "85% or more, but without the writes or change alerts an A needs: allows a B"
    return GATE2_RULE[g2["allows"]]


# Flow chart lines from the two gates to "Letter from the gates" (Andrew, 2026-12-09):
# more room (the same gap as from the letter box down to the score bar), gentle
# curves, and the line from the gate that set the letter drawn darker and heavier.
# When both gates allow the same letter, both lines are drawn strong.
# Approved and rolled out to every vendor page on 2026-12-09.
LAD_JOIN_OLD = ('<svg class="lad-join" viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true">'
                '<path d="M25 0 L50 38 M75 0 L50 38" fill="none" stroke="#8aa0b2" stroke-width="2" '
                'vector-effect="non-scaling-stroke"/></svg>')


def lad_join(d):
    """Brace-shaped join (Andrew's mockup, 2026-12-09): each line drops from its gate,
    turns a rounded corner, runs flat toward the middle, then curves down into the
    arrow. Built from bordered boxes so the corners stay round at any width."""
    b = d["binding_gate"]
    strong = {"gate1": (True, False), "gate2": (False, True)}.get(b, (True, True))
    def side(name, on):
        st = " is-strong" if on else ""
        return (f'<span class="lj-{name}-run{st}"></span>'
                f'<span class="lj-{name}-dip{st}"></span>')
    return ('<div class="lad-join lad-join2" aria-hidden="true">'
            f'{side("l", strong[0])}{side("r", strong[1])}</div>')


def v12_ladder(co, d):
    """The platform's own path through the ladder, always visible."""
    g1, g2, pl, mcp = d["gate1"], d["gate2"], d["placement"], d["mcp"]
    marks = {c["id"]: c["mark"] for c in d["checks"]}
    pre, final = d["pre_mcp"]["score"], d["score"]
    e = sum(float(pl[k][0]) for k in ("c2", "c3", "c4"))
    a = sum(int(pl[k][1]) for k in ("c2", "c3", "c4"))
    g1_rule = {"A": "Both yes: allows an A", "B": "A partial, no no: allows a B at most",
               "C": "A no on either: allows a C at most"}[g1["allows"]]
    gate1 = (
        '<div class="lad-box">'
        '<p class="lad-h">Gate 1: Open access</p>'
        '<ul class="lad-rows">'
        f'<li><span>Self-serve API key (C5.1)</span>{_mark(g1["c5_1"])}</li>'
        f'<li><span>Not commercially gated (C5.2)</span>{_mark(g1["c5_2"])}</li>'
        '</ul>'
        f'<p class="lad-allow"><span>Allows</span>{_g(g1["allows"])}<i>{g1_rule}</i></p>'
        '</div>')
    crit = "Yes, rules out an A" if g2["critical_zero"] else "None"
    gate2 = (
        '<div class="lad-box">'
        '<p class="lad-h">Gate 2: Documented capability</p>'
        '<ul class="lad-rows">'
        f'<li><span>Checklist coverage <i>({fmt_pts(g2["earned"])} of {g2["weight"]} weight)</i></span>'
        f'<b class="lad-v">{fmt_pct(g2["coverage_pct"])}</b></li>'
        f'<li><span>Write coverage (C1.2)</span><b class="lad-v">{fmt_pct(g2["write_pct"])}</b></li>'
        f'<li><span>Change alerts (C1.4)</span>{_mark(g2["c1_4"])}</li>'
        f'<li><span>Critical item at zero</span><b class="lad-v">{crit}</b></li>'
        '</ul>'
        f'<p class="lad-allow"><span>Allows</span>{_g(g2["allows"])}<i>{v12_gate2_reason(g2)}</i></p>'
        '</div>')
    # The score bar, with this platform's score pinned above it and, when the MCP
    # step applied, its score before the step marked below it.
    segs = "".join(
        f'<div class="lad-seg {cls}{" is-here" if _seg_index(final) == i else ""}">'
        f'<b>{g}</b>{lo}-{hi}</div>'
        for i, (g, lo, hi, cls) in enumerate(SEGS))
    pins = (f'<span class="lad-pin" style="left:{_seg_pos(final):.1f}%">'
            f'<b>{final}</b></span>')
    if mcp["has"]:
        pins += (f'<span class="lad-pin is-pre" style="left:{_seg_pos(pre):.1f}%">'
                 f'<b>{pre} before MCP</b></span>')
    if mcp["has"]:
        mcp_html = (f'<div class="mcp-card is-on"><h4 class="lad-h4" style="margin:0 0 6px;">'
                    f'<span class="lad-mcp">{ARROW_UP}MCP step applied: {pre} '
                    f'({d["pre_mcp"]["grade"]}) to {final} ({d["grade"]})</span></h4>'
                    f'<p>{mcp["note"]}</p></div>')
    else:
        mcp_html = (f'<div class="mcp-card is-off"><h4 class="lad-h4" style="margin:0 0 6px;">'
                    f'MCP step not applied</h4><p>{mcp["note"]}</p></div>')
    return (
        '<div class="v12-ladder" aria-label="How the grade was reached">'
        f'<div class="lad-gates">{gate1}{gate2}</div>'
        f'{lad_join(d)}'
        '<div class="lad-stem lad-m is-strong" aria-hidden="true"></div>'
        '<div class="lad-tip is-strong" aria-hidden="true"></div>'
        f'<div class="lad-min">Letter from the gates: {d["letter"]}'
        f'<span class="lad-why">{v12_binding_text(d)}</span></div>'
        '<div class="lad-stem lad-stem-out is-strong" aria-hidden="true"></div>'
        '<div class="lad-tip is-strong" aria-hidden="true"></div>'
        f'<div class="lad-track{" has-pre" if mcp["has"] else ""}">'
        f'<div class="lad-bar">{segs}</div>{pins}</div>'
        f'<p class="lad-cap"><strong>Placement:</strong> {co} earned {fmt_pts(e)} of {a} '
        f'design, access-control, and documentation checks ({fmt_pct(pl["share_pct"])}).<br>'
        f'{html_escape(pl["math"])} ({d["pre_mcp"]["grade"]})</p>'
        f'{mcp_html}'
        '</div>')


# v12_full_ladder (the per-vendor "See the grading ladder" dropdown) was removed on
# 2026-12-09: it repeated the flow chart above it. Vendor pages link to the board's
# "What gets graded" explainer instead (Andrew).

def v12_check_rows(d, ids):
    out = []
    for c in d["checks"]:
        if c["id"] not in ids:
            continue
        out.append(
            f'<div class="rc-chk">'
            f'<div class="id">{c["id"]}</div>'
            f'<div><h4>{c["title"]}</h4><p>{c["why"]}</p></div>'
            f'{_mark(c["mark"])}'
            f'</div>')
    return '<div class="rc-checks v12-checks">' + "".join(out) + '</div>'


def v12_groups(co, d):
    """The five "What gets graded" items, each open, with this platform's result,
    its plain-English read and its checks."""
    pl, g1, g2 = d["placement"], d["gate1"], d["gate2"]
    def item(n, title, tag, result, body, anchor):
        return (f'<details class="acc" open id="{anchor}">'
                f'<summary><span class="acc-n">{n}</span>'
                f'<span class="acc-t">{title}</span>'
                f'<span class="cat-pts">{tag}</span>'
                f'<span class="acc-res">{result}</span></summary>'
                f'<div class="acc-body">{body}</div></details>')
    out = []
    # 1: the two gates
    # Gate 1 then gate 2, matching the item's title and its body on /api-grader/
    # (Andrew, 2026-11-17: the gates read in order, cost first, then coverage).
    body1 = (
        f'<h3 class="v12-sub">Accessibility and Cost (Gate 1) <span>allows {_g(g1["allows"])}</span></h3>'
        f'<p>{g1["read"]}</p>'
        f'{v12_check_rows(d, {"C5.1", "C5.2"})}'
        f'<h3 class="v12-sub">Functional Coverage and Usefulness (Gate 2) <span>allows {_g(g2["allows"])}</span></h3>'
        f'<p>{g2["read"]}</p>'
        f'<p class="v12-facts">Checklist coverage {fmt_pct(g2["coverage_pct"])} '
        f'({fmt_pts(g2["earned"])} of {g2["weight"]} weight points), write coverage '
        f'{fmt_pct(g2["write_pct"])}. <a href="#checklist">See the coverage checklist</a></p>'
        f'{v12_check_rows(d, {"C1.1", "C1.2", "C1.3", "C1.4"})}'
        f'<p class="v12-facts"><strong>Letter from the gates: {d["letter"]}.</strong> '
        f'{v12_binding_text(d)}</p>')
    res1 = f'Letter {d["letter"]}'
    out.append(item(1, GROUP_INFO[0][1], GROUP_INFO[0][2], res1, body1, "group-1"))
    # 2-4: placement groups
    for n, key in ((2, "c2"), (3, "c3"), (4, "c4")):
        earned, appl = pl[key]
        ids = {c["id"] for c in d["checks"] if c["id"].startswith(f"C{n}.")}
        na = sum(1 for c in d["checks"] if c["id"] in ids
                 and str(c["mark"]).lower() in ("na", "unverified"))
        extra = f" ({na} not applicable or unverified, left out)" if na else ""
        body = (f'<p class="v12-facts"><strong>{fmt_pts(earned)} of {appl} checks earned</strong>'
                f'{extra}. A partial counts as half.</p>'
                f'<p>{d["reads"][key]}</p>'
                f'{v12_check_rows(d, ids)}')
        out.append(item(n, GROUP_INFO[n - 1][1], GROUP_INFO[n - 1][2],
                        f'{fmt_pts(earned)} / {appl} checks', body, f"group-{n}"))
    # 5: MCP
    mcp = d["mcp"]
    if mcp["has"]:
        body5 = (f'<p class="v12-facts"><strong>Applied: {d["pre_mcp"]["score"]} '
                 f'({d["pre_mcp"]["grade"]}) to {d["score"]} ({d["grade"]}).</strong></p>'
                 f'<p>{mcp["note"]}</p>')
        res5 = "Applied"
    else:
        body5 = (f'<p class="v12-facts"><strong>Not applied.</strong></p><p>{mcp["note"]}</p>')
        res5 = "No"
    out.append(item(5, GROUP_INFO[4][1], GROUP_INFO[4][2], res5, body5, "group-5"))
    return "\n        ".join(out)


def v12_checklist(d):
    rows = []
    for i, r in enumerate(d["checklist"], 1):
        st = str(r.get("state", "")).lower()
        lab, cls = STATE_LABEL.get(st, (st.title(), "m-na"))
        sc = r.get("score")
        sc = (fmt_pts(sc) if isinstance(sc, (int, float))
              else "Unverified" if str(r.get("state", "")).lower() == "unverified" else "N-A")
        klass = str(r.get("class", "")).lower()
        rows.append(
            f'<tr>'
            f'<td class="ck-item" data-k="Item"><span class="ck-n">{i}</span>{r["item"]}</td>'
            f'<td class="ck-f" data-k="Kind">{KIND_LABEL.get(r.get("kind"), r.get("kind", ""))}</td>'
            f'<td class="ck-f" data-k="Class"><span class="ck-cls c-{klass}">{klass.title()}</span></td>'
            f'<td class="ck-f n" data-k="Weight">{r.get("weight", "")}</td>'
            f'<td class="ck-f" data-k="State"><span class="mark {cls}">{lab}</span></td>'
            f'<td class="ck-f n" data-k="Score"><b>{sc}</b></td>'
            f'<td class="ck-note">{r.get("note", "")}</td>'
            f'</tr>')
    return ('<div class="ck-wrap"><table class="ck-table">'
            '<thead><tr><th>Item</th><th>Kind</th><th>Class</th><th class="n">Weight</th>'
            '<th>State</th><th class="n">Score</th><th>Note</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>')


def v12_runs(d):
    rn = d["runs"]
    boxes = "".join(
        f'<div class="run-box"><div class="k">Run {i}</div>'
        + (f'<div class="v">{s}</div>{_g(v12_band(s))}</div>' if isinstance(s, int)
         else f'<div class="v" style="font-size:22px;">{s}</div></div>')
        for i, s in enumerate(rn["scores"], 1))
    out = [f'<div class="run-row">{boxes}</div>',
           f'<p class="v12-facts"><strong>Agreement:</strong> {rn.get("agreement", "")}</p>']
    dis = rn.get("disagreements") or []
    if dis:
        items = "".join(
            f'<div class="dis-item"><h4>{x["what"]}</h4>'
            f'<p class="dis-facts"><span>Runs 1 / 2 / 3: <b>{x["runs"]}</b></span>'
            f'<span>Resolved: <b>{x["resolved"]}</b></span>'
            f'<span>Effect on the score: <b>{x.get("score_effect", "none")}</b></span></p>'
            f'<p>{x["why"]}</p></div>'
            for x in dis)
        out.append(f'<h3 class="v12-sub" style="margin-top:22px;">Where the runs disagreed, '
                   f'and how it was settled</h3><div class="dis-list">{items}</div>')
    else:
        out.append('<p class="v12-facts">The three runs agreed on every check and checklist item.</p>')
    if rn.get("summary"):
        out.append(f'<p class="v12-sum">{rn["summary"]}</p>')
    if d.get("sensitivity"):
        out.append(f'<p class="lad-eg"><strong>Sensitivity:</strong> {d["sensitivity"]}</p>')
    return "\n      ".join(out)


def build_v12_page(co, d, cat_heading):
    r = SHOWN[co]
    pl = d["placement"]
    marks = [str(c["mark"]).lower() for c in d["checks"]]
    na = sum(m == "na" for m in marks)
    unv = sum(m == "unverified" for m in marks)
    checkcount = f"{len(marks) - na - unv} of {len(marks)} scored"
    if na:
        checkcount += f", {na} N-A"
    if unv:
        checkcount += f", {unv} unverified"
    # "placement NN%" removed from this line (Andrew, 2026-12-09): the term wasn't
    # obvious here, and the flow chart below spells out the checks and the math.
    rawline = (f"Gates: letter {d['letter']}"
               + (" &middot; MCP +1 step" if d["mcp"]["has"] else ""))
    if co in HONORED:
        rawline = "Original grade kept &middot; see the note at the bottom"
    md = OUTDIR / "reports" / f"{slug(co)}.md"
    if md.exists():
        dl = (f'<a class="btn btn-primary" href="/api-grader/reports/{slug(co)}.md" '
              f'download>Download the {co} report</a>')
    else:
        dl = '<span class="sub" style="font-size:14.5px;">Publishing shortly.</span>'
    fit = (f'<p><strong>What it is:</strong> {d["provider_fit"]}</p>'
           if d.get("provider_fit") else "")
    g2 = d["gate2"]
    html = SUB_PAGE_V12.format(
        name=co,
        desc=_attr(v12_desc(co, d)),
        cat=re.sub("&amp;", "&", cat_heading),
        pill=regrade_pill(r),
        graded_word="Regraded" if graded_before(co) else "Graded",
        score=r["score"], grade=r["grade"],
        gcls=grade_letter_class(r["grade"]),
        rawline=rawline,
        tier=d["meta"].get("tier", "Not listed"),
        run=d["meta"].get("run", "Not listed"),
        model=d["meta"].get("model", "Not listed"),
        ptype=d["meta"].get("product_type", "Not listed"),
        ptype_lc=re.sub(r"^([A-Z])(?=[a-z])", lambda m: m.group(1).lower(),
                        d["meta"].get("product_type", "")),
        checkcount=checkcount,
        ladder=v12_ladder(co, d),
        bottom=r["bottom"], fit=fit,
        strengths="".join(f"<li>{s}</li>" for s in d["strengths"]),
        watch="".join(f"<li>{s}</li>" for s in d["watch"]),
        groups=v12_groups(co, d),
        ck_earned=fmt_pts(g2["earned"]), ck_weight=g2["weight"],
        ck_cov=fmt_pct(g2["coverage_pct"]),
        checklist=v12_checklist(d),
        runs=v12_runs(d),
        dlbtn=dl,
        fixnote=fix_html(),
        banner=banner_html(co),
        asset_v=ASSET_V,
        robots="",
        seo=seo_vendor(co, r, cat_heading),
    )
    if co in HONORED:
        note = ('  <section class="band tight">\n    <div class="wrap">\n      '
                '<p class="sub grade-note" style="margin:0;max-width:80ch;font-size:15px;">'
                f'{honored_note(co, d)}</p>\n    </div>\n  </section>\n\n  ')
        key = "<!-- CORRECTIONS -->"
        assert html.count(key) == 1
        html = html.replace(key, note + key)
    return withheld_page(html, co, d) if d.get("withheld") else html


def withheld_page(html, co, d):
    """A grade the report withheld. On the finalized board (Andrew, 2026-11-30) the
    page reads like any other graded page; the reason sits in a plain note under
    the disclosure note instead of an orange box and a "Provisional" label."""
    w = d["withheld"]
    note = ('<p class="sub grade-note" style="margin:14px 0 0;max-width:80ch;font-size:15px;">'
            f'<strong>Note on this grade:</strong> {w["why"]} {w["fix"]}</p>')
    key = '<p class="disclosure-note" style="margin:18px 0 0;">'
    assert key in html
    i = html.index(key); j = html.index("</p>", i) + len("</p>")
    return html[:j] + "\n      " + note + html[j:]


def v12_desc(co, d):
    if d.get("withheld") and not FINAL_V12:
        return (f"{co}'s grade on the PM API Report Card (methodology v1.2) is withheld pending a "
                f"rerun; provisional {d['score']}/100 ({d['grade']}). How the two gates set the letter, "
                f"every check, the coverage checklist, and the full report.")
    if co in HONORED:
        sc, gr = HONORED[co]
        return (f"{co}'s grade on the PM API Report Card is {sc}/100 ({gr}), kept from "
                f"methodology v1.1. This page shows its methodology v1.2 grading: the two "
                f"gates, every check, the coverage checklist, and the full report.")
    sc, gr = d["score"], d["grade"]
    return (f"{co} scored {sc}/100 ({gr}) on the PM API Report Card, "
            f"methodology v1.2: how the two gates set the letter, every check, the "
            f"coverage checklist, and the full report.")


# Pages for platforms that have left the board under an old name. They are hand
# written redirects, not generated, and must never be clobbered by a build.
KEEP_AS_IS = set()   # e.g. {"old-name.html"} for a hand-written redirect after a rebrand


def method_version(r):
    """(major, minor) of the methodology a shown result was graded under."""
    try:
        return tuple(int(x) for x in str((r.get("meta") or {}).get("method", "1.1")).split(".")[:2])
    except ValueError:
        return (1, 1)


def methodology_file(r):
    """The grading file a platform page links to, from its own methodology version
    (Andrew, 2026-11-17): a page whose current grade is v1.1 offers
    /files/methodology-v1.1.md; v1.2 pages (and pages not graded yet) offer
    /files/methodology-v1.2.md. Flips automatically when a v1.2 JSON lands.
    Returns (url, "1.1")."""
    ver = "%d.%d" % method_version(r)
    if not (HERE / "files" / f"methodology-v{ver}.md").exists():
        raise SystemExit(f"files/methodology-v{ver}.md is missing, but a platform is graded on v{ver}")
    return f"/files/methodology-v{ver}.md", ver


def v11_note(co):
    """The note at the top of every page still showing a v1.1 grade."""
    return (
        '<div class="v11-note">'
        '<p><strong>This grade uses methodology v1.1</strong>: five weighted categories, with '
        f'points adding up to a score out of 100. {co} is being regraded under methodology '
        'v1.2 for the December update. The v1.1 points on this page are not comparable to '
        'the v1.2 checks shown for regraded platforms.</p>'
        '<p><a href="/api-grader/#what-gets-graded">How v1.2 grades</a> &middot; '
        '<a href="/files/methodology-v1.2.md" download>Download the new methodology (v1.2)</a></p>'
        '</div>')


def build_subpages(checks_data):
    """One standalone page per graded platform. Returns the count written."""
    written = 0
    for _, cat_heading, companies in CATEGORIES:
        for co in companies:
            if co in NO_API:
                continue
            r = SHOWN.get(co)
            if r and r.get("v12"):
                out = OUTDIR / f"{slug(co)}.html"
                if out.name in KEEP_AS_IS:
                    continue
                out.write_text(finalize(build_v12_page(co, r["v12"], cat_heading),
                                        f"/api-grader/{slug(co)}.html"), encoding="utf-8")
                written += 1
                continue
            if not r:
                out = OUTDIR / f"{slug(co)}.html"
                if out.name in KEEP_AS_IS:
                    continue
                out.write_text(finalize(build_pending_page(co, cat_heading), f"/api-grader/{slug(co)}.html"), encoding="utf-8")
                written += 1
                continue
            cd = checks_data.get(co)
            if not cd:
                raise SystemExit(
                    f"{co} is on the board but absent from data/checks.json. "
                    f"Run:  python3 extract-checks.py")

            maxima = (r["legacy"]["maxima"] if r.get("legacy")
                      else [m for _, m in CAT_LABELS])

            # --- category cards -------------------------------------------
            cards = []
            for i, (p, _, _) in enumerate(r["cats"]):
                pct = float(p) / maxima[i] * 100
                cards.append(
                    f'<a class="rc-cat" href="#read-c{i+1}">'
                    f'<div class="rc-cat-top">'
                    f'<div><div class="n">Category {i+1}</div>'
                    f'<h3>{CAT_LABELS[i][0]}</h3></div>'
                    f'<div class="p">{fmt_pts(p)}<i> / {maxima[i]}</i>'
                    f'<span class="go" aria-hidden="true">&rarr;</span></div>'
                    f'</div>'
                    f'<div class="rc-bar"><span class="{tier(p, maxima[i])}" '
                    f'style="width:{pct:.0f}%"></span></div>'
                    f'</a>')

            # --- plain-language read per category -------------------------
            reads = []
            for i, (p, _, txt) in enumerate(r["cats"]):
                reads.append(
                    f'<div class="rc-read" id="read-c{i+1}">'
                    f'<h3>{i+1} &middot; {CAT_LABELS[i][0]}</h3>'
                    f'<div class="pts">{fmt_pts(p)} / {maxima[i]} points</div>'
                    f'<p>{txt}</p>'
                    f'<a class="rc-more" href="#checks-c{i+1}">See technical details'
                    f'<span aria-hidden="true">&rarr;</span></a>'
                    f'</div>')

            # --- the 27 checks, grouped by category -----------------------
            blocks = []
            for ci in range(1, 6):
                rows = [c for c in cd["checks"] if c["cat"] == ci]
                if not rows:
                    continue
                p, mx = r["cats"][ci - 1][0], maxima[ci - 1]
                body = []
                for c in rows:
                    body.append(
                        f'<div class="rc-chk">'
                        f'<div class="id">{c["id"]}</div>'
                        f'<div><h4>{html_escape(c["title"])}</h4>'
                        f'<p>{code_up(c["why"])}</p></div>'
                        f'<span class="mark m-{c["mark"]}">'
                        f'{MARK_LABEL[c["mark"]]}</span>'
                        f'</div>')
                blocks.append(
                    f'<div class="rc-checks" id="checks-c{ci}" '
                    f'style="margin-bottom:18px;">'
                    f'<div class="rc-chead">'
                    f'<span class="sq" style="background:{CAT_SQ[ci-1]}"></span>'
                    f'<h3>Category {ci} &middot; {CAT_LABELS[ci-1][0]}</h3>'
                    f'<span class="pts">{fmt_pts(p)} / {mx}</span></div>'
                    f'{"".join(body)}</div>')

            # --- the markdown download ------------------------------------
            md = OUTDIR / "reports" / f"{slug(co)}.md"
            if md.exists():
                dl = (f'<a class="btn btn-primary" href="/api-grader/reports/{slug(co)}.md" '
                      f'download>Download the {co} report</a>')
            else:
                dl = ('<span class="sub" style="font-size:14.5px;">'
                      'Publishing shortly.</span>')

            page = SUB_PAGE.format(
                name=co,
                cat=re.sub("&amp;", "&", cat_heading),
                score=r["score"], grade=r["grade"],
                gcls=grade_letter_class(r["grade"]),
                raw=r["meta"].get("raw", "&ndash;"),
                tier=r["meta"].get("tier", "&ndash;"),
                run=r["meta"].get("run", "&ndash;"),
                model=r["meta"].get("model", "&ndash;"),
                cov=short(cd["meta"].get("coverage")),
                battery=short(cd["meta"].get("battery"), 52),
                nchecks=len(cd["checks"]),
                catcards="\n        ".join(cards),
                bands=build_bands(r["grade"]),
                reads="\n      ".join(reads),
                strengths="".join(f"<li>{s}</li>" for s in r["strengths"]),
                watch="".join(f"<li>{s}</li>" for s in r["watch"]),
                bottom=r["bottom"],
                checkblocks="\n      ".join(blocks),
                dlbtn=dl,
                fixnote=fix_html(),
                banner=banner_html(co),
                asset_v=ASSET_V,
                robots="",
                seo=seo_vendor(co, r, cat_heading),
                methfile=methodology_file(r)[0],
                methver=methodology_file(r)[1],
                v11note=v11_note(co),
            )
            out = OUTDIR / f"{slug(co)}.html"
            if out.name in KEEP_AS_IS:
                continue
            out.write_text(finalize(page, f"/api-grader/{slug(co)}.html"), encoding="utf-8")
            written += 1
    return written


# =============================================================================
# SEARCH, SHARING AND AI-ANSWER METADATA
# Canonical URLs, Open Graph / LinkedIn cards, and schema.org JSON-LD for the
# index and every platform page, plus the 1200x630 share images. All of it is
# derived from RESULTS, so a rebuild keeps it in step with the published scores.
# =============================================================================

AUTHOR = {"@type": "Person", "name": "Peter Lohmann", "url": SITE + "/"}


def _attr(s):
    """Plain text safe for a double-quoted HTML attribute."""
    import html as _h
    t = _h.unescape(re.sub(r"<[^>]+>", "", str(s)))
    return _h.escape(re.sub(r"\s+", " ", t).strip(), quote=True)


def _plain(s):
    import html as _h
    return re.sub(r"\s+", " ", _h.unescape(re.sub(r"<[^>]+>", "", str(s)))).strip()


def _iso(run):
    for fmt in ("%b %d, %Y", "%B %d, %Y"):
        try:
            return datetime.strptime(_plain(run), fmt).date().isoformat()
        except ValueError:
            pass
    return None


def _jsonld(obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return '<script type="application/ld+json">' + s.replace("</", "<\\/") + "</script>"


def _og(url, title, desc, img, alt, kind="article"):
    return "\n".join([
        f'<link rel="canonical" href="{url}" />',
        f'<meta property="og:type" content="{kind}" />',
        '<meta property="og:site_name" content="Peter Lohmann" />',
        f'<meta property="og:title" content="{_attr(title)}" />',
        f'<meta property="og:description" content="{_attr(desc)}" />',
        f'<meta property="og:url" content="{url}" />',
        f'<meta property="og:image" content="{img}" />',
        '<meta property="og:image:width" content="1200" />',
        '<meta property="og:image:height" content="630" />',
        f'<meta property="og:image:alt" content="{_attr(alt)}" />',
        '<meta name="twitter:card" content="summary_large_image" />',
    ])


def _crumbs(*items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u}
        for i, (n, u) in enumerate(items)]}


INDEX_URL = SITE + "/api-grader/"
INDEX_IMG = SITE + "/images/api-grader/og-api-grader.png"


def seo_vendor(co, r, cat_heading):
    url = f"{SITE}/api-grader/{slug(co)}"
    if r.get("v12"):
        desc = v12_desc(co, r["v12"])
    else:
        desc = (f"{co} scored {r['score']}/100 ({r['grade']}) on the PM API Report Card. "
                f"All 27 checks, the evidence behind each mark, and the full report.")
    img = f"{SITE}/images/api-grader/og-{slug(co)}.png"
    review = {
        "@type": "Review",
        "name": f"{co} API Report Card",
        "url": url,
        "itemReviewed": {"@type": "SoftwareApplication", "name": co,
                         "applicationCategory": "BusinessApplication",
                         "operatingSystem": "Web"},
        "reviewRating": {"@type": "Rating", "ratingValue": r["score"],
                         "bestRating": 100, "worstRating": 0},
        "author": AUTHOR,
        "publisher": AUTHOR,
        "isPartOf": {"@type": "WebPage", "name": "The PM API Report Card", "url": INDEX_URL},
    }
    d = _iso(r["meta"].get("run", ""))
    if d:
        review["datePublished"] = d
    graph = {"@context": "https://schema.org", "@graph": [
        review,
        _crumbs(("Home", SITE + "/"), ("API Grader", INDEX_URL), (co, url)),
    ]}
    return (_og(url, f"{co} API Report Card: {r['score']}/100 ({r['grade']})", desc, img,
                f"{co} API Report Card: {r['score']} out of 100, grade {r['grade']}")
            + "\n" + _jsonld(graph))


def seo_pending(co):
    url = f"{SITE}/api-grader/{slug(co)}"
    desc = (f"{co} has not been graded yet on the PM API Report Card. "
            f"Here is what will be checked, and how to get it graded sooner.")
    return _og(url, f"{co} API Report Card", desc, INDEX_IMG, "The PM API Report Card")


def graded_in_order():
    """Every graded platform on the board, best score first."""
    on_board = [co for _, _, cos in CATEGORIES for co in cos if co in SHOWN]
    return sorted(on_board, key=lambda c: (-SHOWN[c]["score"], c.lower()))


def seo_index():
    desc = ("Grading the property management platforms we all use on whether they will "
            "actually let you access your own data. Same rubric, every platform, published in full.")
    graded = graded_in_order()
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": INDEX_URL + "#page", "url": INDEX_URL,
         "name": "The PM API Report Card", "description": desc,
         "author": AUTHOR, "publisher": AUTHOR,
         "about": "API quality and data access in property management software",
         "isPartOf": {"@type": "WebSite", "name": "Peter Lohmann", "url": SITE + "/"},
         "mainEntity": {"@id": INDEX_URL + "#results"}},
        {"@type": "ItemList", "@id": INDEX_URL + "#results",
         "name": "PM API Report Card scores",
         "numberOfItems": len(graded),
         "itemListElement": [
             {"@type": "ListItem", "position": i + 1,
              "name": f"{co}: {SHOWN[co]['score']}/100 ({SHOWN[co]['grade']})",
              "url": f"{SITE}/api-grader/{slug(co)}"}
             for i, co in enumerate(graded)]},
        _crumbs(("Home", SITE + "/"), ("API Grader", INDEX_URL)),
    ]}
    return (_og(INDEX_URL, "The PM API Report Card", desc, INDEX_IMG,
                "The PM API Report Card by Peter Lohmann", kind="website")
            + "\n" + _jsonld(graph))


# ---- share images ------------------------------------------------------------
def _font(size, bold=True, serif=False):
    from PIL import ImageFont
    sup = "/System/Library/Fonts/Supplemental/"
    names = (["Georgia Bold.ttf", "Times New Roman Bold.ttf"] if serif else
             (["Arial Bold.ttf"] if bold else ["Arial.ttf"]))
    for n in names:
        try:
            return ImageFont.truetype(sup + n, size)
        except OSError:
            continue
    return ImageFont.load_default()


GRADE_RGB = {"A": ((231, 245, 238), (36, 138, 92)), "B": ((220, 231, 239), (37, 106, 152)),
             "C": ((253, 243, 224), (154, 106, 28)), "D": ((253, 234, 222), (169, 90, 36)),
             "F": ((253, 234, 234), (166, 59, 59))}
NAVY, BLUE, MUTED = (31, 58, 77), (44, 124, 176), (95, 114, 128)


def _fit(d, text, size, maxw, serif=True):
    while size > 30:
        f = _font(size, serif=serif)
        if d.textlength(text, font=f) <= maxw:
            return f
        size -= 4
    return _font(size, serif=serif)


def _save_if_changed(img, path):
    import io
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    data = buf.getvalue()
    if path.exists() and path.read_bytes() == data:
        return 0
    path.write_bytes(data)
    return 1


def make_share_cards():
    """One 1200x630 card per graded platform, plus one for the index. Written only
    when the picture actually changes, so rebuilds do not churn git."""
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("  (Pillow not installed: share cards skipped)")
        return 0
    OG_DIR.mkdir(parents=True, exist_ok=True)
    W, H = 1200, 630
    n = 0
    cat_of = {co: re.sub("&amp;", "&", h) for _, h, cos in CATEGORIES for co in cos}
    for co in graded_in_order():
        r = SHOWN[co]
        img = Image.new("RGB", (W, H), "white")
        d = ImageDraw.Draw(img)
        d.rectangle([0, 0, W, 10], fill=BLUE)
        d.text((80, 92), "THE PM API REPORT CARD", font=_font(28), fill=BLUE)
        d.text((80, 150), co, font=_fit(d, co, 92, 640), fill=NAVY)
        d.text((80, 290), cat_of.get(co, ""), font=_font(34, bold=False), fill=MUTED)
        cap = ("Grade kept from methodology v1.1" if co in HONORED
               else "Graded under methodology v%d.%d" % method_version(r))
        d.text((80, 340), cap, font=_font(30, bold=False), fill=MUTED)
        bg, fg = GRADE_RGB.get(r["grade"][0], GRADE_RGB["B"])
        d.rounded_rectangle([790, 110, 1120, 440], radius=36, fill=bg)
        g = r["grade"]
        fg_font = _font(150)
        d.text((955 - d.textlength(g, font=fg_font) / 2, 150), g, font=fg_font, fill=fg)
        s = f"{r['score']} / 100"
        sf = _font(46)
        d.text((955 - d.textlength(s, font=sf) / 2, 350), s, font=sf, fill=fg)
        d.line([80, 520, 1120, 520], fill=(220, 231, 239), width=2)
        d.text((80, 548), "Peter Lohmann", font=_font(34, serif=True), fill=NAVY)
        u = "peterlohmann.com/api-grader"
        uf = _font(30, bold=False)
        d.text((1120 - d.textlength(u, font=uf), 552), u, font=uf, fill=BLUE)
        n += _save_if_changed(img, OG_DIR / f"og-{slug(co)}.png")
    # index card
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=BLUE)
    t = "The PM API Report Card"
    tf = _font(84, serif=True)
    d.text(((W - d.textlength(t, font=tf)) / 2, 170), t, font=tf, fill=NAVY)
    d.rectangle([(W - 132) / 2, 290, (W + 132) / 2, 297], fill=BLUE)
    for i, line in enumerate(["Property management software, graded on whether",
                              "it lets you access your own data"]):
        lf = _font(38, bold=False)
        d.text(((W - d.textlength(line, font=lf)) / 2, 340 + i * 52), line, font=lf, fill=MUTED)
    u = "peterlohmann.com/api-grader"
    uf = _font(31, bold=False)
    d.text(((W - d.textlength(u, font=uf)) / 2, 540), u, font=uf, fill=BLUE)
    n += _save_if_changed(img, OG_DIR / "og-api-grader.png")
    return n


BANDS = [(97,"A+"),(93,"A"),(90,"A-"),(87,"B+"),(83,"B"),(80,"B-"),
         (77,"C+"),(73,"C"),(70,"C-"),(67,"D+"),(63,"D"),(60,"D-"),(0,"F")]


def check_math():
    """Every row must add up, and its letter must match the published number.

    The category points, the headline score, and the grade are three separate
    fields that a careless edit can knock out of step. This recomputes the score
    from the parts and re-derives the letter from the v1.1 bands, and refuses to
    build if either disagrees. Rounding tolerance is one point, because the
    displayed category points are rounded to one decimal.
    """
    for name, r in RESULTS.items():
        maxima = r["legacy"]["maxima"] if r.get("legacy") else [m for _, m in CAT_LABELS]
        raw = sum(float(p) for p, _, _ in r["cats"])
        got = raw / sum(maxima) * 100
        if abs(got - r["score"]) > 1.0:
            raise SystemExit(
                f"{name}: categories sum to {raw:.2f}/{sum(maxima)} = {got:.1f}, "
                f"but the published score is {r['score']}")
        letter = next(g for lo, g in BANDS if r["score"] >= lo)
        if letter != r["grade"]:
            raise SystemExit(
                f"{name}: {r['score']}/100 is {letter} under the v1.1 bands, "
                f"but the grade is set to {r['grade']}")
        print(f"  ok  {name:15} {raw:5.2f}/{sum(maxima)} -> {r['score']} {r['grade']}")
    for name, d in V12.items():
        check_math_v12(name, d)


# The v1.2 bands in ascending order, for the MCP step: one step up lands on the
# bottom of the next band (methodology v1.2, "How scoring works").
V12_STEPS = [(60, "D-"), (63, "D"), (67, "D+"), (70, "C-"), (73, "C"), (77, "C+"),
             (80, "B-"), (83, "B"), (87, "B+"), (90, "A-"), (93, "A"), (97, "A+")]
V12_RANGE = {"A": (90, 6), "B": (80, 9), "C": (70, 9), "D": (60, 9)}   # base, width
V12_CHECK_IDS = ([f"C1.{i}" for i in range(1, 5)] + [f"C2.{i}" for i in range(1, 13)]
                 + [f"C3.{i}" for i in range(1, 7)] + [f"C4.{i}" for i in range(1, 5)]
                 + ["C5.1", "C5.2"])
MARK_POINTS = {"yes": 1.0, "partial": 0.5, "no": 0.0}


def v12_band(score):
    return next(g for lo, g in reversed(V12_STEPS) if score >= lo) if score >= 60 else "F"


def check_math_v12(name, d):
    """Recompute a v1.2 grade from its own parts and refuse to build on any mismatch.

    Methodology v1.2: gate 1 from C5.1/C5.2, gate 2 from capability coverage, the
    letter is the lower gate, the score is the letter's base plus round(width x
    share) with exact halves rounded up (A 90 + round(6x), B/C/D base + round(9x)),
    where share = Category 2+3+4 points earned / applicable checks. Then an
    official MCP server moves the grade up one step, to the bottom of the next
    band. Every number on the page comes from the JSON, so it has to add up."""
    from fractions import Fraction as F
    import math
    def fail(msg):
        raise SystemExit(f"{name} (data/api-grader-v12/{d['slug']}.json): {msg}")
    order = "ABCD"

    # --- the 28 checks ---------------------------------------------------------
    ids = [c["id"] for c in d["checks"]]
    if ids != V12_CHECK_IDS:
        fail(f"checks must be the 28 checks C1.1 to C5.2 in order; got {', '.join(ids)}")
    marks = {c["id"]: str(c["mark"]).strip().lower() for c in d["checks"]}
    for cid, m in marks.items():
        if cid in ("C1.1", "C1.2", "C1.3"):
            if mark_pct(m) is None and m not in ("na", "unverified"):
                fail(f"{cid} mark should be a percentage, na, or unverified, not {m!r}")
        elif m not in MARK_LABEL:
            fail(f"{cid} mark {m!r} is not one of yes, partial, no, na, unverified")

    # --- gate 1 ----------------------------------------------------------------
    g1 = d["gate1"]
    for k, cid in (("c5_1", "C5.1"), ("c5_2", "C5.2")):
        if g1[k] != marks[cid]:
            fail(f"gate1 {k} is {g1[k]!r} but check {cid} is marked {marks[cid]!r}")
    pair = (marks["C5.1"], marks["C5.2"])
    if "unverified" in pair:
        fail("C5.1 or C5.2 is unverified, so the grade must be withheld")
    want1 = "C" if "no" in pair else ("A" if pair == ("yes", "yes") else "B")
    if g1["allows"] != want1:
        fail(f"gate 1 should allow {want1} (C5.1 {pair[0]}, C5.2 {pair[1]}), JSON says {g1['allows']}")

    # --- gate 2 ----------------------------------------------------------------
    g2 = d["gate2"]
    rows = [r for r in d["checklist"] if isinstance(r.get("score"), (int, float))
            and str(r.get("state", "")).lower() not in ("na", "n-a", "unverified")]
    for r in d["checklist"]:
        if r.get("weight") != {"critical": 3, "important": 2, "optional": 1}.get(r.get("class")):
            fail(f"checklist item {r.get('item')!r}: class {r.get('class')} should weigh "
                 f"3/2/1 (critical/important/optional), not {r.get('weight')}")
    earned = sum(F(str(r["score"])) * r["weight"] for r in rows)
    weight = sum(r["weight"] for r in rows)
    if F(str(g2["earned"])) != earned or g2["weight"] != weight:
        fail(f"checklist adds up to {float(earned)} of {weight} weight, "
             f"gate2 says {g2['earned']} of {g2['weight']}")
    cov = earned / weight * 100
    if abs(float(cov) - float(g2["coverage_pct"])) > 0.051:
        fail(f"coverage is {float(cov):.2f}%, gate2 says {g2['coverage_pct']}%")
    crit0 = any(r["class"] == "critical" and float(r["score"]) == 0 for r in rows)
    if bool(g2["critical_zero"]) != crit0:
        fail(f"critical_zero is {g2['critical_zero']} but the checklist says {crit0}")
    if g2["c1_4"] != marks["C1.4"]:
        fail(f"gate2 c1_4 is {g2['c1_4']!r} but check C1.4 is marked {marks['C1.4']!r}")
    write = float(g2["write_pct"])
    if cov >= 85 and write >= 70 and g2["c1_4"] in ("yes", "partial"):
        want2 = "A"
    elif cov >= 60:
        want2 = "B"
    elif cov >= 35:
        want2 = "C"
    else:
        want2 = "D"
    if crit0 and want2 == "A":
        want2 = "B"
    if g2["allows"] != want2:
        fail(f"gate 2 should allow {want2} (coverage {float(cov):.1f}%, writes {write}%, "
             f"C1.4 {g2['c1_4']}, critical at zero {crit0}), JSON says {g2['allows']}")

    # --- the letter --------------------------------------------------------------
    letter = max(want1, want2, key=order.index)
    if d["letter"] != letter:
        fail(f"the lower of gate 1 ({want1}) and gate 2 ({want2}) is {letter}, JSON says {d['letter']}")
    binding = ("none" if want1 == want2 == "A" else "both" if want1 == want2
               else "gate1" if order.index(want1) > order.index(want2) else "gate2")
    if d["binding_gate"] != binding:
        fail(f"binding gate should be {binding!r}, JSON says {d['binding_gate']!r}")

    # --- placement -----------------------------------------------------------------
    pl = d["placement"]
    tot_e, tot_a = F(0), 0
    for g, key in ((2, "c2"), (3, "c3"), (4, "c4")):
        got = [marks[c] for c in V12_CHECK_IDS if c.startswith(f"C{g}.") and marks[c] in MARK_POINTS]
        e = sum(F(str(MARK_POINTS[m])) for m in got)
        if F(str(pl[key][0])) != e or pl[key][1] != len(got):
            fail(f"group {g}: the check marks give {float(e)} of {len(got)}, "
                 f"placement {key} says {pl[key][0]} of {pl[key][1]}")
        tot_e += e
        tot_a += len(got)
    share = tot_e / tot_a
    if abs(float(share) * 100 - float(pl["share_pct"])) > 0.051:
        fail(f"placement share is {float(share) * 100:.2f}%, JSON says {pl['share_pct']}%")
    base, width = V12_RANGE[letter]
    pre = base + math.floor(width * share + F(1, 2))      # exact halves round up
    if d["pre_mcp"]["score"] != pre:
        fail(f"{base} + round({width} x {float(share):.4f}) = {pre}, "
             f"but pre_mcp score is {d['pre_mcp']['score']}")
    pre_g = v12_band(pre)
    if d["pre_mcp"]["grade"] != pre_g or pre_g[0] != letter:
        fail(f"{pre} is {pre_g}, but pre_mcp grade is {d['pre_mcp']['grade']}")

    # --- MCP step ------------------------------------------------------------------
    if d["mcp"]["has"]:
        i = [g for _, g in V12_STEPS].index(pre_g)
        final = V12_STEPS[min(i + 1, len(V12_STEPS) - 1)][0]
    else:
        final = pre
    if d["score"] != final or d["grade"] != v12_band(final):
        fail(f"published score should be {final} ({v12_band(final)}) "
             f"{'after' if d['mcp']['has'] else 'with no'} MCP step, JSON says {d['score']} ({d['grade']})")
    if len(d["runs"].get("scores", [])) != 3:
        fail("runs.scores should hold the three runs' scores")
    print(f"  ok  {name:15} v1.2 gates {want1}/{want2} -> {letter}, share "
          f"{float(share) * 100:.1f}% -> {pre} {pre_g}"
          + (f", MCP -> {final} {d['grade']}" if d["mcp"]["has"] else ""))


def publish_v12_reports():
    """Copy each v1.2 platform's final report to api-grader/reports/<slug>.md, using
    the same function as publish-api-grader-reports.py (verbatim, REDACT list only)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "publish_api_grader_reports", HERE / "publish-api-grader-reports.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.publish_v12_reports()


def main():
    check_math()
    print(f"v1.2 reports: {publish_v12_reports()} copied to api-grader/reports/")
    checks_data = load_checks()
    html = PAGE.read_text(encoding="utf-8")

    # Results intro rewritten Dec 15, 2026 (Andrew): "Results" heading, leads with the v1.2 spirit
    # (free and functional, MCP as a bonus), one disclosure note instead of two overlapping ones.
    results_block = f"""      <h2 class="h-lead">Results</h2>
      <p class="sub" style="margin:10px 0 14px;">Two questions set every letter grade: Is the API free, meaning you can get access yourself without paying extra? And is it functional, meaning it covers the work a platform like it actually does? The other checks fine-tune the score, and an official MCP server is a bonus on top. Scores come from each platform&#x27;s API docs plus read-only testing with a real account, as of the date it was checked. Click any platform to see every check and download its full report.</p>

      <p class="sub" style="margin:0 0 18px;">An AI analysis does the grading, using the same published grading file for every platform (<a href="/files/methodology-v1.2.md" download>download it here</a>). It covers API and data access only. It&#x27;s not my opinion of a company or of its features, reliability, interface, support, or standing in the industry.</p>

      <p class="disclosure-note"><strong>Note:</strong> I may have consulting agreements with, or financial interests in, companies on this page. None of that affects the grades, and there are <strong>no affiliate links</strong> on this page or the individual results pages. <a href="/financial-interest-disclosure">More on my financial interests</a>.</p>

        {build_pills()}
        {build_pills("mcat", " pills-mob")}

      <p class="tbl-hint">Scroll the table sideways to see every category &rarr;</p>
      <div class="table-scroll">
        <table class="rank-table">
          <thead>
            <tr>
              <th class="col-plat">Platform &amp; grade<button class="info" type="button"
                    aria-label="How the grade is calculated"
                    data-tip="Methodology v1.2: two gates, open access and documented coverage, set the letter, the share of design, access-control, and documentation checks passed sets the score inside it, and an official MCP server adds one step. Scores are absolute, never curved against other platforms."><span aria-hidden="true">i</span></button></th>
{chr(10).join(f'              <th class="num col-cat {("col-base", "col-grp", "col-grp", "col-grp", "col-mcp")[i]}">{l}' + (BASE_TIP if i == 0 else '') + (f'<span class="th-sub">{sub}</span>' if sub else '') + '</th>' for i, (l, sub) in enumerate(TABLE_COLS))}
            </tr>
          </thead>
          <tbody>
            {build_rows()}
          </tbody>
        </table>
      </div>

      {build_cards()}

      <p class="tbl-note small">Scores are point-in-time and tied to the evidence access date. Every grade uses methodology v1.2. A platform listed without a grade has not been graded yet.</p>
      <p class="tbl-note"><strong>Categories still to come:</strong> Market Rent &amp; Property Data, Inspections, Pets, Security Deposits, Insurance, E-sign, and Other. Platforms in those categories are not graded yet and are not counted anywhere on this page.</p>"""

    html = re.sub(
        r"(<!-- RESULTS:START -->\n).*?(\s*<!-- RESULTS:END -->)",
        lambda m: m.group(1) + results_block + m.group(2),
        html, flags=re.S,
    )

    # The per-vendor detail moved out of a modal and onto its own page, so the
    # blob the modal read from is no longer emitted. The marker stays put: it is
    # cheap, and it keeps the option of re-adding an inline preview later.
    html = re.sub(
        r"(<!-- DATA:START -->\n).*?(\s*<!-- DATA:END -->)",
        lambda m: m.group(1) + m.group(2),
        html, flags=re.S,
    )

    # Shared copy blocks, rendered into the index from the same strings the
    # vendor pages use, so the wording can only be changed in one place.
    for marker, blockfn in (("BANNER", lambda: banner_html()),
                            ("FIXNOTE", fix_html),
                            ("RERUN", rerun_html),
                            ("KEPT", kept_footnote_html)):
        html = re.sub(
            rf"(<!-- {marker}:START -->\n).*?(\s*<!-- {marker}:END -->)",
            lambda m, f=blockfn: m.group(1) + "      " + f() + m.group(2),
            html, flags=re.S,
        )

    html = re.sub(r"(<!-- SEO:START -->\n).*?(<!-- SEO:END -->)",
                  lambda m: m.group(1) + seo_index() + "\n" + m.group(2), html, flags=re.S)
    PAGE.write_text(finalize(html, "/api-grader/index.html"), encoding="utf-8")
    print(f"Wrote {PAGE}")
    print(f"  {sum(len(c) for _,_,c in CATEGORIES)} companies in "
          f"{len(CATEGORIES)} categories, {len(SHOWN)} graded")

    n = build_subpages(checks_data)
    print(f"Wrote {n} vendor pages: api-grader/<platform>.html")
    print(f"Share cards: {make_share_cards()} written to images/api-grader/")


if __name__ == "__main__":
    main()
