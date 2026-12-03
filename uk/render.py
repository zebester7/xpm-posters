"""Render XPM UK posters (1080x1350) in the same design as the UAE set."""
import base64, csv, sys, html
from datetime import date, timedelta
from pathlib import Path
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).parent))
from uk_data import POSTERS, caption

HERE = Path(__file__).parent
LOGO = base64.b64encode((HERE.parent / "sat-content-kit/XPM_Logo.png").read_bytes()).decode()
SG = "data:font/ttf;base64," + base64.b64encode((Path.home() / ".fonts/SG.ttf").read_bytes()).decode()

COL = {"physics": "#FFB020", "chemistry": "#2DC5B6", "biology": "#7BD387",
 "maths": "#FF8979", "all": "#8AB4FE"}
LABEL = {"physics": "PHYSICS", "chemistry": "CHEMISTRY", "biology": "BIOLOGY",
         "maths": "MATHS", "all": "ALL SUBJECTS"}

ICON = {
 "physics": '<g fill="none" stroke-width="22"><ellipse cx="0" cy="0" rx="300" ry="115"/><ellipse cx="0" cy="0" rx="300" ry="115" transform="rotate(60)"/><ellipse cx="0" cy="0" rx="300" ry="115" transform="rotate(-60)"/></g><circle r="38" stroke="none"/>',
 "chemistry": '<g fill="none" stroke-width="18" stroke-linejoin="round"><path d="M-70,-260 h140 M-55,-260 v190 L-190,170 q-20,45 30,45 h320 q50,0 30,-45 L55,-70 v-190"/><circle cx="-25" cy="120" r="26"/><circle cx="55" cy="90" r="20"/></g>',
 "biology": '<g fill="none" stroke-width="18"><path d="M-120,-330 C-120,-230 120,-210 120,-110 C120,-10 -120,10 -120,110 C-120,210 120,230 120,330"/><path d="M120,-330 C120,-230 -120,-210 -120,-110 C-120,-10 120,10 120,110 C120,210 -120,230 -120,330"/><path d="M-110,-275 h220 M-110,-165 h220 M-110,55 h220 M-110,165 h220 M-60,-220 h120 M-60,0 h120 M-60,220 h120"/></g>',
 "maths": '<g fill="none" stroke-width="16"><path d="M-260,-300 V300 M-330,180 H330"/><path d="M-200,-250 Q-60,520 120,-250"/><path d="M180,-120 h90 M225,-165 v90"/></g>',
 "all": '<g fill="none" stroke-width="20" stroke-linejoin="round"><path d="M0,-200 L320,-60 L0,80 L-320,-60 Z"/><path d="M-160,10 V150 Q0,240 160,150 V10"/></g>',
}

TPL = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:SG;src:url('{sg}');font-weight:300 700}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#0B1F3A;font-family:Inter,sans-serif;color:#fff;position:relative;overflow:hidden}}
.icon{{position:absolute;left:930px;top:{iy}px;width:760px;height:760px;transform:translate(-50%,-50%);opacity:.22}}
.logo{{position:absolute;left:78px;top:78px;width:168px;height:168px}}
.loc{{position:absolute;right:73px;top:137px;height:50px;padding:0 22px;border:2px solid #5B6E8C;border-radius:30px;font-weight:600;font-size:22px;letter-spacing:3px;display:flex;align-items:center}}
.main{{position:absolute;left:72px;top:296px;right:72px}}
.pills{{display:flex;gap:16px;margin-bottom:40px}}
.pill{{height:54px;padding:0 24px;border-radius:30px;display:flex;align-items:center;font-weight:600;font-size:22px}}
.p1{{background:{c};color:#0B1F3A;letter-spacing:2px}}
.p2{{border:2px solid #fff;letter-spacing:.5px}}
h1{{font-family:SG;font-weight:700;font-size:{hs}px;line-height:1.08;letter-spacing:-1px;max-width:900px}}
.sub{{margin-top:34px;font-size:33px;color:#B9C8E8;max-width:860px;line-height:1.3}}
ul{{list-style:none;margin-top:38px}}
li{{display:flex;align-items:center;font-size:31px;margin-bottom:22px}}
.ck{{width:40px;height:40px;border-radius:50%;background:{c};margin-right:20px;flex:none;display:flex;align-items:center;justify-content:center}}
.card{{position:absolute;left:72px;right:72px;top:1020px;height:258px;background:#fff;border-radius:28px;color:#0B1F3A;padding:0 40px}}
.wa{{position:absolute;left:40px;top:47px;width:80px;height:80px;border-radius:50%;background:#1F9D55;display:flex;align-items:center;justify-content:center}}
.l1{{position:absolute;left:145px;top:38px;font-weight:600;font-size:22px;letter-spacing:2.5px;color:#46546A}}
.l2{{position:absolute;left:145px;top:68px;font-family:SG;font-weight:700;font-size:60px}}
.hr{{position:absolute;left:40px;right:40px;top:159px;border-top:2px solid #E3E7EE}}
.web{{position:absolute;left:40px;top:184px;display:flex;align-items:center;gap:18px;font-weight:700;font-size:31px}}
</style></head><body>
<svg class="icon" viewBox="-380 -380 760 760" stroke="{c}" fill="{c}">{icon}</svg>
<img class="logo" src="data:image/png;base64,{logo}">
<div class="loc">UK · ONLINE</div>
<div class="main">
 <div class="pills"><div class="pill p1">{label}</div><div class="pill p2">{tag}</div></div>
 <h1>{title}</h1>
 <div class="sub">{sub}</div>
 <ul>{bullets}</ul>
</div>
<div class="card">
 <div class="wa"><svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2"><path d="M3.5 20.5l1.3-4.2A8.5 8.5 0 1 1 8 19.4z" stroke-linejoin="round"/></svg></div>
 <div class="l1">WHATSAPP US TO BOOK A CLASS</div>
 <div class="l2">+92 300 9508592</div>
 <div class="hr"></div>
 <div class="web"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#0B1F3A" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2c3 3 3 17 0 20M12 2c-3 3-3 17 0 20"/></svg>www.xpmtutors.com/uk</div>
</div>
</body></html>"""

CHECK = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#0B1F3A" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'

RAW = "https://raw.githubusercontent.com/zebester7/xpm-posters/main/uk/"
JSD = "https://cdn.jsdelivr.net/gh/zebester7/xpm-posters@main/uk/"


def build(i, p):
    subj, tag, title, sub, bullets, _, _ = p
    hs = 84 if len(title) <= 34 else 76
    return TPL.format(sg=SG, c=COL[subj], icon=ICON[subj], logo=LOGO, label=LABEL[subj],
                      tag=html.escape(tag), title=html.escape(title.replace("'","\u2019")), sub=html.escape(sub), hs=hs,
                      iy=560, bullets="".join(f'<li><span class="ck">{CHECK}</span>{html.escape(b)}</li>' for b in bullets))


def main():
    start = date(2026, 12, 4)
    rows = []
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_page(viewport={"width": 1080, "height": 1350})
        for i, p in enumerate(POSTERS, 1):
            nn = f"{i:02d}"
            pg.set_content(build(i, p))
            pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
            pg.screenshot(path=str(HERE / f"xpm-uk-{nn}.jpg"), type="jpeg", quality=92)
            rows.append({"n": nn, "date_uk": (start + timedelta(days=i - 1)).isoformat(),
                         "title": p[2], "media_url": RAW + f"xpm-uk-{nn}.jpg",
                         "media_url_alt": JSD + f"xpm-uk-{nn}.jpg", "caption": caption(p)})
        br.close()
    with open(HERE / "schedule.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader(); w.writerows(rows)
    print(len(rows), "posters")


if __name__ == "__main__":
    main()
