"""Renders the 8 French posters (1080x1350) in the XPM poster design. Usage: python3 posters.py"""
import base64, html, os, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE=Path(__file__).parent
src=(HERE.parent/"uk/render.py").read_text()
TPL=re.search(r'TPL = """(.*?)"""',src,re.S).group(1); CHECK=re.search(r"CHECK = '(.*?)'\n",src).group(1)
LOGO=base64.b64encode((HERE.parent/"sat-content-kit/XPM_Logo.png").read_bytes()).decode()
SG="data:font/woff2;base64,"+base64.b64encode((Path(os.environ["SG_FONT"]).read_bytes() if "SG_FONT" in os.environ else b"")).decode()
C="#C9A7FF"
ICON='<g fill="none" stroke-width="20" stroke-linejoin="round"><path d="M-300,-240 H200 Q250,-240 250,-190 V60 Q250,110 200,110 H-90 L-200,220 V110 H-300 Q-350,110 -350,60 V-190 Q-350,-240 -300,-240 Z"/></g><text x="-50" y="35" font-family="Inter" font-weight="800" font-size="290" text-anchor="middle" stroke="none">é</text>'
P=[ # tag, title, sub, bullets
("Beginner to advanced","Learn French with a live tutor","One-to-one or in a small group, from home.",["Speaking practice in every lesson","Levels A1 to C2, beginners welcome","Free trial lesson, no payment details"]),
("AQA · Edexcel","GCSE French: fix your weakest skill","Foundation or Higher tier.",["Speaking, listening, reading and writing","Grammar and vocabulary by topic","Lessons planned around your exam date"]),
("Cambridge 0520 · 3015","IGCSE and O Level French tutoring","Lessons that follow your Cambridge syllabus.",["IGCSE French 0520","O Level French 3015","Speaking time with correction"]),
("A Level · IB","A Level or IB French? Say more, better","For students who need depth, not just vocabulary.",["Cambridge 9898, AQA and Edexcel","IB Language B and ab initio","Practice for the IB individual oral"]),
("DELF · DALF","Which DELF level are you ready for?","Find your level first. Then prepare for it.",["DELF A1 to B2, DALF C1 and C2","All four skills: listen, read, write, speak","One-to-one or matched by level"]),
("TEF · TCF Canada","Moving to Canada? Prepare your French","Tutoring for the TEF Canada and TCF Canada tests.",["Speaking and writing with feedback","Listening and reading practice","Flexible times around your job"]),
("Kids","French for kids, with songs and games","Live online lessons children can enjoy.",["Songs, games and simple conversation","One-to-one or small groups","Free trial lesson first"]),
("Adults · Beginners","Never spoken a word of French? Good.","Start from zero, at your own pace.",["Real conversation from the start","Flexible scheduling","Use a laptop, tablet or phone"]),
]
if __name__=="__main__":
    t=TPL.replace("UK · ONLINE","LIVE · ONLINE").replace("www.xpmtutors.com/uk","www.xpmtutors.com/french-tutoring").replace("WHATSAPP US TO BOOK A CLASS","WHATSAPP US FOR A FREE TRIAL")
    with sync_playwright() as pw:
        b=pw.chromium.launch(); pg=b.new_page(viewport=dict(width=1080,height=1350))
        for i,(tag,ti,sub,bl) in enumerate(P,1):
            pg.set_content(t.format(sg=SG,c=C,icon=ICON,logo=LOGO,label="FRENCH",tag=html.escape(tag),title=html.escape(ti),sub=html.escape(sub),hs=84 if len(ti)<=34 else 76,iy=560,bullets="".join(f'<li><span class="ck">{CHECK}</span>{html.escape(x)}</li>' for x in bl)))
            pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
            bot=pg.evaluate("document.querySelector('ul').getBoundingClientRect().bottom")
            if bot>1005: print("OVERLAP",i,bot)
            pg.screenshot(path=str(HERE/f"xpm-french-{i:02d}.jpg"),type="jpeg",quality=92)
