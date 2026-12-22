import csv, json
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo as Z
from scripts import REELS, CTA
PKT=Z("Asia/Karachi")
SLOT={"AU":("Australia/Sydney",18,40),"UK":("Europe/London",17,40),"GU":("Asia/Dubai",19,40),"US":("America/New_York",18,40)}
PLACE={"US":"For SAT students across the USA: New York, Texas, California, Florida, Illinois and beyond.",
"UK":"For GCSE and A Level students across the UK: London, Birmingham, Manchester, Leeds, Glasgow and beyond.",
"AU":"For teaching students across Australia: Sydney, Melbourne, Brisbane, Perth, Adelaide and beyond.",
"GU":"For IGCSE and A Level students across the Gulf: Dubai, Abu Dhabi, Sharjah, Riyadh, Jeddah, Doha, Kuwait and Muscat."}
OFFER={"US":"Message us for a free SAT diagnostic. Live online classes, 1-on-1 or in groups of max 5.",
"UK":"Book a free demo class. Live online GCSE and A Level Maths and Science tutoring.",
"AU":"One-to-one LANTITE tutoring with expert teachers: A$550 per month for 20 one-hour sessions, live online.",
"GU":"Book a free demo class. Live online IGCSE and A Level Maths and Science tutoring."}
HT={"US":"#SAT #DigitalSAT #SATPrep #USA","UK":"#GCSE #ALevels #UKStudents","AU":"#LANTITE #LANTITEPrep #Australia #PreserviceTeachers","GU":"#IGCSE #UAE #Dubai #SaudiArabia #Qatar"}
KW={"US":"SAT prep, digital SAT, SAT 2027, SAT practice question, SAT tutor online","UK":"GCSE revision, GCSE 2027, A level revision, GCSE exam question, online tutor UK","AU":"LANTITE, LANTITE practice test, LANTITE prep 2027, LANTITE numeracy, LANTITE literacy, teaching degree Australia","GU":"IGCSE, IGCSE revision, Cambridge IGCSE, Edexcel IGCSE, IGCSE tutor Dubai, UAE students"}
def cap(r):
    g=r["reg"]; url=CTA[g][3]
    ask="What did you pick? Comment A, B or C before you see the answer." if r["opts"] else "Which step are you on? Comment 1, 2 or 3."
    return f"{r['title']}\n\n{ask}\n\nSave this one for revision: {r['topic']} explained in about 30 seconds.\n\n{OFFER[g]}\n{PLACE[g]}\n\nWhatsApp: +92 300 9508592\nWebsite: https://www.{url}\n\n{HT[g]} {r['tags']} #XPMTutors"
by={r["id"]:r for r in REELS}; rows=[]; d0=datetime(2026,12,23)
for i in range(10):              # odd days AU + UK, even days Gulf + US = 2 a day
    for g in (("AU","UK") if i%2==0 else ("GU","US")):
        r=by[f"{g}{i//2+1}"]; tz,h,m=SLOT[g]; t=(d0+timedelta(days=i)).replace(hour=h,minute=m,tzinfo=Z(tz))
        rows.append((t.astimezone(timezone.utc),r))
rows.sort(key=lambda x:x[0]); base="global-reels/%s.mp4"
with open("schedule.csv","w",newline="") as f:
    w=csv.writer(f); w.writerow("id,market,time_utc,time_local,time_pkt,title,caption,media_url,media_url_alt".split(","))
    for t,r in rows:
        p=base%r["id"]; w.writerow([r["id"],r["reg"],t.strftime("%Y-%m-%dT%H:%M:%SZ"),t.astimezone(Z(SLOT[r["reg"]][0])).strftime("%Y-%m-%d %H:%M"),t.astimezone(PKT).strftime("%Y-%m-%d %H:%M"),r["title"],cap(r),"https://zebester7.github.io/xpm-posters/"+p,"https://raw.githubusercontent.com/zebester7/xpm-posters/main/"+p])
# YouTube rows (merged into youtube-tiktok/queue.csv)
yt=[]
for t,r in rows:
    g=r["reg"]; p=base%r["id"]; url="https://www."+CTA[g][3]
    desc=f"{r['title']}.\n\nDid you get it before the countdown ended? Comment your answer.\n\nThis Short covers {r['topic']} ({r['tag'].title().replace('Sat','SAT').replace('Gcse','GCSE').replace('Igcse','IGCSE').replace('Lantite','LANTITE')}). {OFFER[g]}\n\nWebsite: {url}\nWhatsApp: +92 300 9508592 (https://wa.me/923009508592)\n\n#Shorts {HT[g].split()[0]} {r['tags'].split()[0]}"
    yt.append(dict(id="GR-"+r["id"],title=r["title"],desc=desc,tags=f"{r['topic']}, {KW[g]}, XPM Tutors",path=p))
json.dump(yt,open("/home/claude/work/yt.json","w"),indent=1)
for t,r in rows: print(r["id"],t.astimezone(PKT).strftime("%a %d %b %H:%M PKT"),"|",r["title"],len(r["title"]))
