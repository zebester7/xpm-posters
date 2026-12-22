"""Extra value posts. Items: (program_key, tag, title, body)."""
X = []
def x(prog, tag, title, body):
    X.append((prog, tag, title, body))

# ---- NET / PMA / FBISE extras
x("net", "NET TIP", "NET Maths: trigonometry identities you must know cold",
"""sin²θ + cos²θ = 1, the double-angle formulas, and the values at 30°, 45°, 60° come up repeatedly. Knowing them instantly saves minutes across the paper.""")
x("net", "NET TIP", "NET Physics: dimensional analysis is a shortcut",
"""When two options differ only in form, check the units/dimensions of each. The one with wrong dimensions is wrong. It often eliminates choices in seconds.""")
x("net", "NET TIP", "NET Chemistry: periodic trends answer many MCQs",
"""Atomic radius, ionisation energy and electronegativity trends across a period and down a group explain a large share of the inorganic questions.""")
x("net", "NET TIP", "NET: practise mock tests on a screen",
"""Reading questions on a screen and working on rough paper is a different skill from a printed paper. Do your mocks in the same format.""")
x("net", "NET TIP", "NET Maths: calculus limits and derivatives are frequent",
"""Standard limits, derivatives of trig and exponential functions, and basic integration appear often. Fast recall is worth more than slow derivation.""")
x("pma", "PMA TIP", "Number series: look at the differences",
"""In number series questions, check the differences between terms, then the differences of differences. If nothing appears, try ratios or alternating patterns.""")
x("pma", "PMA TIP", "Analogies: name the relationship in a sentence",
""""A doctor works in a hospital." Then test each option with the same sentence. The one that fits exactly is the answer.""")
x("pma", "PMA TIP", "Non-verbal reasoning: track one element at a time",
"""In pattern sequences, follow one feature at a time: rotation, shading, number of sides, position. Changing several features at once is designed to confuse.""")
x("pma", "PMA TIP", "Build vocabulary daily",
"""Synonyms, antonyms and word meanings appear in verbal tests. Ten new words a day, reviewed weekly, adds up quickly.""")
x("fbise", "FBISE TIP", "FBISE English: grammar marks are the easiest to secure",
"""Tenses, narration, voice and punctuation follow clear rules. Practising them regularly gives dependable marks in the English paper.""")
x("fbise", "FBISE TIP", "Pakistan Studies: write with structure",
"""Introduction, points with headings, and a short conclusion. Examiners mark faster and more generously when answers are organised.""")
x("fbise", "FBISE TIP", "SSC Chemistry: balance every equation you write",
"""Unbalanced equations often lose marks. Count atoms on both sides every time, even in long answers.""")
x("fbise", "FBISE TIP", "HSSC Computer Science: practise programs on paper",
"""In the exam you write code by hand. Practise writing C/Python programs on paper with correct syntax and indentation, then test them.""")

# ---- Junior extras
x("junior", "PARENT TIP", "Reading 15 minutes a day changes everything",
"""Children who read a little every day build vocabulary, focus and comprehension that help in every subject. Let them choose books they enjoy.""")
x("junior", "MATHS", "Fractions make sense with pictures",
"""Pizzas, chocolate bars and number lines turn fractions from rules into ideas. Once the picture makes sense, the procedures stick.""")
x("junior", "ENGLISH", "Writing practice: one paragraph a day",
"""A short daily paragraph about the child's day or a favourite topic improves spelling, grammar and confidence quickly, especially with gentle feedback.""")
x("junior", "MATHS", "Mental maths: little and often",
"""A few quick mental sums at breakfast or in the car keeps number skills sharp without feeling like homework.""")
x("junior", "STUDY HABIT", "Building a homework routine in primary years",
"""Same time, same place, short sessions. Habits built at 8 make the teenage years much easier.""")

# ---- IB / AP / Uni extras
x("ib", "IB TIP", "IB Physics: data booklet fluency",
"""Know where everything is in the data booklet so you aren't hunting in the exam. Practise with it from the start of the course.""")
x("ib", "IB TIP", "IB Chemistry: command terms matter",
"""IB uses precise command terms: state, outline, describe, explain, discuss. Each sets a depth of answer. Match it.""")
x("ib", "IB TIP", "IB Maths: use the GDC well, but show your method",
"""Your graphing calculator saves time, but write down what you entered and why. Method marks still count.""")
x("ap", "AP TIP", "AP Calculus: justify with the right theorem",
"""For "justify your answer", name the reason: Mean Value Theorem, Intermediate Value Theorem, sign change of f′. A correct answer without justification loses points.""")
x("ap", "AP TIP", "AP Physics 1: qualitative questions need clear reasoning",
"""Many AP Physics 1 questions ask you to explain without numbers. Link each claim to a physical principle in a logical chain.""")
x("ap", "AP TIP", "AP Calculus: units in context",
"""If f(t) is in gallons per hour, ∫f(t)dt is in gallons. Context questions often award a point for the correct unit and meaning.""")
x("unicalc", "CALCULUS TIP", "Related rates: draw, label, differentiate",
"""Draw the situation, label quantities that change with time, write the relationship, then differentiate with respect to t. Substitute values only after differentiating.""")
x("unicalc", "CALCULUS TIP", "Partial derivatives: hold the other variables constant",
"""∂f/∂x treats every other variable as a constant. Once that clicks, multivariable calculus becomes far more approachable.""")
x("unicalc", "CALCULUS TIP", "L'Hôpital's rule: only for 0/0 or ∞/∞",
"""Check the indeterminate form first. Using L'Hôpital where it doesn't apply gives wrong answers.""")

# ---- GP extras
x("gp", "GP TIP", "Reflection: be honest about what changed your mind",
"""Good reflection explains how your thinking developed: which evidence surprised you, which perspective you now take more seriously, and why.""")
x("gp", "GP TIP", "Courses of action must follow from your evidence",
"""Proposed solutions should be realistic and clearly linked to the causes and consequences you've discussed, not added at the end without support.""")

# ---- French / Quran extras
x("french", "FRENCH TIP", "Learn French nouns with their article",
"""Learn "la table", not just "table". Gender affects adjectives and articles, and learning it from the start saves a lot of correction later.""")
x("french", "FRENCH TIP", "Ten minutes of listening a day",
"""French podcasts or songs for learners, even ten minutes daily, train your ear faster than grammar books alone.""")
x("quran", "QURAN", "Consistency over quantity",
"""A few verses read correctly every day, with steady revision, build lasting progress for children and adults alike.""")

# ---- Portal extras
x("portal", "PORTAL", "Retake a test until the chapter is green",
"""On the portal, a low score isn't the end. Review the explanations, revise, and retake until the chapter shows as exam-ready.""")
x("portal", "PORTAL", "Practise on the bus, at break, anywhere",
"""Short chapter tests work on a phone too, so a spare ten minutes becomes useful practice.""")
x("portal", "PORTAL", "SAT on the portal: tests, tips and Desmos tricks",
"""SAT students get practice tests in English and Math, short tip videos and Desmos tricks on the portal, alongside live classes.""")

# ---- More science/maths depth spread to programs
x("olevel", "PHYSICS", "O Level Physics: the 'explain' answers that score",
"""Write cause → effect → result. "Temperature increases, so particles move faster, so they hit the walls more often and with more force, so pressure increases." Each arrow can be a mark.""")
x("olevel", "CHEMISTRY", "O Level Chemistry: salts preparation in three routes",
"""Soluble salt from an insoluble base: add excess base, filter, crystallise. From an alkali: titrate. Insoluble salt: precipitation, filter, wash, dry. Choosing the route is a common question.""")
x("olevel", "MATHS", "O Level Maths: Paper 1 is non-calculator. Practise that way.",
"""Fractions, standard form, percentages and estimation without a calculator need practice. Do Paper 1 questions without one from the start.""")
x("olevel", "BIOLOGY", "O Level Biology: learn definitions word for word",
"""Definitions like diffusion, osmosis, transpiration and homeostasis are tested often. Learn the syllabus wording exactly.""")
x("igcse", "PHYSICS", "IGCSE Physics: learn the required equations",
"""Edexcel and Cambridge both expect you to recall certain equations. Make a list of the ones you must memorise versus those given in the paper.""")
x("igcse", "CHEMISTRY", "IGCSE Chemistry: chromatography Rf values",
"""Rf = distance moved by the spot ÷ distance moved by the solvent. Measure from the baseline, which should be drawn in pencil.""")
x("igcse", "BIOLOGY", "IGCSE Biology: practical questions follow a pattern",
"""Independent variable, dependent variable, controlled variables, repeats, and how to measure. Most planning questions ask for exactly these.""")
x("igcse", "MATHS", "IGCSE Maths: functions, composite and inverse",
"""fg(x) means apply g first, then f. For the inverse, swap x and y and rearrange.""")
x("gcse", "PHYSICS", "GCSE Physics: required practicals are guaranteed marks",
"""Every required practical can appear in the exam. Know the method, variables, risks and how to improve accuracy for each one.""")
x("gcse", "CHEMISTRY", "GCSE Chemistry: the reactivity series links many topics",
"""Displacement, metal extraction and reactions with acids and water all depend on it. Learn the order and the topics fall into place.""")
x("gcse", "BIOLOGY", "GCSE Biology: six-mark questions need structure",
"""Plan three linked points, each with a reason. Use the scientific terms. Write in a logical order rather than a list of facts.""")
x("gcse", "MATHS", "GCSE Maths Higher: algebraic proof",
"""Represent an even number as 2n and an odd number as 2n + 1. Expand, simplify and show the result is a multiple of what's asked.""")
x("alevel", "PHYSICS", "A Level Physics: capacitors discharge exponentially",
"""Q = Q₀e^(−t/RC). After one time constant RC, the charge falls to about 37% of its starting value. Expect graph questions with log plots.""")
x("alevel", "CHEMISTRY", "A Level Chemistry: Kc expressions use equilibrium concentrations",
"""Products over reactants, each raised to its coefficient. Solids are left out. Units depend on the expression, so work them out each time.""")
x("alevel", "BIOLOGY", "A Level Biology: data questions reward precise comparisons",
"""Compare with numbers and units: "rate in B is 2.5 times higher than in A at 30 °C". Vague comparisons lose marks.""")
x("alevel", "MATHS", "A Level Maths: exponential models",
"""For growth like P = Ae^(kt), take natural logs to linearise: ln P = ln A + kt. A straight-line graph of ln P against t gives k as the gradient.""")
x("sat", "SAT MATH", "SAT Math: unit conversions step by step",
"""Write each conversion factor as a fraction and cancel units. Hours to minutes, miles to feet: the units guide you to the answer.""")
x("sat", "SAT MATH", "SAT Math: parallel and perpendicular lines",
"""Parallel lines have equal slopes. Perpendicular slopes are negative reciprocals: 2 and −1/2.""")
x("sat", "SAT R&W", "SAT R&W: pronoun agreement",
"""A singular noun takes a singular pronoun: "The company announced its plan", not "their plan".""")
x("sat", "SAT R&W", "SAT R&W: dangling modifiers",
""""Walking to school, the rain started." The rain wasn't walking. The noun right after the comma must be the one doing the action.""")
x("sat", "SAT R&W", "SAT R&W: choose the quote that proves the claim",
"""For "which quotation best illustrates the claim", identify the exact claim first, then pick the quote that supports all of it, not just part.""")
x("sat", "SAT R&W", "SAT R&W: graphs in the English section",
"""Data questions ask what the graph actually shows. Check the axes, the units and the specific values; reject choices that go beyond the data.""")
