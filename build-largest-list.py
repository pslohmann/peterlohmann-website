#!/usr/bin/env python3
"""
Regenerates largest-pm-companies.html from data/largest-pm-2026.csv.

WHEN MORE SUBMISSIONS COME IN:
  1) Export the latest responses to data/largest-pm-2026.csv (same columns).
  2) Run:  python3 build-largest-list.py
  3) Commit + push. The page rebuilds with the new ranking, stats, and charts.

No external libraries needed (standard library only).
"""
import csv, re, collections, html, os, json, urllib.request, ssl, concurrent.futures
from site_common import finalize

HERE = os.path.dirname(os.path.abspath(__file__))
CSV  = os.path.join(HERE, "data", "largest-pm-2026.csv")
OUT  = os.path.join(HERE, "largest-pm-companies.html")
JOTFORM_FORM_ID = "240037996931060"
SUBMISSION_YEAR = "2026"   # only include submissions from this year (newest data, top of the JotForm sheet)
PRIOR_YEAR = "2025"        # used for the "Change from 2025" column
# Absolute site origin, for per-state page canonical URLs + JSON-LD. CHANGE TO https://www.peterlohmann.com AT LAUNCH.
SITE_URL = "https://www.peterlohmann.com"
NAME_Q  = "Company Name"
DOORS_Q = "Total 3rd party rental doors under management:"
CRANE_Q = "Are you (or is someone on your team) a Crane member?"

# Company website is derived from the submitter's email domain (unless it's a generic mailbox).
GENERIC_EMAIL = {"gmail.com","yahoo.com","outlook.com","hotmail.com","aol.com","icloud.com","comcast.net",
                 "me.com","live.com","msn.com","protonmail.com","att.net","verizon.net","sbcglobal.net","ymail.com"}
def email_domain(email):
    email = (email or "").strip().lower()
    if "@" not in email:
        return ""
    dom = email.rsplit("@", 1)[-1].strip().strip(".")
    return "" if (not dom or dom in GENERIC_EMAIL) else dom

# ---- manual data corrections ----
# Applied on top of the live submissions so they survive the daily auto-refresh.
# Keys are the raw company name, lowercased.
NAME_FIXES = {
    "pmi": "PMI Indianapolis",                  # disambiguate the bare "PMI" (Indianapolis office)
    "pmi midwest": "PMI Midwest",               # capital-I typo in the submission
    "pmi midwest.": "PMI Midwest",
    "pacific shpre property management": "Pacific Shore Property Management",  # 'Shpre' typo
    "turbotenant": 'TurboTenant "Autopilot"',   # use their product name
    "20 property management": "206 Property Management",  # WA company; submitted name missing the '6' (they flagged it). Safety net; the JotForm entry now reads "206" already.
    "johnson property mgmt": "Johnson Property Management",  # merge duplicate submission (was doubled in the Idaho top 10)
}
CRANE_MEMBERS_FORCE = {                          # Crane roster (crane members.xlsx, 08/17): website domain == member email domain, or exact name match
    "1st cavalry homes real estate & property management",
    "1st choice property management",
    "3g properties group",
    "a step ahead management",
    "action properties, inc.",
    "allview real estate",
    "american west realty and management",
    "athens property management",
    "athens property management, llc",
    "auben realty",
    "authority property management",
    "avalon property management",
    "axon property management",
    "beach rental group",
    "benoit management, llc",
    "blue door living",
    "blue door living, llc",
    "bluesky property management",
    "brun property management",
    "brun property management llc",
    "bullseye property management",
    "capvest",
    "capvest, llc",
    "centurion real estate management",
    "colorado realty and property management",
    "cornerstone real estate team",
    "coyote property management",
    "darwin homes",
    "dmg real estate services",
    "domain property management",
    "eaton realty",
    "ejf rental services",
    "evernest",
    "evolve property management group",
    "factor property management",
    "falcon property company",
    "foursquare property management",
    "freedom path property management",
    "freedom property advantage",
    "galaxy strategy inc.",
    "gc realty & development",
    "gem realty group, llc",
    "good life property management",
    "grace property management & real estate",
    "grove",
    "happy homes property manager",
    "hearthside rentals",
    "hearthside rentals, llc",
    "henderson properites",
    "home forward",
    "honest property management",
    "integrity property management",
    "invest idaho management",
    "invested property management",
    "jmax property management",
    "kader property management",
    "keyrenter boise property management",
    "kmb property management",
    "lake michigan property management",
    "lukeman property management",
    "landmark real estate management",           # Crane member; same Landmark as Top-40 #14 (Andrew, 08/20)
    "landmark real estate management llc",
    "mainlander property management",
    "mark brower properties",                     # late add 08/20, approved by Peter; Crane + Boom confirmed by Andrew
    "masterkey property management",
    "maxfield property management",
    "neighborhood pm",
    "nest finders property management",
    "nestwell property management",
    "next generation property management",
    "ocean blue property management, inc",
    "on q property management",
    "owens management group",
    "pacific shpre property management",
    "park property management solutions",
    "patriot property management",
    "performance properties, inc.",
    "performance property management",
    "pmi arrico realty and pm lakeland",
    "power properties",
    "premier property management",
    "progressive property management, inc.",
    "pros pm",
    "rent right",
    "rent solutions",
    "riner rentals",
    "rl property management",
    "rma (real estate management associates)",
    "robert c. white and company",
    "roost real estate co.",
    "rosenbaum realty group",
    "rpm pittsburgh",
    "scudo real estate + property management",
    "shannon property management",
    "shultis & worthington property management",
    "sin city real estate and management",
    "sin city real estate and management llc",
    "smart move property management",
    "southwest equity partners",
    "spectrum realty services",
    "spectrum realty services llc",
    "spectrum realty services, llc",
    "stonelink property management",
    "stratton vantage property management",
    "sureway property management llc",
    "swiss property management group",
    "tct property management services",
    "the arena group",
    "tiner properties, inc.",
    "touchstone property management",
    "tower bridge property management",
    "tpg management",
    "unlimited re",
    "uplift property management",
    "upper management realty",
    "verraterra property management",
    "welch randall property management",
    "welcome home milwaukee",
    "west usa property management",              # Crane member; Top-40 #16, Phoenix AZ (Andrew, 08/25)
    "westrom group",
    "whitehead rental management, inc",
    "wits property management",
    "zeal property management",
}
# 2025 door counts for companies whose name changed year-over-year (so "Change from 2025"
# matches despite the different name). Keyed by the 2026 company name, lowercased.
PRIOR_YEAR_DOORS = {
    "renosy by renters warehouse": 11827,   # was "Renters Warehouse" in 2025
    "jwb": 5300,                            # was "JWB PROPERTY MANAGEMENT" in 2025
    "auben realty": 2184,                   # submitted as "Auben" in 2025
    "realiant": 1812,                       # submitted as "Realiant Property Managememt" (typo) in 2025
}
BOOM_CUSTOMERS = {                               # Boom customers (Boom's confirmed list, 08/17 update; matched by raw or display name)
    "1836 property management",
    "a step ahead management",
    "allstar management",
    "allview real estate",
    "america's rental managers",
    "ameritrue real estate & management",
    "brandywine homes usa",
    "bridgestream property management",
    "c & h property rentals",
    "crm properties",
    "elevate property management",
    "evernest",
    "foursquare property management",
    "fox group properties",
    "freedom property advantage",
    "good life property management",
    "granite management",
    "harrisburg property management group",
    "hearthside rentals",
    "hive real estate group & property management, las vegas",
    "home ladder",
    "invested property management",
    "jwb",
    "keyrenter austin",
    "keyrenter boise property management",
    "keyrenter buxmont",
    "keyrenter richmond property management",
    "keyrenter west seattle",
    "lake michigan property management",
    "mainlander property management",
    "mark brower properties",                     # late add 08/20, approved by Peter; Crane + Boom confirmed by Andrew
    "masterkey property management",
    "nestwell property management",
    "on q property management",
    "orange realty group",
    "otter property management",
    "owens management group",
    "oz realty",
    "performance properties, inc.",
    "performance property management (lincoln, ne)",  # the Boom customer is the Nebraska company (self-reported Yes; ppmnebraska.com), NOT the Denver, CO company that shares the name
    "pmi arrico realty and pm lakeland",
    "pmi indianapolis",
    "pmi midwest",
    "prosperkey property management",
    "real property management insight",
    "realty consultants property management",
    "recovery realty",
    "renosy by renters warehouse",
    "renu property management",
    "revolution rental management",
    "riner rentals",
    "rl property management",
    "shamrock property management",
    "stratton vantage property management",
    "sureway property management",
    "traverse property management",
    "united properties of west michigan",
    "wrightdavis",
    "zenith properties nw",
}
EXCLUDE_COMPANIES = {                            # scratched from the list (not residential PM, or opt-out requests still in the form)
    "the storage mall management group",
    "galaxy strategy inc.",                      # opt-out (CA) — still in JotForm
    "rosenbaum realty group",                    # opt-out (AZ) — still in JotForm
    "windermere signature properties",           # duplicate of "Windermere Signature Property Management"
    "movezen, inc",                              # duplicate of "MoveZen Property Management"
    "crofton perdue assoc. inc.",                # removed (also deleted from JotForm)
    "the joseph group",                          # opt-out (WA); Rebecca Addison, thejosephgroup.com; still in JotForm as of Aug 10
    "rize property management",                   # removed (SLC, UT) — scratched from the state lists per Andrew, Aug 20
}
# Manual per-state unit splits for multi-state operators, provided directly (by email), independent of
# JotForm. The overall Top 40 still ranks each company by its TOTAL doors; only the state lists use these
# per-state counts (the company appears in each listed state at that count, if it qualifies). Baked in
# here so they persist across daily JotForm refreshes and into the final list. Keyed by lowercased name.
# Add a one-off with a line like:  "company name": {"ST": units, "ST2": units}
STATE_BREAKDOWN = {
    "real property management preferred": {"TX": 1423, "NM": 633},   # Shawn Wolfswinkel, htownrpm.com
    "on q property management": {"AZ": 6664, "TX": 1445},            # onqpm.com; HQ Gilbert AZ (AZ: Phoenix+Tucson, TX: Dallas+Austin)
    "homeservices property management": {"VA": 1280, "MD": 440, "NC": 260, "PA": 150, "DC": 105, "NJ": 60},  # Patrick Bain, homeservicespm.com; HQ Fairfax VA
    "granite management": {"IN": 3303, "VA": 1574, "AL": 49},  # John Rabold, livegranite.com; HQ West Lafayette IN. AL=Auburn(49), VA=Blacksburg+Christiansburg+Radford, IN=rest
}

def _jotform_key():
    """API key from env (GitHub Action) or a local gitignored .jotform_key file. Never printed/committed."""
    k = os.environ.get("JOTFORM_API_KEY")
    if not k:
        p = os.path.join(HERE, ".jotform_key")
        if os.path.exists(p):
            k = open(p).read().strip()
    return k or None

def _row_from_submission(s):
    """Flatten one JotForm submission into a dict keyed by the question labels (same
    shape as the CSV export), plus a 'Submission Date'."""
    row = {"Submission Date": s.get("created_at", "")}
    for a in (s.get("answers") or {}).values():
        label = (a.get("text") or "").strip()
        ans = a.get("answer")
        if isinstance(ans, dict):    # e.g. full-name {first,last}
            ans = " ".join(str(v) for v in ans.values() if v)
        elif isinstance(ans, list):
            ans = ", ".join(str(v) for v in ans)
        row[label] = "" if ans is None else str(ans)
    return row

def fetch_jotform(key):
    """Pull submissions from the JotForm API. The ranking uses CURRENT-YEAR submissions only,
    but Crane membership is treated as a company attribute drawn from ALL years: recent
    submissions rarely fill in the Crane question, so a company counts as a Crane member if
    ANY of its submissions (any year) said Yes."""
    url = f"https://api.jotform.com/form/{JOTFORM_FORM_ID}/submissions?apiKey={key}&limit=1000"
    data = json.load(urllib.request.urlopen(url, timeout=45)).get("content", [])
    # The JotForm API still returns submissions that were DELETED (moved to trash), so honor the
    # status: deleting a submission in JotForm (e.g. an opt-out) now actually drops it from the list.
    data = [s for s in data if (s.get("status") or "").upper() != "DELETED"]
    all_rows = [_row_from_submission(s) for s in data]

    crane_by_name = {}
    for r in all_rows:
        nm = (r.get(NAME_Q) or "").strip().lower()
        if nm and (r.get(CRANE_Q) or "").strip().lower().startswith("y"):
            crane_by_name[nm] = True

    # Prior-year (2025) door counts, by company name -> highest doors that year.
    # Used to show "Change from 2025" for companies that submitted both years.
    doors_2025 = {}
    for r in all_rows:
        if (r.get("Submission Date") or "").startswith(PRIOR_YEAR + "-"):
            nm = (r.get(NAME_Q) or "").strip().lower()
            dd = num(r.get(DOORS_Q, ""))
            if nm and dd > 0 and dd > doors_2025.get(nm, 0):
                doors_2025[nm] = dd

    kept, skipped = [], 0
    for r in all_rows:
        if not (r.get("Submission Date") or "").startswith(SUBMISSION_YEAR + "-"):
            skipped += 1
            continue
        nm = (r.get(NAME_Q) or "").strip().lower()
        r[CRANE_Q] = "Yes" if crane_by_name.get(nm) else "No"   # all-year Crane lookup
        r["__doors_2025"] = PRIOR_YEAR_DOORS.get(nm, doors_2025.get(nm))   # override handles name changes
        kept.append(r)
    crane_yes = sum(1 for r in kept if r[CRANE_Q] == "Yes")
    both = sum(1 for r in kept if r.get("__doors_2025"))
    print(f"JotForm: kept {len(kept)} submissions from {SUBMISSION_YEAR}, skipped {skipped} from other years; "
          f"{crane_yes} Crane members; {both} also submitted in {PRIOR_YEAR}.")
    return kept

def load_records():
    """Prefer live JotForm data; fall back to the committed CSV snapshot."""
    key = _jotform_key()
    if key:
        try:
            rows = fetch_jotform(key)
            print(f"Loaded {len(rows)} submissions from the JotForm API.")
            return rows
        except Exception as e:
            print(f"JotForm fetch failed ({e}); falling back to CSV.")
    with open(CSV, newline="") as f:
        rows = list(csv.DictReader(f))
    print(f"Loaded {len(rows)} rows from {os.path.basename(CSV)} (CSV fallback).")
    return rows

STATE_ABBR = {'AL','AK','AZ','AR','CA','CO','CT','DE','FL','GA','HI','ID','IL','IN','IA','KS','KY','LA','ME','MD','MA','MI','MN','MS','MO','MT','NE','NV','NH','NJ','NM','NY','NC','ND','OH','OK','OR','PA','RI','SC','SD','TN','TX','UT','VT','VA','WA','WV','WI','WY','DC'}
STATE_NAME = {'AL':'Alabama','AK':'Alaska','AZ':'Arizona','AR':'Arkansas','CA':'California','CO':'Colorado','CT':'Connecticut','DE':'Delaware','DC':'Washington, D.C.','FL':'Florida','GA':'Georgia','HI':'Hawaii','ID':'Idaho','IL':'Illinois','IN':'Indiana','IA':'Iowa','KS':'Kansas','KY':'Kentucky','LA':'Louisiana','ME':'Maine','MD':'Maryland','MA':'Massachusetts','MI':'Michigan','MN':'Minnesota','MS':'Mississippi','MO':'Missouri','MT':'Montana','NE':'Nebraska','NV':'Nevada','NH':'New Hampshire','NJ':'New Jersey','NM':'New Mexico','NY':'New York','NC':'North Carolina','ND':'North Dakota','OH':'Ohio','OK':'Oklahoma','OR':'Oregon','PA':'Pennsylvania','RI':'Rhode Island','SC':'South Carolina','SD':'South Dakota','TN':'Tennessee','TX':'Texas','UT':'Utah','VT':'Vermont','VA':'Virginia','WA':'Washington','WV':'West Virginia','WI':'Wisconsin','WY':'Wyoming'}
FULLMAP = {'washington':'WA','oregon':'OR','california':'CA','texas':'TX','arizona':'AZ','montana':'MT','wisconsin':'WI','missouri':'MO','indiana':'IN','idaho':'ID','minnesota':'MN','maryland':'MD','georgia':'GA','massachusetts':'MA','tennessee':'TN'}

# ---- location copy-editing (normalize to "City, ST"; fill known missing states) ----
US_FULL = {'alabama':'AL','alaska':'AK','arizona':'AZ','arkansas':'AR','california':'CA','colorado':'CO','connecticut':'CT','delaware':'DE','florida':'FL','georgia':'GA','hawaii':'HI','idaho':'ID','illinois':'IL','indiana':'IN','iowa':'IA','kansas':'KS','kentucky':'KY','louisiana':'LA','maine':'ME','maryland':'MD','massachusetts':'MA','michigan':'MI','minnesota':'MN','mississippi':'MS','missouri':'MO','montana':'MT','nebraska':'NE','nevada':'NV','new hampshire':'NH','new jersey':'NJ','new mexico':'NM','new york':'NY','north carolina':'NC','north dakota':'ND','ohio':'OH','oklahoma':'OK','oregon':'OR','pennsylvania':'PA','rhode island':'RI','south carolina':'SC','south dakota':'SD','tennessee':'TN','texas':'TX','utah':'UT','vermont':'VT','virginia':'VA','washington':'WA','west virginia':'WV','wisconsin':'WI','wyoming':'WY'}
US_FULL_SORTED = sorted(US_FULL.items(), key=lambda x: -len(x[0]))
CA_PROV = {'alberta':'AB','british columbia':'BC','ontario':'ON','quebec':'QC','manitoba':'MB','saskatchewan':'SK','nova scotia':'NS','new brunswick':'NB'}
# Unambiguous large cities -> state, used ONLY when a location has no state at all.
CITY_STATE = {'denver':'CO','indianapolis':'IN','houston':'TX','sacramento':'CA','minneapolis':'MN','anaheim':'CA','newport beach':'CA','las vegas':'NV','lake oswego':'OR','kokomo':'IN','grand rapids':'MI','salt lake city':'UT','chicago':'IL','san antonio':'TX','austin':'TX','phoenix':'AZ','san diego':'CA','cincinnati':'OH','tampa':'FL','oklahoma city':'OK','milwaukee':'WI','madison':'WI','omaha':'NE','tucson':'AZ','mesa':'AZ','gilbert':'AZ','chandler':'AZ','albuquerque':'NM','boise':'ID','spokane':'WA','reno':'NV','missoula':'MT','toledo':'OH','norman':'OK','indianpolis':'IN'}
# Per-company location overrides (lowercased display name) for missing states / data-entry errors we've verified.
LOCATION_FIXES = {
    "marblestone property group":"Chicago, IL",   # was "Southside Chicago"
    "sja property management":"Redmond, WA",       # location field held the company name
    "marchant property management":"Greenville, SC",
    "jwb":"Jacksonville, FL",
    "henderson properites":"Charlotte, NC",
    "sureway property management llc":"Marlton, NJ",
    "home365":"Las Vegas, NV",
}

def num(s):
    m = re.search(r"\d+", (s or "").replace(",",""))
    return int(m.group()) if m else 0

def state_of(loc):
    loc = (loc or "").strip()
    for p in reversed(re.split(r"[,\s]+", loc)):
        pu = p.upper().strip(".")
        if pu in STATE_ABBR: return pu
    low = loc.lower()
    if 'ontario' in low or 'canada' in low: return 'ON'
    if 'd.c' in low or 'washington, d' in low: return 'DC'
    for k,v in FULLMAP.items():
        if k in low: return v
    return '??'

def _clean_city(c):
    c = c.strip(' ,.')
    return c.title() if c else c

def clean_location(name, raw):
    """Copy-edit a HQ location to 'City, ST': uppercase abbreviations, convert full state
    names, fill known-missing states, tidy case. Never guesses an ambiguous state."""
    key = (name or "").strip().lower()
    if key in LOCATION_FIXES:
        return LOCATION_FIXES[key]
    raw = re.sub(r"\s+", " ", (raw or "").strip()).strip(" ,.")
    if not raw:
        return ""
    low = raw.lower(); lownd = low.replace(".", "")
    if 'district of columbia' in low or re.search(r"washington\s*,?\s*d\s*c\b", lownd) or re.search(r"\bd\s*c\b$", lownd):
        return "Washington, DC"
    for prov, ab in CA_PROV.items():
        m = re.search(r"(?<![a-z])" + re.escape(prov) + r"(?![a-z])", low)
        if m:
            city = _clean_city(raw[:m.start()])
            return f"{city}, {ab}, Canada" if city else f"{ab}, Canada"
    state = None; city = raw
    toks = re.split(r"[,\s]+", raw)
    for i in range(len(toks) - 1, -1, -1):
        t = re.sub(r"[^A-Za-z]", "", toks[i]).upper()
        if t in STATE_ABBR:
            state = t; city = " ".join(toks[:i]); break
    if not state:
        for full, ab in US_FULL_SORTED:
            m = re.search(r"(?<![a-z])" + re.escape(full) + r"(?![a-z])", low)
            if m:
                state = ab; city = raw[:m.start()]; break
    if not state:
        ck = re.sub(r"[^a-z ]", "", low).strip()
        if ck in CITY_STATE:
            state = CITY_STATE[ck]; city = raw
    city = _clean_city(city)
    if state and city:
        return f"{city}, {state}"
    if state:
        return state
    return _clean_city(raw)

def norm_soft(s):
    s = (s or "").strip().lower()
    for key,label in [('appfolio','AppFolio'),('rentvine','Rentvine'),('rentmanager','Rent Manager'),
                      ('rent manager','Rent Manager'),('buildium','Buildium'),('propertyware','Propertyware'),
                      ('rentec','Rentec Direct'),('hostaway','Hostaway')]:
        if key in s: return label
    # Peter's call: Yardi, RealPage, custom / in-house / proprietary all roll up into "Other".
    if 'yardi' in s or 'realpage' in s or 'custom' in s or 'in-house' in s or 'in house' in s or 'proprietary' in s: return 'Other'
    return s.title() if s else 'Unknown'

def norm_org(s):
    s = (s or "").strip().lower()
    if 'hybr' in s: return 'Pod-Departmental Hybrid'   # also catches typos like 'hybrib'
    if 'pod' in s or 'squad' in s: return 'Pods (Squads)'
    if 'depar' in s: return 'Departmental'
    if 'potfolio' in s or 'portfolio' in s: return 'Portfolio'
    # Everything else (process-driven, small/family-operated, one-offs) rolls up into "Other".
    return 'Other' if s else 'Unknown'

def hq_location(d):
    """Raw HQ location, matched by label PREFIX so a wording change to the JotForm question
    (e.g. '(City, State)' -> '(City, STATE please)') can't silently empty it and break the map."""
    for k, v in d.items():
        if k.lower().startswith("company hq location"):
            return (v or "").strip()
    return ""

# ---- load + clean ----
raw = load_records()

def strip_llc(name):
    """Naming rule: drop the 'LLC' / 'L.L.C.' suffix from company names (Peter's call). This also
    merges any '<Name>, LLC' entry with a plain '<Name>' entry, since they dedupe on the cleaned name."""
    n = re.sub(r',?\s*\bL\.?\s*L\.?\s*C\.?\b\.?', '', name, flags=re.I)
    return re.sub(r'\s+', ' ', n).strip().strip(',').strip()

DOORS_OVERRIDE = {                               # manual current-year door corrections (lowercased name -> total doors)
    "liberty asset group": 1323,                 # Andrew, 08/17: corrected total across all their doors
}

EXEC_OVERRIDE = {                                # manual exec name/title corrections (lowercased name -> "Name, Title")
    'home365': 'Ziv Ben-Barouch, CEO',            # CEO change, per Home365 + home365.co/about (Dec 22, 2026)
    "wrightdavis": "Joe Wright, Owner/Broker",   # Andrew, 08/18: was "CEO"
}

records = []
for d in raw:
    doors = num(d.get('Total 3rd party rental doors under management:', ''))
    raw_name = (d.get('Company Name') or '').strip()
    name = strip_llc(NAME_FIXES.get(raw_name.lower(), raw_name))
    # Two DIFFERENT companies both submitted the exact name "Performance Property Management":
    # Denver, CO (ppmdenver.com, 805 doors) and Lincoln, NE (ppmnebraska.com, 485 doors). They are
    # unrelated (different owners, domains, states), so disambiguate the Nebraska one by email domain,
    # otherwise the name-dedupe below silently drops it. This lands it on the Nebraska list. (Andrew, 08/18)
    _web = ""   # per-record website override (used when the shared-name lookup would resolve wrongly)
    if name.lower() == "performance property management" and "ppmnebraska" in (d.get('Your Email', '') or '').lower():
        name = "Performance Property Management (Lincoln, NE)"
        _web = "https://www.ppmnebraska.com"   # its own site — the shared raw name otherwise grabs Denver's ppmdenver.com
    _bd = STATE_BREAKDOWN.get(name.lower())
    if _bd:
        doors = sum(_bd.values())   # multi-state operator: overall total = the sum of its per-state breakdown
    if name.lower() in DOORS_OVERRIDE:
        doors = DOORS_OVERRIDE[name.lower()]   # manual correction, wins over the submitted count
    lraw, lname = raw_name.lower(), name.lower()
    if lraw in EXCLUDE_COMPANIES or lname in EXCLUDE_COMPANIES:
        continue
    # Crane membership is authoritative from Crane's own roster (CRANE_MEMBERS_FORCE, built from
    # crane members.xlsx), not the JotForm self-report, per Andrew.
    crane = lraw in CRANE_MEMBERS_FORCE or lname in CRANE_MEMBERS_FORCE
    records.append({
        'name': name,
        'raw_name': raw_name,
        '_web': _web,
        'loc': clean_location(name, hq_location(d)),
        'state': state_of(clean_location(name, hq_location(d))),
        'doors': doors,
        'soft': norm_soft(d.get('Primary Software Used For Property Accounting?', '')),
        'narpm': (d.get('Is your company a member of NARPM?') or '').strip().lower().startswith('y'),
        'crane': crane,
        'boom': lname in BOOM_CUSTOMERS or lraw in BOOM_CUSTOMERS,
        'exec': EXEC_OVERRIDE.get(lname, (d.get('Name + Title of Highest-Ranking Corporate Officer?') or '').strip()),
        'email_domain': email_domain(d.get('Your Email', '')),
        'doors_2025': d.get('__doors_2025'),
        'org': norm_org(d.get('How is your PM Company Organized?', '')),
        'markets': num(d.get('How many markets (metro areas) does your company operate in?', '')),
    })

# keep >=50 doors; dedupe by lowercased name (keep highest doors)
valid = [r for r in records if r['doors'] >= 50]
best = {}
for r in valid:
    k = r['name'].lower().strip()
    if k not in best or r['doors'] > best[k]['doors']:
        best[k] = r
valid = sorted(best.values(), key=lambda x: -x['doors'])

# Canada is excluded from the US Top 40 and the state-by-state structure (Peter's call). Any Canadian
# company large enough to have placed in the Top 40 is surfaced as an honorable mention at the bottom.
def _is_canada(r):
    return 'canada' in (r['loc'] or '').lower()
canada = sorted([r for r in valid if _is_canada(r)], key=lambda x: -x['doors'])
valid = [r for r in valid if not _is_canada(r)]
TOP_N = 40
canada_honorable = [(r, 1 + sum(1 for u in valid if u['doors'] > r['doors'])) for r in canada]
canada_honorable = [(r, hyp) for r, hyp in canada_honorable if hyp <= TOP_N]

overall_rank = {r['name']: i for i, r in enumerate(valid, 1)}  # name -> position on the full (US) ranking

# Per-state placements for the state lists/map. Multi-state operators (STATE_BREAKDOWN) are split into
# one virtual entry per operated state at their per-state count; everyone else sits in their HQ state.
# The overall Top 40 above is untouched (each company still ranks by its total doors).
state_entries = []
for r in valid:
    _bd = STATE_BREAKDOWN.get(r['name'].lower().strip())
    if _bd:
        for _st, _d in _bd.items():
            _vr = dict(r); _vr['doors'] = _d; _vr['doors_2025'] = None; _vr['state'] = _st
            state_entries.append(_vr)
    else:
        state_entries.append(r)

n = len(valid)
total_doors = sum(r['doors'] for r in valid)
median = sorted(r['doors'] for r in valid)[n//2]
us_states = sorted({r['state'] for r in state_entries if r['state'] in STATE_NAME})

# --- Safety guard: abort loudly instead of silently publishing a broken list. This is what would have
# caught today's JotForm location-field rename (the map collapsed to 6 states). If it trips, the daily
# Action fails and emails us, rather than shipping a broken list. Raise the floors as the list grows.
_guard = []
if n < 200:
    _guard.append(f"only {n} companies ranked (expected 300+); a JotForm question may have been renamed")
if len(us_states) < 25:
    _guard.append(f"only {len(us_states)} states have companies (expected 40+); the HQ location field may have changed")
_no_state = sum(1 for r in valid if r['state'] == '??')
if _no_state > n * 0.5:
    _guard.append(f"{_no_state} of {n} companies have no detectable state; check the HQ location field")
_no_name = sum(1 for r in valid if not r['name'])
if _no_name > n * 0.1:
    _guard.append(f"{_no_name} of {n} companies have no name; the Company Name field may have changed")
if _guard:
    raise SystemExit("BUILD ABORTED - output looks broken, not publishing:\n  - " + "\n  - ".join(_guard))

def _chart_counts(field, keep=6):
    # Exclude 'Unknown' (older submissions predate these questions); lump a long tail into 'Other'.
    c = [(k, v) for k, v in collections.Counter(r[field] for r in valid).most_common() if k != 'Unknown']
    reported = sum(v for _, v in c)
    # Keep the top `keep` NAMED categories; everything else (long tail + anything already
    # normalized to 'Other', e.g. custom/in-house software) merges into a single 'Other' bar.
    named = [(k, v) for k, v in c if k != 'Other']
    other = sum(v for k, v in c if k == 'Other')
    head = named[:keep]
    other += sum(v for _, v in named[keep:])
    if other:
        head.append(('Other', other))
    return head, reported
soft_counts, soft_reported = _chart_counts('soft', keep=5)   # top 5 named platforms; the rest (incl. Yardi/RealPage/Origin) roll into "Other"
org_counts,  org_reported  = _chart_counts('org')
narpm_n = sum(1 for r in valid if r['narpm'])
biggest = valid[0]
footprint = max((r for r in valid if r['markets'] < 500), key=lambda x: x['markets'])
multi = sum(1 for r in valid if 1 < r['markets'] < 500)

# --- Fastest-growing: rank by % growth vs the same company's 2025 self-report.
# Floor the 2025 base at 300 doors so a tiny company doubling from a small base doesn't dominate.
GROWTH_FLOOR_2025 = 300
_growers = []
for r in valid:
    d25 = r.get('doors_2025')
    if d25 and d25 >= GROWTH_FLOOR_2025 and r['doors'] > d25:
        _growers.append((r, d25, (r['doors'] - d25) / d25))
_growers.sort(key=lambda t: -t[2])
fastest = _growers[:10]

# --- Median door count by PM software / by org structure (groups with enough companies to be meaningful).
def _medians_by(field, min_n=4):
    groups = collections.defaultdict(list)
    for r in valid:
        if r[field] and r[field] not in ('Unknown', 'Other'):
            groups[r[field]].append(r['doors'])
    out = []
    for k, arr in groups.items():
        if len(arr) >= min_n:
            arr.sort()
            out.append((k, arr[len(arr)//2], len(arr)))   # (label, median doors, company count)
    out.sort(key=lambda t: -t[1])
    return out
soft_medians = _medians_by('soft')
org_medians  = _medians_by('org')

# states with 3-10 clean entries -> mini rankings (uses per-state placements, so multi-state splits count)
by_state = collections.Counter(r['state'] for r in state_entries)
state_lists = []
for st, c in by_state.most_common():
    if st in STATE_NAME and c >= 1:   # every US state with at least one company; show its top 10
        rows = sorted([r for r in state_entries if r['state'] == st], key=lambda x: -x['doors'])[:10]
        state_lists.append((st, rows))

def esc(s): return html.escape(s, quote=True)
def comma(x): return f"{x:,}"

WEBSITES_CSV = os.path.join(HERE, "data", "company-websites.csv")

def load_website_rows():
    """Company websites on file: data/company-websites.csv (company_name, website_url, source)."""
    rows = []
    if os.path.exists(WEBSITES_CSV):
        with open(WEBSITES_CSV, newline="") as f:
            rd = csv.reader(f); next(rd, None)
            for row in rd:
                if len(row) >= 2 and row[0].strip() and row[1].strip():
                    rows.append([row[0].strip(), row[1].strip(), (row[2].strip() if len(row) > 2 else "")])
    return rows
WEBSITE_ROWS = load_website_rows()
WEBSITES = {}
for _nm, _url, _src in WEBSITE_ROWS:
    WEBSITES.setdefault(_nm.lower(), _url)

def linked_name(r):
    """Company name, hyperlinked to its website when we have one on file (or auto-discovered)."""
    url = r.get("_web") or WEBSITES.get((r.get("raw_name") or r["name"]).lower()) or WEBSITES.get(r["name"].lower())
    nm = esc(r["name"])
    if url:
        return f'<a class="co-link" href="{esc(url)}" target="_blank" rel="noopener">{nm}</a>'
    return nm

# ---- real-time website discovery (from the submitter's company-domain email) ----
_SSL = ssl.create_default_context(); _SSL.check_hostname = False; _SSL.verify_mode = ssl.CERT_NONE
def _verify_site(domain):
    """Return the live final URL if the domain serves a real (non-parked) site, else None."""
    for cand in (f"https://www.{domain}", f"https://{domain}"):
        try:
            req = urllib.request.Request(cand, headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15) AppleWebKit/537.36"})
            r = urllib.request.urlopen(req, timeout=8, context=_SSL)
            if r.getcode() >= 400:
                continue
            head = r.read(20000).decode("utf-8", "ignore").lower()
            if any(k in head for k in ("domain is for sale", "buy this domain", "is parked", "this domain may be for sale", "godaddy.com/domainsearch")):
                continue
            return r.geturl().rstrip("/")
        except Exception:
            continue
    return None

def discover_and_cache_websites(companies):
    """For companies not already on file, derive the website from the submitter's
    company-domain email, verify it's live, hyperlink it, and cache it to the CSV so it
    isn't re-checked next build. Verified sites only -> no dead/parked links go live."""
    todo, seen = [], set()
    for r in companies:
        k, rk = r["name"].lower(), (r.get("raw_name") or "").lower()
        if k in WEBSITES or rk in WEBSITES or k in seen:
            continue
        dom = r.get("email_domain")
        if dom:
            todo.append((r["name"], dom)); seen.add(k)
    if not todo:
        return
    capped = todo[:80]  # bound build time; the rest get picked up on later builds
    with concurrent.futures.ThreadPoolExecutor(max_workers=24) as ex:
        results = list(ex.map(lambda t: (t[0], _verify_site(t[1])), capped))
    found = {nm: url for nm, url in results if url}
    if not found:
        print(f"Website discovery: checked {len(capped)} new companies, none verified live.")
        return
    for nm, url in found.items():
        WEBSITES.setdefault(nm.lower(), url)
        WEBSITE_ROWS.append([nm, url, "email-auto"])
    out, kseen = [], set()
    for nm, url, src in WEBSITE_ROWS:          # dedupe by name (existing/manual entries win), sorted
        kk = nm.lower()
        if kk in kseen:
            continue
        kseen.add(kk); out.append([nm, url, src])
    out.sort(key=lambda x: x[0].lower())
    with open(WEBSITES_CSV, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["company_name", "website_url", "source"]); w.writerows(out)
    print(f"Website discovery: linked + cached {len(found)} new website(s) (of {len(capped)} checked).")

discover_and_cache_websites(valid)   # real-time: auto-find + link websites for new companies

# ---- build fragments ----
NAV_LINKS = """      <a href="newsletter.html">Newsletter</a>
      <a href="podcast.html">Podcast</a>
      <a href="largest-pm-companies.html" class="active">Largest PM Companies</a>
      <a href="api-grader/index.html">API Grader</a>
      <div class="nav-group">
        <a href="/blog" class="nav-group-btn" aria-haspopup="true" aria-expanded="false">Resources</a>
        <div class="nav-menu" id="nav-resources">
          <a href="blog.html">Blog</a>
          <a href="/courses/">Free Courses</a>
          <a href="/blog/ai-property-management-timeline/">AI Timeline</a>
          <a href="peterbot.html">PeterBot</a>
        </div>
      </div>
      <a href="report/index.html">M&amp;A Report</a>
      <a href="products.html">Products</a>"""

FOOT_LINKS = """        <a href="index.html">About</a>
        <a href="newsletter.html">Newsletter</a>
        <a href="podcast.html">Podcast</a>
        <a href="largest-pm-companies.html">Largest PM Companies</a>
        <a href="api-grader/index.html">API Grader</a>
        <a href="blog.html">Blog</a>
        <a href="/courses/">Free Courses</a>
        <a href="report/index.html">M&amp;A Report</a>
        <a href="products.html">Products</a>
        <a href="featured.html">Featured</a><a href="/sponsor/">Sponsor</a>
        <a href="contact.html">Contact</a>
        <a href="https://www.linkedin.com/in/pslohmann/" target="_blank" rel="noopener">LinkedIn</a>
        <a href="faq.html">FAQ</a>"""

FOOT_SOCIAL = """    <div class="foot-social" aria-label="Peter Lohmann on social media">
      <a href="https://www.youtube.com/@peterlohmann" target="_blank" rel="noopener" aria-label="YouTube"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.5 12 3.5 12 3.5s-7.5 0-9.4.6A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.6 9.4.6 9.4.6s7.5 0 9.4-.6a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.5 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg></a>
      <a href="https://www.linkedin.com/in/pslohmann/" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.5 2h-17A1.5 1.5 0 0 0 2 3.5v17A1.5 1.5 0 0 0 3.5 22h17a1.5 1.5 0 0 0 1.5-1.5v-17A1.5 1.5 0 0 0 20.5 2zM8 19H5v-9h3zM6.5 8.3a1.7 1.7 0 1 1 0-3.5 1.7 1.7 0 0 1 0 3.5zM19 19h-3v-4.4c0-1 0-2.4-1.5-2.4S13 13.4 13 14.5V19h-3v-9h2.9v1.2h.04a3.2 3.2 0 0 1 2.9-1.6c3.1 0 3.7 2 3.7 4.7z"/></svg></a>
      <a href="https://x.com/pslohmann" target="_blank" rel="noopener" aria-label="X (formerly Twitter)"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.9 2H22l-7.6 8.7L23.3 22h-6.9l-5.4-7-6.2 7H1.7l8.1-9.3L.9 2h7.1l4.9 6.5zM17.7 20h1.9L7.1 4H5.1z"/></svg></a>
      <a href="https://www.facebook.com/lohmann" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M24 12a12 12 0 1 0-13.9 11.9v-8.4H7v-3.5h3.1V9.4c0-3 1.8-4.7 4.5-4.7 1.3 0 2.7.24 2.7.24v3H15.8c-1.5 0-2 .93-2 1.9v2.2h3.4l-.54 3.5h-2.9v8.4A12 12 0 0 0 24 12z"/></svg></a>
      <a href="https://www.instagram.com/peterlohmann_media/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.9.07 1.2.05 1.8.25 2.2.42.56.2.96.48 1.38.9.42.42.7.82.9 1.38.17.4.37 1 .42 2.2.06 1.3.07 1.7.07 4.9s0 3.6-.07 4.9c-.05 1.2-.25 1.8-.42 2.2a3.7 3.7 0 0 1-.9 1.38 3.7 3.7 0 0 1-1.38.9c-.4.17-1 .37-2.2.42-1.3.06-1.7.07-4.9.07s-3.6 0-4.9-.07c-1.2-.05-1.8-.25-2.2-.42a3.7 3.7 0 0 1-1.38-.9 3.7 3.7 0 0 1-.9-1.38c-.17-.4-.37-1-.42-2.2-.06-1.3-.07-1.7-.07-4.9s0-3.6.07-4.9c.05-1.2.25-1.8.42-2.2.2-.56.48-.96.9-1.38.42-.42.82-.7 1.38-.9.4-.17 1-.37 2.2-.42C8.4 2.2 8.8 2.2 12 2.2zm0 3.14A6.66 6.66 0 1 0 18.66 12 6.66 6.66 0 0 0 12 5.34zm0 10.98A4.32 4.32 0 1 1 16.32 12 4.32 4.32 0 0 1 12 16.32zm6.9-11.24a1.56 1.56 0 1 1-1.56-1.56 1.56 1.56 0 0 1 1.56 1.56z"/></svg></a>
      <a href="https://www.tiktok.com/@peterlohmann" target="_blank" rel="noopener" aria-label="TikTok"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M16.6 5.82A4.28 4.28 0 0 1 15.54 3h-3.09v12.4a2.59 2.59 0 0 1-2.59 2.5 2.59 2.59 0 0 1 0-5.18c.27 0 .52.04.76.12v-3.2a5.78 5.78 0 0 0-.76-.05A5.78 5.78 0 0 0 4.08 15.4a5.78 5.78 0 0 0 5.78 5.78 5.78 5.78 0 0 0 5.78-5.78V9.01a7.35 7.35 0 0 0 4.3 1.38V7.3a4.3 4.3 0 0 1-3.34-1.48z"/></svg></a>
    </div>"""

# podium (top 3)
def pod(r, cls, badge_cls, num_txt):
    return f"""        <div class="pod {cls}">
          <div class="rank-badge {badge_cls} pod-badge"><span class="rb-label">RANK</span><span class="rb-num"><span class="rb-hash">#</span><span class="rb-digit">{num_txt}</span></span></div>
          <div class="pod-doors">{comma(r['doors'])}<small> doors</small></div>
          <div class="pod-co">{linked_name(r)}</div>
          <div class="pod-loc">{esc(r['loc'])}</div>
        </div>"""
podium = "\n".join([
    pod(valid[1], 'second', '', '2'),
    pod(valid[0], 'first', 'gold', '1'),
    pod(valid[2], 'third', '', '3'),
])

# ranking table rows (cap the displayed list at the top 40)
LIST_CAP = 40
# Small person glyph marking the highest-ranking executive (reused in the row + the caption key).
PERSON_SVG = ('<svg class="pico" viewBox="0 0 16 16" aria-hidden="true">'
              '<circle cx="8" cy="5" r="2.6" fill="none" stroke="currentColor" stroke-width="1.3"/>'
              '<path d="M3.2 13c0-2.6 2.1-4.2 4.8-4.2s4.8 1.6 4.8 4.2" fill="none" stroke="currentColor" stroke-width="1.3"/></svg>')
def id_subline(r):
    # location + highest-ranking exec on ONE line (dot-separated), so the company-name line can run wider
    loc = esc(r["loc"])
    exec_html = f'{PERSON_SVG}<span>{esc(r["exec"])}</span>' if r.get("exec") else ''
    if loc and exec_html:
        return f'<div class="r-sub"><span class="r-loc">{loc}</span><span class="r-dot">&middot;</span><span class="r-exec">{exec_html}</span></div>'
    if loc:
        return f'<div class="r-sub"><span class="r-loc">{loc}</span></div>'
    if exec_html:
        return f'<div class="r-sub"><span class="r-exec">{exec_html}</span></div>'
    return ''
def change_cell(r):
    # shared by the desktop table + the mobile cards
    d25 = r.get('doors_2025')
    if not d25:
        return '<span class="chg-na">N/A</span>'
    delta = r['doors'] - d25
    if delta > 0:
        return f'<span class="chg-up">+{comma(delta)}</span>'
    if delta < 0:
        return f'<span class="chg-down">-{comma(abs(delta))}</span>'
    return '<span class="chg-flat">0</span>'
def yn_badge(on, label):
    return (f'<span class="pmc-tag on"><svg viewBox="0 0 16 16" class="pmc-tick" aria-hidden="true"><path d="M3 8.5l3.2 3.2L13 4.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>{label}</span>'
            if on else f'<span class="pmc-tag off">{label}</span>')
NO_CHIP = '<span class="chip-no">No</span>'
def render_rows(subset):
    """(desktop table rows, mobile cards) for a list of companies, ranked 1..N in the given order.
    Reused by the main top-40 table and every state page."""
    tr, mc = [], []
    for i, r in enumerate(subset, 1):
        natrank = overall_rank.get(r['name'])
        top1 = (natrank == 1)
        topcls = ' class="top1"' if top1 else ''
        cardtop = ' top1' if top1 else ''
        chip = '<img src="images/narpm-logo.webp" alt="NARPM member" class="yn-logo" style="height:36px;width:auto" />' if r['narpm'] else NO_CHIP
        crane_chip = '<img src="images/crane-icon.webp" alt="Crane member" class="yn-crane" />' if r['crane'] else NO_CHIP
        boom_chip = '<img src="images/boom-logo.webp" alt="Boom customer" class="yn-logo" />' if r['boom'] else NO_CHIP
        soft_txt = esc(r["soft"]) if r["soft"] != "Unknown" else '<span style="color:#9aa5ad">n/a</span>'
        org_txt  = esc(r["org"])  if r["org"]  != "Unknown" else '<span style="color:#9aa5ad">n/a</span>'
        soft_m = esc(r["soft"]) if r["soft"] != "Unknown" else 'n/a'
        org_m  = esc(r["org"])  if r["org"]  != "Unknown" else 'n/a'
        tr.append(
            f'          <tr{topcls}>'
            f'<td class="r-rank">{i}</td>'
            f'<td class="r-cell"><div class="r-co">{linked_name(r)}</div>{id_subline(r)}</td>'
            f'<td class="num r-doors">{comma(r["doors"])}</td>'
            f'<td class="chg">{change_cell(r)}</td>'
            f'<td class="hide-sm">{soft_txt}</td>'
            f'<td class="hide-sm">{org_txt}</td>'
            f'<td class="yn">{chip}</td>'
            f'<td class="yn">{crane_chip}</td>'
            f'<td class="yn">{boom_chip}</td>'
            f'</tr>')
        mc.append(
            f'        <div class="pmcard{cardtop}">\n'
            f'          <div class="pmc-head">\n'
            f'            <span class="pmc-rank">{i}</span>\n'
            f'            <div class="pmc-id"><div class="pmc-name">{linked_name(r)}</div>{id_subline(r)}</div>\n'
            f'            <div class="pmc-doors"><span class="pmc-dn">{comma(r["doors"])}</span><span class="pmc-dl">doors</span></div>\n'
            f'          </div>\n'
            f'          <div class="pmc-meta">\n'
            f'            <div class="pmc-mrow"><span class="pmc-k">Change from 2025</span><span class="pmc-v chg">{change_cell(r)}</span></div>\n'
            f'            <div class="pmc-mrow"><span class="pmc-k">Software</span><span class="pmc-v">{soft_m}</span></div>\n'
            f'            <div class="pmc-mrow"><span class="pmc-k">Structure</span><span class="pmc-v">{org_m}</span></div>\n'
            f'          </div>\n'
            f'          <div class="pmc-tags">{yn_badge(r["narpm"],"NARPM")}{yn_badge(r["crane"],"Crane")}{yn_badge(r["boom"],"Boom customer")}</div>\n'
            f'        </div>')
    return "\n".join(tr), "\n".join(mc)

table_rows, mobile_cards = render_rows(valid[:LIST_CAP])
shown = min(LIST_CAP, n)

# data bars
def bars(counts, klass_cycle, denom):
    out = []
    top = counts[0][1]
    for idx, (label, c) in enumerate(counts):
        pct = round(100 * c / denom)
        cls = klass_cycle[idx % len(klass_cycle)]
        out.append(
            f'        <div class="databar {cls}">'
            f'<div class="db-top"><span class="db-label">{esc(label)}</span>'
            f'<span class="db-val">{c} &middot; {pct}%</span></div>'
            f'<div class="db-track"><span class="db-fill" style="--w:{round(100*c/top)}%"></span></div></div>')
    return "\n".join(out)
soft_bars = bars(soft_counts, ['', 'c3', 'c4', 'c2'], soft_reported)
org_bars  = bars(org_counts, ['', 'c2', 'c4', 'c3'], org_reported)

# median-door bars (bar width scaled to the largest median in the set)
def median_bars(items, klass_cycle):
    if not items:
        return '        <p style="color:var(--muted);font-size:14px;margin:0;">Not enough data yet.</p>'
    top = items[0][1]
    out = []
    for idx, (label, med, cnt) in enumerate(items):
        cls = klass_cycle[idx % len(klass_cycle)]
        out.append(
            f'        <div class="databar {cls}">'
            f'<div class="db-top"><span class="db-label">{esc(label)}</span>'
            f'<span class="db-val">{comma(med)} <span class="db-n">({cnt})</span></span></div>'
            f'<div class="db-track"><span class="db-fill" style="--w:{round(100*med/top)}%"></span></div></div>')
    return "\n".join(out)
soft_median_bars = median_bars(soft_medians, ['', 'c3', 'c4', 'c2'])
custom_note = ''  # custom / in-house software now folded into "Other"; no separate footnote
org_median_bars  = median_bars(org_medians, ['', 'c2', 'c4', 'c3'])

# fastest-growing table (columns match the format Peter provided: #, company, 2025, 2026, % growth, +doors)
if fastest:
    _gr, _gc = [], []
    for i, (r, d25, pct) in enumerate(fastest, 1):
        delta = r['doors'] - d25
        _gr.append(
            f'            <tr><td class="gt-rank">{i}</td>'
            f'<td class="gt-co">{linked_name(r)}</td>'
            f'<td class="gt-n">{comma(d25)}</td>'
            f'<td class="gt-n">{comma(r["doors"])}</td>'
            f'<td class="gt-n gt-up">+{100*pct:.1f}%</td>'
            f'<td class="gt-n gt-up">+{comma(delta)}</td></tr>')
        _gc.append(
            f'          <div class="growcard">\n'
            f'            <div class="gc-head"><span class="gc-rank">{i}</span>'
            f'<span class="gc-co">{linked_name(r)}</span>'
            f'<span class="gc-pct">+{100*pct:.1f}%</span></div>\n'
            f'            <div class="gc-meta">'
            f'<span class="gc-cell"><span class="gc-k">2025</span><span class="gc-v">{comma(d25)}</span></span>'
            f'<span class="gc-cell"><span class="gc-k">2026</span><span class="gc-v">{comma(r["doors"])}</span></span>'
            f'<span class="gc-cell"><span class="gc-k">Change</span><span class="gc-v gc-up">+{comma(delta)}</span></span>'
            f'</div>\n'
            f'          </div>')
    fastest_rows = "\n".join(_gr)
    fastest_cards = "\n".join(_gc)
else:
    fastest_rows = '            <tr><td colspan="6" style="color:var(--muted)">Not enough year-over-year data yet.</td></tr>'
    fastest_cards = '          <p style="color:var(--muted);font-size:14px;margin:0;">Not enough year-over-year data yet.</p>'

# state cards
def top40_note(r):
    rk = overall_rank.get(r['name'])
    return f' <span class="sl-top40">(#{rk} on the top 40)</span>' if rk and rk <= LIST_CAP else ''

def state_slug(st):
    return STATE_NAME[st].lower().replace(' ', '-')
def state_page_filename(st):
    return f"pm-{state_slug(st)}.html"

scards = []
for st, rows in state_lists:
    items = "\n".join(
        f'            <li><span class="sl-rank">{i}</span><span class="sl-co">{linked_name(r)}{top40_note(r)}</span>'
        f'<span class="sl-doors">{comma(r["doors"])}</span></li>'
        for i, r in enumerate(rows, 1))
    total_in_state = by_state[st]
    more = (f'          <a class="state-more" href="{state_page_filename(st)}">All {total_in_state} in {esc(STATE_NAME[st])} &rarr;</a>\n'
            if total_in_state > len(rows) else
            f'          <a class="state-more" href="{state_page_filename(st)}">Open the {esc(STATE_NAME[st])} page &rarr;</a>\n')
    scards.append(
        f'        <details class="state-card">\n'
        f'          <summary>\n'
        f'            <span class="sc-title"><span class="sc-name">{esc(STATE_NAME[st])}</span><span class="st-count">{len(rows)} ranked</span></span>\n'
        f'            <span class="sc-hint"><span class="sc-hint-t"></span>'
        f'<svg class="sc-caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></span>\n'
        f'          </summary>\n'
        f'          <ul class="state-list">\n{items}\n          </ul>\n'
        f'{more}'
        f'        </details>')
state_cards = "\n".join(scards)

# ---- Tile-grid US map (Phase 2 interactive state explorer) ----
# (row, col) for a US "box map": row 0 = north, col 0 = west. Hand-tuned to read like the US.
STATE_GRID = {
    'AK':(0,0),                                                                 'ME':(0,10),
                                                                     'VT':(1,9),'NH':(1,10),
    'WA':(2,0),'ID':(2,1),'MT':(2,2),'ND':(2,3),'MN':(2,4),'WI':(2,5),          'MI':(2,7),'NY':(2,8),'MA':(2,9),'RI':(2,10),
    'OR':(3,0),'NV':(3,1),'WY':(3,2),'SD':(3,3),'IA':(3,4),'IL':(3,5),'IN':(3,6),'OH':(3,7),'PA':(3,8),'NJ':(3,9),'CT':(3,10),
    'CA':(4,0),'UT':(4,1),'CO':(4,2),'NE':(4,3),'MO':(4,4),'KY':(4,5),'WV':(4,6),'VA':(4,7),'MD':(4,8),'DE':(4,9),
               'AZ':(5,1),'NM':(5,2),'KS':(5,3),'AR':(5,4),'TN':(5,5),'NC':(5,6),'SC':(5,7),'DC':(5,8),
                                     'OK':(6,3),'LA':(6,4),'MS':(6,5),'AL':(6,6),'GA':(6,7),
    'HI':(7,0),                      'TX':(7,3),                                 'FL':(7,8),
}
state_doors = collections.defaultdict(int)
for r in valid:
    if r['state'] in STATE_NAME:
        state_doors[r['state']] += r['doors']

def tile_bucket(cnt):
    return 't0' if cnt <= 0 else 't1' if cnt <= 2 else 't2' if cnt <= 5 else 't3' if cnt <= 9 else 't4'

tiles = []
for st, (rr, cc) in STATE_GRID.items():
    cnt = by_state.get(st, 0)
    full = STATE_NAME.get(st, st)
    pos = f'style="grid-row:{rr+1};grid-column:{cc+1};"'
    if cnt > 0:
        tiles.append(f'      <a class="tile {tile_bucket(cnt)}" {pos} href="{state_page_filename(st)}" '
                     f'data-st="{st}" aria-label="{esc(full)}: {cnt} companies"><span class="t-ab">{st}</span>'
                     f'<span class="t-n">{cnt}</span></a>')
    else:
        tiles.append(f'      <span class="tile t0" {pos} aria-label="{esc(full)}: no companies on the list">'
                     f'<span class="t-ab">{st}</span><span class="t-n">0</span></span>')
map_tiles_html = "\n".join(tiles)

# compact per-state payload for the click-to-open modal (the per-state PAGES remain the SEO source)
def _weburl(x):
    return WEBSITES.get((x.get("raw_name") or x["name"]).lower()) or WEBSITES.get(x["name"].lower()) or ""
def _top40(x):
    rk = overall_rank.get(x['name'])
    return rk if (rk and rk <= LIST_CAP) else 0   # only note a rank if they're in the top 40
_modal = {}
for st, rows in state_lists:
    _modal[st] = {
        "n": STATE_NAME.get(st, st),
        "c": by_state.get(st, 0),
        "d": state_doors.get(st, 0),
        "p": "/" + state_page_filename(st)[:-5],  # clean extensionless URL to the full state page (matches the tiles/canonical)
        "co": [{"t": _top40(x), "n": x['name'], "u": _weburl(x), "loc": x['loc'], "ex": x.get('exec', ''),
                "d": x['doors'], "cr": 1 if x['crane'] else 0, "bo": 1 if x['boom'] else 0,
                "na": 1 if x['narpm'] else 0} for x in rows],
    }
state_modal_json = json.dumps(_modal, separators=(',', ':'))

ca_note = ""

# Canadian honorable mention: a short note appended under the Top 40 list (Canada sits outside the US ranking).
if canada_honorable:
    _ent = []
    for r, hyp in canada_honorable:
        _tail = f' &middot; {esc(r["exec"])}' if r.get('exec') else ''
        _ent.append(f'{linked_name(r)} - {comma(r["doors"])} doors - {esc(r["loc"])}{_tail}')
    _hm = "Honorable mention: " if len(_ent) == 1 else "Honorable mentions: "
    canada_note = ('        <p class="rank-note canada-note">' + _hm + "; ".join(_ent) + '.</p>\n')
else:
    canada_note = ""

# Dataset structured data (schema.org/Dataset) so the ranking is treated as a citable data source
# by Google Dataset Search and AI systems.
dataset_ld = '<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "Dataset",
    "name": "Largest Property Management Companies in America (2026)",
    "description": "An annual, self-reported ranking of the largest residential property management companies in the United States by third-party doors (units) under management, with a top 10 for every state plus each company's software, organizational structure, and NARPM / Crane / Boom status.",
    "url": f"{SITE_URL}/largest-pm-companies",
    "keywords": ["property management", "largest property management companies", "doors under management", "units under management", "NARPM", "property management software"],
    "creator": {"@type": "Person", "name": "Peter Lohmann", "url": f"{SITE_URL}/"},
    "isAccessibleForFree": True, "temporalCoverage": "2026",
    "variableMeasured": ["doors under management", "headquarters location", "primary property accounting software", "organizational structure", "NARPM membership"],
}, separators=(",", ":"), ensure_ascii=False) + '</script>'

# ---- full page ----
# Google Analytics (GA4) — injected right before </head> on every generated page.
GA4 = ('<!-- Google Analytics (GA4) -->\n'
       '<script async src="https://www.googletagmanager.com/gtag/js?id=G-DRCVXMNK1D"></script>\n'
       '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
       "gtag('js',new Date());/* Count clean URLs: a visit to /x.html or /x/index.html is recorded as /x or /x/. */(function(){try{var p=location.pathname,c=p.replace(/(^|\\/)index\\.html$/,'$1').replace(/\\.html$/,'');if(c!==p)history.replaceState(null,'',c+location.search+location.hash);}catch(e){}})();/* Live site only, so local previews and test copies stay out of the numbers. */if(/(^|\\.)peterlohmann\\.com$/.test(location.hostname))gtag('config','G-DRCVXMNK1D');</script>")

page = f"""<!--
  PETER LOHMANN - THE LARGEST PM COMPANIES (2026)
  ============================================================================
  THIS FILE IS GENERATED. Do not hand-edit the data sections.
  Data source: live JotForm submissions (form 240037996931060), pulled by build-largest-list.py.
  Auto-refreshes daily via GitHub Actions; also runnable by hand: python3 build-largest-list.py
  ============================================================================
-->
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="preconnect" href="https://use.typekit.net" crossorigin />
<title>The Largest PM Companies &middot; Peter Lohmann</title>
<meta name="description" content="Peter Lohmann's 2026 ranking of the largest residential property management companies, with software share, org structure, NARPM membership, and top-10-by-state breakdowns." />
<link rel="canonical" href="{SITE_URL}/largest-pm-companies" />
<meta property="og:type" content="website" />
<meta property="og:title" content="The Largest Property Management Companies (2026)" />
<meta property="og:description" content="The 2026 ranking of the largest residential property management companies in America, plus a top 10 for every state." />
<meta property="og:url" content="{SITE_URL}/largest-pm-companies" />
<meta property="og:image" content="{SITE_URL}/images/og-default.png?v=2" />
<meta property="og:site_name" content="Peter Lohmann" />
<meta name="twitter:card" content="summary_large_image" />
{dataset_ld}
<link rel="icon" type="image/svg+xml" href="favicon.svg" />
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="manifest" href="/site.webmanifest" />
<link rel="stylesheet" href="https://use.typekit.net/dik1zcl.css" media="print" onload="this.media='all'" />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" media="print" onload="this.media='all'" /><noscript><link rel="stylesheet" href="https://use.typekit.net/dik1zcl.css" /><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" /></noscript>
<link rel="stylesheet" href="styles.css?v=32" />
<style>
  /* Boom sponsor presentation (scoped to this page) */
  .presented-by{{ display:inline-flex; align-items:center; gap:12px; margin:-2px 0 14px;
    font-size:clamp(18px,2.2vw,22px); font-weight:400; color:var(--muted); text-decoration:none; }}
  .presented-by img{{ height:clamp(27px,3.3vw,35px); width:auto; display:block; transform:translateY(1px); }}
  .hero-rule{{ width:56px; height:3px; background:var(--primary); border-radius:2px; margin:0 0 18px; }}
  .presented-by:hover{{ text-decoration:none; opacity:.82; }}
  /* Uniform two-line, centered yes/no headers (NARPM / Crane / Boom Customer) */
  .rank-table th.yn-col{{ width:96px; text-align:center; line-height:1.18; vertical-align:bottom;
    padding-left:10px; padding-right:10px; border-left:1px solid var(--line); }}
  .rank-table td.yn{{ text-align:center; padding-left:10px; padding-right:10px; border-left:1px solid var(--line); }}
  /* Org logos: fit each into the same box so the square Crane mark and the wide
     Boom/NARPM wordmarks read at a consistent size. */
  .yn-col .hdr-logo{{ display:block; margin:0 auto 5px; height:24px; width:72px; object-fit:contain; }}
  .yn-col .cust{{ display:block; }}
  td.yn .yn-logo{{ display:block; margin:0 auto; height:30px; width:74px; object-fit:contain; }}
  td.yn .yn-crane{{ display:block; margin:0 auto; height:31px; width:auto; }}  /* cropped icon; ~as tall as NARPM */
  /* Podium rank badges: keep 'RANK', add '#' prefix, drop stars; center content in the shield body */
  .rank-badge{{ height:116px; padding-top:12px; padding-bottom:34px; }}   /* top space for RANK; centers content in the shield body */
  .rank-badge .rb-label{{ font-size:14px; font-weight:800; letter-spacing:.09em; opacity:.85; line-height:1; margin-bottom:5px; display:block; text-align:center; }}
  .rank-badge .rb-num{{ position:relative; display:inline-block; }}   /* digit centers; '#' hangs to its left */
  .rank-badge .rb-hash{{ position:absolute; right:100%; top:50%; transform:translateY(-46%); margin-right:3px; font-size:26px; font-weight:400; opacity:.7; }}
  .state-list .sl-top40{{ font-weight:400; font-size:12px; color:#9aa5ad; white-space:nowrap; }}
  /* Company website links (keep the name's color; underline on hover) */
  .co-link{{ color:inherit; text-decoration:none; }}
  .co-link:hover{{ text-decoration:underline; text-decoration-color:var(--primary); text-underline-offset:2px; }}
  /* Location + highest-ranking exec share ONE line (dot-separated), freeing width for the company name */
  .r-sub{{ display:flex; align-items:center; flex-wrap:wrap; gap:6px; margin-top:3px; color:var(--muted); font-size:13px; line-height:1.3; }}
  .r-sub .r-loc{{ color:var(--muted); }}
  .r-sub .r-dot{{ color:#c2ccd4; }}
  .r-sub .r-exec{{ display:inline-flex; align-items:center; gap:5px; color:#8493a0; font-size:12.5px; }}
  .r-sub .r-exec .pico{{ width:13px; height:13px; flex:none; color:#a4b0ba; }}
  .exec-key{{ display:inline-flex; align-items:center; gap:5px; white-space:nowrap; color:var(--muted); }}
  .exec-key .pico{{ width:14px; height:14px; flex:none; color:var(--primary-dark); }}
  /* Change from 2025 column */
  .rank-wrap{{ max-width:1320px; }}   /* ~10% wider table on desktop */
  .rank-table th.chg-col{{ text-align:center; line-height:1.18; white-space:nowrap; }}
  .rank-table td.chg{{ text-align:center; white-space:nowrap; font-weight:700; font-variant-numeric:tabular-nums; }}
  .chg-up{{ color:#2f9e6b; }}
  .chg-down{{ color:#c0492f; }}
  .chg-flat{{ color:#9aa5ad; }}
  .chg-na{{ color:#9aa5ad; font-weight:400; }}
  /* reclaim a little room: tighten the roomy Software/Structure columns */
  .rank-table th.hide-sm, .rank-table td.hide-sm{{ padding-left:10px; padding-right:10px; text-align:center; }}
  .rank-table th.num, .rank-table td.num{{ text-align:center; }}   /* center # and Doors */
  .boom-sticky{{ position:fixed; right:18px; bottom:18px; z-index:60;
    display:inline-flex; align-items:center; gap:7px; padding:8px 13px;
    background:#fff; border:1px solid var(--line); border-radius:999px;
    box-shadow:0 6px 20px rgba(31,58,77,.16);
    font-size:12px; font-weight:600; letter-spacing:.01em; color:var(--muted); text-decoration:none;
    opacity:0; transform:translateY(12px); pointer-events:none;
    transition:opacity .35s ease, transform .35s ease; }}
  .boom-sticky.show{{ opacity:1; transform:translateY(0); pointer-events:auto; }}
  .boom-sticky img{{ height:18px; width:auto; display:block; }}
  .boom-sticky:hover{{ box-shadow:0 8px 26px rgba(31,58,77,.22); }}
  @media (max-width:600px){{ .boom-sticky{{ right:10px; bottom:10px; padding:7px 12px; flex-direction:column; gap:2px; align-items:center; text-align:center; }} .boom-sticky span{{ display:block; font-size:9.5px; line-height:1; }} .boom-sticky img{{ height:16px; }} }}

  /* Rank column: centered (header + number aligned), snug to the company name */
  .rank-table td.r-rank{{ width:34px; padding-left:6px; padding-right:6px; text-align:center; }}
  .rank-table thead th:first-child{{ padding-left:6px; padding-right:6px; text-align:center; }}
  .rank-table td.r-cell{{ padding-left:8px; }}
  .rank-table thead th:nth-child(2){{ padding-left:8px; }}
  /* Bigger company name, closer in size to the door count */
  .rank-table .r-co{{ font-size:18px; line-height:1.2; }}
  /* Faint vertical dividers between every column (matches the NARPM/Crane/Boom borders) */
  .rank-table tbody td + td, .rank-table thead th + th{{ border-left:1px solid var(--line); }}
  .db-n{{ opacity:.6; font-weight:600; }}

  /* Fastest-growing list (two columns on desktop, one on mobile) */
  .grow-list{{ list-style:none; margin:0; padding:0; display:grid; grid-template-columns:1fr 1fr; gap:6px 30px; }}
  .grow-list li{{ display:flex; align-items:baseline; flex-wrap:wrap; gap:10px; padding:9px 0; border-bottom:1px solid var(--line); }}
  .grow-list .gl-rank{{ font-family:var(--display); font-weight:900; color:var(--primary-dark); min-width:20px; font-size:14px; }}
  .grow-list .gl-co{{ font-weight:700; color:var(--navy); flex:1; min-width:0; }}
  .grow-list .gl-pct{{ font-weight:800; color:#2f9e6b; font-variant-numeric:tabular-nums; white-space:nowrap; }}
  .grow-list .gl-detail{{ flex-basis:100%; margin-left:30px; color:var(--muted); font-size:12.5px; font-variant-numeric:tabular-nums; }}

  /* ---- Mobile: swap the horizontal-scroll table for stacked full-width cards ---- */
  .rank-cards{{ display:none; }}
  .pmcard{{ border:1px solid var(--line); border-radius:14px; background:#fff; box-shadow:var(--shadow); padding:16px; }}
  .pmcard.top1{{ border-color:#e4cf93; box-shadow:0 0 0 2px #f4e9c8 inset, var(--shadow); }}
  .pmc-head{{ display:flex; align-items:flex-start; gap:12px; }}
  .pmc-rank{{ font-family:var(--display); font-weight:900; font-size:20px; color:var(--primary-dark); min-width:24px; line-height:1.15; }}
  .pmcard.top1 .pmc-rank{{ color:#bea060; }}
  .pmc-id{{ flex:1; min-width:0; }}
  .pmc-name{{ font-weight:700; color:var(--navy); font-size:17px; line-height:1.22; }}
  .pmc-doors{{ text-align:right; line-height:1.05; flex:none; }}
  .pmc-dn{{ font-family:var(--display); font-weight:900; font-size:20px; color:var(--navy); font-variant-numeric:tabular-nums; display:block; }}
  .pmc-dl{{ font-size:11px; color:var(--muted); text-transform:uppercase; letter-spacing:.05em; }}
  .pmc-meta{{ margin-top:12px; border-top:1px solid var(--line); padding-top:10px; display:flex; flex-direction:column; gap:7px; }}
  .pmc-mrow{{ display:flex; justify-content:space-between; align-items:center; gap:12px; font-size:14px; }}
  .pmc-k{{ color:var(--muted); }}
  .pmc-v{{ color:var(--navy); font-weight:600; text-align:right; }}
  .pmc-tags{{ display:flex; flex-wrap:wrap; gap:7px; margin-top:12px; }}
  .pmc-tag{{ display:inline-flex; align-items:center; gap:5px; font-size:12px; font-weight:700; padding:4px 10px; border-radius:999px; }}
  .pmc-tag.on{{ background:var(--wash); color:var(--primary-dark); }}
  .pmc-tag.off{{ background:#f0f3f6; color:#9aa5ad; border:1px solid #e2e8ee; }}
  .pmc-tick{{ width:12px; height:12px; }}
  @media (max-width:760px){{
    .table-scroll{{ display:none; }}
    .rank-cards{{ display:grid; gap:14px; }}
    .grow-list{{ grid-template-columns:1fr; }}
  }}

  /* Hero subtitle: 64ch (the site default) breaks this sentence onto three lines and
     leaves a short dangler. Widen it here only, so the other page heroes are untouched. */
  .page-hero .lead{{ max-width:82ch; }}
</style>
</head>
<body>

<a class="skip" href="#main">Skip to content</a>

<nav class="top" aria-label="Primary">
  <div class="bar">
    <a class="brand" href="index.html">Peter <span>Lohmann</span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="navlinks">Menu</button>
    <div class="links" id="navlinks">
{NAV_LINKS}
    </div>
    <a class="btn btn-navy btn-sm cta" href="contact.html">Contact</a>
  </div>
</nav>

<main id="main">

  <header class="page-hero">
    <div class="wrap">
      <div class="ticks" aria-hidden="true"><i></i><i></i><i></i></div>
      <span class="kicker">Industry Research &middot; 2026</span>
      <h1>The Largest Property Management Companies</h1>
      <a class="presented-by" href="https://www.boompay.app/?utm_source=peter-lohmann&amp;utm_medium=plm-largest-pmcs" target="_blank" rel="noopener">Presented by <img src="images/boom-logo.webp" alt="Boom" /></a>
      <div class="hero-rule" aria-hidden="true"></div>
      <p class="lead">A self-reported ranking of the largest residential property management companies, plus what the data says about software, structure, and how the best operators are built.</p>
      <div class="hero-jump" style="display:flex;flex-wrap:wrap;gap:12px;margin-top:24px;">
        <a class="btn btn-primary" href="#ranking">Top 40 List</a>
        <a class="btn btn-ghost" href="#by-state">Top 10 by State</a>
      </div>
    </div>
  </header>

  <!-- TOP 3 PODIUM -->
  <section class="band">
    <div class="wrap">
      <span class="kicker reveal">The Top of the List</span>
      <h2 class="h-lead reveal">The three largest, right now.</h2>
      <div class="podium reveal mt-md">
{podium}
      </div>
    </div>
  </section>

  <!-- FULL RANKING -->
  <section class="band tight" id="ranking">
    <div class="wrap rank-wrap">
      <span class="kicker reveal">The Ranking</span>
      <h2 class="h-lead reveal">The full list.</h2>
      <p class="sub reveal" style="margin-bottom:22px;">By third-party doors under management. Self-reported. SFR and small multifamily (under 100 units). <span class="exec-key">{PERSON_SVG} = highest-ranking executive</span></p>
      <div class="table-scroll reveal">
        <table class="rank-table">
          <thead><tr><th class="num">#</th><th>Company</th><th class="num doors-col">Doors</th><th class="chg-col">Change<br>from 2025</th><th class="hide-sm">Software</th><th class="hide-sm">Structure</th><th class="yn-col"><img src="images/narpm-logo.webp" alt="NARPM" class="hdr-logo" style="height:30px;width:auto" /><span class="cust">member</span></th><th class="yn-col"><img src="images/crane-full-logo.webp" alt="Crane" class="hdr-logo" /><span class="cust">member</span></th><th class="yn-col boom-col"><img src="images/boom-logo.webp" alt="Boom" class="hdr-logo" /><span class="cust">Customer</span></th></tr></thead>
          <tbody>
{table_rows}
          </tbody>
        </table>
      </div>
      <div class="rank-cards reveal" aria-label="Company ranking (mobile)">
{mobile_cards}
      </div>
      <p class="rank-note">Showing the top {shown} of {n} companies submitted for 2026. Click to see submissions for <a href="/blog/top-20-largest-property-management-companies">2024</a> and <a href="/blog/largest-property-management-companies-2025">2025</a>.</p>
{canada_note}
    </div>
  </section>

  <!-- BY THE NUMBERS -->
  <section class="band wash">
    <div class="wrap">
      <span class="kicker reveal">By the Numbers</span>
      <h2 class="h-lead reveal">What the data says.</h2>
      <div class="stats stats-color g4 reveal mt-md" aria-label="At a glance">
        <div class="stat"><div class="v">{n}</div><div class="k">Companies ranked</div></div>
        <div class="stat"><div class="v">{round(total_doors/1000)}k+</div><div class="k">Doors under management</div></div>
        <div class="stat"><div class="v">{len(us_states)}</div><div class="k">U.S. states on the list{ca_note}</div></div>
        <div class="stat"><div class="v">{comma(median)}</div><div class="k">Median doors per company</div></div>
      </div>
      <div class="split mt-lg" style="align-items:start;">
        <div class="card reveal">
          <h3 style="margin-bottom:6px;">Accounting software</h3>
          <p style="color:var(--muted);font-size:14.5px;margin-bottom:18px;">What the largest operators run their books on. Based on the {soft_reported} companies that reported.</p>
          <div class="databars in">
{soft_bars}
          </div>
        </div>
        <div class="card reveal">
          <h3 style="margin-bottom:6px;">How they're organized</h3>
          <p style="color:var(--muted);font-size:14.5px;margin-bottom:18px;">Structure across the {org_reported} companies that reported.</p>
          <div class="databars in">
{org_bars}
          </div>
        </div>
      </div>
      <div class="split mt-lg" style="align-items:start;">
        <div class="card reveal">
          <h3 style="margin-bottom:6px;">Median size by software</h3>
          <p style="color:var(--muted);font-size:14.5px;margin-bottom:18px;">Typical (median) door count among companies on each platform. Count in parentheses.</p>
          <div class="databars in">
{soft_median_bars}
          </div>
          {custom_note}
        </div>
        <div class="card reveal">
          <h3 style="margin-bottom:6px;">Median size by structure</h3>
          <p style="color:var(--muted);font-size:14.5px;margin-bottom:18px;">Typical (median) door count by how the company is organized. Count in parentheses.</p>
          <div class="databars in">
{org_median_bars}
          </div>
        </div>
      </div>
      <div class="card reveal mt-lg grow-card" id="fastest-growing" style="scroll-margin-top:90px;">
        <h3 style="margin-bottom:6px;">Fastest-growing</h3>
        <p style="color:var(--muted);font-size:14.5px;margin-bottom:18px;">Biggest year-over-year jump in self-reported doors, among companies that submitted in both 2025 and 2026 (2025 base of {GROWTH_FLOOR_2025}+ doors).</p>
        <div class="grow-scroll">
          <table class="grow-table">
            <thead><tr><th class="gt-rank">#</th><th class="gt-co">Company</th><th class="gt-n">2025</th><th class="gt-n">2026</th><th class="gt-n">Growth</th><th class="gt-n">Change</th></tr></thead>
            <tbody>
{fastest_rows}
            </tbody>
          </table>
        </div>
        <div class="grow-cards" aria-label="Fastest-growing (mobile)">
{fastest_cards}
        </div>
      </div>
      <div class="fact-grid mt-lg stagger">
        <div class="fact"><div class="f-num">{round(100*narpm_n/n)}%</div><h3>Are NARPM members</h3><p>{narpm_n} of {n} companies belong to the National Association of Residential Property Managers.</p></div>
        <div class="fact"><div class="f-num">{comma(biggest['doors'])}</div><h3>Largest single portfolio</h3><p>{esc(biggest['name'])} in {esc(biggest['loc'])} tops the list.</p></div>
        <div class="fact"><div class="f-num">{footprint['markets']}</div><h3>Widest footprint</h3><p>{esc(footprint['name'])} operates across the most metro markets of anyone on the list.</p></div>
        <div class="fact"><div class="f-num">{soft_counts[0][1]}</div><h3>Run {esc(soft_counts[0][0])}</h3><p>Roughly {round(100*soft_counts[0][1]/n)}% of the list uses it, more than every other platform combined.</p></div>
        <div class="fact"><div class="f-num">{multi}</div><h3>Operate in multiple markets</h3><p>The rest run deep in a single metro rather than spreading across regions.</p></div>
        <div class="fact"><div class="f-num">{comma(round(total_doors/n))}</div><h3>Average portfolio</h3><p>The typical company on the list manages this many third-party doors.</p></div>
      </div>
    </div>
  </section>

  <!-- TOP 10 BY STATE -->
  <section class="band" id="by-state">
    <div class="wrap">
      <span class="kicker reveal">Top 10 by State</span>
      <h2 class="h-lead reveal">A ranking for every state.</h2>
      <p class="sub reveal" style="margin-bottom:22px;">Click any state for its top 10, or open its full page. Shaded by how many companies are on the list, darker means more.</p>
      <div class="tilemap-scroll reveal">
        <span class="map-scroll-hint" aria-hidden="true">Scroll to see more &rarr;</span>
        <div class="tilemap-wrap">
        <div class="tilemap" role="group" aria-label="U.S. states, shaded by number of companies">
{map_tiles_html}
        </div>
        <div class="tile-legend" aria-hidden="true">
          <span>Fewer</span>
          <i class="tile t1"></i><i class="tile t2"></i><i class="tile t3"></i><i class="tile t4"></i>
          <span>More companies</span>
        </div>
      </div>
      </div>

      <h3 class="reveal" style="margin:44px 0 4px;font-size:22px;">Or browse the full lists</h3>
      <p class="sub reveal" style="margin-bottom:22px;">Every state with at least one company on the list.</p>
      <div class="state-grid reveal">
{state_cards}
      </div>
    </div>
  </section>

  <!-- STATE MODAL (populated by JS; each state also has its own crawlable page) -->
  <div class="smodal" id="stateModal" aria-hidden="true">
    <div class="smodal-card" role="dialog" aria-modal="true" aria-labelledby="smTitle">
      <button class="smodal-close" id="smClose" aria-label="Close">&times;</button>
      <div id="smBody"></div>
    </div>
  </div>
  <script id="stateData" type="application/json">{state_modal_json}</script>

  <!-- 2027 NOTIFY -->
  <section class="band tight wash">
    <div class="wrap">
      <div class="cta-final">
        <span class="tag tag-warn" style="margin-bottom:14px;display:inline-block;">The 2026 list is final</span>
        <h2>Missed your chance for 2026?</h2>
        <p>Submissions for this year's ranking are closed. Subscribe to the newsletter and I'll let you know the moment the 2027 list opens, so you can get your company in.</p>
        <a class="btn btn-primary" href="newsletter.html">Join the newsletter</a>
      </div>
    </div>
  </section>

  <!-- METHODOLOGY -->
  <section class="band">
    <div class="wrap">
      <div class="split">
        <div>
          <span class="kicker">Why It Matters</span>
          <h2 class="h-lead">Benchmarks for a fragmented industry.</h2>
          <p class="sub">Property management is famously fragmented. Whether you manage 200 doors or 20,000, seeing how the largest operators are built gives you a real benchmark to measure against, and a map of where the ceiling actually is.</p>
        </div>
        <div>
          <h3 style="font-size:19px;margin-bottom:10px;">Methodology</h3>
          <ul class="feat">
            <li>Only third-party managed doors are counted</li>
            <li>Figures are self-reported</li>
            <li>Covers SFR and small multifamily only (under 100 units)</li>
            <li>No HOAs, no big multifamily, no mixed portfolios</li>
            <li>Based on companies submitted for the 2026 ranking</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <!-- PREVIOUS YEARS -->
  <section class="band tight wash">
    <div class="wrap center">
      <h2 class="h-lead">See previous years&#x27; rankings.</h2>
      <p class="sub" style="margin:8px auto 20px;">The list has run since 2024. Earlier editions are archived on the blog.</p>
      <div style="display:flex;flex-wrap:wrap;gap:12px;justify-content:center;">
        <a class="btn btn-navy" href="/blog/largest-property-management-companies-2025">2025 Rankings</a>
        <a class="btn btn-navy" href="/blog/top-20-largest-property-management-companies">2024 Rankings</a>
      </div>
    </div>
  </section>

</main>

<footer class="site">
  <div class="wrap">
    <div class="foot-grid">
      <div class="brand" style="font-weight:700;color:var(--navy);">Peter <span style="color:var(--primary);">Lohmann</span></div>
      <nav class="foot-links" aria-label="Footer">
{FOOT_LINKS}
      </nav>
    </div>
{FOOT_SOCIAL}
    <p class="disc">The content of this website is for informational purposes only and does not constitute professional advice. I may have <a href="financial-interest-disclosure.html">consulting agreements with, or financial interests in</a>, companies mentioned on this website. Additionally, some of the links across this site may be affiliate links, meaning I may earn a commission if you make a purchase through those links. Always perform your own due diligence before making any financial or business decisions. <a href="privacy-policy.html">Privacy Policy</a> &middot; <a href="terms.html">Terms and Conditions</a></p>
  </div>
</footer>

<a class="boom-sticky" id="boomSticky" href="https://www.boompay.app/?utm_source=peter-lohmann&amp;utm_medium=plm-largest-pmcs" target="_blank" rel="noopener" aria-label="Presented by Boom">
  <span>Presented by</span><img src="images/boom-logo.webp" alt="Boom" />
</a>

<script src="site.js?v=32"></script>
<script>
(function(){{
  var hero = document.querySelector('.page-hero'),
      badge = document.getElementById('boomSticky');
  if (!hero || !badge) return;
  if (!('IntersectionObserver' in window)) {{ badge.classList.add('show'); return; }}
  new IntersectionObserver(function(entries){{
    entries.forEach(function(e){{ badge.classList.toggle('show', !e.isIntersecting); }});
  }}, {{ threshold: 0 }}).observe(hero);
}})();
</script>
<script>
(function(){{
  var el = document.getElementById('stateData'); if (!el) return;
  var data; try {{ data = JSON.parse(el.textContent); }} catch(e) {{ return; }}
  var modal = document.getElementById('stateModal'),
      body = document.getElementById('smBody'),
      closeBtn = document.getElementById('smClose'), lastFocus = null;
  function esc(s){{ return String(s).replace(/[&<>"]/g, function(c){{ return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]; }}); }}
  function fmt(x){{ return Number(x).toLocaleString('en-US'); }}
  var CK = '<span class="sm-ck" role="img" aria-label="yes">&#10003;</span>', DASH = '<span class="sm-no" aria-hidden="true">&middot;</span>';
  function render(st){{
    var s = data[st]; if (!s) return;
    var cards = s.co.map(function(c,i){{
      var nm = c.u ? '<a class="co-link" href="'+c.u+'" target="_blank" rel="noopener">'+esc(c.n)+'</a>' : esc(c.n);
      var t40 = c.t ? ' <span class="sm-t40">#'+c.t+' top 40</span>' : '';
      var parts = [];
      if (c.loc) parts.push('<span class="sm-loc">'+esc(c.loc)+'</span>');
      if (c.ex) parts.push('<span class="sm-ex">'+esc(c.ex)+'</span>');
      var sub = parts.length ? '<div class="sm-sub">'+parts.join('<span class="sm-dot">&middot;</span>')+'</div>' : '';
      function bdg(on,label){{ return '<span class="sm-badge '+(on?'on':'off')+'">'+(on?'&#10003; ':'')+label+'</span>'; }}
      return '<div class="sm-card">'
        +'<div class="sm-crow"><span class="sm-rk">'+(i+1)+'</span>'
        +'<div class="sm-cell"><div class="sm-name">'+nm+t40+'</div>'+sub+'</div>'
        +'<div class="sm-doors"><span class="sm-dnum">'+fmt(c.d)+'</span><span class="sm-dlbl">doors</span></div></div>'
        +'<div class="sm-tags">'+bdg(c.na,'NARPM')+bdg(c.cr,'Crane')+bdg(c.bo,'Boom')+'</div>'
        +'</div>';
    }}).join('');
    body.innerHTML = '<div class="sm-head"><h3 id="smTitle">The Largest PM Companies in '+esc(s.n)+'</h3>'
      +'<p class="sm-stat">'+s.c+' companies &middot; '+fmt(s.d)+' doors under management</p>'
      +'<a class="sm-toplink" href="'+s.p+'">View the full '+esc(s.n)+' page &rarr;</a></div>'
      +'<div class="sm-cards">'+cards+'</div>'
      +'<a class="btn btn-primary sm-full" href="'+s.p+'">View the full '+esc(s.n)+' page &rarr;</a>';
  }}
  function openM(st){{ lastFocus=document.activeElement; render(st); modal.classList.add('open'); modal.setAttribute('aria-hidden','false'); document.body.style.overflow='hidden'; closeBtn.focus(); }}
  function closeM(){{ modal.classList.remove('open'); modal.setAttribute('aria-hidden','true'); document.body.style.overflow=''; if(lastFocus) lastFocus.focus(); }}
  document.querySelectorAll('a.tile[data-st]').forEach(function(t){{
    t.addEventListener('click', function(e){{ e.preventDefault(); openM(t.getAttribute('data-st')); }});
  }});
  closeBtn.addEventListener('click', closeM);
  modal.addEventListener('click', function(e){{ if(e.target===modal) closeM(); }});
  document.addEventListener('keydown', function(e){{ if(e.key==='Escape' && modal.classList.contains('open')) closeM(); }});
}})();
</script>
</body>
</html>
"""

with open(OUT, "w") as f:
    f.write(finalize(page, "/largest-pm-companies.html"))

print(f"Wrote {OUT}")

# ============================ PER-STATE PAGES ============================
# One real, crawlable/indexable HTML page per US state (SEO + AI-citation foundation;
# the interactive map/modal, Phase 2, will link + progressively enhance these).
THEAD = ('<thead><tr><th class="num">#</th><th>Company</th><th class="num doors-col">Doors</th>'
         '<th class="chg-col">Change<br>from 2025</th><th class="hide-sm">Software</th><th class="hide-sm">Structure</th>'
         '<th class="yn-col"><img src="images/narpm-logo.webp" alt="NARPM" class="hdr-logo" style="height:30px;width:auto" /><span class="cust">member</span></th>'
         '<th class="yn-col"><img src="images/crane-full-logo.webp" alt="Crane" class="hdr-logo" /><span class="cust">member</span></th>'
         '<th class="yn-col boom-col"><img src="images/boom-logo.webp" alt="Boom" class="hdr-logo" /><span class="cust">Customer</span></th></tr></thead>')

# all companies per US state, highest doors first (state pages show everyone, not just the top 10)
state_all = {}
for _st in by_state:
    if _st in STATE_NAME:
        state_all[_st] = sorted([r for r in state_entries if r['state'] == _st], key=lambda x: -x['doors'])

def render_state_page(st, rows):
    name = STATE_NAME[st]
    url = f"{SITE_URL}/{state_page_filename(st)[:-5]}"   # clean/extensionless canonical (matches sitemap)
    top10, rest = rows[:10], rows[10:]
    st_rows, st_cards = render_rows(top10)
    rest_html = ''
    if rest:
        _items = []
        for j, r in enumerate(rest, 11):
            _bits = [esc(r['loc'])] if r['loc'] else []
            if r.get('exec'): _bits.append(esc(r['exec']))
            _items.append(
                f'          <li class="rest-row"><span class="rest-rank">{j}</span>'
                f'<span class="rest-co">{linked_name(r)}</span>'
                f'<span class="rest-meta">{" &middot; ".join(_bits)}</span></li>')
        rest_html = ('      <div class="rank-rest reveal">\n'
                     f'        <h3 class="rest-h">The rest of the {esc(name)} list</h3>\n'
                     '        <ol class="rest-list">\n' + "\n".join(_items) + "\n        </ol>\n      </div>\n")
    cnt = len(rows)
    tot = sum(r['doors'] for r in rows)
    med = sorted(r['doors'] for r in rows)[cnt//2] if cnt else 0
    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "ItemList",
        "name": f"Largest Property Management Companies in {name} (2026)",
        "url": url, "numberOfItems": cnt,
        "itemListElement": [
            {"@type": "ListItem", "position": i,
             "item": {"@type": "Organization", "name": r["name"],
                      "address": {"@type": "PostalAddress", "addressLocality": r["loc"]}}}
            for i, r in enumerate(rows, 1)],
    })
    plural = "company" if cnt == 1 else "companies"
    lead = (f"The largest residential property management companies in {name}, ranked by third-party "
            f"doors under management. {cnt} {plural} listed"
            + (f", managing {comma(tot)} doors combined." if cnt > 1 else "."))
    quick = ('' if cnt < 2 else
        '      <div class="stats stats-color g3 reveal mt-md" aria-label="At a glance">\n'
        f'        <div class="stat"><div class="v">{cnt}</div><div class="k">Companies in {esc(name)}</div></div>\n'
        f'        <div class="stat"><div class="v">{comma(round(tot, -2))}+</div><div class="k">Doors under management</div></div>\n'
        f'        <div class="stat"><div class="v">{comma(med)}</div><div class="k">Median doors</div></div>\n'
        '      </div>\n')
    return f"""<!-- GENERATED per-state page. Do not hand-edit; produced by build-largest-list.py. -->
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link rel="preconnect" href="https://use.typekit.net" crossorigin />
<title>The {cnt} Largest Property Management Companies in {esc(name)} (2026) &middot; Peter Lohmann</title>
<meta name="description" content="The largest residential property management companies in {esc(name)} for 2026, ranked by third-party doors under management, with software, structure, and NARPM, Crane, and Boom status." />
<link rel="canonical" href="{url}" />
<meta property="og:type" content="website" />
<meta property="og:title" content="The Largest Property Management Companies in {esc(name)} (2026)" />
<meta property="og:description" content="The largest residential property management companies in {esc(name)} for 2026, ranked by third-party doors under management." />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{SITE_URL}/images/og-default.png?v=2" />
<meta property="og:site_name" content="Peter Lohmann" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" type="image/svg+xml" href="favicon.svg" />
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="manifest" href="/site.webmanifest" />
<link rel="stylesheet" href="https://use.typekit.net/dik1zcl.css" media="print" onload="this.media='all'" />
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" media="print" onload="this.media='all'" /><noscript><link rel="stylesheet" href="https://use.typekit.net/dik1zcl.css" /><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" /></noscript>
<link rel="stylesheet" href="styles.css?v=32" />
<script type="application/ld+json">{jsonld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<nav class="top" aria-label="Primary">
  <div class="bar">
    <a class="brand" href="index.html">Peter <span>Lohmann</span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="navlinks">Menu</button>
    <div class="links" id="navlinks">
{NAV_LINKS}
    </div>
    <a class="btn btn-navy btn-sm cta" href="contact.html">Contact</a>
  </div>
</nav>
<main id="main">
  <header class="page-hero">
    <div class="wrap">
      <a class="back-link" href="largest-pm-companies.html">&larr; All states &amp; the national list</a>
      <h1>The Largest Property Management Companies in {esc(name)}</h1>
      <p class="lead">{esc(lead)}</p>
    </div>
  </header>
  <section class="band tight">
    <div class="wrap rank-wrap">
{quick}      <p class="sub reveal" style="margin:22px 0;">By third-party doors under management. Self-reported. SFR and small multifamily (under 100 units). <span class="exec-key">{PERSON_SVG} = highest-ranking executive</span></p>
      <div class="table-scroll reveal">
        <table class="rank-table">
          {THEAD}
          <tbody>
{st_rows}
          </tbody>
        </table>
      </div>
      <div class="rank-cards reveal" aria-label="Company ranking (mobile)">
{st_cards}
      </div>
{rest_html}      <p class="rank-note">Part of the 2026 national ranking of the largest residential PM companies.</p>
    </div>
  </section>
  <section class="band tight wash">
    <div class="wrap center">
      <h2 class="h-lead">See the rest of the country.</h2>
      <p class="sub" style="margin:8px auto 18px;">This is the {esc(name)} cut of the national ranking of the largest residential PM companies.</p>
      <a class="btn btn-primary" href="largest-pm-companies.html">The national list &amp; every state</a>
    </div>
  </section>
</main>
<footer class="site">
  <div class="wrap">
    <div class="foot-grid">
      <div class="brand" style="font-weight:700;color:var(--navy);">Peter <span style="color:var(--primary);">Lohmann</span></div>
      <nav class="foot-links" aria-label="Footer">
{FOOT_LINKS}
      </nav>
    </div>
{FOOT_SOCIAL}
    <p class="disc">The content of this website is for informational purposes only and does not constitute professional advice. I may have <a href="financial-interest-disclosure.html">consulting agreements with, or financial interests in</a>, companies mentioned on this website. Additionally, some of the links across this site may be affiliate links, meaning I may earn a commission if you make a purchase through those links. Always perform your own due diligence before making any financial or business decisions. <a href="privacy-policy.html">Privacy Policy</a> &middot; <a href="terms.html">Terms and Conditions</a></p>
  </div>
</footer>
<script src="site.js?v=32"></script>
</body>
</html>
"""

_sp = 0
for _st, _rows in state_all.items():
    with open(os.path.join(HERE, state_page_filename(_st)), "w") as f:
        f.write(finalize(render_state_page(_st, _rows), "/" + state_page_filename(_st)))
    _sp += 1
print(f"Wrote {_sp} per-state pages.")
print(f"companies={n}  total_doors={total_doors}  median={median}  states={len(us_states)}")
print(f"canada total={len(canada)}  honorable_mentions={[(r['name'], r['doors'], f'~#{hyp}') for r,hyp in canada_honorable]}")
print(f"software={soft_counts}")
print(f"org={org_counts}")
print(f"narpm={narpm_n}/{n}  state_lists={[(s,len(r)) for s,r in state_lists]}")
