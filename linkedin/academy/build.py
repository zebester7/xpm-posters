"""Build the XPM Tutors academy LinkedIn schedule (6 Dec 2026 - 6 Apr 2027, 4 posts/day)
and render one 1080x1350 image per post.

Usage: python3 build.py [--no-render]
Writes schedule.json and LinkedIn_Academy_Posts.csv next to this file, images in img/.
"""
import base64, csv, html, json, sys, collections
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from programs import PROGRAMS, P, WA
from subject_tips import T
from more_posts import M, SEASONAL
from extra_posts import X

START, END = date(2026, 12, 7), date(2027, 4, 6)
SLOT_TIME = {"C": "01:47", "D": "09:47", "A": "17:47", "B": "21:47"}
DAY_ORDER = ["C", "D", "A", "B"]
RAW = "https://raw.githubusercontent.com/zebester7/xpm-posters/main/linkedin/academy/img/"

# ------------------------------------------------------------------ promos
SHORT = {"olevel": "O Level", "alevel": "A Level", "igcse": "IGCSE", "gcse": "GCSE", "sat": "SAT",
 "fbise": "Federal Board", "net": "NUST NET", "pma": "PMA test", "ib": "IB", "ap": "AP",
 "unicalc": "University Calculus", "gp": "Global Perspectives", "junior": "Grades 1-8",
 "quran": "Quran", "french": "French", "portal": "Practice Portal"}
PITCH = {
 "olevel": "Cambridge O Level Physics, Chemistry, Maths, Biology and Computer Science, taught live online, topic by topic, then through past papers.",
 "alevel": "Cambridge and Edexcel A Level Physics, Chemistry, Maths, Biology and Computer Science, with tutors who know each board's papers.",
 "igcse": "Cambridge IGCSE and Edexcel International GCSE Physics, Chemistry, Maths and Biology, on UAE-friendly timings.",
 "gcse": "GCSE and A Level Maths and Sciences for AQA, Edexcel and OCR, on UK timings.",
 "sat": "Digital SAT and PSAT prep in groups of at most five, or private 1-on-1, with a practice portal included.",
 "fbise": "Federal Board SSC and HSSC: Physics, Chemistry, Maths, Biology, Computer Science, English and Pakistan Studies.",
 "net": "NUST Entry Test preparation: Maths, Physics, Chemistry/Computer Science and English, with timed computer-based mocks.",
 "pma": "PMA Long Course written test coaching: verbal and non-verbal intelligence tests and the academic test.",
 "ib": "IB Diploma Maths (AA and AI), Physics and Chemistry at SL and HL, plus coaching on Internal Assessment method.",
 "ap": "AP Physics 1, AP Physics C and AP Calculus AB/BC, on US time, focused on free-response questions.",
 "unicalc": "One-to-one University Calculus matched to your course: limits, derivatives, integration, series and multivariable.",
 "gp": "Global Perspectives Individual Report coaching: research questions, source evaluation, perspectives and reflection. The student writes; we coach the method.",
 "junior": "One-to-one Maths, English and Science for Grades 1-8, matched to your child's school curriculum.",
 "quran": "One-to-one online Quran lessons: Qaida, Nazra and Tajweed, for children and adults.",
 "french": "One-to-one French lessons for beginners, school exams and conversation.",
 "portal": "Chapter-wise tests with instant marking, topical past papers, notes, a syllabus tracker and a readiness dashboard.",
}
FEATS = [
 "Free demo class before you decide",
 "Live lessons, one-to-one or small group",
 "24/7 WhatsApp support between lessons",
 "Tutors who teach to your exact board and syllabus",
 "Regular progress updates for parents",
 "Weekday and weekend timings in your time zone",
 "Practice portal with tests and past papers included",
 "12 years of proven teaching experience",
]
PROMO_T = [
 ("NOW ENROLLING", "Now enrolling: {s} classes"),
 ("FREE DEMO", "Try a free {s} demo class"),
 ("YOUR BOARD", "{s} with a tutor who knows your board"),
 ("STRUGGLING?", "Finding {s} hard? Start with one free lesson"),
 ("YOUR CHOICE", "{s}: one-to-one or small group"),
 ("YOUR TIME ZONE", "{s} classes in your time zone"),
 ("WEEKENDS", "Weekend {s} classes available"),
 ("INSIDE A LESSON", "What a {s} lesson at XPM looks like"),
 ("SPOTLIGHT", "Program spotlight: {s}"),
 ("NEW STUDENTS", "New {s} students joining this month"),
 ("SUPPORT", "{s} help that doesn't stop when the lesson ends"),
 ("ASK US", "Questions about {s}? Ask us on WhatsApp"),
]
BOARD_PROGS = {"olevel", "alevel", "igcse", "gcse", "fbise", "ib", "ap"}
EXTRA_F = ["Lessons matched to the student's level and goals", "Short, focused sessions with clear homework"]
INSIDE = ("A typical lesson: a quick check of last week's homework, one topic taught with worked examples, "
          "questions from past papers on that topic, and a short task to practise before next time.")
PROMO_N = {"olevel": 12, "alevel": 12, "igcse": 12, "gcse": 12, "sat": 6, "fbise": 10, "net": 8, "pma": 6,
           "ib": 8, "ap": 7, "unicalc": 6, "gp": 6, "junior": 8, "quran": 6, "french": 5, "portal": 5}

def promos():
    out = []
    for prog, n in PROMO_N.items():
        s = SHORT[prog]
        for i in range(n):
            tag, tt = PROMO_T[(i * 5 + len(prog)) % len(PROMO_T)] if n < len(PROMO_T) else PROMO_T[i]
            title = tt.format(s=s)
            pool_f = FEATS if prog in BOARD_PROGS else [f for f in FEATS if "board" not in f and "past papers" not in f] + EXTRA_F
            feats = [pool_f[(i + k * 3 + len(prog)) % len(pool_f)] for k in range(3)]
            body = PITCH[prog]
            if tag == "INSIDE A LESSON":
                body += "\n\n" + INSIDE
            body += "\n\n" + "\n".join("✔ " + f for f in dict.fromkeys(feats))
            out.append((prog, tag, title, body, "promo"))
    return out

# ------------------------------------------------------------------ assemble pool
def pool():
    items = [(p, tg, ti, b, "program") for p, tg, ti, b in P]
    items += [(p, tg, ti, b, "value") for p, tg, ti, b in M + X]
    # subject tips: give each to the eligible program with fewest tips so far
    cnt = collections.Counter()
    for subj, levels, ti, b in T:
        prog = min(levels, key=lambda l: (cnt[l], levels.index(l)))
        cnt[prog] += 1
        items.append((prog, subj.upper() if subj != "cs" else "COMPUTER SCIENCE", ti, b, "tip"))
    items += promos()
    return items

# ------------------------------------------------------------------ text
BRIDGE = [
 "This is the level of detail our {n} tutors work on in every lesson.",
 "Small points like this add up to grades. It's how we teach {n} at XPM Tutors.",
 "Want help like this every week? Our {n} classes are live, online and small.",
 "Our {n} tutors teach exactly this, with past papers and 24/7 WhatsApp support.",
]
BRIDGE_NAME = {"olevel": "O Level", "alevel": "A Level", "igcse": "IGCSE", "gcse": "GCSE", "fbise": "Federal Board",
 "ib": "IB", "ap": "AP", "sat": "SAT", "net": "NET", "pma": "PMA test", "unicalc": "calculus",
 "gp": "Global Perspectives", "junior": "primary", "quran": "Quran", "french": "French", "portal": "", "academy": "", "tutors": ""}
CTA = [
 "Free demo class: WhatsApp {wa} | {link}",
 "Book a free demo: WhatsApp {wa} (24/7) | {link}",
 "Questions? WhatsApp us any time: {wa} | {link}",
]

def compose(i, prog, tag, title, body, kind):
    meta = PROGRAMS[prog]
    parts = [title, body]
    if kind in ("tip", "value") and BRIDGE_NAME.get(prog):
        parts.append(BRIDGE[i % 4].format(n=BRIDGE_NAME[prog]))
    parts.append(CTA[i % 3].format(wa=WA, link=meta["link"]))
    parts.append(meta["tags"])
    return "\n\n".join(parts)

# ------------------------------------------------------------------ schedule
def schedule(items):
    slots = []
    slots.append((date(2026, 12, 6), "B"))
    d = START
    while d <= END:
        for s in DAY_ORDER:
            slots.append((d, s))
        d += timedelta(days=1)
    assert len(slots) >= len(items) + len(SEASONAL), (len(slots), len(items) + len(SEASONAL))

    placed = {}
    # pinned: first academy intro tonight; seasonal on their dates
    intro = next(it for it in items if it[0] == "academy" and it[1] == "INTRODUCING")
    items.remove(intro)
    placed[(date(2026, 12, 6), "B")] = intro
    for ds, prog, tag, title, body in SEASONAL:
        dd = date.fromisoformat(ds)
        el = PROGRAMS[prog]["slots"]
        s = next(s for s in DAY_ORDER if s in el and (dd, s) not in placed)
        placed[(dd, s)] = (prog, tag, title, body, "seasonal")

    by = collections.defaultdict(list)
    for it in items:
        by[it[0]].append(it)
    # within a program: PROGRAM intro first, then interleave kinds
    for p, lst in by.items():
        intro_l = [x for x in lst if x[4] == "program" and x[1] == "PROGRAM"]
        rest = [x for x in lst if x not in intro_l]
        kinds = collections.defaultdict(list)
        for x in rest:
            kinds[x[4]].append(x)
        mixed, ks = [], sorted(kinds, key=lambda k: -len(kinds[k]))
        tot = len(rest)
        # proportional interleave
        idx = {k: 0 for k in ks}
        for n in range(tot):
            k = min((k for k in ks if idx[k] < len(kinds[k])),
                    key=lambda k: (idx[k] + 0.5) / len(kinds[k]))
            mixed.append(kinds[k][idx[k]]); idx[k] += 1
        by[p] = intro_l + mixed

    free = [s for s in slots if s not in placed]
    total = len(free)
    n_p = {p: len(v) for p, v in by.items()}
    used = {p: 0 for p in by}
    day_count = collections.defaultdict(collections.Counter)
    for (dd, s), it in placed.items():
        day_count[dd][it[0]] += 1
    for pos, (dd, s) in enumerate(free):
        def ok(p, strict_day=True, strict_slot=True):
            if used[p] >= n_p[p]:
                return False
            if strict_slot and s not in PROGRAMS[p]["slots"]:
                return False
            lim = 2 if p == "academy" else 1
            if strict_day and day_count[dd][p] >= lim:
                return False
            return True
        def due(p):
            nxt = by[p][used[p]]
            if nxt[1] == "PROGRAM":   # introduce every program early
                return -1.0
            return (used[p] + 0.5) / n_p[p] * total - pos
        cands = [p for p in by if ok(p)] or [p for p in by if ok(p, strict_slot=False)] \
            or [p for p in by if ok(p, False, False)]
        p = min(cands, key=due)
        placed[(dd, s)] = by[p][used[p]]
        used[p] += 1
        day_count[dd][p] += 1
    left = sum(n_p[p] - used[p] for p in by)
    assert left == 0, left
    return [(k, placed[k]) for k in slots if k in placed]

# ------------------------------------------------------------------ images
SG = None
LOGO = None
ICON = {
 "physics": '<g fill="none" stroke-width="22"><ellipse rx="300" ry="115"/><ellipse rx="300" ry="115" transform="rotate(60)"/><ellipse rx="300" ry="115" transform="rotate(-60)"/></g><circle r="38" stroke="none"/>',
 "chemistry": '<g fill="none" stroke-width="18" stroke-linejoin="round"><path d="M-70,-260 h140 M-55,-260 v190 L-190,170 q-20,45 30,45 h320 q50,0 30,-45 L55,-70 v-190"/><circle cx="-25" cy="120" r="26"/><circle cx="55" cy="90" r="20"/></g>',
 "biology": '<g fill="none" stroke-width="18"><path d="M-120,-330 C-120,-230 120,-210 120,-110 C120,-10 -120,10 -120,110 C-120,210 120,230 120,330"/><path d="M120,-330 C120,-230 -120,-210 -120,-110 C-120,-10 120,10 120,110 C120,210 -120,230 -120,330"/><path d="M-110,-275 h220 M-110,-165 h220 M-110,55 h220 M-110,165 h220"/></g>',
 "maths": '<g fill="none" stroke-width="16"><path d="M-260,-300 V300 M-330,180 H330"/><path d="M-200,-250 Q-60,520 120,-250"/><path d="M180,-120 h90 M225,-165 v90"/></g>',
 "all": '<g fill="none" stroke-width="20" stroke-linejoin="round"><path d="M0,-200 L320,-60 L0,80 L-320,-60 Z"/><path d="M-160,10 V150 Q0,240 160,150 V10"/></g>',
 "globe": '<g fill="none" stroke-width="18"><circle r="280"/><ellipse rx="120" ry="280"/><path d="M-280,0 H280 M-240,-140 H240 M-240,140 H240"/></g>',
 "book": '<g fill="none" stroke-width="18" stroke-linejoin="round"><path d="M0,-180 Q-150,-250 -300,-200 V220 Q-150,170 0,240 Q150,170 300,220 V-200 Q150,-250 0,-180 Z M0,-180 V240"/></g>',
 "speech": '<g fill="none" stroke-width="18" stroke-linejoin="round"><path d="M-280,-200 H280 Q320,-200 320,-160 V80 Q320,120 280,120 H-60 L-200,240 V120 H-280 Q-320,120 -320,80 V-160 Q-320,-200 -280,-200 Z"/></g>',
 "laptop": '<g fill="none" stroke-width="18" stroke-linejoin="round"><rect x="-240" y="-200" width="480" height="300" rx="20"/><path d="M-330,160 H330 L290,210 H-290 Z"/></g>',
 "cs": '<g fill="none" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"><path d="M-120,-180 L-300,0 L-120,180 M120,-180 L300,0 L120,180 M60,-240 L-60,240"/></g>',
}
SUBJ_ICON = {"PHYSICS": "physics", "CHEMISTRY": "chemistry", "BIOLOGY": "biology", "MATHS": "maths",
             "COMPUTER SCIENCE": "cs", "SAT MATH": "maths", "SAT R&W": "speech"}
LOC = {"igcse": "UAE · ONLINE", "gcse": "UK · ONLINE", "sat": "USA · ONLINE", "ap": "USA · ONLINE",
       "fbise": "PAKISTAN · ONLINE", "net": "PAKISTAN · ONLINE", "pma": "PAKISTAN · ONLINE"}

TPL = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:SG;src:url('{sg}') format('woff2');font-weight:300 700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#0B1F3A;font-family:Inter,sans-serif;color:#fff;position:relative;overflow:hidden}}
.icon{{position:absolute;left:930px;top:560px;width:760px;height:760px;transform:translate(-50%,-50%);opacity:.20}}
.logo{{position:absolute;left:78px;top:78px;width:168px;height:168px}}
.loc{{position:absolute;right:73px;top:137px;height:50px;padding:0 22px;border:2px solid #5B6E8C;border-radius:30px;font-weight:600;font-size:22px;letter-spacing:3px;display:flex;align-items:center}}
.main{{position:absolute;left:72px;top:300px;right:72px}}
.pills{{display:flex;gap:16px;margin-bottom:44px;flex-wrap:wrap}}
.pill{{height:54px;padding:0 24px;border-radius:30px;display:flex;align-items:center;font-weight:600;font-size:22px}}
.p1{{background:{c};color:#0B1F3A;letter-spacing:2px}}
.p2{{border:2px solid #fff;letter-spacing:1.5px}}
h1{{font-family:SG;font-weight:700;font-size:{hs}px;line-height:1.08;letter-spacing:-1px;max-width:900px}}
.sub{{margin-top:36px;font-size:31px;color:#B9C8E8;max-width:880px;line-height:1.3}}
.card{{position:absolute;left:72px;right:72px;top:1020px;height:258px;background:#fff;border-radius:28px;color:#0B1F3A}}
.wa{{position:absolute;left:40px;top:47px;width:80px;height:80px;border-radius:50%;background:#1F9D55;display:flex;align-items:center;justify-content:center}}
.l1{{position:absolute;left:145px;top:38px;font-weight:600;font-size:22px;letter-spacing:2.5px;color:#46546A}}
.l2{{position:absolute;left:145px;top:68px;font-family:SG;font-weight:700;font-size:60px}}
.hr{{position:absolute;left:40px;right:40px;top:159px;border-top:2px solid #E3E7EE}}
.web{{position:absolute;left:40px;top:184px;display:flex;align-items:center;gap:18px;font-weight:700;font-size:31px}}
</style></head><body>
<svg class="icon" viewBox="-380 -380 760 760" stroke="{c}" fill="{c}">{icon}</svg>
<img class="logo" src="data:image/png;base64,{logo}">
<div class="loc">{loc}</div>
<div class="main">
 <div class="pills"><div class="pill p1">{label}</div><div class="pill p2">{tag}</div></div>
 <h1>{title}</h1>
 <div class="sub">{sub}</div>
</div>
<div class="card">
 <div class="wa"><svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2"><path d="M3.5 20.5l1.3-4.2A8.5 8.5 0 1 1 8 19.4z" stroke-linejoin="round"/></svg></div>
 <div class="l1">FREE DEMO CLASS · WHATSAPP 24/7</div>
 <div class="l2">+92 300 9508592</div>
 <div class="hr"></div>
 <div class="web"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#0B1F3A" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2c3 3 3 17 0 20M12 2c-3 3-3 17 0 20"/></svg>www.{link}</div>
</div>
</body></html>"""

def page(prog, tag, title):
    meta = PROGRAMS[prog]
    icon = SUBJ_ICON.get(tag, meta["icon"])
    n = len(title)
    hs = 84 if n <= 34 else 74 if n <= 48 else 66 if n <= 62 else 58
    return TPL.format(sg=SG, logo=LOGO, c=meta["col"], icon=ICON[icon], loc=LOC.get(prog, "ONLINE · WORLDWIDE"),
                      label=html.escape(meta["label"]), tag=html.escape(tag), hs=hs,
                      title=html.escape(title.replace("'", "’")), sub=html.escape(meta["name"]), link=meta["link"])

def main(render=True):
    global SG, LOGO
    items = pool()
    sched = schedule(items)
    posts, rows = [], []
    for i, ((dd, s), (prog, tag, title, body, kind)) in enumerate(sched, 1):
        fn = f"post_{i:03d}.jpg"
        posts.append({"post": i, "date_pkt": dd.isoformat(), "slot": s, "time_pkt": SLOT_TIME[s],
                      "program": prog, "kind": kind, "title": title, "image_url": RAW + fn,
                      "text": compose(i, prog, tag, title, body, kind)})
    out = {"page_company_id": "145487362", "timezone": "Asia/Karachi",
           "slots": SLOT_TIME, "start": "2026-12-06", "end": END.isoformat(), "posts": posts}
    (HERE / "schedule.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    with open(HERE / "LinkedIn_Academy_Posts.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["post", "date_pkt", "time_pkt", "program", "type", "title", "text", "image_url"])
        for p in posts:
            w.writerow([p["post"], p["date_pkt"], p["time_pkt"], PROGRAMS[p["program"]]["label"], p["kind"],
                        p["title"], p["text"], p["image_url"]])
    print(len(posts), "posts;", collections.Counter(p["program"] for p in posts))
    if not render:
        return
    from playwright.sync_api import sync_playwright
    font = Path("/tmp/sgf/package/files/space-grotesk-latin-wght-normal.woff2")
    SG = "data:font/woff2;base64," + base64.b64encode(font.read_bytes()).decode()
    LOGO = base64.b64encode((HERE.parent.parent / "sat-content-kit/XPM_Logo.png").read_bytes()).decode()
    (HERE / "img").mkdir(exist_ok=True)
    tags = {i: tg for i, (_, (_, tg, _, _, _)) in enumerate(sched, 1)}
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for p in posts:
            pg.set_content(page(p["program"], tags[p["post"]], p["title"]))
            pg.evaluate("document.fonts.ready")
            pg.screenshot(path=str(HERE / "img" / f"post_{p['post']:03d}.jpg"), type="jpeg", quality=85)
        br.close()

if __name__ == "__main__":
    main("--no-render" not in sys.argv)
