"""Writes schedule.csv (Facebook, Instagram, LinkedIn) and youtube-tiktok.csv. Approved by Zubair 22 Dec 2026."""
import csv,datetime as dt
from data import P,LINKS,caption
from reels import REELS
RAW="https://raw.githubusercontent.com/zebester7/xpm-posters/main/digital-products/"; ALT="https://cdn.jsdelivr.net/gh/zebester7/xpm-posters@main/digital-products/"
PKT=dt.timezone(dt.timedelta(hours=5)); rows=[]; yt=[]
def row(id,type,plat,t,title,cap,f): rows.append(dict(id=id,type=type,platforms=plat,time_utc=t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),time_pkt=t.strftime("%Y-%m-%d %H:%M"),title=title,caption=cap,media_url=RAW+f,media_url_alt=ALT+f))
for i,p in enumerate(P):
    pr=15 if p[0]=="sat" else 25
    row("DPP-"+p[0],"photo","facebook|linkedin",dt.datetime(2026,12,24+i,21,41,tzinfo=PKT),p[5],caption(p,pr),f"xpm-digital-{i+1:02d}-{p[0]}{'-15' if pr==15 else ''}.jpg")
K={"SAT":"sat","IGCSE":"igcse","OCR":"ocr","AP":"ap","AL":"alevel","AQA":"aqa","IB":"ib"}; D={p[0]:p for p in P}; BY={r["id"]:r for r in REELS}
KW={"SAT":"SAT prep, digital SAT, SAT math, SAT practice test","IGCSE":"IGCSE physics, IGCSE revision, Cambridge IGCSE, Edexcel IGCSE","OCR":"OCR GCSE maths, GCSE maths, GCSE revision, OCR A level","AP":"AP Calculus, AP Calculus AB, AP exams, product rule","AL":"A level physics, A level revision, Edexcel physics, CAIE physics","AQA":"AQA GCSE chemistry, GCSE chemistry, GCSE revision, AQA","IB":"IB maths, IB maths AA, IB diploma, logarithms"}
TT={"SAT":"There is a middle term, and most people forget it. What is b? #SAT #DigitalSAT #SATmath #SATprep","AL":"At the top it stops. So why isn't the acceleration zero? #ALevelPhysics #ALevels #Physics #Revision","OCR":"If you said 7, you're not alone. #GCSEMaths #GCSE #Maths #OCR","IGCSE":"Did you pick doubles? Watch what kelvin does to it. #IGCSE #IGCSEPhysics #Physics #Revision","AQA":"A catalyst makes it faster. So why don't you get more? #GCSEChemistry #GCSE #AQA #Chemistry","AP":"Most people's first answer is wrong here. What was yours? #APCalculus #APCalc #Calculus #APExams","IB":"It looks like log 7. It's something much nicer. #IBMath #IBDP #Logarithms #IB"}
for i,k in enumerate(["SAT","AL","OCR","IGCSE","AQA","AP","IB"]):
    r=BY["DP-"+k]; p=D[K[k]]; pr=15 if k=="SAT" else 25; per=" a month for Cambridge or for Edexcel" if k in("IGCSE","AL") else " for a month"
    offer="\n".join("✅ "+x for x in p[7])+f"\n💳 ${pr}{per}, with no automatic renewal"
    links="\n".join("https://www.xpmtutors.com/signup?"+x for x in LINKS[p[9]]) if len(LINKS[p[9]])==1 else "Cambridge: https://www.xpmtutors.com/signup?plan=cambridge-international\nEdexcel: https://www.xpmtutors.com/signup?plan=pearson-edexcel"
    body=f"{r['title']}\n\nWhat did you pick? Comment A, B or C before you see the answer.\n\n{offer}\n\n👉 {links}\n📲 WhatsApp +92 300 9508592\n\n#XPMTutors {p[11]}"
    row(r["id"],"video","facebook|instagram",dt.datetime(2026,12,24+i,17,41,tzinfo=PKT),r["title"],body,r["id"]+".mp4")
    yt.append(dict(id=r["id"],youtube_publish_pkt=f"2026-12-{24+i} 21:00",youtube_title=r["title"],youtube_description=f"{r['title']}.\n\nDid you get it before the countdown ended? Comment your answer.\n\n{offer}\n\n{links}\nWhatsApp: +92 300 9508592 (https://wa.me/923009508592)\n\n#Shorts "+" ".join(p[11].split()[:2]),youtube_tags=KW[k]+", XPM Tutors",tiktok_publish_pkt=(dt.datetime(2026,12,31)+dt.timedelta(i)).strftime("%Y-%m-%d 05:00"),tiktok_caption=TT[k],file=r["id"]+".mp4"))
rows.sort(key=lambda r:r["time_utc"])
for f,x in(("schedule.csv",rows),("youtube-tiktok.csv",yt)):
    with open(f,"w",newline="") as h: w=csv.DictWriter(h,x[0]);w.writeheader();w.writerows(x)
for r in rows: print(r["time_pkt"],r["id"],r["platforms"])
for y in yt: print(y["id"],y["youtube_publish_pkt"],y["tiktok_publish_pkt"],len(y["youtube_title"]))
