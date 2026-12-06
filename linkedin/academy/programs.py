"""XPM Tutors programs: metadata and program-specific LinkedIn posts.

Each post item: (program_key, tag, title, body)
title = first line of the post and the headline on the image.
"""

WA = "+92 300 9508592"

# key: label (image pill), full name, link, icon, colour, hashtags, eligible slots
PROGRAMS = {
 "academy": dict(label="XPM TUTORS", name="Online tutoring for every stage", link="xpmtutors.com", icon="all", col="#8AB4FE",
   tags="#XPMTutors #OnlineTutoring #Education #Students #Parents", slots="ABCD"),
 "olevel": dict(label="O LEVEL", name="Cambridge O Level · Physics, Chemistry, Maths, Biology, CS", link="xpmtutors.com", icon="all", col="#FFB020",
   tags="#OLevel #Cambridge #CAIE #OnlineTutoring #XPMTutors", slots="DA"),
 "alevel": dict(label="A LEVEL", name="Cambridge & Edexcel A Level · Physics, Chemistry, Maths, Biology, CS", link="xpmtutors.com", icon="all", col="#FF8979",
   tags="#ALevel #Cambridge #Edexcel #OnlineTutoring #XPMTutors", slots="DAB"),
 "igcse": dict(label="IGCSE", name="Cambridge IGCSE & Edexcel International GCSE", link="xpmtutors.com/ae", icon="all", col="#2DC5B6",
   tags="#IGCSE #Edexcel #Cambridge #UAE #XPMTutors", slots="A"),
 "gcse": dict(label="GCSE · UK", name="GCSE & A Level · AQA, Edexcel, OCR", link="xpmtutors.com/uk", icon="all", col="#7BD387",
   tags="#GCSE #ALevel #UKEducation #OnlineTutoring #XPMTutors", slots="AB"),
 "ib": dict(label="IB DIPLOMA", name="IB Maths, Physics & Chemistry · SL and HL", link="xpmtutors.com", icon="maths", col="#C9A7FF",
   tags="#IBDiploma #InternationalBaccalaureate #IBMaths #OnlineTutoring #XPMTutors", slots="ABC"),
 "ap": dict(label="AP", name="AP Physics & AP Calculus", link="xpmtutors.com", icon="physics", col="#FFB020",
   tags="#APExams #APPhysics #APCalculus #CollegeBoard #XPMTutors", slots="BC"),
 "sat": dict(label="SAT · PSAT", name="Digital SAT & PSAT · Math and Reading & Writing", link="xpmtutors.com", icon="maths", col="#8AB4FE",
   tags="#SATPrep #DigitalSAT #CollegeAdmissions #PSAT #XPMTutors", slots="BC"),
 "fbise": dict(label="FEDERAL BOARD", name="FBISE SSC & HSSC · Matric and FSc", link="xpmtutors.com", icon="all", col="#7BD387",
   tags="#FBISE #FederalBoard #Matric #FSc #XPMTutors", slots="D"),
 "net": dict(label="NUST NET", name="NUST Entry Test (NET) preparation", link="xpmtutors.com", icon="maths", col="#FF8979",
   tags="#NUST #NET #EntryTest #Engineering #XPMTutors", slots="D"),
 "pma": dict(label="PMA LONG COURSE", name="PMA Long Course written test coaching", link="xpmtutors.com", icon="all", col="#FFB020",
   tags="#PMA #PakistanArmy #PMALongCourse #TestPreparation #XPMTutors", slots="D"),
 "unicalc": dict(label="UNIVERSITY", name="University Calculus · one-to-one", link="xpmtutors.com", icon="maths", col="#C9A7FF",
   tags="#Calculus #UniversityMaths #Engineering #STEM #XPMTutors", slots="BC"),
 "gp": dict(label="GLOBAL PERSPECTIVES", name="O Level & IGCSE Global Perspectives · Individual Report", link="xpmtutors.com", icon="globe", col="#2DC5B6",
   tags="#GlobalPerspectives #OLevel #IGCSE #Research #XPMTutors", slots="DA"),
 "junior": dict(label="GRADES 1-8", name="Maths, English & Science · one-to-one", link="xpmtutors.com", icon="all", col="#7BD387",
   tags="#PrimaryEducation #KidsLearning #OnlineTutoring #Parents #XPMTutors", slots="DA"),
 "quran": dict(label="QURAN", name="Quran reading & Tajweed · one-to-one online", link="xpmtutors.com", icon="book", col="#7BD387",
   tags="#Quran #Tajweed #OnlineQuranClasses #IslamicEducation #XPMTutors", slots="DAB"),
 "french": dict(label="FRENCH", name="French lessons · beginners to school exams", link="xpmtutors.com", icon="speech", col="#8AB4FE",
   tags="#LearnFrench #French #LanguageLearning #OnlineClasses #XPMTutors", slots="AB"),
 "portal": dict(label="PRACTICE PORTAL", name="Chapter-wise tests, past papers & instant marking", link="xpmtutors.com", icon="laptop", col="#FF8979",
   tags="#PracticeTests #PastPapers #ExamPrep #EdTech #XPMTutors", slots="ABCD"),
 "tutors": dict(label="CAREERS", name="Teach with XPM Tutors", link="xpmtutors.com", icon="all", col="#C9A7FF",
   tags="#TutorJobs #Teaching #Hiring #OnlineTeaching #XPMTutors", slots="DA"),
}

P = []  # program posts
def add(prog, tag, title, body):
    P.append((prog, tag, title, body))

# ---------------------------------------------------------------- ACADEMY
add("academy", "INTRODUCING", "Meet XPM Tutors: one academy, every stage of school",
"""For the last few weeks this page has been mostly about the SAT. Time for a proper introduction.

XPM Tutors is an online academy with 12 years of proven experience in teaching. We teach live, online, to students in Pakistan, the UK, the UAE, the US and more than 20 countries.

What we teach:
Grades 1-8 Maths, English and Science
O Level, IGCSE and GCSE
A Level (Cambridge and Edexcel), IB and AP
SAT and PSAT
Federal Board SSC and HSSC
NUST NET and PMA Long Course tests
University Calculus, Quran, French and Global Perspectives

Over the coming months we will introduce each program here, one by one, with the tips our tutors actually use in class.""")

add("academy", "HOW WE TEACH", "Three things every XPM lesson has in common",
"""Whatever the subject or level, every class at XPM Tutors is built on three rules.

1) Live, not recorded. A real tutor, a real whiteboard, and questions answered on the spot.
2) Small or one-to-one. Groups stay small so every student is noticed, and private lessons are available for any subject.
3) Support between lessons. Students can message their tutor on WhatsApp, 24/7, when they get stuck on homework at 11 pm.

That combination is what 12 years of teaching taught us works.""")

add("academy", "FREE DEMO", "Why our first class is always free",
"""Parents should not have to pay to find out whether a tutor is a good fit.

So every program at XPM Tutors starts with a free demo class. The student meets the tutor, works through a real topic, and you see exactly how we teach before deciding anything.

After the demo we share what we noticed: strong areas, gaps, and a suggested plan. No pressure, no long contract.""")

add("academy", "24/7 SUPPORT", "Homework doubt at midnight? Message your tutor.",
"""Most learning problems don't appear during the lesson. They appear two days later, alone, on question 7.

That's why every XPM Tutors student gets WhatsApp access to their tutor, 24/7. Send a photo of the question, get a hint or a worked step back, and keep going instead of giving up.

It is a small thing that saves a lot of lost evenings.""")

add("academy", "ONE-TO-ONE OR GROUP?", "One-to-one or small group? How to choose",
"""Parents ask us this every week. Our honest answer:

Choose one-to-one if the student has big gaps, needs to move at their own pace, has an exam very soon, or is shy about asking questions in front of others.

Choose a small group if the student is roughly on track, learns well from hearing other students' questions, and wants a lower monthly cost.

Not sure? The free demo class usually makes the answer obvious, and you can switch later.""")

add("academy", "WORLDWIDE", "Students in 20+ countries, one timetable that works",
"""Our students log in from Islamabad, London, Dubai, New York, Riyadh, Toronto and many places in between.

Teaching across time zones means we schedule around the student, not the other way round: early mornings for the Gulf, after-school slots for the UK, evenings and weekends for the US.

If you are outside Pakistan and wondering whether online tutoring from us works in your time zone, it almost certainly does. Ask us.""")

add("academy", "12 YEARS", "What 12 years of teaching has taught us",
"""A few lessons that hold true across every board and every level:

Most "weak" students have three or four specific gaps, not a weak brain.
Past papers matter more than any textbook in the final months.
Confidence follows competence. Fix the topic and the anxiety usually fades.
Parents who get regular, honest updates make better decisions.

Every program at XPM Tutors is built around these.""")

add("academy", "PARENT UPDATES", "You should never have to guess how your child is doing",
"""At XPM Tutors, parents get regular updates on what was covered, what the student found difficult, and what comes next.

If a test goes badly, you hear it from us, along with the plan to fix it. If homework isn't being done, you hear that too.

Tuition only works when the student, the tutor and the parent are looking at the same picture.""")

add("academy", "ALL BOARDS", "Cambridge, Edexcel, AQA, OCR, IB, AP, FBISE: we teach them all",
"""Different boards ask the same physics in very different ways. An Edexcel mark scheme rewards different wording than a Cambridge one; an IB paper looks nothing like a Federal Board paper.

Our tutors teach to the board the student is actually sitting, using that board's past papers, mark schemes and command words.

Tell us your board and subject, and we'll match you with a tutor who knows it.""")

add("academy", "HOW TO START", "Starting with XPM Tutors takes three messages",
"""1) WhatsApp us your child's level, board, subjects and time zone.
2) We book a free demo class with a matched tutor.
3) After the demo, you choose one-to-one or group and a schedule that fits.

That's it. Most students start within the same week.""")

add("academy", "OUR TUTORS", "How we choose the tutors who teach your child",
"""Subject knowledge is the minimum. We also look for three things:

Can they explain one idea in three different ways?
Do they know the board's past papers and mark schemes well?
Do students leave their demo lesson wanting to come back?

Tutors' documents are verified, and every tutor is reviewed on student progress, not just hours taught.""")

add("academy", "WEEKENDS", "Weekend classes for busy school weeks",
"""Between school, homework, sports and family, weekdays fill up fast.

Many of our students take their classes on Saturday and Sunday, with WhatsApp support during the week for anything that comes up.

We run weekday and weekend timings across all programs. Tell us what works for your family.""")

add("academy", "PROGRESS", "What progress actually looks like in the first month",
"""Parents sometimes expect grades to jump in week two. Real progress usually looks like this:

Week 1: the tutor finds the actual gaps.
Week 2: the first gap closes; homework gets easier.
Week 3: the student starts asking better questions.
Week 4: timed practice shows fewer silly mistakes.

Grades follow, typically at the next test or mock. We tell you honestly where things stand at each step.""")

# ---------------------------------------------------------------- O LEVEL
add("olevel", "PROGRAM", "O Level tutoring at XPM Tutors",
"""We teach Cambridge O Level Physics, Chemistry, Mathematics, Biology and Computer Science, live and online.

Lessons follow the current syllabus topic by topic, then move into topical past papers and full timed papers before the exams. Students get WhatsApp support 24/7 between classes.

Available one-to-one or in small groups, for students in Pakistan, the Gulf and beyond.""")
add("olevel", "WHO IT'S FOR", "Is O Level tuition right for your child?",
"""It usually helps most when:

marks in one or two sciences are dropping while others are fine,
the student understands lessons but loses marks in written answers,
or Paper 2 / theory questions take too long to finish.

Each of these has a specific fix, and a good tutor can usually spot which one in a single lesson.""")
add("olevel", "EXAM SEASON", "O Level May/June: what the next few months should look like",
"""A simple plan for O Level candidates sitting in May/June:

December to January: finish the syllabus and close weak topics.
February: topical past papers, chapter by chapter.
March to April: full timed papers, marked strictly against the mark scheme.
Final weeks: error log review and the topics that keep costing marks.

If your child is behind this plan, now is the time to catch up, not April.""")
add("olevel", "MISTAKE", "The O Level mistake that costs a grade: not reading mark schemes",
"""Many O Level students know the science but lose marks because they don't write what the examiner is looking for.

Mark schemes show the exact keywords that earn each mark. Reading a few dozen of them changes how a student writes answers.

In our classes, every past paper is marked against the official scheme, and students learn the phrases that score.""")
add("olevel", "PAPER 1", "O Level multiple choice: 4 habits that add marks",
"""1) Cover the options and answer the question in your head first.
2) Eliminate the clearly wrong options before choosing.
3) Watch for "NOT" and "LEAST" in the stem.
4) Don't change an answer unless you find a real reason.

Small habits, but across 40 questions they add up.""")
add("olevel", "COMPUTER SCIENCE", "O Level Computer Science: the paper students underestimate",
"""Many students assume Computer Science is easy marks, then meet the programming and pseudocode questions.

What helps most: writing pseudocode by hand regularly, dry-running algorithms with trace tables, and practising the theory definitions word for word.

Our CS tutors teach both the theory paper and the problem-solving paper, with real past-paper practice.""")

# ---------------------------------------------------------------- A LEVEL
add("alevel", "PROGRAM", "A Level tutoring: Cambridge and Edexcel",
"""A Level is where many strong O Level students hit their first real wall. The jump in depth is big, and the pace doesn't wait.

XPM Tutors teaches A Level Physics, Chemistry, Mathematics (Pure, Mechanics, Statistics), Biology and Computer Science for Cambridge (CAIE) and Pearson Edexcel International A Level.

One-to-one or small group, live online, with 24/7 WhatsApp support.""")
add("alevel", "AS TO A2", "The AS to A2 jump: why grades dip and how to stop it",
"""Grades often dip in the second year for one reason: A2 assumes AS is solid.

Circular motion needs AS mechanics. Electrochemistry needs AS redox. Further calculus needs AS differentiation to be automatic.

Before pushing into new A2 topics, our tutors check the AS foundations underneath them. It saves months.""")
add("alevel", "MATHS", "A Level Maths: Pure, Mechanics or Statistics, we teach all three",
"""Students often struggle with only one strand. Pure feels fine; Mechanics feels impossible. Or the reverse.

We teach each strand separately, so the student only spends time where they are losing marks. Cambridge 9709 and Edexcel IAL modules are both covered.""")
add("alevel", "PRACTICALS", "A Level Physics and Chemistry: don't ignore the practical paper",
"""The practical and planning papers carry real marks, and they reward a skill most students never practise: handling data.

Tables with units in the headers, consistent significant figures, best-fit lines, gradients from large triangles, uncertainties. All learnable, all predictable.

Our tutors run dedicated sessions on practical skills, not just theory.""")
add("alevel", "UNIVERSITY", "Aiming for engineering or medicine? Your A Levels are the real application",
"""Offers depend on grades, and the subjects that matter most for engineering and medicine (Maths, Physics, Chemistry, Biology) are the ones where students most often drop a grade.

Starting support early in Year 12 is far easier than repairing a predicted grade in Year 13.""")
add("alevel", "EDEXCEL IAL", "Edexcel International A Level: module by module",
"""Edexcel IAL is modular, which is great news: you can sit units in different series and resit to improve.

It also means planning matters. Which units in January? Which in May/June? Our tutors help students plan the order and prepare unit by unit.""")

# ---------------------------------------------------------------- IGCSE (UAE)
add("igcse", "PROGRAM", "IGCSE tutoring for students in the UAE",
"""XPM Tutors teaches Cambridge IGCSE and Pearson Edexcel International GCSE Physics, Chemistry, Mathematics and Biology to students across the UAE.

Live online classes after school, timed for the Gulf, with 24/7 WhatsApp support and a free demo class to start.

UAE page: xpmtutors.com/ae""")
add("igcse", "CORE OR EXTENDED?", "IGCSE Core or Extended: which one should you sit?",
"""Core caps the grade (C/grade 4 on the 9-1 scale), Extended opens the full range up to A*/9.

If a student is currently borderline, the decision deserves a real look at their recent work, not a guess. A few months of focused tuition often makes Extended realistic.""")
add("igcse", "CAMBRIDGE VS EDEXCEL", "Cambridge IGCSE vs Edexcel International GCSE: what's different?",
"""The content overlaps a lot. The papers don't.

Question styles, mark scheme wording and paper structure differ, so practising with the wrong board's papers gives a false picture.

Our tutors teach to the board your school has entered you for, using its own past papers.""")
add("igcse", "AFTER SCHOOL", "Online classes that fit a UAE school day",
"""School ends, the commute in Dubai or Abu Dhabi takes its time, and evenings are short.

Our UAE classes run in late-afternoon and evening slots, with weekend options. No travel, and lessons can be recorded for revision.""")
add("igcse", "MATHS", "IGCSE Maths: the topics that decide the A*",
"""Across years of past papers, the same topics separate A from A*: functions, vectors, circle theorems, probability with conditions, and harder algebra like rearranging and algebraic fractions.

If those feel shaky, that's where tuition time goes first.""")
add("igcse", "SCIENCES", "IGCSE Sciences: why 'I understand it' isn't enough",
"""Students can understand a lesson and still score 60%. The gap is usually written explanation: keywords, logical steps, and answering what the command word asks.

We train that directly: one concept, one question, one marked answer at a time.""")

# ---------------------------------------------------------------- GCSE (UK)
add("gcse", "PROGRAM", "GCSE and A Level tutoring for UK students",
"""XPM Tutors teaches GCSE and A Level Maths, Physics, Chemistry and Biology to students across the UK, for AQA, Edexcel and OCR.

Live online lessons after school or at weekends, one-to-one or in small groups, with WhatsApp support between sessions.

UK page: xpmtutors.com/uk""")
add("gcse", "TIERS", "Foundation or Higher tier: a decision worth getting right",
"""Foundation caps at grade 5; Higher opens grades up to 9 but has a lower floor.

Students on the 4/5 borderline often get moved to Foundation as a safety net. With the right support, many can sit Higher and aim for a 6 or 7. That conversation is worth having with the school early.""")
add("gcse", "MOCKS", "GCSE mocks: what to do with the results",
"""Mock results are information, not a verdict.

Go through every lost mark and sort it: didn't know it, misread the question, ran out of time, or careless slip. Each category has a different fix.

We do this analysis with every student after mocks, then build the plan for summer around it.""")
add("gcse", "COMBINED SCIENCE", "Combined Science or Triple? What it means for your child",
"""Combined (Trilogy) gives two GCSEs across biology, chemistry and physics; Triple gives three separate GCSEs with more content.

Both are good routes. Triple suits students who want science A Levels, but Combined students can still take science A Levels. We tutor both.""")
add("gcse", "MATHS", "GCSE Maths: the grade 4 that opens doors",
"""A grade 4 in GCSE Maths is a requirement for so many next steps, and students who miss it usually have to keep studying maths.

The good news: grade 4 topics are predictable and very teachable. Focused practice on number, ratio, basic algebra and geometry moves students over the line.""")
add("gcse", "UK TIMES", "After-school and weekend slots on UK time",
"""We are online, but our UK timetable is built around UK school days: after-school slots, evening sessions and weekend mornings, all in GMT.

Free demo class first, so you can judge the teaching before committing.""")

# ---------------------------------------------------------------- IB
add("ib", "PROGRAM", "IB Diploma tutoring: Maths, Physics and Chemistry",
"""XPM Tutors supports IB Diploma students in Maths (Analysis and Approaches, Applications and Interpretation), Physics and Chemistry, at SL and HL.

We cover the exam papers and help students plan their Internal Assessment properly (the thinking and structure are the student's own; we coach the method).""")
add("ib", "AA OR AI?", "IB Maths: AA or AI?",
"""Analysis and Approaches is more algebraic and abstract; Applications and Interpretation is more about modelling, statistics and technology.

University course requirements matter here: some engineering, physics and economics courses ask for AA HL. Check before choosing.""")
add("ib", "INTERNAL ASSESSMENT", "IB Internal Assessment: start with a narrow question",
"""The most common IA problem is a research question that is far too broad.

"How does temperature affect reactions?" is a topic. "How does temperature affect the rate of decomposition of hydrogen peroxide catalysed by manganese(IV) oxide?" is a question you can actually investigate.

Narrow first, then plan the data.""")
add("ib", "HL", "IB HL students: Paper 3 deserves its own practice",
"""HL Maths and science students often prepare for Papers 1 and 2 and leave Paper 3 to chance. Its extended, unfamiliar problems reward a calm, step-by-step approach that has to be practised.

We set Paper 3-style problems regularly, not just in the last month.""")
add("ib", "MAY EXAMS", "IB May session: a realistic plan from now",
"""Finish teaching new content first, then switch to past papers by paper type, then full timed sets. Keep IA deadlines separate from exam revision so neither suffers.

If your plan has no dates on it yet, that's the first job.""")

# ---------------------------------------------------------------- AP
add("ap", "PROGRAM", "AP Physics and AP Calculus tutoring",
"""XPM Tutors teaches AP Physics 1, AP Physics C (Mechanics and Electricity & Magnetism) and AP Calculus AB and BC, live online on US time.

Private 1-on-1 sessions focus on the concepts and the free-response questions where most points are lost.""")
add("ap", "FRQ", "AP free-response: show the setup, not just the answer",
"""On AP Physics and Calculus FRQs, graders award points for the setup: the equation you start from, the substitution, the units, the justification.

A correct final number with no setup can score almost nothing. Write the reasoning every time.""")
add("ap", "AB OR BC", "AP Calculus AB or BC?",
"""BC covers everything in AB plus series, parametric and polar curves, and more integration techniques. BC students also receive an AB subscore.

If a student is strong in algebra and pre-calculus, BC is often worth it. If not, a strong AB score is better than a weak BC one.""")
add("ap", "PHYSICS C", "AP Physics C uses calculus. Make sure your calculus is ready.",
"""Physics C Mechanics expects students to differentiate and integrate in the middle of physics problems: variable forces, work integrals, differential equations for drag.

Students taking Calculus at the same time sometimes meet techniques in Physics before Math. We bridge that gap in lessons.""")
add("ap", "MAY", "AP exams are in May. Here's when to start practising.",
"""By late February, most of the course should be taught. March and April are for full free-response practice under time and reviewing the scoring guidelines.

Starting focused prep in winter makes spring far calmer.""")

# ---------------------------------------------------------------- SAT
add("sat", "PROGRAM", "SAT & PSAT prep at XPM Tutors",
"""SAT and PSAT preparation is one of our programs, for students in the US and around the world.

Small groups of at most five students, or private 1-on-1 sessions, covering Digital SAT Math and Reading & Writing topic by topic. Plus a practice portal with tests, tips and Desmos tricks, and 24/7 WhatsApp support.""")
add("sat", "GROUP SIZE", "Why our SAT groups stop at five students",
"""Five is the largest group where a tutor can still track every student's mistakes, session by session. Beyond that, quieter students stop asking questions.

At five, each student's weekly practice reflects their own error patterns, and students still learn from each other's questions.""")
add("sat", "DIGITAL SAT", "The Digital SAT in one minute",
"""Two sections: Reading & Writing, then Math. Each has two modules, and the second module adapts to how you did on the first.

It's shorter than the old paper test, calculators are allowed throughout Math, and there's a built-in Desmos graphing calculator. Strategy has changed accordingly.""")
add("sat", "PSAT", "Why the PSAT matters more than students think",
"""The PSAT/NMSQT in junior year is the qualifying test for National Merit recognition, and it's the best rehearsal for the real SAT.

Preparing in sophomore year means junior year starts with confidence.""")
add("sat", "PLANS", "Group or 1-on-1 SAT prep? Here's how we decide",
"""Groups (max five) suit students who are roughly on track and want structure and lower cost. Private 1-on-1 suits students with a specific target score, a test date soon, or large gaps in one section.

The free demo class shows which fits.""")

# ---------------------------------------------------------------- FBISE
add("fbise", "PROGRAM", "Federal Board SSC and HSSC tutoring",
"""XPM Tutors teaches Federal Board (FBISE) students in SSC (Matric) and HSSC (FSc): Physics, Chemistry, Mathematics, Biology, Computer Science, English and Pakistan Studies.

Lessons focus on understanding concepts, solved numericals and the paper pattern, with practice tests on our portal.""")
add("fbise", "UNDERSTANDING", "Federal Board papers reward understanding, not rote",
"""FBISE papers increasingly test understanding of each learning outcome (SLO), not memorised paragraphs. Questions are often worded in unfamiliar ways.

Students who understand the concept can handle a new wording; students who only memorised can't. That's how we teach.""")
add("fbise", "NUMERICALS", "FSc Physics numericals: a five-line method",
"""1) List the givens with units.
2) Write what is required.
3) Write the formula.
4) Substitute with units.
5) Box the answer with the correct unit.

Examiners reward this structure, and it catches unit mistakes before they cost you.""")
add("fbise", "ANNUAL EXAMS", "Annual exams are closer than they look",
"""SSC and HSSC annual exams come in spring. With school tests, mocks and send-ups in between, the free time left for proper revision is shorter than most students think.

A chapter-wise plan made now beats a panic in March.""")
add("fbise", "MCQs", "The MCQ section: fast marks or fast losses",
"""Section A rewards careful reading. Most lost MCQ marks come from misreading, not from not knowing.

Practise MCQs chapter by chapter, under time, and review every wrong answer: was it knowledge or reading?""")
add("fbise", "MATRIC TO FSc", "Moving from Matric to FSc? The jump is real.",
"""FSc Physics and Maths go much deeper than Matric, and the pace is faster. Students who coasted in Matric often struggle in the first months.

A few weeks of bridging on vectors, functions and basic calculus makes the start much smoother.""")

# ---------------------------------------------------------------- NET
add("net", "PROGRAM", "NUST Entry Test (NET) preparation",
"""XPM Tutors coaches students for the NUST Entry Test (NET) for engineering and computing: Mathematics, Physics, Chemistry or Computer Science, and English.

Concepts first, then timed MCQ practice in the computer-based format, with full mock tests before your series.""")
add("net", "WEIGHTAGE", "In NET Engineering, maths and physics carry the most weight",
"""The biggest share of the paper is mathematics, followed by physics. That's where preparation time should go first.

Fast, accurate algebra, trigonometry and calculus from FSc are the foundation. Speed comes from practice, not from tricks.""")
add("net", "SPEED", "NET is a speed test as much as a knowledge test",
"""Many students know enough to score well and still run out of time.

Train with a timer from week one. Learn when to skip a question and come back. Practise on screen, because the real test is computer-based.""")
add("net", "SERIES", "NET has several series. Plan which one you're aiming for.",
"""NUST runs the NET in multiple series through the year. Choosing a target series lets you work backwards: syllabus revision, MCQ practice, then mocks.

Students who plan this way usually arrive calmer and better prepared.""")
add("net", "ENGLISH", "Don't skip NET English",
"""English is the section students prepare least, yet it's marks that come quickly with practice: vocabulary, analogies, sentence correction and comprehension.

Twenty minutes a day for a few weeks makes a real difference.""")

# ---------------------------------------------------------------- PMA
add("pma", "PROGRAM", "PMA Long Course: written test coaching",
"""XPM Tutors coaches candidates for the PMA Long Course initial written tests: verbal and non-verbal intelligence tests and the academic test.

Focused practice, timed mock tests and clear explanations of every question type, so nothing on test day is a surprise.""")
add("pma", "INTELLIGENCE TESTS", "Intelligence tests can be practised",
"""Many candidates think verbal and non-verbal intelligence tests can't be prepared for. They can.

Series, analogies, odd-one-out, pattern completion and coding-decoding follow recognisable types. Familiarity and timed practice raise both speed and accuracy.""")
add("pma", "ACADEMIC TEST", "The academic test: back to basics",
"""The academic portion checks fundamentals: English, maths and general knowledge at school level.

Candidates who have been out of school for a while often just need structured revision of basics they once knew well.""")
add("pma", "TIME", "Speed and accuracy under pressure",
"""Initial tests are tightly timed. Practising full sections against the clock, then reviewing errors, is the most reliable way to improve.

Our sessions end with timed sets every time.""")

# ---------------------------------------------------------------- UNI CALCULUS
add("unicalc", "PROGRAM", "University Calculus, one-to-one",
"""First-year calculus is a gatekeeper course for engineering, physics, economics and computer science.

XPM Tutors offers one-to-one University Calculus support: limits, differentiation, integration techniques, sequences and series, and multivariable calculus, matched to your course and textbook.""")
add("unicalc", "LIMITS", "Calculus starts with limits. Don't rush them.",
"""Many students skip through limits to get to "real" calculus, then struggle with continuity, derivatives from first principles, and series.

A solid feel for limits makes the rest of the course make sense.""")
add("unicalc", "INTEGRATION", "Integration techniques: how to choose the right one",
"""A quick decision order: is it a standard integral? Is there a function and its derivative (substitution)? A product of different types (by parts)? A rational function (partial fractions)? Square roots of quadratics (trig substitution)?

Practise the choice, not just the method.""")
add("unicalc", "SERIES", "Sequences and series: the topic that ends many calculus grades",
"""Convergence tests feel like a long list of rules. They're easier as a flowchart: divergence test first, then compare, ratio, root, integral, alternating series.

We build that flowchart with students, then drill it.""")

# ---------------------------------------------------------------- GP
add("gp", "PROGRAM", "Global Perspectives Individual Report: coaching that builds skills",
"""The Individual Report is the student's own research, and that's how it should stay.

What we do: help students choose a focused global question, find and evaluate sources, structure perspectives (global, national, local), and reflect clearly. Students write; we coach the method, the way a good teacher would.""")
add("gp", "QUESTION", "A good IR starts with a good question",
""""Climate change" is a topic. "Should Pakistan prioritise solar energy over new coal plants?" is a question with perspectives, evidence and a conclusion to reach.

Spend time on the question. Everything else gets easier.""")
add("gp", "SOURCES", "Evaluating sources: the skill examiners look for",
"""Don't just quote a source; judge it. Who wrote it? What's their expertise or bias? How recent is it? Is the evidence data, opinion or anecdote?

One well-evaluated source beats three quoted without comment.""")
add("gp", "PERSPECTIVES", "Global, national, local: show all three perspectives",
"""Strong reports show how an issue looks from different viewpoints and different scales, then compare them fairly before reaching a supported conclusion.

Balance is the point.""")

# ---------------------------------------------------------------- JUNIOR
add("junior", "PROGRAM", "Grades 1 to 8: building strong foundations early",
"""XPM Tutors teaches Maths, English and Science to children in Grades 1-8, one-to-one and online.

Short, focused lessons that build reading, number sense and curiosity, matched to the child's school curriculum. Parents get regular updates.""")
add("junior", "TIMES TABLES", "Times tables: still worth mastering in 2026",
"""Quick recall of multiplication facts frees a child's attention for the actual problem in fractions, division, ratio and algebra later on.

Ten minutes a day, little and often, works better than one long session a week.""")
add("junior", "READING", "Reading comprehension is the skill behind every subject",
"""Maths word problems, science questions and history all depend on reading carefully.

Ask your child to explain a paragraph in their own words after reading it. It's simple and powerful.""")
add("junior", "CONFIDENCE", "A child who says 'I'm bad at maths' usually has one gap",
"""Often it's place value, fractions or times tables, and everything after it feels hard.

Find that gap, fix it gently, and the confidence comes back. One-to-one lessons make that possible.""")
add("junior", "SCIENCE", "Keep science curious at home",
"""Ask "why" questions at home: why does ice float? Why do plants lean toward the window? Simple at-home experiments make school science click.

Our science lessons use the same approach: question first, explanation second.""")

# ---------------------------------------------------------------- QURAN
add("quran", "PROGRAM", "Online Quran classes with Tajweed",
"""XPM Tutors offers one-to-one online Quran lessons: Qaida for beginners, Nazra (reading) and Tajweed, for children and adults.

Flexible timings for families in Pakistan, the UK, the Gulf, North America and beyond.""")
add("quran", "TAJWEED", "Why Tajweed is worth learning properly",
"""Tajweed helps every letter get its right and every sound its proper place. Learning it early, with a teacher who listens and corrects, builds habits that last.""")
add("quran", "ABROAD", "Quran lessons for families living abroad",
"""Families overseas often struggle to find a teacher nearby at a convenient time. Online one-to-one lessons solve both, with timings that fit school and work.""")
add("quran", "CHILDREN", "Short, regular lessons work best for children",
"""Daily or near-daily short lessons, with steady revision of what was learned, help children progress steadily and keep their enthusiasm.""")

# ---------------------------------------------------------------- FRENCH
add("french", "PROGRAM", "French lessons online",
"""XPM Tutors offers French lessons for beginners, school students (including IGCSE and O Level French) and adults who want to speak with confidence.

Live one-to-one lessons covering speaking, listening, reading and writing.""")
add("french", "SPEAKING", "Speak from the first lesson",
"""Many learners study French for years and still freeze when speaking. Our lessons include speaking from day one: short dialogues, real situations, gentle correction.""")
add("french", "SCHOOL FRENCH", "IGCSE and O Level French: the speaking exam can be prepared",
"""The speaking test follows predictable topics. Preparing answers on those topics, then practising them aloud with a tutor, turns a stressful exam into a familiar one.""")

# ---------------------------------------------------------------- PORTAL
add("portal", "PROGRAM", "The XPM Practice Portal",
"""Our practice portal at xpmtutors.com has chapter-wise online tests in science and maths, instant marking, notes, past papers and a readiness dashboard that shows which chapters are exam-ready.

It covers Cambridge, Edexcel, AQA, OCR, IB, AP, Federal Board and SAT, and it's included with our live classes.""")
add("portal", "INSTANT MARKING", "Instant marking changes how students practise",
"""Waiting a week for a test to be marked kills momentum. On the portal, students see their score and mistakes immediately, then retry while the topic is fresh.""")
add("portal", "DASHBOARD", "Know which chapters are exam-ready",
"""The readiness dashboard shows, chapter by chapter, where a student is scoring well and where they aren't. Revision time goes where it's actually needed.""")
add("portal", "PAST PAPERS", "Topical past papers, all in one place",
"""Practising past-paper questions sorted by topic is one of the most efficient ways to revise. The portal groups them so students can finish a topic thoroughly before moving on.""")
add("portal", "SYLLABUS TRACKER", "Track the syllabus, point by point",
"""The syllabus tracker lists each learning point so students can mark what's done and what's left. No more "I think I've covered everything".""")

# ---------------------------------------------------------------- TUTORS
add("tutors", "WE'RE HIRING", "Teach with XPM Tutors",
"""We're growing and looking for tutors in Physics, Chemistry, Maths, Biology, Computer Science, English and more, at O Level, IGCSE, A Level, IB, AP and SAT.

If you know your board's past papers well and enjoy explaining things clearly, register through "Become a Tutor" on xpmtutors.com.""")
add("tutors", "WHAT WE LOOK FOR", "What makes a great online tutor",
"""Clear explanations, patience, deep familiarity with mark schemes, and the ability to notice what a student doesn't say. Those matter more than any single qualification.""")
add("tutors", "FLEXIBLE", "Flexible online teaching from home",
"""Our tutors teach live online, with students across many time zones. If you want flexible hours and serious students, we'd like to hear from you.""")
