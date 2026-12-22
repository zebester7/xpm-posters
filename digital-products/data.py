"""Digital packages (Practice Portal plans). Counts come from xpm2/portal-content, 22 Dec 2026.
key, colour, icon, pill, tag, title, sub, bullets, price, plan id, hook, tags"""
P=[
("launch","#8AB4FE","all","EXAM PREP PACKAGES","Cambridge · Edexcel · AQA · OCR · AP · IB","Your whole exam board for $25",
 "One plan opens every science and maths test we have for your board.",
 ["Every question explained, step by step","Marked the moment you answer","Pay only for the board you study"],25,None,
 "One hour with a private tutor can cost more than this. $25 opens a full month of practice for your whole exam board.",
 "#ExamPrep #IGCSE #GCSE #ALevel #APExams #IBDiploma #OnlineLearning"),
("sat","#FFB020","maths","DIGITAL SAT","Math · Reading & Writing","Find the SAT mistakes you keep making",
 "Practise by skill, see why you missed it, then go again.",
 ["360+ timed tests, 4,800+ questions","50 video lessons with tips and tricks","Every question explained"],25,"sat",
 "Taking test after test won't raise your SAT score if you keep missing the same type of question. The fix is seeing why you missed it.",
 "#SAT #DigitalSAT #SATPrep #SATMath #CollegeBound #HighSchool"),
("igcse","#2DC5B6","chemistry","IGCSE","Cambridge or Edexcel","IGCSE practice, chapter by chapter",
 "Know which chapter is costing you marks before the exam does.",
 ["100 tests in every subject","Sciences, Maths and more","Chapter notes, tips and tricks"],25,"igcse",
 "Which IGCSE chapter would you skip if you could? That's the one to start with.",
 "#IGCSE #CambridgeIGCSE #EdexcelIGCSE #IGCSEPhysics #IGCSEMaths #IGCSEChemistry"),
("ocr","#7BD387","biology","OCR","GCSE · A Level","Revising for OCR? Practise for OCR",
 "Tests arranged by OCR specification topics, not a mix of boards.",
 ["1,000 tests, 12,900 questions","10 GCSE and A Level subjects","Every question explained"],25,"ocr",
 "Revising OCR from another board's questions? You could be practising topics that aren't on your paper.",
 "#OCR #GCSE #ALevel #GCSERevision #ALevelRevision #UKStudents"),
("ap","#FF8979","physics","AP EXAMS","10 science and maths courses","10 AP courses. One $25 plan.",
 "Physics, Chemistry, Biology, Calculus, Precalculus and Statistics.",
 ["1,000 tests, 13,200 questions","Multiple-choice and type-in answers","Every question explained"],25,"ap",
 "Taking more than one AP this year? You don't need a separate prep book for each. All 10 of our AP courses sit in one plan.",
 "#APExams #APPhysics #APCalculus #APChemistry #APBiology #APStatistics"),
("alevel","#FFB020","physics","A LEVEL","Cambridge or Edexcel","A Level topics, one test at a time",
 "Short timed tests for the chapters you keep putting off.",
 ["Physics, Chemistry, Biology","Maths and Further Maths","Chapter notes, tips and tricks"],25,"alevel",
 "Everyone has an A Level chapter they keep putting off. Give it 15 minutes today.",
 "#ALevel #CAIE #Edexcel #ALevelPhysics #ALevelMaths #ALevelChemistry"),
("aqa","#2DC5B6","chemistry","AQA","GCSE · A Level","Turn AQA revision into marks",
 "Stop rereading notes. Answer, check, fix, repeat.",
 ["1,000 tests, 12,900 questions","10 GCSE and A Level subjects","Every question explained"],25,"aqa",
 "Rereading your notes feels like revision, but it won't show you what you'd get wrong. A short test will.",
 "#AQA #GCSE #ALevel #GCSERevision #ALevelRevision #UKStudents"),
("ib","#8AB4FE","maths","IB","Diploma · MYP","IB sciences and maths in one place",
 "Practise topic by topic, for Diploma and MYP.",
 ["700 tests, 9,300 questions","Physics, Chemistry, Biology","Maths AA and Maths AI"],25,"ib",
 "IB leaves you very little free time. Spend it on the topics you actually get wrong.",
 "#IB #IBDiploma #IBMYP #IBMath #IBPhysics #IBChemistry"),
]
LINKS={"sat":["plan=sat"],"igcse":["plan=cambridge-international","plan=pearson-edexcel"],"alevel":["plan=cambridge-international","plan=pearson-edexcel"],
"ocr":["plan=ocr"],"ap":["plan=ap"],"aqa":["plan=aqa"],"ib":["plan=international-baccalaureate"]}
def caption(p,price):
    b="\n".join("✅ "+x for x in p[7])
    if p[0]=="launch": what="💳 $25 a month per exam board, with no automatic renewal"; go="👉 Choose your board: https://www.xpmtutors.com/practice"
    else:
        what=f"💳 ${price} for a month, with no automatic renewal"
        if p[0] in("igcse","alevel"): what=f"💳 ${price} a month for Cambridge or for Edexcel, with no automatic renewal"
        l=LINKS[p[9]]; names=["Cambridge","Edexcel"]
        go="\n".join((f"👉 {names[i]}: " if len(l)>1 else "👉 Get it here: ")+"https://www.xpmtutors.com/signup?"+x for i,x in enumerate(l))
    return f"{p[10]}\n\n{b}\n{what}\n\n{go}\n📲 Questions? WhatsApp +92 300 9508592\n\n#XPMTutors {p[11]}"
