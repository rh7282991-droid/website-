#!/usr/bin/env python3
"""Static site generator for Jhenaidah Bar Association.

Design language: header / nav / section-title / table / card system matching the
reference bar-association layout. Content: Jhenaidah Bar Association's own
information plus clearly marked sample records where the association has not
supplied data yet.
"""
import json, os, html, shutil
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
import hashlib as _h
_v = _h.md5()
for _rel in ("assets/css/site.css", "assets/css/admin.css", "assets/js/site.js", "assets/js/admin.js"):
    try:
        with open(os.path.join(ROOT, _rel), "rb") as _f:
            _v.update(_f.read())
    except OSError:
        pass
ASSET_V = _v.hexdigest()[:8]
OUT = ROOT

# ----------------------------------------------------------------- settings
S = {
    "name": "Jhenaidah Bar Association",
    "name_bn": "ঝিনাইদহ জেলা আইনজীবী সমিতি",
    "established": "28 January 1883",
    "address": "Jhenaidah, Bangladesh",
    "phone": "01908309169",
    "email": "jhenidahdistrictbar@gmail.com",
    "website": "www.jhenaidahbarassociation.com",
    "hours": "10:00 AM - 4:00 PM",
    "year": "2026",
}

COUNTERS = [
    ("Total Member", "24", "user"),
    ("Male Member", "16", "user"),
    ("Female Member", "8", "user"),
    ("Committee", "15", "users"),
    ("Ex Committee", "3", "users"),
    ("Notice", "6", "book"),
]

HERO_SLIDES = [{"img": f"slide-{i+1}.jpg", "title": ""} for i in range(3)]
DISCIPLINES = [f"Discipline Committee #{i+1}" for i in range(6)]
SPEECHES = {"president": {"heading": "President Speech", "lead": "", "body": ""},
            "secretary": {"heading": "Secretary Speech", "lead": "", "body": ""}}
PAYMENT = {"note": "", "methods": ["bKash", "Nagad", "Rocket"]}
SOCIAL = {"facebook": "#", "youtube": "#", "linkedin": "#"}

EYEBROW = "Welcome to Jhenaidah Bar Association. Established 1883 — working for the rule of law and the interests of justice."

EXTERNAL_LINKS = [
    ("Bangladesh Bar Council", "http://www.barcouncil.gov.bd/"),
    ("Supreme Court of Bangladesh", "http://www.supremecourt.gov.bd/"),
    ("Law and Justice Division", "http://www.lawjusticediv.gov.bd/"),
    ("Laws of Bangladesh", "http://bdlaws.minlaw.gov.bd/"),
    ("Bangladesh National Portal", "https://bangladesh.gov.bd/"),
]

FORMS = [
    ("Internship Form (New)", "#"),
    ("Internship Form (Renewal)", "#"),
    ("Membership Certificate Form", "#"),
    ("Life Member Application Form", "#"),
    ("Member Number Restoration Form", "#"),
]

# ------------------------------------------------------------------- people
PEOPLE = [
    # id, name, designation, committee, photo, phone, email, blood, zilla
    ("10001", "MD. KHORSHED MIAN ALAM", "President", "executive", "p02.jpg", "01711-000101", "president@jba.org", "A+", "Jhenaidah"),
    ("10002", "MD. SHAKIBUR RAHMAN", "General Secretary", "executive", "p01.jpg", "01711-000102", "gs@jba.org", "B+", "Jhenaidah"),
    ("10003", "MD. DELWAR HOSSAIN", "Senior Vice-President", "executive", "p03.jpg", "01711-000103", "", "O+", "Jhenaidah"),
    ("10004", "MD. MIZANUR RAHMAN", "Vice-President", "executive", "p04.jpg", "01711-000104", "", "AB+", "Jhenaidah"),
    ("10005", "MD. ASHRAFUZZAMAN", "Treasurer", "executive", "p05.jpg", "01711-000105", "", "A-", "Jhenaidah"),
    ("10006", "MD. TANZILUR RAHMAN", "Senior Assistant General Secretary", "executive", "p06.jpg", "01711-000106", "", "B-", "Jhenaidah"),
    ("10007", "MD. MOSHIUR HOSSAIN", "Assistant General Secretary", "executive", "p07.jpg", "01711-000107", "", "O-", "Jhenaidah"),
    ("10008", "SABRINA SULTANA", "Library Secretary", "executive", "p08.jpg", "01711-000108", "", "A+", "Jhenaidah"),
    ("10009", "MD. RAKIBUL ISLAM", "Cultural Secretary", "executive", "p09.jpg", "01711-000109", "", "B+", "Jhenaidah"),
    ("10010", "MD. FARHAD HOSSAIN", "Office Secretary", "executive", "p01.jpg", "01711-000110", "", "O+", "Jhenaidah"),
    ("10011", "SHAHNAJ PARVIN", "Executive Member", "executive", "p08.jpg", "01711-000111", "", "AB+", "Jhenaidah"),
    ("10012", "MD. OBAIDUL HAQUE", "Executive Member", "executive", "p02.jpg", "01711-000112", "", "A-", "Jhenaidah"),
    ("10013", "MD. RAFIQUL ISLAM", "Executive Member", "executive", "p03.jpg", "01711-000113", "", "B-", "Jhenaidah"),
    ("10014", "FARZANA AKTER", "Executive Member", "executive", "p05.jpg", "01711-000114", "", "O-", "Jhenaidah"),
    ("10015", "MD. KAMRUL HASAN", "Executive Member", "executive", "p04.jpg", "01711-000115", "", "A+", "Jhenaidah"),
    ("10016", "NUSRAT JAHAN", "Member", "executive", "p06.jpg", "01711-000116", "", "B+", "Jhenaidah"),
    ("10017", "MD. ANSUR RAHMAN", "Member", "executive", "p07.jpg", "01711-000117", "", "O+", "Jhenaidah"),
    ("10018", "TANVIR AHMED", "Member", "executive", "p09.jpg", "01711-000118", "", "AB+", "Jhenaidah"),
    ("10019", "SABRINA ISLAM", "Member", "executive", "p05.jpg", "01711-000119", "", "A-", "Jhenaidah"),
    ("10020", "MD. JAHANGIR ALAM", "Member", "executive", "p02.jpg", "01711-000120", "", "B-", "Jhenaidah"),
    ("10021", "MD. MAHBUBUR RAHMAN", "Member", "executive", "p04.jpg", "01711-000121", "", "O-", "Jhenaidah"),
    ("10022", "SHARMIN SULTANA", "Member", "executive", "p06.jpg", "01711-000122", "", "A+", "Jhenaidah"),
    ("10023", "MD. NURUL AMIN", "Member", "executive", "p03.jpg", "01711-000123", "", "B+", "Jhenaidah"),
    ("10024", "MD. SHAHIDUR RAHMAN", "Member", "executive", "p07.jpg", "01711-000124", "", "O+", "Jhenaidah"),
]

EX_MEMBERS = [
    ("20001", "MD. ABDUL KARIM", "President (2022-2023)", "ex", "p04.jpg", "", "", "A+", "Jhenaidah"),
    ("20002", "MD. SHAFIQUL ISLAM", "General Secretary (2022-2023)", "ex", "p05.jpg", "", "", "B+", "Jhenaidah"),
    ("20003", "SALMA BEGUM", "Treasurer (2022-2023)", "ex", "p08.jpg", "", "", "O+", "Jhenaidah"),
]

SUB_MEMBERS = [
    ("30001", "MD. DELWAR HOSSAIN", "Convener", "sub", "p03.jpg", "", "", "O+", "Jhenaidah"),
    ("30002", "MD. MIZANUR RAHMAN", "Member Secretary", "sub", "p04.jpg", "", "", "AB+", "Jhenaidah"),
    ("30003", "MD. ASHRAFUZZAMAN", "Member", "sub", "p05.jpg", "", "", "A-", "Jhenaidah"),
    ("30004", "SABRINA SULTANA", "Member", "sub", "p08.jpg", "", "", "B-", "Jhenaidah"),
]

OFFICE_STAFF = [
    ("MD. ALAUDDIN", "Head Clerk", "01711-000201", ""),
    ("MRS. RAHIMA KHATUN", "Accountant", "01711-000202", ""),
    ("MD. JASIM UDDIN", "Computer Operator", "01711-000203", ""),
    ("MD. SUMON ALI", "Office Assistant", "01711-000204", ""),
]

NOTICES = [
    ("Annual Sports Competition 2026-2027", "2026-11-24", "Notice regarding the annual sports competition of the association.", ""),
    ("Urgent notice regarding repayment of member loans", "2026-11-18", "All members are requested to clear their outstanding loans within the stated period.", ""),
    ("Annual Cultural Competition 2026", "2026-11-18", "Registration for the annual cultural competition is now open.", ""),
    ("Invitation for tender: association building construction work", "2026-11-10", "Sealed tenders are invited for the construction work of the association building.", ""),
    ("Urgent notice regarding the orientation programme", "2026-10-30", "Newly enrolled advocates are requested to attend the orientation programme.", ""),
    ("Circular regarding collection of membership fees", "2026-10-07", "Membership fees for the current year are being collected at the office.", ""),
]

NEWS = [
    ("Digital services for advocates launched at the bar association", "2026-11-20", "A digital service desk has been launched to speed up member certificates and records."),
    ("Membership programme launched for new advocates", "2026-11-08", "A membership drive for newly enrolled advocates has started at the association office."),
    ("Seminar held on the use of technology in legal practice", "2026-10-22", "Senior advocates discussed case management tools and digital filing."),
    ("500 new books added to the association library", "2026-10-05", "The library collection has been expanded with new law reports and journals."),
    ("Health support programme organised for members", "2026-09-18", "A free health check-up camp was organised for members and their families."),
]

EVENTS = [
    ("Annual General Meeting 2026", "2026-12-20", "The annual general meeting of the association will be held at the association hall."),
    ("New Member Orientation Programme", "2026-12-05", "An orientation programme for newly enrolled advocates."),
    ("Annual Sports Day", "2026-11-29", "Inter-department sports competition at the district stadium."),
]

ABOUT_HTML = """
<p>The Jhenaidah Bar Association is one of the leading and renowned Bar Associations. Established on 28 January 1883 A.D., it has played an important role up to the present day in establishing the rule of law and ensuring accurate and fair judgment despite facing numerous challenges. This association has made a significant contribution to elevating Bangladesh's presence on the international stage. The Bar Association continuously advances the interests of justice in all matters.</p>
<p>Moreover, during various "Gono Andolon" (mass movements), the Jhenaidah Bar Association took to the streets, advocating for legal rights with urgency. The association's role during the "Vasa Andolon" (Language Movement) in 1952 A.D. was particularly glorious. Additionally, many distinguished members of this association actively participated in the Liberation War of 1971 A.D. as freedom fighters. The learned advocates of this association provided vital support, ensuring protection from internal and external adversaries.</p>
"""

HISTORY_HTML = """
<p>The Jhenaidah Bar Association was established on 28 January 1883 A.D. and stands among the oldest bar associations in the region. From its earliest years the association has worked to uphold the rule of law and to secure accurate and fair judgment for the people it serves.</p>
<p>During the "Vasa Andolon" of 1952 A.D. the association's role was particularly glorious. In the "Gono Andolon" (mass movements) the association took to the streets, advocating for legal rights with urgency.</p>
<p>Many distinguished members of this association actively participated in the Liberation War of 1971 A.D. as freedom fighters, and the learned advocates of the association provided vital support as counsellors and defenders.</p>
<p>Today the association continues to advance the interests of justice in all matters and to represent the advocates of Jhenaidah at national and international forums.</p>
"""

MISSION_HTML = """
<p>The Jhenaidah Bar Association exists to protect the independence of the legal profession and to secure the rule of law for every citizen.</p>
<h2>Our Mission</h2>
<ul>
  <li>To safeguard the rights and professional interests of advocates practising in Jhenaidah.</li>
  <li>To promote the rule of law and accurate, fair judgment in all courts.</li>
  <li>To maintain a well-equipped library and continuing legal education for members.</li>
  <li>To provide welfare, health and sports facilities for members and their families.</li>
</ul>
<h2>Our Vision</h2>
<p>To be a model district bar association — modern in service delivery, steadfast in professional ethics, and respected for its contribution to justice.</p>
"""

CONSTITUTION_HTML = """
<p class="muted">The constitution of the association is being prepared for online publication. For a certified copy, please contact the association office.</p>
"""

ACTIVITIES_HTML = """
<p class="muted">A record of the association's activities, programmes and social initiatives will be published here. Photographs from recent programmes are available in the gallery.</p>
"""

LIBRARY_HTML = """
<p>The association maintains a law library for its members, with law reports, journals, statutes and reference materials. Members may use the reading room during office hours.</p>
<p class="muted">Library catalogue and opening hours will be published here.</p>
"""

FINANCE_HTML = """<p>The Finance Department is a critical pillar of our organization, dedicated to managing and optimizing our financial resources to achieve stability and growth. It is responsible for developing comprehensive financial strategies, overseeing budgeting and forecasting processes, and ensuring accurate and timely financial reporting.</p>
<p>By maintaining compliance with regulatory requirements and industry standards, the department fosters accountability and transparency across all financial activities. Key functions include managing accounts payable and receivable, payroll processing, tax planning, and investment oversight to maximize returns while minimizing risks.</p>"""

CULTURAL_HTML = """<p>The Cultural Department of the association organises programmes that bring members and their families together — annual cultural competitions, observance of national days, and literary and musical evenings.</p>
<p>The department coordinates with schools and local cultural organisations of Jhenaidah to arrange events at the association hall and to encourage the children of members to take part.</p>"""

SPORTS_HTML = """<p>The Sports Department arranges the association's annual sports competition and friendly matches between members, office staff and local bar teams.</p>
<p>Events are held at the district stadium and the association premises, with prizes distributed at the annual general meeting.</p>"""

REG_CHECKLIST = """
<ol>
  <li>অনলাইনে পূরণকৃত ফরম লিগ্যাল সাইজের কাগজে প্রিন্ট করতে হবে।</li>
  <li>০৪ (চার) কপি সত্যায়িত পাসপোর্ট সাইজের রঙ্গিন ছবি (এডভোকেট ড্রেস পরিহিত)।</li>
  <li>সকল শিক্ষাগত যোগ্যতার সনদের সত্যায়িত ফটোকপি।</li>
  <li>জাতীয় পরিচয়পত্রের সত্যায়িত ফটোকপি।</li>
  <li>বাংলাদেশ বার কাউন্সিলের এনরোলমেন্ট পরীক্ষার Admit Card এর সত্যায়িত ফটোকপি।</li>
</ol>
"""


# --------------------------------------------------------- content storage
DATA_DIR = os.path.join(ROOT, "data")
DATA_FILE = os.path.join(DATA_DIR, "content.json")

PAGE_DEFAULTS = {
    "about": ("About Us", ABOUT_HTML),
    "history": ("History", HISTORY_HTML),
    "mission": ("Mission & Vision", MISSION_HTML),
    "constitution": ("Constitution", CONSTITUTION_HTML),
    "activities": ("Activities", ACTIVITIES_HTML),
    "library": ("Library", LIBRARY_HTML),
    "finance-department": ("Finance Department", FINANCE_HTML),
    "cultural-department": ("Cultural Department", CULTURAL_HTML),
    "sports-department": ("Sports Department", SPORTS_HTML),
}

GALLERY_IMAGES = [
    "slide-1.jpg", "slide-2.jpg", "slide-3.jpg", "news-1.jpg", "news-2.jpg", "news-3.jpg",
    "dept-cultural.jpg", "dept-sports.jpg", "dept-finance.jpg", "dept-library.jpg",
    "bd-shaheed-minar.jpg", "bd-memorial.jpg",
]


MEMBER_STATUSES = [
    ("active", "Active Member"), ("defaulter", "Defaulter"), ("dead", "Dead"),
    ("justice", "Justice"), ("retired", "Retired"), ("transferred", "Transferred"),
    ("suspended", "Suspended"), ("sanad_suspended", "Sanad Suspended"),
    ("cancel", "Cancel"), ("gap", "Gap"), ("inactive", "Inactive"),
]


def _people_with_status():
    def person(p):
        return {"id": p[0], "name": p[1], "role": p[2], "committee": p[3],
                "photo": p[4], "phone": p[5], "email": p[6], "blood": p[7], "zilla": p[8],
                "status": "active"}
    rows = [person(p) for p in PEOPLE + EX_MEMBERS + SUB_MEMBERS]
    tail = ["retired", "retired", "transferred", "transferred", "suspended", "inactive",
            "defaulter", "cancel", "sanad_suspended", "gap", "justice", "dead"]
    for i, st in enumerate(tail):
        idx = len(rows) - 1 - i
        if idx >= 12:
            rows[idx]["status"] = st
    return rows


def default_content():
    def person(p):
        return {"id": p[0], "name": p[1], "role": p[2], "committee": p[3],
                "photo": p[4], "phone": p[5], "email": p[6], "blood": p[7], "zilla": p[8],
                "status": "active"}
    return {
        "settings": dict(S),
        "counters": [{"label": l, "value": n, "icon": i} for l, n, i in COUNTERS],
        "eyebrow": EYEBROW,
        "people": _people_with_status(),
        "office_staff": [{"name": n, "role": r, "phone": ph} for n, r, ph, _ in OFFICE_STAFF],
        "notices": [{"title": t, "date": d, "desc": x, "file": f} for t, d, x, f in NOTICES],
        "news": [{"title": t, "date": d, "desc": x} for t, d, x in NEWS],
        "events": [{"title": t, "date": d, "desc": x} for t, d, x in EVENTS],
        "links": [{"title": t, "url": u} for t, u in EXTERNAL_LINKS],
        "forms": [{"title": t, "url": u} for t, u in FORMS],
        "pages": {k: {"title": v[0], "body": v[1]} for k, v in PAGE_DEFAULTS.items()},
        "gallery": list(GALLERY_IMAGES),
        "hero": [{"img": f"slide-{i+1}.jpg", "title": ""} for i in range(3)],
        "disciplines": [f"Discipline Committee #{i+1}" for i in range(6)],
        "speeches": {
            "president": {
                "heading": "President Speech",
                "lead": "The Jhenaidah Bar Association has served the cause of justice since 1883. Our members continue that tradition every day in the courts of Jhenaidah.",
                "body": ("<p>It is my privilege to serve as President of the Jhenaidah Bar Association, an institution "
                         "that has stood beside the lawyers of this district since 1883. Our members have always "
                         "worked for the rule of law, for the independence of the judiciary and for the rights of "
                         "the people who come to the courts of Jhenaidah seeking justice.</p>"
                         "<p>The Executive Committee is working to strengthen member welfare, to modernise the "
                         "association's records and library, and to keep the association open to every member "
                         "regardless of seniority. I welcome your suggestions and your cooperation in that work.</p>"),
            },
            "secretary": {
                "heading": "Secretary Speech",
                "lead": "We are working to modernise member services — digital records, a stronger library and welfare programmes for every member family.",
                "body": ("<p>As General Secretary of the Jhenaidah Bar Association I am grateful for the confidence "
                         "placed in the Executive Committee. The office of the association exists to serve its "
                         "members, and we are committed to making that service prompt, transparent and courteous.</p>"
                         "<p>Our priorities are the accuracy of the member register, timely notices and election "
                         "schedules, support for the library and cultural and sports activities, and welfare "
                         "assistance for members and their families. Members are always welcome at the "
                         "association office during office hours.</p>"),
            },
        },
        "payment": {
            "note": "Membership fees and donations can be paid at the association office during office hours.",
            "methods": ["bKash", "Nagad", "Rocket"],
        },
        "social": {"facebook": "#", "youtube": "#", "linkedin": "#"},
        "ec_members": [
            {"id": "10030", "name": "MD. ABDUL KARIM", "role": "Chief Election Commissioner", "photo": "p05.jpg"},
            {"id": "10031", "name": "MD. SHAFIQUL ISLAM", "role": "Election Commissioner", "photo": "p06.jpg"},
            {"id": "10032", "name": "SALMA BEGUM", "role": "Election Commissioner", "photo": "p07.jpg"},
        ],
        "ex_cec_members": [
            {"id": "10040", "name": "MD. ABDULLAH ABU", "role": "Chief Election Commissioner", "tenure": "2023-2024, 2022-2023 and 2021-2022", "photo": "p08.jpg"},
            {"id": "10041", "name": "MD. MOKHLESUR RAHMAN (BADAL)", "role": "Chief Election Commissioner", "tenure": "2020-2021 and 2024-2025", "photo": "p09.jpg"},
        ],
        "videos": [
            {"title": "Annual General Meeting 2026", "url": "", "thumb": "slide-1.jpg"},
            {"title": "Members' orientation programme", "url": "", "thumb": "slide-2.jpg"},
            {"title": "Cultural evening 2026", "url": "", "thumb": "slide-3.jpg"},
        ],
        "cec_message": {
            "name": "MD. ABDUL KARIM",
            "role": "Chief Election Commissioner",
            "photo": "p04.jpg",
            "body": "<p>It is my privilege to serve as Chief Election Commissioner of the Jhenaidah Bar Association. The commission is committed to conducting a free, fair and transparent election of the Executive Committee.</p><p>Every member entitled to vote will be able to exercise that right without hindrance. The commission publishes the voter list and the election schedule in advance so that members can verify their particulars.</p>",
        },
        "accounts": {
            "opening": 0,
            "currency": "BDT",
            "categories": ["Membership fee", "Donation", "Office rent", "Salary",
                           "Utilities", "Stationery", "Programme", "Repair & maintenance", "Other"],
            "transactions": [],
        },
    }


def load_content():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, encoding="utf-8") as f:
                data = json.load(f)
            base = default_content()
            base.update(data)
            for _k in ("settings", "cec_message", "payment", "social", "accounts", "speeches"):
                if isinstance(base.get(_k), dict) and isinstance(data.get(_k), dict):
                    base[_k] = {**base[_k], **data[_k]}
            return base
        except Exception:
            return default_content()
    return default_content()


def apply_content():
    """Overwrite module globals so every page builder renders live data."""
    global S, COUNTERS, EYEBROW, PEOPLE, EX_MEMBERS, SUB_MEMBERS, OFFICE_STAFF
    global NOTICES, NEWS, EVENTS, EXTERNAL_LINKS, FORMS, GALLERY_IMAGES
    global HERO_SLIDES, DISCIPLINES, SPEECHES, PAYMENT, SOCIAL
    global EC_MEMBERS, EX_CEC, ALL_PEOPLE, VIDEOS, CEC_MESSAGE
    global ABOUT_HTML, HISTORY_HTML, MISSION_HTML, CONSTITUTION_HTML
    global ACTIVITIES_HTML, LIBRARY_HTML, FINANCE_HTML, CULTURAL_HTML, SPORTS_HTML

    c = load_content()
    S = {**S, **c.get("settings", {})}
    COUNTERS = [(x["label"], x["value"], x.get("icon", "user")) for x in c.get("counters", [])]
    EYEBROW = c.get("eyebrow", EYEBROW)
    VIDEOS = c.get("videos", [])
    CEC_MESSAGE = c.get("cec_message", {}) or {}
    EC_MEMBERS = c.get("ec_members", [])
    EX_CEC = c.get("ex_cec_members", [])

    rows = c.get("people", [])
    def tup(x):
        return (str(x.get("id", "")), x.get("name", ""), x.get("role", ""), x.get("committee", "executive"),
                x.get("photo", "p01.jpg"), x.get("phone", ""), x.get("email", ""),
                x.get("blood", ""), x.get("zilla", "Jhenaidah"), x.get("status", "active"))
    all_people = [tup(x) for x in rows]
    ALL_PEOPLE = all_people
    PEOPLE = [p for p in all_people if p[3] == "executive"]
    EX_MEMBERS = [p for p in all_people if p[3] == "ex"]
    SUB_MEMBERS = [p for p in all_people if p[3] == "sub"]

    OFFICE_STAFF = [(x.get("name", ""), x.get("role", ""), x.get("phone", ""), x.get("photo", ""))
                    for x in c.get("office_staff", [])]
    NOTICES = [(x.get("title", ""), x.get("date", ""), x.get("desc", ""), x.get("file", ""))
               for x in c.get("notices", [])]
    NEWS = [(x["title"], x.get("date", ""), x.get("desc", "")) for x in c.get("news", [])]
    EVENTS = [(x["title"], x.get("date", ""), x.get("desc", "")) for x in c.get("events", [])]
    EXTERNAL_LINKS = [(x["title"], x.get("url", "#")) for x in c.get("links", [])]
    FORMS = [(x["title"], x.get("url", "#")) for x in c.get("forms", [])]
    GALLERY_IMAGES = list(c.get("gallery", GALLERY_IMAGES))
    HERO_SLIDES = list(c.get("hero", HERO_SLIDES))
    DISCIPLINES = list(c.get("disciplines", DISCIPLINES))
    SPEECHES = c.get("speeches", SPEECHES)
    PAYMENT = c.get("payment", PAYMENT)
    SOCIAL = c.get("social", SOCIAL)

    pages = c.get("pages", {})
    g = lambda k: pages.get(k, {}).get("body", PAGE_DEFAULTS[k][1])
    ABOUT_HTML, HISTORY_HTML, MISSION_HTML = g("about"), g("history"), g("mission")
    CONSTITUTION_HTML, ACTIVITIES_HTML, LIBRARY_HTML = g("constitution"), g("activities"), g("library")
    FINANCE_HTML = g("finance-department")
    CULTURAL_HTML = g("cultural-department")
    SPORTS_HTML = g("sports-department")


def save_defaults_file():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(default_content(), f, indent=1, ensure_ascii=False)


# ------------------------------------------------------------------- icons
ICONS = {
    "mail": '<svg viewBox="0 0 24 24"><path d="M2 5h20v14H2z" fill="none" stroke="currentColor" stroke-width="2"/><path d="M2 6l10 7 10-7" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "phone": '<svg viewBox="0 0 24 24"><path d="M6 3h4l2 5-3 2a12 12 0 005 5l2-3 5 2v4a2 2 0 01-2 2A17 17 0 014 5a2 2 0 012-2z" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "pin": '<svg viewBox="0 0 24 24"><path d="M12 22s7-7.6 7-13a7 7 0 10-14 0c0 5.4 7 13 7 13z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="9" r="2.6" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "clock": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7v5l4 2" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "user": '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "users": '<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M2 20c0-3.4 3.2-5 7-5s7 1.6 7 5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="9" r="2.6" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "book": '<svg viewBox="0 0 24 24"><path d="M4 4h7v16H4zM13 4h7v16h-7z" fill="none" stroke="currentColor" stroke-width="2"/></svg>',
    "search": '<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16.5 16.5L21 21" stroke="currentColor" stroke-width="2"/></svg>',
    "download": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M11 3h2v7.2h3.2L12 16 7.8 10.2H11z"/><path d="M4 17.5h16V21H4z"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24"><path d="M13.5 22v-8h2.7l.4-3.1h-3.1V8.9c0-.9.3-1.5 1.6-1.5h1.6V4.6c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.4-4 4.1v2.3H7.6V14h2.7v8z"/></svg>',
    "youtube": '<svg viewBox="0 0 24 24"><path d="M21.6 7.2a2.6 2.6 0 00-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.6 2.6 0 002.4 7.2C2 8.8 2 12 2 12s0 3.2.4 4.8a2.6 2.6 0 001.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.6 2.6 0 001.8-1.8C22 15.2 22 12 22 12s0-3.2-.4-4.8zM10 15.5v-7l6 3.5z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24"><path d="M4.98 3.5a2.5 2.5 0 11-.02 5 2.5 2.5 0 01.02-5zM3 9h4v12H3zM9 9h3.8v1.7h.05A4.2 4.2 0 0116.6 9c3 0 3.9 1.9 3.9 4.9V21h-4v-6.4c0-1.5 0-3.4-2.1-3.4s-2.4 1.6-2.4 3.3V21H9z"/></svg>',
    "twitter": '<svg viewBox="0 0 24 24"><path d="M22 5.9a8 8 0 01-2.3.6 4 4 0 001.8-2.2 8 8 0 01-2.5 1 4 4 0 00-6.9 3.6A11.3 11.3 0 013 4.8a4 4 0 001.2 5.3 3.9 3.9 0 01-1.8-.5 4 4 0 003.2 4 4 4 0 01-1.8.1 4 4 0 003.7 2.8A8 8 0 012 18.3 11.3 11.3 0 008.1 20c7.3 0 11.3-6.1 11.3-11.3v-.5A8 8 0 0022 5.9z"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 00-8.6 15L2 22l5.2-1.4A10 10 0 1012 2zm0 18a8 8 0 01-4.1-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8 8 0 1112 20zm4.5-5.6c-.2-.1-1.4-.7-1.6-.8-.2-.1-.4-.1-.5.1l-.7.9c-.1.2-.3.2-.5.1a6.5 6.5 0 01-3.2-2.8c-.1-.2 0-.4.1-.5l.6-.7c.1-.2.1-.3 0-.5l-.7-1.7c-.1-.3-.3-.3-.5-.3h-.5c-.2 0-.5.1-.7.4-.3.3-.9 1-.9 2.2s.9 2.4 1 2.6c.1.2 1.7 2.8 4.2 3.8 1.9.8 2.3.7 2.7.6.5-.1 1.4-.6 1.6-1.2.2-.6.2-1.1.1-1.2z"/></svg>',
    "play": '<svg viewBox="0 0 24 24"><path d="M8 5l12 7-12 7z"/></svg>',
    "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 3 2.5 15 0 18M12 3c-2.5 3-2.5 15 0 18"/></svg>',
    "send": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M2 21l20-9L2 3v7l14 2-14 2z"/></svg>',
    "person": '<svg viewBox="0 0 24 24"><circle cx="12" cy="7" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7z"/></svg>',
    "male": '<svg viewBox="0 0 24 24"><circle cx="12" cy="6.5" r="4"/><path d="M5 21c0-4.2 3.1-7 7-7s7 2.8 7 7h-3.2l-.8 0-1-4-1 4h-2l-1-4-1 4z"/></svg>',
    "female": '<svg viewBox="0 0 24 24"><circle cx="12" cy="6.5" r="4"/><path d="M8 21c0-3 1.6-5 4-5s4 2 4 5z"/><path d="M9 15.4h6l1.6 5.6h-9.2z"/></svg>',
}


def ico(name, cls=""):
    return f'<span class="ic {cls}">{ICONS.get(name, "")}</span>'


def esc(t):
    return html.escape(str(t), quote=True)


def slug(t):
    out = "".join(c.lower() if c.isalnum() else "-" for c in t)
    while "--" in out:
        out = out.replace("--", "-")
    return out.strip("-")


NAV = [
    ("Home", "index.html", []),
    ("About", "about.html", [
        ("About Us", "about.html"),
        ("Constitution", "constitution.html"),
        ("History", "history.html"),
        ("Mission & Vision", "mission.html"),
        ("Activities", "activities.html"),
        ("President Speech", "president-speech.html"),
        ("Secretary Speech", "secretary-speech.html"),
        ("Library", "library.html"),
    ]),
    ("Committee", "committee.html", [
        ("EC 2026-27", "committee.html"),
        ("Sub Committee", "sub-committee.html"),
        ("Ex Executive Committee", "ex-cec.html"),
    ]),
    ("Member", "members.html", [
        ("Active Member", "members.html"),
        ("Defaulter", "member-defaulter.html"),
        ("Dead", "member-dead.html"),
        ("Justice", "member-justice.html"),
        ("Retired", "member-retired.html"),
        ("Transferred", "member-transferred.html"),
        ("Suspended", "member-suspended.html"),
        ("Sanad Suspended", "member-sanad-suspended.html"),
        ("Cancel", "member-cancel.html"),
        ("Gap", "member-gap.html"),
        ("Inactive", "member-inactive.html"),
    ]),
    ("Office Staff", "office-staff.html", []),
    ("Apprentice", "apprentice.html", []),
    ("Gallery", "photo-gallery.html", [
        ("Photo Gallery", "photo-gallery.html"),
        ("Video Gallery", "video-gallery.html"),
    ]),
    ("Notice", "notice.html", []),
    ("News", "news.html", []),
    ("Events", "events.html", []),
    ("Election", "election-commission.html", [
        ("Election Commission", "election-commission.html"),
        ("EX CEC", "ex-cec-commission.html"),
        ("Voter List", "voter-list.html"),
    ]),
    ("Contact", "contact.html", []),
]


def head(title, desc="Official website of Jhenaidah Bar Association."):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css">
<link href="https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&family=Raleway:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css?v={ASSET_V}">
<link rel="icon" href="assets/img/logo.png">
</head>
<body>"""


def header(active=""):
    items = []
    for label, href, subs in NAV:
        cls = "has-sub" if subs else ""
        if label == active:
            cls += " is-active"
        sub = ""
        if subs:
            sub = '<ul class="sub-menu">' + "".join(
                f'<li><a href="{h}">{esc(t)}</a></li>' for t, h in subs) + "</ul>"
        items.append(f'<li class="{cls}"><a href="{href}">{esc(label)}</a>{sub}</li>')
    return f"""
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="index.html">
      <img src="assets/img/logo.png" alt="{esc(S['name'])}">
      <span class="brand-text">
        <span class="brand-name">{esc(S['name'])}</span>
        <span class="brand-name-bn">{esc(S['name_bn'])}</span>
        <span class="brand-name-bn" style="font-size:13px;color:#6b7b83">Established {esc(str(S['established']).split()[-1])} &middot; {esc(S['address'])}</span>
      </span>
    </a>
     <div class="header-side">
       <button class="lang-toggle" id="langToggle" type="button" title="English / বাংলা" aria-label="Switch language">
         <svg class="lang-toggle__globe" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 2.5 15.3 0 18M12 3c-2.5 2.7-2.5 15.3 0 18"/></svg>
         <span class="lang-toggle__opt is-on" data-lang="en">EN</span><span class="lang-toggle__sep">/</span><span class="lang-toggle__opt" data-lang="bn">বাংলা</span>
       </button>
       <div class="social-circles">
        <a href="{esc(SOCIAL.get('facebook') or '#')}" aria-label="Facebook">{ICONS['facebook']}</a>
        <a href="{esc(SOCIAL.get('youtube') or '#')}" aria-label="YouTube">{ICONS['youtube']}</a>
        <a href="{esc(SOCIAL.get('linkedin') or '#')}" aria-label="LinkedIn">{ICONS['linkedin']}</a>
      </div>
      <a class="btn-register" href="registration.html">Member Registration</a>
    </div>
  </div>
  <nav class="main-nav">
    <div class="nav-inner">
      <button class="nav-toggle" id="navToggle" aria-label="Menu">&#9776; Menu</button>
      <ul class="nav-list" id="navList">
        {"".join(items)}
      </ul>
    </div>
  </nav>
</header>"""


def footer():
    links = "".join(
        f'<div class="footer-line"><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></div>'
        for t, u in EXTERNAL_LINKS[:4])
    return f"""
<footer class="site-footer">
  <div class="footer-main container">
    <div>
      <h4>Address</h4>
      <div class="footer-line">{ICONS['pin']}<span>{esc(S['name'])}, {esc(S['address'])}</span></div>
      <div class="footer-line">{ICONS['clock']}<span>Office hours: {esc(S['hours'])}</span></div>
      <div class="footer-line">{ICONS['mail']}<a href="mailto:{esc(S['email'])}">{esc(S['email'])}</a></div>
      <div class="footer-line">{ICONS['phone']}<a href="tel:{esc(S['phone'])}">{esc(S['phone'])}</a></div>
    </div>
    <div>
      <h4>Important Links</h4>
      {links}
    </div>
    <div>
      <h4>Payment</h4>
      <p style="margin:0 0 6px">{esc(PAYMENT.get("note", ""))}</p>
      <div class="pay-logos">{"".join(f"<span>{esc(m)}</span>" for m in PAYMENT.get("methods", []))}</div>
    </div>
    <div>
      <h4>About</h4>
      <p style="margin:0 0 8px">{esc(S.get('footer_about') or (S['name'] + " has served the lawyers and the people of Jhenaidah since " + str(S['established']).split()[-1] + ", working for the rule of law and the interests of justice."))}</p>
      <a class="btn btn--sm" href="about.html">Read more</a>
    </div>
  </div>
  <div class="footer-social">
    <a href="{esc(SOCIAL.get('facebook') or '#')}" aria-label="Facebook">{ICONS['facebook']}</a>
    <a href="{esc(SOCIAL.get('youtube') or '#')}" aria-label="YouTube">{ICONS['youtube']}</a>
    <a href="#" aria-label="LinkedIn">{ICONS['linkedin']}</a>
  </div>
  <div class="footer-bottom">
    <div class="container">
      <span>Copyright &copy; {S['year']} by {esc(S['name'])}</span>
      <span>Design and Develop by JBA IT Team &nbsp;·&nbsp; <a href="admin.html">Admin</a></span>
    </div>
  </div>
</footer>
 <script src="assets/js/site.js?v={ASSET_V}"></script>
 <script src="assets/js/i18n-dict.js?v={ASSET_V}"></script>
 <script src="assets/js/i18n.js?v={ASSET_V}"></script>
 </body>
 </html>"""


def sec(title, teal=False, extra=""):
    cls = "sec-title sec-title--teal" if teal else "sec-title"
    ex = f'<span class="sec-title__extra">{extra}</span>' if extra else ""
    return f'<div class="{cls}"><span>{esc(title)}</span>{ex}</div>'


def _img(value, sub="people"):
    """Resolve a data value to a web path: 'uploads/x.jpg' -> assets/img/uploads/x.jpg,
    bare filename -> assets/img/<sub>/<name>, absolute assets/ path kept as-is."""
    v = (value or "").strip()
    if not v:
        return ""
    if v.startswith("assets/"):
        return v
    if "/" in v:
        return "assets/img/" + v
    return ("assets/img/%s/%s" % (sub, v)) if sub else ("assets/img/" + v)


def panel(title, inner, teal=False, cls=""):
    return f'<div class="panel {cls}">{sec(title, teal)}<div class="panel__body">{inner}</div></div>'


def search_widget(prefix=""):
    return f"""
<div class="search-row"><label for="{prefix}q">Name</label><input type="search" id="{prefix}q" placeholder="Name"></div>
<div class="search-row"><label for="{prefix}mid">Member ID</label><input type="search" id="{prefix}mid" placeholder="Member ID"></div>
<div class="search-row"><label for="{prefix}ph">Phone</label><input type="search" id="{prefix}ph" placeholder="Phone"></div>
<div class="search-row"><label for="{prefix}zilla">Zilla Name</label>
  <select id="{prefix}zilla"><option value="">Select Zilla</option>
  <option>Jhenaidah</option><option>Jessore</option><option>Magura</option><option>Kushtia</option><option>Dhaka</option></select>
</div>
<div class="search-actions"><button class="btn" type="button" data-search-go="members.html">Search</button></div>"""


def voter_widget():
    return """
<div class="search-row"><label for="voterId">Member ID</label><input type="text" id="voterId" placeholder="Member ID"></div>
<div class="search-actions"><button class="btn" type="button" data-voter-go>Search</button></div>"""


def notice_side_list(limit=6):
    rows = "".join(f"""
    <div class="list-row">
      <img src="assets/img/thumb-doc.png" alt="">
      <div>
        <p class="list-row__title"><a href="notice-detail.html">{esc(t)}</a></p>
        <span class="list-row__meta">{ICONS['clock']}{d}</span>
      </div>
    </div>""" for t, d, _x, _f in NOTICES[:limit])
    return f'<div class="list-rows">{rows}</div>'


def sidebar(with_links=True, ):
    return f"""
<aside class="stack">
  {panel("Member Search", search_widget("s_"))}
  {panel("Search Voter No", voter_widget())}
  {panel("Notice", notice_side_list(5))}
  {panel("Important Links", '<div class="list-links">' + "".join(f'<a href="{u}" target="_blank" rel="noopener">{esc(t)}</a>' for t, u in EXTERNAL_LINKS) + '</div>') if with_links else ''}
</aside>"""


def person_card(p, lead=False):
    pid, name, role, comm, photo, *_ = p
    cls = "person-card person-card--lead" if lead else "person-card"
    return f"""
<a class="{cls}" href="member.html?id={pid}">
  <img src="{_img(photo)}" alt="{esc(name)}" loading="lazy">
  <p class="person-card__name">{esc(name)}</p>
  <p class="person-card__role">{esc(role)}</p>
</a>"""


def content_payload():
    """Full content object embedded in admin.html so the dashboard also works
    on static hosts (no API available)."""
    return json.dumps(load_content(), ensure_ascii=False)


def page_shell(title, body, active="", show_hero=False, hero_sub="", wide=False):
    hero = ""
    payload = f'<script>window.CONTENT={content_payload()};</script>'
    early_lang = ("<script>try{if(localStorage.getItem('jba_lang')==='bn'){"
                  "document.documentElement.lang='bn';"
                  "document.documentElement.classList.add('lang-bn');}}catch(e){}</script>")
    return f"""{head(title + " | " + S['name'])}
{header(active)}
{hero}
<main class="page-wrap">
  {body if wide else '<div class="container">' + body + '</div>'}
</main>
{footer()}""".replace("</head>", payload + early_lang + "\n</head>")


def wrap_tables(html_text):
    """Put every table in a horizontal scroll box so wide tables scroll
    inside their panel on phones/tablets instead of being clipped."""
    if "<table" not in html_text:
        return html_text
    html_text = html_text.replace('<table', '<div class="table-scroll"><table')
    html_text = html_text.replace('</table>', '</table></div>')
    return html_text


def write(name, content):
    if name.endswith(".html"):
        content = wrap_tables(content)
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path) or OUT, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return name


# ================================================================== pages
def page_home():
    slides = "".join(f"""
    <div class="hero-slide{' is-active' if i == 0 else ''}">
      <img src="{_img(h.get('img') or 'slide-1.jpg', '')}" alt="">
      {f'<span class="hero-slide__cap">{esc(h.get("title"))}</span>' if h.get('title') else ''}
    </div>""" for i, h in enumerate(HERO_SLIDES)) or ""

    counters = "".join(f"""
  <div class="counter">
    <span class="counter__icon"><i class="{ic}"></i></span>
    <span><b class="counter__num">{n}</b><span class="counter__label">{esc(l)}</span></span>
  </div>""" for ic, (l, n, _x) in zip(["fa-solid fa-user", "fa-solid fa-user-tie", "fa-solid fa-person-dress", "fa-solid fa-users", "fa-solid fa-user-group", "fa-solid fa-book"], COUNTERS))

    ec = PEOPLE[:15]
    leads = "".join(person_card(p, lead=True) for p in ec[:2])
    officers = "".join(person_card(p) for p in ec[2:9])
    members = "".join(person_card(p) for p in ec[9:])

    notice_rows = "".join(f"""
    <div class="list-row list-row--tight">
      <img src="assets/img/thumb-doc.png" alt="">
      <div><p class="list-row__title"><a href="notice.html">{esc(t)}</a></p>
      <span class="list-row__meta">{d}</span></div>
    </div>""" for t, d, _x, _f in NOTICES)

    news_rows = "".join(f"""
    <div class="list-row list-row--tight">
      <img src="assets/img/news-{(i % 3) + 1}.jpg" alt="">
      <div><p class="list-row__title"><a href="news.html">{esc(t)}</a></p>
      <span class="list-row__meta">{d}</span></div>
    </div>""" for i, (t, d, _) in enumerate(NEWS))

    depts = "".join(f"""
    <a class="dept-tile" href="{u}">
      <img src="assets/img/{img}.jpg" alt="{esc(n)}">
      <span>{esc(n)}</span>
    </a>""" for n, img, u in [
        ("Finance Department", "dept-finance", "finance-department.html"),
        ("Library Department", "dept-library", "library.html"),
        ("Cultural Department", "dept-cultural", "cultural-department.html"),
        ("Sports Department", "dept-sports", "sports-department.html"),
    ])

    disciplines = "".join(
        f'<a class="chip-link" href="sub-committee.html">{esc(d)}</a>' for d in DISCIPLINES)

    ev_title, ev_date = (EVENTS[0][0], EVENTS[0][1]) if EVENTS else ("No event", "")

    body = f"""
<section class="top-area">
  <div class="container">
    <div class="top-grid">
      <div class="hero">
        <div class="hero-slides" id="heroSlides">{slides}</div>
        <div class="hero-emblem"><img src="assets/img/logo.png" alt="{esc(S['name'])}"></div>
        <div class="hero-ribbons">
          <span class="rb rb--olive">To protect the public&rsquo;s rights</span>
          <span class="rb rb--purple">To improve justice administration</span>
        </div>
        <button class="hero-nav hero-nav--prev" data-hero="prev" aria-label="Previous">&#8249;</button>
        <button class="hero-nav hero-nav--next" data-hero="next" aria-label="Next">&#8250;</button>
        <div class="hero-dots" id="heroDots"></div>
      </div>
      <div class="panel side-panel">
        {sec("Bangladesh")}
        <figure class="bd-figure">
          <img src="assets/img/bd-shaheed-minar.jpg" alt="National Martyrs' Memorial">
          <figcaption>জাতীয় স্মৃতিসৌধ</figcaption>
        </figure>
      </div>
    </div>
  </div>
  <div class="exclusive-wrap">
    <div class="container">
      <div class="exclusive-bar">
        <span class="exclusive-label">Exclusive:</span>
        <div class="marquee"><span>{esc(EYEBROW)}</span></div>
      </div>
    </div>
  </div>
</section>

<section class="counter-section">
  <div class="container"><div class="counter-grid">{counters}</div></div>
</section>

<section class="page-wrap">
  <div class="container">
    <div class="home-cols">
      <div class="home-col">
        {panel("Member Search", search_widget())}
        {panel("Search Voter No", voter_widget())}
        {panel("Notice", f'<div class="list-rows list-scroll">{notice_rows}</div>')}
        {panel("Event", f'''<a class="event-card" href="events.html">
            <img src="assets/img/news-1.jpg" alt="">
            <span class="event-card__time">Event date: {ev_date}</span>
            <b>{esc(ev_title)}</b></a>''')}
        {panel("News", f'<div class="list-rows">{news_rows}</div>')}
        <div class="chip-list">{disciplines}</div>
      </div>

      <div class="home-col">
        {panel("Executive Committee 2024-2025", f'<div class="people-grid people-grid--two">{leads}</div><div class="people-grid" style="margin-top:18px">{officers}</div><div class="people-grid" style="margin-top:18px">{members}</div>')}
      </div>

      <div class="home-col">
        {panel("President Speech", f'''<div class="speech">
            <img src="assets/img/people/p02.jpg" alt="">
            <p class="person-card__name">MD. KHORSHED MIAN ALAM</p>
            <p class="person-card__role">President</p>
            <p class="speech__text">{esc(SPEECHES.get("president", {}).get("lead", ""))}</p>
            <a class="btn btn--sm" href="president-speech.html">Read More</a></div>''')}
        {panel("Secretary Speech", f'''<div class="speech">
            <img src="assets/img/people/p01.jpg" alt="">
            <p class="person-card__name">MD. SHAKIBUR RAHMAN</p>
            <p class="person-card__role">General Secretary</p>
            <p class="speech__text">{esc(SPEECHES.get("secretary", {}).get("lead", ""))}</p>
            <a class="btn btn--sm" href="secretary-speech.html">Read More</a></div>''')}
        {panel("Departments", f'<div class="dept-list">{depts}</div>')}
        {panel("Important Forms Download", '<div class="form-list">' + "".join(
            f'<a class="form-row" href="{u}"><span class="form-ico">{ICONS["download"]}</span><span>{esc(t)}</span></a>'
            for t, u in FORMS) + '</div>')}
        {panel("Important Links", '<div class="list-links">' + "".join(
            f'<a href="{u}" target="_blank" rel="noopener">{esc(t)}</a>' for t, u in EXTERNAL_LINKS) + '</div>')}
      </div>
    </div>
  </div>
</section>"""
    out = page_shell("Home", body, wide=True)
    return out.replace("<title>Home | ", "<title>").replace(
        '<meta name="description" content="Official website of Jhenaidah Bar Association.">',
        '<meta name="description" content="Official website of Jhenaidah Bar Association (ঝিনাইদহ জেলা আইনজীবী সমিতি), established 1883 — members, notices, news, committee and downloads.">')


def _pt(slug_):
    c = load_content().get("pages", {}).get(slug_, {})
    return c.get("title") or PAGE_DEFAULTS.get(slug_, ("Page", ""))[0]


def page_content(title, html_body, active="About", img=None, show_share=True):
    art = html_body
    if img:
        art = f'<div class="article-logo"><img src="assets/img/{img}" alt=""></div>' + art
    if show_share:
        art += f"""
<div class="article-share"><h3>Share</h3><div class="row">
  <a href="#" aria-label="Facebook">{ICONS['facebook']}</a>
  <a class="tw" href="#" aria-label="Twitter">{ICONS['twitter']}</a>
  <a class="wa" href="#" aria-label="WhatsApp">{ICONS['whatsapp']}</a>
  <a class="li" href="#" aria-label="LinkedIn">{ICONS['linkedin']}</a>
</div></div>"""
    body = f"""
<div class="two-col">
  <div>{panel(title, f'<article class="article">{art}</article>')}</div>
  {sidebar(with_links=False)}
</div>"""
    return page_shell(title, body, active)


def page_committee():
    leads = "".join(person_card(p, lead=True) for p in PEOPLE[:2])
    officers = "".join(person_card(p) for p in PEOPLE[2:9])
    members = "".join(person_card(p) for p in PEOPLE[9:15])
    menu = """<div class="side-menu">
      <a class="is-active" href="committee.html">Ad Hoc Committee 2024-2025</a>
      <a href="sub-committee.html">Sub Committee</a>
      <a href="ex-cec.html">Ex Executive Committee</a>
    </div>"""
    body = f"""
<div class="two-col two-col--3side">
  <div>{panel("Our Committee", menu)}</div>
  <div>{panel("Ad Hoc Committee 2024-2025", f'<div class="people-grid people-grid--two">{leads}</div><div class="people-grid" style="margin-top:20px">{officers}</div><div class="people-grid" style="margin-top:20px">{members}</div>')}</div>
  <aside class="stack">
    {panel("Member Search", search_widget("c_"))}
    {panel("Search Voter No", voter_widget())}
    {panel("Notice", notice_side_list(4))}
  </aside>
</div>"""
    return page_shell("Committee", body, "Committee")


def page_people_grid(title, people, active="Committee", menu_active="committee.html"):
    cards = "".join(person_card(p) for p in people)
    menu = f"""<div class="side-menu">
      <a class="{'is-active' if menu_active == 'committee.html' else ''}" href="committee.html">Ad Hoc Committee 2024-2025</a>
      <a class="{'is-active' if menu_active == 'sub-committee.html' else ''}" href="sub-committee.html">Sub Committee</a>
      <a class="{'is-active' if menu_active == 'ex-cec.html' else ''}" href="ex-cec.html">Ex Executive Committee</a>
    </div>"""
    body = f"""
<div class="two-col two-col--3side">
  <div>{panel("Our Committee", menu)}</div>
  <div>{panel(title, f'<div class="people-grid">{cards}</div>')}</div>
  <aside class="stack">{panel("Member Search", search_widget("p_"))}{panel("Notice", notice_side_list(4))}</aside>
</div>"""
    return page_shell(title, body, active)


def page_member_status(slug, label):
    rows = [p for p in ALL_PEOPLE if (p[9] if len(p) > 9 else "active") == slug]
    cards = ""
    for p in rows:
        cards += f"""
    <div class="mcard">
      <a class="mcard__img" href="member.html?id={esc(p[0])}">
        <img src="{_img(p[4])}" alt="{esc(p[1])}">
      </a>
      <p class="mcard__id">Member Id: <b>{esc(p[0])}</b></p>
      <p class="mcard__name">{esc(p[1])}</p>
      <a class="mcard__btn" href="member.html?id={esc(p[0])}">Details</a>
    </div>"""
    if not cards:
        cards = '<p class="empty-note" style="padding:16px 4px">No member records in this category yet.</p>'
    body = f"""
<div class="two-col">
  <div class="cards-zone">
    {sec(label, extra=f"Showing {len(rows)} of {len(ALL_PEOPLE)}")}
    <div class="mcard-grid">{cards}</div>
  </div>
  {sidebar()}
</div>"""
    return page_shell(label, body, "Member")


def page_members():
    cards = "".join(person_card(p) for p in PEOPLE)
    data = json.dumps([{
        "id": p[0], "name": p[1], "role": p[2], "photo": p[4],
        "phone": p[5], "email": p[6], "blood": p[7], "zilla": p[8],
    } for p in PEOPLE + EX_MEMBERS + SUB_MEMBERS])
    body = f"""
<div class="two-col">
  <div>
    <div class="panel">
      {sec("Member Directory", extra="Showing 1-24 of 24")}
      <div class="panel__body">
        <div class="form-grid" style="margin-bottom:14px">
          <div class="field"><label>Name / Member ID / Mobile</label><input type="search" id="mQ" placeholder="e.g. 10001 or advocate name"></div>
          <div class="field"><label>Zilla</label><select id="mZilla"><option value="">All Zilla</option><option>Jhenaidah</option><option>Jessore</option><option>Magura</option><option>Kushtia</option></select></div>
          <div class="field"><label>Blood Group</label><select id="mBlood"><option value="">All Groups</option><option>A+</option><option>A-</option><option>B+</option><option>B-</option><option>AB+</option><option>AB-</option><option>O+</option><option>O-</option></select></div>
        </div>
        <div class="people-grid" id="memberGrid">{cards}</div>
        <div class="pagination"><span class="is-active">1</span><a href="#">2</a><a href="#">&raquo;</a></div>
      </div>
    </div>
  </div>
  {sidebar()}
</div>"""
    out = page_shell("Member Directory", body, "Member")
    return out.replace("<body>", f'<body>\n<script>window.MEMBERS={data};</script>')


def page_member_detail():
    body = """
<div class="two-col">
  <div id="profileRoot"></div>
  <aside class="stack">
    <div class="panel"><div class="sec-title"><span>Member Search</span></div><div class="panel__body">
      <div class="search-row"><label>Name</label><input type="search" placeholder="Name"></div>
      <div class="search-row"><label>Member ID</label><input type="search" placeholder="Member ID"></div>
      <div class="search-row"><label>Phone</label><input type="search" placeholder="Phone"></div>
      <div class="search-actions"><a class="btn" href="members.html">Search</a></div>
    </div></div>
    <div class="panel"><div class="sec-title"><span>Notice</span></div><div class="panel__body" style="padding:0">
      <div class="list-rows">__NOTICE__</div>
    </div></div>
  </aside>
</div>"""
    rows = "".join(f'<div class="list-row"><img src="assets/img/thumb-doc.png" alt=""><div><p class="list-row__title"><a href="notice-detail.html">{esc(t)}</a></p><span class="list-row__meta">{d}</span></div></div>' for t, d, _x, _f in NOTICES[:5])
    body = body.replace("__NOTICE__", rows)
    out = page_shell("Member Profile", body, "Member")
    data = json.dumps([{
        "id": p[0], "name": p[1], "role": p[2], "photo": p[4],
        "phone": p[5], "email": p[6], "blood": p[7], "zilla": p[8], "committee": p[3],
    } for p in PEOPLE + EX_MEMBERS + SUB_MEMBERS])
    return out.replace("</body>", f"<script>window.MEMBERS={data};</script>\n</body>")


def page_notice_list():
    rows = "".join(f"""
    <tr>
      <td class="idx">{i+1}</td>
      <td><a href="notice-detail.html?id={i+1}">{esc(t)}</a></td>
      <td>{f'<a class="btn btn--sm btn--green" href="{esc(_f)}" target="_blank" rel="noopener">Download {ICONS["download"]}</a>' if _f else '<span class="muted">—</span>'}</td>
      <td>{d}</td>
      <td><a class="btn btn--sm btn--blue" href="notice-detail.html?id={i+1}">View</a></td>
    </tr>""" for i, (t, d, _, _f) in enumerate(NOTICES))
    body = f"""
<div class="two-col">
  <div class="panel">
    {sec("Notice")}
    <table class="data-table">
      <thead><tr><th class="idx">#</th><th>Notice Title</th><th style="width:150px">Attachment</th><th style="width:110px">Date</th><th style="width:80px">View</th></tr></thead>
      <tbody id="noticeRows">{rows}</tbody>
    </table>
    <div class="pagination"><span class="is-active">1</span><a href="#">2</a><a href="#">3</a><a href="#">&raquo;</a><a href="#">Last</a></div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Notice", body, "Notice")


def page_notice_detail():
    rows = "".join(f"""
      <div class="notice-item">
        <h3 class="notice-item__title">{esc(t)}</h3>
        <div class="article-meta"><span>{d}</span><span>Attachment: PDF</span></div>
        <p>{esc(desc)}</p>
        <a class="btn btn--sm btn--green" href="#">Download {ICONS['download']}</a>
      </div>""" for i, (t, d, desc, _f) in enumerate(NOTICES[:3]))
    body = f"""
<div class="two-col">
  <div>{panel("Notice Details", '<div class="article" id="noticeArticle"><h2 style="margin-top:0">' + esc(NOTICES[0][0]) + '</h2><div class="article-meta"><span>' + NOTICES[0][1] + '</span></div><p>' + esc(NOTICES[0][2]) + '</p><a class="btn btn--sm btn--green" href="#">Download attachment</a></div>')}
  <div class="panel" style="margin-top:22px"><div class="sec-title"><span>More Notices</span></div><div class="panel__body" style="padding:0" id="moreNotices">{rows}</div></div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Notice", body, "Notice")


def page_news_list():
    cards = "".join(f"""
    <div class="list-row" style="grid-template-columns:150px minmax(0,1fr);padding:14px 16px">
      <img src="assets/img/news-{(i % 3) + 1}.jpg" alt="" style="width:150px;height:100px">
      <div>
        <p class="list-row__title" style="font-size:16px"><a href="news-detail.html?id={i+1}">{esc(t)}</a></p>
        <span class="list-row__meta">{d}</span>
        <p style="font-size:14px;color:#5b6b74;margin:6px 0 0">{esc(desc)}</p>
      </div>
    </div>""" for i, (t, d, desc) in enumerate(NEWS))
    body = f"""
<div class="two-col">
  <div>{panel("News", f'<div class="list-rows" id="newsRows">{cards}</div>')}
      <div class="pagination"><span class="is-active">1</span><a href="#">2</a><a href="#">&raquo;</a></div></div>
  {sidebar()}
</div>"""
    return page_shell("News", body, "News")


def page_news_detail():
    t, d, desc = NEWS[0]
    article = f"""
<div class="article" id="newsArticle">
  <img src="assets/img/news-1.jpg" alt="" style="border-radius:4px;width:100%;height:300px;object-fit:cover">
  <div class="article-meta"><span>{d}</span><span>News</span></div>
  <p>{esc(desc)}</p>
  <p>The association continues to expand services for its members. Further details are available from the association office during office hours.</p>
  <a class="btn btn--sm btn--ghost" href="news.html">&larr; Back to News</a>
</div>"""
    body = f"""
<div class="two-col">
  <div>{panel("News Details", article)}</div>
  {sidebar()}
</div>"""
    return page_shell("News", body, "News")


def page_events():
    rows = "".join(f"""
    <tr>
      <td><img src="assets/img/news-{(i % 3) + 1}.jpg" alt="" style="width:90px;height:60px;object-fit:cover"></td>
      <td><a href="events.html">{esc(t)}</a></td>
      <td>{d}</td>
      <td>{esc(desc[:60])}…</td>
      <td><a class="btn btn--sm btn--blue" href="events.html">View</a></td>
    </tr>""" for i, (t, d, desc) in enumerate(EVENTS))
    body = f"""
<div class="two-col">
  <div class="panel">
    {sec("Events")}
    <table class="data-table">
      <thead><tr><th style="width:110px">Image</th><th>Title</th><th style="width:130px">Event Date</th><th>Details</th><th style="width:80px">View</th></tr></thead>
      <tbody id="eventRows">{rows}</tbody>
    </table>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Events", body, "Events")


def page_gallery():
    imgs = GALLERY_IMAGES or ["slide-1.jpg", "slide-2.jpg", "slide-3.jpg"]
    captions = [e[0] for e in EVENTS] + [n[0] for n in NEWS] + ["Association programme"] * 6
    albums = []
    per = 4
    for i in range(0, min(len(imgs), 24), 3):
        chunk = imgs[i:i + 3] or imgs[:1]
        cap = captions[(i // 3) % len(captions)] if captions else "Association programme"
        albums.append((chunk[0], len(chunk) + 2, cap))
    cards = "".join(f"""
    <a class="album" href="{_img(cover, '')}" target="_blank" rel="noopener">
      <span class="album__count">{cnt} Photo</span>
      <img src="{_img(cover, '')}" alt="">
      <span class="album__cap">{esc(cap)}</span>
    </a>""" for cover, cnt, cap in albums)
    body = f"""
<div class="two-col">
  <div>{panel("Photo Gallery", f'<div class="album-grid">{cards}</div><div class="pagination"><span class="is-active">1</span><a href="#">2</a><a href="#">3</a><a href="#">&raquo;</a><a href="#">Last</a></div>')}</div>
  {sidebar()}
</div>"""
    return page_shell("Photo Gallery", body, "Gallery")


def page_videos():
    cells = ""
    for v in VIDEOS:
        thumb = v.get("thumb") or "slide-1.jpg"
        url = (v.get("url") or "").strip()
        link_open = f'<a href="{esc(url)}" target="_blank" rel="noopener">' if url else ""
        link_close = "</a>" if url else ""
        play = '<span class="video-play">&#9658;</span>' if url else ""
        cells += f"""
    <figure class="video-card" style="margin:0">
      <div class="video-thumb">{link_open}<img src="{_img(thumb, '')}" alt="">{play}{link_close}</div>
      <figcaption>{esc(v.get('title') or '')}</figcaption>
    </figure>"""
    body = f"""
<div class="two-col">
  <div>{panel("Video Gallery", f'<div class="video-grid">{cells}</div>')}</div>
  {sidebar()}
</div>"""
    return page_shell("Video Gallery", body, "Gallery")


def page_contact():
    body = f"""
<div class="contact-grid">
  <div>
    {sec("Address")}
    <div class="contact-info-box">
      <ul class="contact-info">
        <li>{ico('pin')}<span><b>ঠিকানাঃ</b> {esc(S['address'])}</span></li>
        <li>{ico('phone')}<span><b>মোবাইলঃ</b> {esc(S['phone'])}</span></li>
        <li>{ico('phone')}<span><b>টেলিফোনঃ</b> {esc(S.get('tel') or '+88-02-9534171')}</span></li>
        <li>{ico('mail')}<span><b>ই-মেইল:</b> {esc(S['email'])}</span></li>
        <li>{ico('globe')}<span><b>ওয়েব:</b> {esc(S.get('website') or 'www.jhenaidahbarcouncil.com')}</span></li>
        <li>{ico('clock')}<span><b>অফিস সময়:</b> {esc(S['hours'])}</span></li>
      </ul>
    </div>
  </div>
  <div>
    {sec("Contact Form")}
    <div class="panel">
      <div class="panel__body">
        <form id="contactForm" class="contact-form">
          <div class="cform-row"><label>Name <sup>*</sup>:</label><input type="text" placeholder="Name" required></div>
          <div class="cform-row"><label>E-Mail <sup>*</sup>:</label><input type="email" placeholder="E-Mail" required></div>
          <div class="cform-row"><label>Subject <sup>*</sup>:</label><input type="text" placeholder="Subject" required></div>
          <div class="cform-row cform-row--top"><label>Message <sup>*</sup>:</label><textarea rows="6" placeholder="Message" required></textarea></div>
          <div class="cform-actions"><button class="btn btn--send" type="submit">Send {ICONS['send']}</button></div>
          <div id="contactMsg" style="margin-top:10px;text-align:center"></div>
        </form>
      </div>
    </div>
  </div>
</div>"""
    return page_shell("Contact", body, "Contact")


def page_registration():
    body = f"""
<div class="two-col">
  <div class="form-card">
    {sec("Registration Form")}
    <div class="steps">
      <span class="is-active"><i>1</i>Personal Information</span>
      <span><i>2</i>Address Information</span>
      <span><i>3</i>Bar and Education</span>
      <span><i>4</i>Photo and File</span>
    </div>
    <div class="form-card__body">
      <div class="form-note">
        <b>আবেদন ফরমের সাথে সংযুক্তিঃ</b>
        {REG_CHECKLIST}
      </div>
      <form id="regForm" style="margin-top:18px">
        <div class="form-grid">
          <div class="field"><label>Name (Bangla)</label><input type="text" required></div>
          <div class="field"><label>Name (English)</label><input type="text" required></div>
          <div class="field"><label>Father Name (Bangla)</label><input type="text"></div>
          <div class="field"><label>Father Name (English)</label><input type="text"></div>
          <div class="field"><label>Mother Name</label><input type="text"></div>
          <div class="field"><label>Gender</label><select><option>Select Gender</option><option>Male</option><option>Female</option><option>Other</option></select></div>
          <div class="field"><label>NID No</label><input type="text"></div>
          <div class="field"><label>Birth Date</label><input type="date"></div>
          <div class="field"><label>Religion</label><select><option>Select Religion</option><option>Islam</option><option>Hindu</option><option>Buddhist</option><option>Christian</option></select></div>
          <div class="field"><label>Blood Group</label><select><option>Select Blood Group</option><option>A+</option><option>A-</option><option>B+</option><option>B-</option><option>AB+</option><option>AB-</option><option>O+</option><option>O-</option></select></div>
          <div class="field"><label>Email</label><input type="email"></div>
          <div class="field"><label>Phone (11 digit)</label><input type="tel" placeholder="01XXXXXXXXX"></div>
          <div class="field"><label>WhatsApp Number</label><input type="tel"></div>
          <div class="field"><label>Nominee Name</label><input type="text"></div>
          <div class="field"><label>Relation with Nominee</label><input type="text"></div>
          <div class="field"><label>Nominee NID</label><input type="text"></div>
        </div>
        <div class="form-actions">
          <button class="btn btn--green" type="submit">Next</button>
        </div>
        <div id="regMsg" style="margin-top:12px"></div>
      </form>
    </div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Member Registration", body, "Member")


def page_office_staff():
    photos = ["p05.jpg", "p06.jpg", "p07.jpg", "p08.jpg", "p09.jpg"]
    cards = ""
    for i, (n, role, ph, _photo) in enumerate(OFFICE_STAFF):
        _pic = _photo or photos[i % len(photos)]
        cards += f"""
    <div class="staff-card">
      <img src="{_img(_pic)}" alt="{esc(n)}" loading="lazy">
      <h3>{esc(n)}</h3>
      <h4>{esc(role)}</h4>
      <p>{esc(ph)}</p>
    </div>"""
    body = f"""
<div class="two-col">
  <div class="panel panel--bare">
    {sec("Office Staff List")}
    <div class="panel__body">
      <div class="staff-grid">{cards}</div>
    </div>
  </div>
  <aside class="stack">
    {panel("Notice", notice_side_list(6))}
    {panel("News", "".join(
        f'<div class="list-row"><img src="assets/img/news-{(i % 3) + 1}.jpg" alt=""><div><p class="list-row__title"><a href="news.html">{esc(t)}</a></p><span class="list-row__meta">{d}</span></div></div>'
        for i, (t, d, _x) in enumerate(NEWS[:5])))}
  </aside>
</div>"""
    return page_shell("Office Staff", body, "Office Staff")


def page_apprentice():
    def fld(label, typ="text", ph="", opts=None, full=False, star=False):
        lab = f'{esc(label)} <sup>*</sup>' if star else esc(label)
        if opts:
            inner = "<select>" + "".join(f"<option>{esc(o)}</option>" for o in opts) + "</select>"
        else:
            inner = f'<input type="{typ}" placeholder="{esc(ph)}">'
        cls = "app-field app-field--full" if full else "app-field"
        return f'<div class="{cls}"><label>{lab}</label>{inner}</div>'

    basic = "".join([
        fld("Name (Bangla)", star=True), fld("Name (English)"), fld("Father Name (Bangla)", star=True),
        fld("Father Name (English)"), fld("Mother Name"), fld("Husband Name (Bangla)"),
        fld("Husband Name (English)"), fld("NID Number"), fld("Birth Date", "date", "dd------yyyy"),
        fld("Religion", opts=["Select Religion", "Islam", "Hinduism", "Buddhism", "Christianity", "Other"]),
        fld("Gender", opts=["Select Gender", "Male", "Female", "Other"]),
        fld("Blood Group", opts=["Select Blood Group", "A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]),
    ])

    bar = "".join([
        fld("Bar Council Entry Date", "date"), fld("Bar Council Roll No"),
        fld("Membership Date", "date"), fld("Senior Advocate ID No"),
    ])

    edu_rows = ""
    for i in range(1, 5):
        edu_rows += (f'<tr><td>{i}</td><td><input type="text"></td><td><input type="text"></td>'
                     f'<td><input type="text"></td><td><input type="text"></td><td><input type="text"></td></tr>')

    contact = "".join([
        fld("Email", "email"), fld("Phone", "tel", star=True), fld("Secondary Phone", "tel"), fld("Telephone", "tel"),
    ])

    present = "".join([
        fld("Division", opts=["Select Division", "Dhaka", "Khulna", "Rajshahi", "Chattogram", "Barishal", "Sylhet", "Rangpur", "Mymensingh"]),
        fld("District", opts=["Select District", "Jhenaidah", "Jashore", "Magura", "Kushtia", "Rajbari", "Other"]),
        fld("Upazila", opts=["Select Upazila", "Jhenaidah Sadar", "Kaliganj", "Kotchandpur", "Shailkupa", "Harinakunda", "Maheshpur"]),
        fld("Post Code"), fld("Village"), fld("House No"), fld("Present Address (English)", full=True),
    ])

    permanent = "".join([
        fld("Division", opts=["Select Division", "Dhaka", "Khulna", "Rajshahi", "Chattogram", "Barishal", "Sylhet", "Rangpur", "Mymensingh"]),
        fld("District", opts=["Select District", "Jhenaidah", "Jashore", "Magura", "Kushtia", "Rajbari", "Other"]),
        fld("Upazila", opts=["Select Upazila", "Jhenaidah Sadar", "Kaliganj", "Kotchandpur", "Shailkupa", "Harinakunda", "Maheshpur"]),
        fld("Post Code"), fld("Village"), fld("House No"),
    ])

    body = f"""
<div class="app-form">
  <div class="panel">
    {sec("Apprentice Application Form")}
    <div class="panel__body app-form__body">
      <form id="apprenticeForm">
        <div class="app-section">
          <h4 class="section-heading">Basic Information</h4>
          <div class="app-grid">{basic}</div>
        </div>

        <div class="app-section">
          <h4 class="section-heading">Bar Council &amp; Membership</h4>
          <div class="app-grid">{bar}</div>
        </div>

        <div class="app-section">
          <h4 class="section-heading">Education Qualification</h4>
          <div class="table-responsive">
            <table class="edu-table">
              <thead><tr><th style="width:5%">SL</th><th>Exam Title</th><th>Class / Division</th><th>Result</th><th>Passing Year</th><th>Board / Institute Name</th></tr></thead>
              <tbody>{edu_rows}</tbody>
            </table>
          </div>
        </div>

        <div class="app-section">
          <h4 class="section-heading">Contact Information</h4>
          <div class="app-grid">{contact}</div>
        </div>

        <div class="app-section">
          <h4 class="section-heading">Present Address</h4>
          <div class="app-grid">{present}</div>
        </div>

        <div class="app-section">
          <h4 class="section-heading">Permanent Address</h4>
          <div class="app-grid">{permanent}</div>
        </div>

        <div class="app-section">
          <h4 class="section-heading">Photo</h4>
          <div class="app-grid">
            <div class="app-field"><label>Profile Photo</label>
              <input type="file" accept="image/*" id="appPhoto">
              <span class="help-text">Optional. JPG / PNG / GIF up to 10 MB.</span>
            </div>
            <div class="app-field app-field--preview"><img id="appPhotoPreview" alt=""></div>
          </div>
        </div>

        <div class="app-submit">
          <button class="btn btn--navy" type="submit">Submit Application {ICONS['send']}</button>
        </div>
      </form>
    </div>
  </div>
</div>"""
    return page_shell("Apprentice", body, "Apprentice")


def page_voter_search():
    body = f"""
<div class="two-col">
  <div class="panel">
    {sec("Search Voter No")}
    <div class="panel__body">
      <p>Enter a member ID to open the voter profile of that member.</p>
      <div class="search-row"><label for="voterId">Member ID</label><input type="text" id="voterId" placeholder="e.g. 10001"></div>
      <div class="search-actions"><button class="btn" data-voter-go>Search</button></div>
      <div id="voterResult" style="margin-top:16px"></div>
    </div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Search Voter No", body, "Member")


def page_voter_list():
    rows = "".join(f"""
    <tr><td class="idx">{i+1}</td><td>{esc(p[0])}</td><td><a href="member.html?id={p[0]}">{esc(p[1])}</a></td><td>{esc(p[2])}</td><td>{esc(p[8])}</td></tr>"""
    for i, p in enumerate(PEOPLE))
    body = f"""
<div class="voter-search-wrap">
  <div class="panel">
    {sec("Search Voter No")}
    <div class="panel__body">
      <form class="voter-form" id="voterListForm" onsubmit="return false">
        <div class="vf-col">
          <label for="voterNo">Membership Number</label>
          <input type="text" id="voterNo" placeholder="Member ID">
        </div>
        <div class="vf-col vf-col--btn">
          <label>&nbsp;</label>
          <button class="btn btn--blue" id="voterListSearch" type="button">Search</button>
        </div>
      </form>
      <div id="voterListResult"></div>
    </div>
  </div>
</div>
<template id="voterRows">{rows}</template>"""
    return page_shell("Voter List", body, "Election")


def page_election_commission():
    members = EC_MEMBERS or []
    cards = ""
    for i, m in enumerate(members):
        photo = m.get("photo") or "p05.jpg"
        cards += f"""
    <a class="person-card" href="member.html?id={esc(m.get('id') or '')}">
      <img src="{_img(photo)}" alt="{esc(m.get('name'))}">
      <b class="person-card__name">{esc(m.get('name'))}</b>
      <span class="person-card__role">{esc(m.get('role'))}</span>
    </a>"""
    body = f"""
<div class="two-col">
  <div class="cards-zone">
    {sec("Election Commission 2026-2027")}
    <div class="people-grid people-grid--three people-grid--lead panel--bare-cards">{cards}</div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Election Commission", body, "Election")


def page_speech(kind):
    """President / General Secretary message page (same pattern as CEC message)."""
    p = PEOPLE[0] if kind == "president" else PEOPLE[1]
    pid, name, role, _comm, photo = p[0], p[1], p[2], p[3], p[4]
    sp = SPEECHES.get(kind, {}) or {}
    title = sp.get("heading") or ("President Speech" if kind == "president" else "Secretary Speech")
    if kind == "president":
        intro = ("It is my privilege to serve as President of the Jhenaidah Bar Association, an institution "
                 "that has stood beside the lawyers of this district since 1883. Our members have always "
                 "worked for the rule of law, for the independence of the judiciary and for the rights of "
                 "the people who come to the courts of Jhenaidah seeking justice.")
        body2 = ("The Executive Committee is working to strengthen member welfare, to modernise the "
                 "association's records and library, and to keep the association open to every member "
                 "regardless of seniority. I welcome your suggestions and your cooperation in that work.")
    else:
        intro = ("As General Secretary of the Jhenaidah Bar Association I am grateful for the confidence "
                 "placed in the Executive Committee. The office of the association exists to serve its "
                 "members, and we are committed to making that service prompt, transparent and courteous.")
        body2 = ("Our priorities are the accuracy of the member register, timely notices and election "
                 "schedules, support for the library and cultural and sports activities, and welfare "
                 "assistance for members and their families. Members are always welcome at the "
                 "association office during office hours.")
    body = f"""
<div class="two-col">
  <div>{panel(title, f'''<article class="article">
    <div style="text-align:center"><img src="{_img(photo)}" alt="{esc(name)}" style="width:150px;height:150px;object-fit:cover;border-radius:50%;margin:0 auto">
      <p class="profile-name" style="margin-top:12px">{esc(name)}</p><p class="profile-sub">{esc(role)}</p></div>
    {sp.get("body") or f"<p>{esc(intro)}</p><p>{esc(body2)}</p>"}
  </article>''')}</div>
  {sidebar()}
</div>"""
    return page_shell(title, body, "About")


def page_cec_message():
    m = CEC_MESSAGE or {}
    name = m.get("name") or ""
    role = m.get("role") or ""
    photo = m.get("photo") or "p04.jpg"
    body_html = m.get("body") or ""
    body = f"""
<div class="two-col">
  <div>{panel("CEC Message", f'''<article class="article">
    <div style="text-align:center"><img src="{_img(photo)}" alt="" style="width:150px;height:150px;object-fit:cover;border-radius:50%">
      <p class="profile-name" style="margin-top:12px">{esc(name)}</p><p class="profile-sub">{esc(role)}</p></div>
    {body_html}
  </article>''')}</div>
  {sidebar()}
</div>"""
    return page_shell("CEC Message", body, "Election")


def page_ex_cec():
    cards = ""
    for m in (EX_CEC or []):
        photo = m.get("photo") or "p07.jpg"
        cards += f"""
    <a class="person-card" href="member.html?id={esc(m.get('id') or '')}">
      <img src="{_img(photo)}" alt="{esc(m.get('name'))}">
      <b class="person-card__name">{esc(m.get('name'))}</b>
      <span class="person-card__role">{esc(m.get('role'))}</span>
      <span class="person-card__tenure">{esc(m.get('tenure') or '')}</span>
    </a>"""
    body = f"""
<div class="two-col">
  <div class="cards-zone">
    {sec("Ex CEC List")}
    <div class="people-grid people-grid--three people-grid--lead panel--bare-cards">{cards}</div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Ex CEC", body, "Election")


def page_login():
    body = f"""
<div class="two-col two-col--side">
  <div class="form-card" style="max-width:520px">
    {sec("Member Login")}
    <div class="form-card__body">
      <p>Members can sign in to view their profile and update contact details.</p>
      <form id="loginForm">
        <div class="field"><label>Member ID</label><input type="text" required></div>
        <div class="field"><label>Password</label><input type="password" required></div>
        <button class="btn btn--block" type="submit">Sign In</button>
        <div id="loginMsg" style="margin-top:12px"></div>
      </form>
      <p style="margin-top:16px;font-size:14px;color:#5b6b74">Not registered yet? <a href="registration.html">Apply for membership</a>.</p>
    </div>
  </div>
  {sidebar()}
</div>"""
    return page_shell("Member Login", body, "Member")


def page_404():
    body = """
<div class="two-col">
  <div class="panel"><div class="sec-title"><span>Page Not Found</span></div>
    <div class="panel__body" style="text-align:center;padding:50px 20px">
      <h1 style="font-size:64px;color:#4AAAD8;margin:0">404</h1>
      <p>The page you are looking for does not exist or has been moved.</p>
      <a class="btn" href="index.html">Back to Home</a>
    </div>
  </div>
  __SIDEBAR__
</div>"""
    return page_shell("404 Not Found", body.replace("__SIDEBAR__", sidebar()))


# =================================================================== build

def page_admin():
    head_html = head("Admin Dashboard | " + S['name']).replace(
        "</head>", f'<link rel="stylesheet" href="assets/css/admin.css?v={ASSET_V}">\n</head>')
    return f"""{head_html}
<div id="adminApp"></div>
<script src="assets/js/admin.js?v={ASSET_V}"></script>
</body>
</html>""".replace("<head>", f'<head>\n<script>window.CONTENT={content_payload()};</script>')


def main():
    apply_content()
    pages = {}
    pages["index.html"] = page_home()
    pages["about.html"] = page_content(_pt("about"), ABOUT_HTML, "About", img="logo.png")
    pages["history.html"] = page_content(_pt("history"), HISTORY_HTML, "About", img="logo.png")
    pages["mission.html"] = page_content(_pt("mission"), MISSION_HTML, "About")
    pages["constitution.html"] = page_content(_pt("constitution"), CONSTITUTION_HTML, "About")
    pages["activities.html"] = page_content(_pt("activities"), ACTIVITIES_HTML, "About")
    pages["library.html"] = page_content(_pt("library"), LIBRARY_HTML, "About", img=None)
    pages["finance-department.html"] = page_content(_pt("finance-department"), FINANCE_HTML, "About")
    pages["cultural-department.html"] = page_content(_pt("cultural-department"), CULTURAL_HTML, "About")
    pages["sports-department.html"] = page_content(_pt("sports-department"), SPORTS_HTML, "About")
    pages["committee.html"] = page_committee()
    pages["sub-committee.html"] = page_people_grid("Sub Committee", SUB_MEMBERS, "Committee", "sub-committee.html")
    pages["ex-cec.html"] = page_people_grid("Ex Executive Committee", EX_MEMBERS, "Committee", "ex-cec.html")
    pages["members.html"] = page_members()
    for _slug, _label in MEMBER_STATUSES:
        if _slug != "active":
            pages["member-" + _slug.replace("_", "-") + ".html"] = page_member_status(_slug, _label)
    pages["member.html"] = page_member_detail()
    pages["notice.html"] = page_notice_list()
    pages["notice-detail.html"] = page_notice_detail()
    pages["news.html"] = page_news_list()
    pages["news-detail.html"] = page_news_detail()
    pages["events.html"] = page_events()
    pages["photo-gallery.html"] = page_gallery()
    pages["video-gallery.html"] = page_videos()
    pages["contact.html"] = page_contact()
    pages["registration.html"] = page_registration()
    pages["office-staff.html"] = page_office_staff()
    pages["apprentice.html"] = page_apprentice()
    pages["voter-search.html"] = page_voter_search()
    pages["voter-list.html"] = page_voter_list()
    pages["election-commission.html"] = page_election_commission()
    pages["president-speech.html"] = page_speech("president")
    pages["secretary-speech.html"] = page_speech("secretary")
    pages["cec-message.html"] = page_cec_message()
    pages["ex-cec-commission.html"] = page_ex_cec()
    pages["login.html"] = page_login()
    pages["404.html"] = page_404()
    pages["admin.html"] = page_admin()

    written = [write(n, html_text) for n, html_text in pages.items()]
    print("wrote", len(written), "pages")
    for n in sorted(written):
        print("  ", n)


if __name__ == "__main__":
    save_defaults_file()
    main()
