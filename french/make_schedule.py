import csv
from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from scripts import REELS
from posters import P
PKT=ZoneInfo("Asia/Karachi"); RAW="https://raw.githubusercontent.com/zebester7/xpm-posters/main/french/"; ALT="https://zebester7.github.io/xpm-posters/french/"
END="WhatsApp: +92 300 9508592\nWebsite: https://www.xpmtutors.com/french-tutoring"
PC=[
("Learn French with a live tutor, from home.\n\nOne-to-one or in a small group matched to your level. You speak in every lesson, and your tutor corrects you as you go.","#LearnFrench #FrenchLessons #FrenchTutor #OnlineFrench"),
("Which is your weakest skill in GCSE French: speaking, listening, reading or writing?\n\nThat is where we start. Lessons for AQA and Edexcel, Foundation or Higher tier, planned around your exam date.","#GCSEFrench #GCSE #AQA #Edexcel #UKStudents"),
("Taking French at IGCSE (0520) or O Level (3015)?\n\nOur lessons follow your Cambridge syllabus, with speaking time and correction built in.","#IGCSEFrench #OLevelFrench #CambridgeIGCSE #IGCSE #FrenchTutor"),
("A Level and IB French ask you to explain, argue and discuss, not just translate.\n\nWe tutor Cambridge 9898, AQA and Edexcel A Level, plus IB Language B and ab initio, including practice for the individual oral.","#ALevelFrench #IBFrench #ALevels #IBDP #FrenchTutor"),
("Not sure which DELF level to sit? Start by finding your level, then prepare for that exam.\n\nTutoring for DELF A1 to B2 and DALF C1 and C2, across listening, reading, writing and speaking.","#DELF #DALF #LearnFrench #FrenchExam"),
("Preparing for TEF Canada or TCF Canada?\n\nPractise speaking and writing with feedback, plus listening and reading, at times that fit around your job. We teach French for the test; we do not give immigration advice.","#TEFCanada #TCFCanada #LearnFrench #FrenchForCanada"),
("Parents: French can start with a song.\n\nLive online lessons for children, with songs, games and simple conversation. One-to-one or in small groups.","#FrenchForKids #KidsFrench #LearnFrench #OnlineLessons"),
("Never spoken a word of French? You are exactly who this is for.\n\nLessons for adult beginners, starting from zero, at your own pace. All you need is a laptop, tablet or phone.","#LearnFrench #FrenchForBeginners #AdultLearners #FrenchLessons"),
]
TT=["You are not your age in French. You HAVE it.","Ask to borrow a book here and they'll make you pay.","French makes you do maths to say 99.","This small verb breaks the French past tense rule you learned first.","Stop saying the last letter in French.","This tiny French word can make you sound rude."]
order=["FR1","P1","FR2","P2","FR3","P6","FR4","P3","FR5","P5","FR6","P8","P4","P7"]
R={r["id"]:r for r in REELS}; rows=[]; d0=datetime(2026,12,23,15,20,tzinfo=PKT); md=["# XPM French campaign: every caption and date\n","One item a day at 3:20 PM Pakistan time.\n"]; yt=[]; tk=[]
for i,k in enumerate(order):
    t=d0+timedelta(days=i)
    if k[0]=="F":
        r=R[k]; ty,f,ti,pl="video",k+".mp4",r["title"],"facebook|instagram"
        cap=f"{ti}\n\nDid you pick A, B or C? Comment your answer.\n\nSave this for revision: {r['topic']}, in about 30 seconds.\n\nBook a free trial lesson with XPM Tutors. Live online French, one-to-one or in a small group, from beginner to advanced.\n\n{END}\n\n#LearnFrench #FrenchLessons {r['tags']} #XPMTutors"
        n=int(k[2])-1; y=datetime(2026,12,24,13,0,tzinfo=PKT)+timedelta(days=n)
        yt.append([k,y.strftime("%Y-%m-%d %H:%M"),y.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),ti,f"{ti}.\n\nDid you get it before the countdown ended? Comment your answer.\n\nThis Short covers {r['topic']}. Book a free trial lesson: live online French, one-to-one or in a small group.\n\n{END}\n\n#Shorts #LearnFrench {r['tags'].split()[0]}",f"{r['topic']}, learn French, French lessons, French tutor online, GCSE French, IGCSE French, XPM Tutors",RAW+f])
        tk.append([k,f,(datetime(2027,1,7)+timedelta(days=n)).strftime("%Y-%m-%d"),TT[n]+" #LearnFrench #French #LanguageLearning #FrenchTok"])
    else:
        n=int(k[1]); ty,f,ti,pl="photo",f"xpm-french-{n:02d}.jpg",P[n-1][1],"facebook|instagram|linkedin|google"
        cap=f"{PC[n-1][0]}\n\nThe trial lesson is free, with no payment details needed.\n\n{END}\n\n{PC[n-1][1]} #XPMTutors"
    rows.append([k,ty,t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),t.strftime("%Y-%m-%d %H:%M"),pl,ti,cap,RAW+f,ALT+f])
    md.append(f"## {t:%a %d %b}: {'Reel' if ty=='video' else 'Poster'}, {ti}\n\n*{pl.replace('|',', ').title().replace('Linkedin','LinkedIn')}*\n\n{cap.replace('#','\\#')}\n")
md.append("# YouTube Shorts (1:00 PM Pakistan time)\n"); md+= [f"- {y[1][:10]}: {y[3]}" for y in yt]
md.append("\n# TikTok (5:00 AM Pakistan time, after the practice-package videos end)\n"); md+= [f"- {x[2]}: {x[3].replace('#','\\#')}" for x in tk]
def w(fn,h,rs):
    with open(fn,"w",newline="",encoding="utf-8") as f: c=csv.writer(f); c.writerow(h.split(",")); c.writerows(rs)
w("schedule.csv","id,type,time_utc,time_pkt,platforms,title,caption,media_url,media_url_alt",rows)
w("youtube.csv","id,publish_at_pkt,publish_at_utc,title,description,tags,media_url",yt); w("tiktok.csv","id,file,date,caption",tk)
open("/home/claude/work/XPM French captions and dates.md","w").write("\n".join(md))
print([(r[0],r[3]) for r in rows]); print(max(len(r[6]) for r in rows))
