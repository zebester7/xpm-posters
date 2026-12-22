import sys,re,base64,csv,datetime,html
from pathlib import Path
from playwright.sync_api import sync_playwright
H=Path(__file__).resolve().parent
src=(H.parent/'uk/render.py').read_text()
ns={}; exec("ICON = {"+src.split("ICON = {",1)[1].split("\n}\n",1)[0]+"\n}",ns)
CHECK=re.search(r"CHECK = '(.*)'",src).group(1)
from data import P,caption
LOGO=base64.b64encode((H.parent/'sat-content-kit/XPM_Logo.png').read_bytes()).decode()
SG=base64.b64encode(Path('/home/claude/fontpkg/package/files/space-grotesk-latin-700-normal.woff2').read_bytes()).decode()
e=html.escape
def page(p,price):
    k,c,ic,pill,tag,t,sub,bl,_,_,_,_=p
    per="a month, per board" if k in("launch","igcse","alevel") else "a month"
    return f"""<meta charset=utf-8><style>@font-face{{font-family:SG;src:url(data:font/woff2;base64,{SG});font-weight:700}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:#0B1F3A;font-family:Inter;color:#fff;position:relative;overflow:hidden}}
.icon{{position:absolute;left:560px;top:190px;width:760px;height:760px;opacity:.18}}.logo{{position:absolute;left:72px;top:64px;width:150px}}
.loc{{position:absolute;right:72px;top:114px;height:50px;padding:0 22px;border:2px solid #5B6E8C;border-radius:30px;font-weight:600;font-size:21px;letter-spacing:2px;display:flex;align-items:center}}
.main{{position:absolute;left:72px;top:254px;right:72px}}.pills{{display:flex;gap:14px;margin-bottom:34px}}.pill{{height:54px;padding:0 22px;border-radius:30px;display:flex;align-items:center;font-weight:600;font-size:22px;white-space:nowrap}}
h1{{font-family:SG;font-size:80px;line-height:1.08;letter-spacing:-1px;max-width:900px;text-wrap:balance}}.sub{{margin-top:26px;font-size:32px;color:#B9C8E8;max-width:830px;line-height:1.35}}
ul{{list-style:none;padding:0;margin-top:34px}}li{{display:flex;align-items:center;font-size:31px;margin-bottom:19px}}.ck{{width:40px;height:40px;border-radius:50%;background:{c};margin-right:20px;display:flex;align-items:center;justify-content:center}}
.card{{position:absolute;left:72px;right:72px;bottom:64px;height:300px;background:#fff;border-radius:28px;color:#0B1F3A;padding:30px 40px}}
.pr{{display:flex;align-items:center;gap:26px}}.pr b{{font-family:SG;font-size:128px;line-height:1.05;letter-spacing:-4px}}.pr div{{font-size:32px;font-weight:700;line-height:1.4}}.pr span{{font-weight:500;color:#46546A;font-size:27px}}
.ft{{border-top:2px solid #E3E7EE;margin-top:16px;padding-top:24px;display:flex;justify-content:space-between;font-size:28px;font-weight:700}}</style>
<svg class=icon viewBox="-380 -380 760 760" stroke="{c}" fill="{c}">{ns['ICON'][ic]}</svg><img class=logo src="data:image/png;base64,{LOGO}"><div class=loc>ONLINE · SELF-STUDY</div>
<div class=main><div class=pills><div class=pill style="background:{c};color:#0B1F3A;letter-spacing:1.5px">{e(pill)}</div><div class=pill style="border:2px solid #fff">{e(tag)}</div></div>
<h1>{e(t)}</h1><div class=sub>{e(sub)}</div><ul>{''.join(f'<li><span class=ck>{CHECK}</span>{e(b)}</li>' for b in bl)}</ul></div>
<div class=card><div class=pr><b>${price}</b><div>{per}<br><span>No automatic renewal</span></div></div><div class=ft><span>xpmtutors.com/practice</span><span>WhatsApp +92 300 9508592</span></div></div>"""
rows=[];d=datetime.date(2026,12,24)
with sync_playwright() as pw:
    b=pw.chromium.launch();g=b.new_page(viewport={'width':1080,'height':1350})
    for i,p in enumerate(P):
        for price in ([15] if p[0]=='sat' else [25]):
            f=f"xpm-digital-{i+1:02d}-{p[0]}{'-15' if price==15 else ''}.jpg"
            g.set_content(page(p,price));g.evaluate('document.fonts.ready');g.wait_for_timeout(150)
            o=g.evaluate("document.querySelector('.card').getBoundingClientRect().top-document.querySelector('.main').getBoundingClientRect().bottom");w=g.evaluate("Math.max(...[...document.querySelectorAll('.pill')].map(x=>x.getBoundingClientRect().right))")
            print(f,'gap',o,'pill right',w)
            g.screenshot(path=str(H/f),type='jpeg',quality=92)
            rows.append(dict(id=f"{i+1:02d}{'-15' if price==15 else ''}",date_pkt=d+datetime.timedelta(i),title=p[5],file=f,caption=caption(p,price)))
    b.close()
with open(H/'posters.csv','w',newline='') as f:
    w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
