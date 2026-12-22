"""SAT tips, study skills, parent guidance, FAQs, seasonal (dated) posts.
Items: (program_key, tag, title, body). Seasonal: (date_pkt, program_key, tag, title, body).
"""
M = []
def m(prog, tag, title, body):
    M.append((prog, tag, title, body))

# ============================ SAT TIPS
S = "sat"
m(S, "SAT MATH", "SAT Math: use the built-in Desmos",
"""The Digital SAT has a Desmos graphing calculator built in. Systems of equations, intersections, vertices and many "how many solutions" questions can be checked in seconds by graphing.

Practise with it before test day so it feels natural.""")
m(S, "SAT MATH", "SAT Math: backsolve from the answer choices",
"""When the question asks for a value and the choices are numbers, plug them in. Start with a middle value so you know whether to go higher or lower.

Often faster than setting up the algebra.""")
m(S, "SAT MATH", "SAT Math: pick your own numbers",
"""When the answers are expressions with variables, choose simple values (like x = 2), work out the answer, and see which choice matches.

Avoid 0 and 1; they can make several choices look right.""")
m(S, "SAT MATH", "No solution vs infinitely many solutions",
"""Two linear equations have no solution when the lines are parallel: same slope, different intercept. Infinitely many solutions when they're the same line.

Compare slopes and intercepts, and the question is quick.""")
m(S, "SAT MATH", "The percent change trap",
"""A 20% increase followed by a 20% decrease does not return to the start: 100 → 120 → 96.

Multiply by the factors (1.2 × 0.8 = 0.96) instead of adding percentages.""")
m(S, "SAT MATH", "The discriminant tells you how many solutions",
"""For ax² + bx + c = 0: b² − 4ac > 0 gives two real solutions, = 0 gives one, < 0 gives none.

Many SAT questions ask exactly this, with no need to solve.""")
m(S, "SAT MATH", "Vertex form shows the turning point",
"""y = a(x − h)² + k has its vertex at (h, k). If a > 0 the parabola opens up and k is the minimum.

Recognising forms saves time.""")
m(S, "SAT MATH", "Sum and product of solutions",
"""For ax² + bx + c = 0, the solutions sum to −b/a and multiply to c/a. Useful when the question asks for the sum without needing each root.""")
m(S, "SAT MATH", "Exponential growth or decay?",
"""In y = a(b)ˣ, b > 1 means growth, 0 < b < 1 means decay. A rate of 6% growth means b = 1.06; 6% decay means b = 0.94.""")
m(S, "SAT MATH", "Circle equations: complete the square",
"""(x − h)² + (y − k)² = r² gives the center (h, k) and radius r. If the equation is expanded, complete the square in x and y to get back to this form.""")
m(S, "SAT MATH", "Special right triangles are on the reference sheet",
"""30-60-90 sides are in the ratio 1 : √3 : 2; 45-45-90 sides are 1 : 1 : √2. Both are on the reference sheet, but knowing them by heart saves time.""")
m(S, "SAT MATH", "Answer the question that's actually asked",
"""You solved for x, but the question asked for 2x + 1. This is one of the most common lost points.

Underline what's being asked before you start.""")
m(S, "SAT MATH", "Mean vs median: outliers",
"""An outlier pulls the mean toward it; the median barely moves. If a question removes an extreme value, expect the mean to change more than the median.""")
m(S, "SAT MATH", "Student-produced responses: no answer choices",
"""Some Math questions need you to type your answer. Negative answers are allowed; fractions or decimals are fine within the space limits.

Double-check those; there's no list to compare against.""")
m(S, "SAT MATH", "Two-way tables: read the denominator carefully",
""""Of the students who play sport, what fraction..." The denominator is the sport row total, not the grand total.

Most table errors are denominator errors.""")
m(S, "SAT MATH", "Function notation: f(x) is just a rule",
"""f(3) means substitute 3 for x. f(x + 2) means substitute (x + 2) for x everywhere.

Treat it as substitution and the "scary" questions become routine.""")
m(S, "SAT R&W", "SAT Reading & Writing: read the question first",
"""Short passages, one question each. Read the question before the passage so you know what to look for.

It saves time and keeps you focused.""")
m(S, "SAT R&W", "Transition questions: decide the relationship first",
"""Read the sentences before and after the blank. Is the second continuing, contrasting, giving a cause, or an example?

Decide the relationship, then pick the transition. "However" for contrast, "therefore" for result, "for example" for illustration.""")
m(S, "SAT R&W", "The semicolon test",
"""A semicolon joins two complete sentences. Cover each side: if both could stand alone as sentences, the semicolon works. If not, it doesn't.""")
m(S, "SAT R&W", "Colons introduce what comes next",
"""The part before a colon must be a complete sentence. What follows explains, lists or illustrates it.""")
m(S, "SAT R&W", "Comma splices: two sentences, one comma",
""""The test was hard, I finished it." That's a comma splice. Fix it with a period, a semicolon, or a comma plus a conjunction like "but".""")
m(S, "SAT R&W", "Subject-verb agreement: find the real subject",
""""The list of items is/are on the desk." The subject is "list", so "is".

Ignore prepositional phrases between the subject and the verb.""")
m(S, "SAT R&W", "Its or it's?",
"""It's = it is (or it has). Its = belonging to it. Test it: replace with "it is". If the sentence still works, use it's.""")
m(S, "SAT R&W", "Concise answers usually win",
"""When choices say the same thing, the shortest grammatically correct one is usually right. Redundant phrases like "annual yearly" are a trap.""")
m(S, "SAT R&W", "Words in context: predict a word first",
"""Before reading the choices, think of your own word for the blank based on the passage. Then pick the closest match.

It stops you being pulled toward a fancy-sounding wrong answer.""")
m(S, "SAT R&W", "Text 1 vs Text 2: how would one respond to the other?",
"""Summarise each author's main claim in a few words. Then ask: would Author 2 agree, disagree, or add a qualification?

The answer is about their relationship, not about either text alone.""")
m(S, "SAT R&W", "Extreme words are red flags",
"""Choices with "always", "never", "proves" or "completely" are often too strong for what the passage actually supports.

Prefer answers that match the passage's strength of claim.""")
m(S, "SAT R&W", "Student notes questions: match the goal",
"""These questions state a goal ("emphasize a difference", "introduce the study"). Pick the choice that does exactly that, using the notes.

Accurate but off-goal choices are the trap.""")
m(S, "SAT STRATEGY", "Never leave an SAT question blank",
"""There's no penalty for a wrong answer. If you're running out of time, make your best guess and move on.

Flag it and return if time allows.""")
m(S, "SAT STRATEGY", "Module 1 matters most",
"""Your performance on the first module of each section determines how hard the second module is, and harder second modules give access to higher scores.

Careful accuracy early pays off.""")
m(S, "SAT STRATEGY", "Pace yourself: don't let one question eat five minutes",
"""Every question is worth the same. If one is taking too long, guess, flag it and move on. Come back with fresh eyes if time allows.""")
m(S, "SAT STRATEGY", "Full-length practice tests: how many and when",
"""Take a diagnostic first, then a full timed practice test every one to two weeks in the final phase, reviewing every mistake in between.

The review is where the score improves.""")
m(S, "SAT STRATEGY", "Keep an error log",
"""Write down every missed question: topic, why you missed it, and the rule you'll remember. Re-read the log weekly.

Patterns appear quickly, and they tell you exactly what to study.""")

# ============================ STUDY SKILLS (academy)
A = "academy"
m(A, "STUDY SKILL", "Active recall beats re-reading",
"""Re-reading notes feels productive but builds little memory. Closing the book and writing down everything you remember, then checking, is harder and far more effective.

Make it a daily habit.""")
m(A, "STUDY SKILL", "Spaced repetition: revisit topics on a schedule",
"""Review a topic a day after learning it, then three days later, then a week later, then a month later. Each review is shorter and the memory lasts longer.

Cramming does the opposite.""")
m(A, "STUDY SKILL", "Past papers are the best revision tool you have",
"""Textbooks teach the content. Past papers teach how it's examined: the style, the command words, the traps.

In the final months, past papers should be the core of revision.""")
m(A, "STUDY SKILL", "Mark your own papers against the official mark scheme",
"""Self-marking strictly against the mark scheme teaches you what examiners want. Be honest: if the keyword is missing, the mark is missing.""")
m(A, "STUDY SKILL", "Read the examiner reports",
"""Examiner reports describe the mistakes students made in each question. Learning from thousands of other students' errors is a shortcut most people ignore.""")
m(A, "STUDY SKILL", "Keep an error notebook",
"""Every mistake from homework, tests and past papers goes in one notebook: the question, what went wrong, and the correct idea.

Before exams, this notebook is worth more than any textbook.""")
m(A, "STUDY SKILL", "Study in focused blocks",
"""Try 25 to 45 minutes of focused work, then a short break. Phone in another room, one task at a time.

Shorter focused sessions beat long distracted ones.""")
m(A, "STUDY SKILL", "Teach it to someone else",
"""If you can explain a topic clearly to a younger sibling or a friend, you understand it. If you can't, you've found a gap.

Teaching is one of the fastest ways to learn.""")
m(A, "STUDY SKILL", "Command words decide what to write",
"""State, describe, explain, calculate, suggest, evaluate. Each asks for something different.

Underline the command word in every question before you answer.""")
m(A, "STUDY SKILL", "Read the question twice",
"""Many lost marks come from answering a slightly different question. Read once for the gist, once for the detail: units, number of points asked, "NOT", "two reasons".""")
m(A, "STUDY SKILL", "Use the marks as a guide",
"""A 3-mark question usually needs three distinct points. A 1-mark question needs one clear statement.

Match the length of your answer to the marks available.""")
m(A, "STUDY SKILL", "Make a revision timetable you can actually keep",
"""List all topics, rate each red, amber or green, and give red topics more slots. Leave buffer time each week for things that run over.

A realistic plan beats an ambitious one that collapses in week two.""")
m(A, "STUDY SKILL", "Mix topics in practice",
"""Practising one topic at a time builds skill; mixing topics trains you to recognise which method a question needs, which is what exams actually test.

Do both.""")
m(A, "STUDY SKILL", "Sleep is part of revision",
"""Memory is consolidated during sleep. An all-nighter before an exam usually costs more than it gains.

Consistent sleep in the weeks before exams is a real advantage.""")
m(A, "STUDY SKILL", "Timed practice: the clock is part of the exam",
"""Knowing the content isn't enough if you can't finish in time. Practise full papers under exam timing in the final months.""")
m(A, "STUDY SKILL", "Start with the questions you can do",
"""In the exam, a quick pass through questions you're confident about builds momentum and secures marks. Then return to the harder ones.""")
m(A, "STUDY SKILL", "Presentation matters more than students think",
"""Neat, organised working makes it easier for examiners to award method marks. Number your steps, draw diagrams with a ruler, and cross out mistakes with a single line.""")
m(A, "STUDY SKILL", "Turn notes into questions",
"""After each lesson, write five questions about it. Answer them a few days later without notes.

You'll remember far more than from highlighting.""")
m(A, "STUDY SKILL", "Don't wait to ask for help",
"""Confusion compounds. A question asked on Monday saves hours on Friday.

That's why our students can message their tutor on WhatsApp between lessons.""")
m(A, "STUDY SKILL", "Exam nerves: prepare the routine, not just the content",
"""Know the start time, the route or login, the equipment and the paper structure in advance. Practise a few slow breaths before turning the page.

A familiar routine leaves more attention for the questions.""")
m(A, "STUDY SKILL", "Flashcards: one fact per card",
"""Keep each card to a single question and answer. Shuffle them, and put cards you get wrong back into the pile sooner.

Simple, and very effective for definitions and formulas.""")
m(A, "STUDY SKILL", "The 2-minute rule for starting",
"""Struggling to start studying? Commit to just two minutes. Starting is the hardest part; most students keep going once they begin.""")
m(A, "STUDY SKILL", "Formula sheets: write your own",
"""Even if the exam gives a formula sheet, write your own: every formula, its units, and when to use it. The act of making it is revision.""")
m(A, "STUDY SKILL", "After a test: review within 48 hours",
"""Go through the marked test within two days while the questions are fresh. Sort mistakes by type and add them to your error notebook.""")
m(A, "STUDY SKILL", "Diagrams make abstract topics stick",
"""Sketch circuits, force diagrams, cell structures, reaction pathways, graphs. Drawing forces you to understand the relationships.""")

# ============================ PARENTS (academy)
m(A, "FOR PARENTS", "How to choose a tutor: five questions to ask",
"""1) Which board and syllabus do you teach?
2) How do you use past papers?
3) How will I know if my child is improving?
4) What happens between lessons if my child is stuck?
5) Can we try a lesson first?

Good tutors answer all five easily.""")
m(A, "FOR PARENTS", "When is the right time to start tuition?",
"""Earlier than most families think. Fixing a gap in Year 9 or Grade 8 is much easier than in the exam year.

The best time is usually the first term a subject starts feeling difficult.""")
m(A, "FOR PARENTS", "Supporting your teen without nagging",
"""Ask about what they learned, not just whether they studied. Agree a weekly plan together and check in on it.

Teenagers respond better to a shared plan than to daily reminders.""")
m(A, "FOR PARENTS", "What to watch for in a demo class",
"""Does the tutor ask questions or only lecture? Does your child participate? Does the tutor notice and correct a mistake gently?

Afterward, ask your child: was it clearer than in school?""")
m(A, "FOR PARENTS", "Is online tutoring as good as in-person?",
"""For most students, yes, and sometimes better: no travel, recorded lessons, digital whiteboards, and access to specialist tutors who aren't in your city.

What matters most is the tutor, not the medium.""")
m(A, "FOR PARENTS", "Mock results disappointed? Here's what to do next",
"""Stay calm, look at the paper together, and sort the lost marks: knowledge gaps, exam technique, or time. Each has a fix.

A mock is a rehearsal. Its job is to show what needs work.""")
m(A, "FOR PARENTS", "Screen time vs study time",
"""Phones in another room during study blocks makes a measurable difference. Agree it as a family rule rather than a punishment.""")
m(A, "FOR PARENTS", "The best motivator is progress",
"""Students who see their own improvement, a better quiz score or a topic that finally makes sense, want more of it.

Small, visible wins matter more than long lectures about the future.""")
m(A, "FOR PARENTS", "Living abroad? Keeping your child on track with the curriculum",
"""Families who move between countries often face a mismatch: a new board, a new syllabus, different expectations.

Online tutoring keeps continuity, with the same tutor, whichever country you're in.""")
m(A, "FOR PARENTS", "Choosing subjects for O Level, IGCSE or GCSE",
"""Think two steps ahead: which A Level or university options does each choice keep open? Sciences and maths keep the most doors open, but strengths and interests matter too.""")
m(A, "FOR PARENTS", "Signs your child might need extra help",
"""Avoiding a subject's homework, sudden drops in test scores, "I just don't get it" more than once, or spending far longer than classmates on the same work.

One or two of these is worth a conversation.""")
m(A, "FOR PARENTS", "Tuition is not a replacement for school",
"""Good tuition works alongside school: filling gaps, practising exam technique, and giving individual attention a classroom can't. The best results come when both work together.""")
m(A, "FOR PARENTS", "How much homework is too much?",
"""If homework regularly takes far longer than expected, the issue is usually a gap in understanding, not effort. Ask your child where they get stuck.""")
m(A, "FOR PARENTS", "Praise effort and strategy, not just results",
""""You kept going on that hard question" builds more resilience than "you're so smart". Students who value effort handle setbacks better.""")
m(A, "FOR PARENTS", "A quiet, consistent study space helps",
"""Same place, same time, good light, few distractions. Routine reduces the energy it takes to start.""")
m(A, "FOR PARENTS", "Ask the school for the syllabus code",
"""Knowing the exact board and syllabus code (for example, Cambridge 5054 or AQA 8463) lets a tutor use precisely the right past papers and mark schemes from day one.""")

# ============================ FAQs per program
m("olevel", "FAQ", "FAQ: Can my child join O Level classes mid-year?",
"""Yes. We start with a short diagnostic to see what's been covered, then fill gaps while keeping pace with the school.""")
m("alevel", "FAQ", "FAQ: Do you teach both Cambridge and Edexcel A Level?",
"""Yes, both Cambridge (CAIE) and Pearson Edexcel International A Level, with tutors who know each board's papers.""")
m("igcse", "FAQ", "FAQ: Are classes on UAE time?",
"""Yes. We schedule UAE students in after-school and evening slots (Gulf Standard Time) and on weekends.""")
m("gcse", "FAQ", "FAQ: Which UK exam boards do you cover?",
"""AQA, Edexcel and OCR for GCSE and A Level Maths and Sciences. Tell us the board and we'll match the tutor.""")
m("sat", "FAQ", "FAQ: How long should SAT prep take?",
"""Most students benefit from two to four months of steady prep. Students aiming for a big score jump, or starting with gaps, should allow longer.""")
m("fbise", "FAQ", "FAQ: Do you teach Pakistan Studies and English for FBISE?",
"""Yes, alongside the sciences, Mathematics and Computer Science, for both SSC and HSSC.""")
m("net", "FAQ", "FAQ: When should I start preparing for NET?",
"""Ideally alongside FSc Part 2, so revision and NET practice reinforce each other. Intensive practice in the final weeks before your series.""")
m("ib", "FAQ", "FAQ: Do you help with the IB Internal Assessment?",
"""We coach the method: choosing a focused question, planning data collection, analysis and evaluation. The work and writing remain the student's own.""")
m("ap", "FAQ", "FAQ: Can I take AP tutoring if my school doesn't offer the course?",
"""Yes. Students can self-study for AP exams and register through a participating school. A tutor provides the structure the class would.""")
m("junior", "FAQ", "FAQ: Are lessons for young children too long online?",
"""We keep lessons for younger children short and interactive, with plenty of activity, so attention stays high.""")
m("quran", "FAQ", "FAQ: Are Quran lessons available for adults?",
"""Yes. We teach adults as well as children, from Qaida to Tajweed, at times that fit work schedules.""")
m("portal", "FAQ", "FAQ: Is the portal included with classes?",
"""Yes, the practice portal is included with our live plans. It is also available on its own.""")
m("academy", "FAQ", "FAQ: What do I need for online classes?",
"""A laptop or tablet, a stable internet connection, and ideally a headset. A pen tablet helps for maths and sciences but isn't required.""")
m("academy", "FAQ", "FAQ: Are lessons recorded?",
"""Lessons can be recorded on request so students can revisit explanations during revision.""")
m("academy", "FAQ", "FAQ: Can siblings learn together?",
"""Yes, if they're at a similar level in the same subject. Otherwise, back-to-back individual lessons usually work better.""")
m("pma", "FAQ", "FAQ: Do you prepare candidates for ISSB?",
"""Our coaching focuses on the PMA initial written tests: intelligence tests and the academic test.""")
m("unicalc", "FAQ", "FAQ: Can you follow my university's textbook?",
"""Yes. Share the course outline and textbook, and sessions are matched to your lectures and problem sets.""")

# ============================ SEASONAL (pinned to dates, PKT)
SEASONAL = [
 ("2026-12-15", "academy", "WINTER BREAK", "Winter break: a plan that still leaves time to rest",
  """Two or three focused hours a day over the break is enough to close real gaps, with evenings and weekends free.

Pick your two weakest topics per subject and finish them before school restarts."""),
 ("2026-12-22", "olevel", "WINTER BREAK", "O Level & IGCSE students: use the break for past papers",
  """The winter break is the last long stretch before the May/June series. Use it to finish any untaught topics and start topical past papers."""),
 ("2026-12-31", "academy", "NEW YEAR", "2027 study goals that actually work",
  """Not "study harder". Try specific goals: "two past papers a week", "error notebook every Sunday", "ask one question per lesson".

Specific beats ambitious. Happy New Year from XPM Tutors."""),
 ("2027-01-05", "gcse", "MOCKS", "January mocks: last-minute checklist",
  """Know the paper structure. Sleep properly. Bring the right equipment. Do one timed past paper per subject this week. Read the command words.

Good luck to everyone sitting mocks."""),
 ("2027-01-12", "alevel", "JANUARY SERIES", "Edexcel IAL January series: good luck",
  """To every student sitting Edexcel International A Level units this January: read each question twice, show your working, and keep moving."""),
 ("2027-01-20", "academy", "NEW TERM", "New term, fresh start: book a free demo class",
  """The start of a new term is the best time to fix last term's weak subjects before the exam season.

Free demo classes available this week."""),
 ("2027-02-01", "olevel", "COUNTDOWN", "The May/June series is only a few months away",
  """From February, revision should shift to topical past papers, then full timed papers in March and April.

If any topic is still untaught, now is the time."""),
 ("2027-02-08", "sat", "SPRING SAT", "Spring SAT: what the final weeks should look like",
  """Full practice tests every week or two, deep review of every mistake, and one focused topic per day.

Small daily improvements add up over a month."""),
 ("2027-02-15", "fbise", "ANNUAL EXAMS", "Federal Board annual exams: final revision plan",
  """Finish every chapter, then solve past papers under time, then review your weakest chapters again.

Best of luck to all SSC and HSSC candidates."""),
 ("2027-02-22", "gcse", "HALF-TERM", "February half-term: catch up, don't burn out",
  """One past paper per subject and a review of mock mistakes is plenty for a half-term week. Rest matters too."""),
 ("2027-02-10", "academy", "RAMADAN", "Studying during Ramadan: adjust the routine",
  """Many students find early-morning sessions after Suhoor very productive. Keep sessions shorter, protect sleep, and plan the hardest topics for when energy is highest.

Ramadan Mubarak from XPM Tutors."""),
 ("2027-03-08", "ap", "AP COUNTDOWN", "AP exams in May: two months of focused practice",
  """Finish new content, then switch to free-response practice under time with the scoring guidelines."""),
 ("2027-03-15", "igcse", "COUNTDOWN", "IGCSE candidates: the final stretch starts now",
  """Full timed papers each week, marked against the mark scheme, with the error notebook reviewed every Sunday."""),
 ("2027-03-22", "alevel", "COUNTDOWN", "A Level: five weeks of past papers changes results",
  """Students who complete and properly review five or more full papers per subject in the final weeks consistently improve. Start this week."""),
 ("2027-03-29", "ib", "COUNTDOWN", "IB May session is close: separate IA and exam work",
  """With IAs submitted, put every study hour into papers by type, then full timed sets."""),
 ("2027-03-11", "academy", "EID", "Eid Mubarak from XPM Tutors",
  """Wishing all our students and families a joyful Eid. Rest, celebrate, and come back refreshed for the final weeks before exams."""),
 ("2027-04-05", "academy", "FINAL WEEKS", "Final weeks before exams: what actually helps",
  """Past papers, error notebook, sleep, and calm. Avoid starting brand-new resources now; deepen what you know.

Our tutors are on WhatsApp 24/7 for last-minute questions."""),
]
