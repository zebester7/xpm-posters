"""Subject tips. Each: (subject, levels, title, body).
levels = programs the tip fits; the scheduler assigns each tip to one of them in rotation.
"""
SCI = ["olevel", "igcse", "gcse", "fbise"]
ADV = ["alevel", "ib", "ap"]
ALL = SCI + ADV

T = []
def t(subject, levels, title, body):
    T.append((subject, levels, title, body))

# ============================ PHYSICS
t("physics", SCI, "Physics tip: write units on every line",
"""Units are free error-checking. If you're calculating a speed and your working ends in kg·m, something went wrong two lines earlier.

Write the unit on every line of a calculation, not just the final answer. Examiners notice, and you'll catch mistakes before they cost marks.""")
t("physics", ALL, "Gradients from graphs: draw a big triangle",
"""When finding a gradient, use a triangle that covers at least half of your best-fit line, and read points that sit exactly on gridlines.

Small triangles magnify reading errors, and mark schemes often expect a large triangle.""")
t("physics", SCI, "Velocity-time graphs: two facts that answer most questions",
"""Gradient = acceleration. Area under the graph = distance travelled (displacement, if you track direction).

Split awkward areas into rectangles and triangles. Most v-t graph questions are just these two facts in disguise.""")
t("physics", SCI, "Moments: take moments about the unknown force",
"""In a balanced beam problem with two unknowns, take moments about the point where one unknown force acts. That force then has zero moment and drops out of the equation.

Clockwise moments = anticlockwise moments, with every distance measured perpendicular to the force.""")
t("physics", SCI, "Parallel resistors: a quick sanity check",
"""The combined resistance of resistors in parallel is always less than the smallest single resistor.

Two 6 Ω resistors in parallel give 3 Ω. If your answer is bigger than the smallest resistor, recheck your working.""")
t("physics", SCI, "Refraction: measure angles from the normal",
"""Angles of incidence and refraction are measured from the normal, the dashed line at 90° to the surface, not from the surface itself.

Entering a denser medium, light bends toward the normal. Measuring from the surface is one of the most common lost marks in optics.""")
t("physics", SCI, "Mass and weight are not the same thing",
"""Mass is the amount of matter, in kg, and doesn't change from place to place. Weight is a force, in N: W = mg.

An astronaut's mass is the same on the Moon; their weight is about a sixth. Use "weight" only when you mean the force.""")
t("physics", SCI, "Specific heat capacity: ΔT means change",
"""In E = mcΔT, ΔT is the temperature change, not the final temperature. Water from 20 °C to 80 °C: ΔT = 60 °C.

And a temperature change in °C equals the same change in kelvin, so no conversion is needed for ΔT.""")
t("physics", SCI, "Half-life questions: halve, count, and subtract background",
"""After each half-life the activity halves: 800, 400, 200, 100... Count the halvings.

If the question gives a background count, subtract it from readings before working out half-life. It's an easy step to forget.""")
t("physics", SCI, "Pressure in liquids depends on depth, not shape",
"""p = ρgh. A narrow tube and a wide tank filled to the same depth with the same liquid have the same pressure at the bottom.

That's why dams are thicker at the base: pressure grows with depth.""")
t("physics", SCI, "Transformers only work with AC",
"""A transformer needs a changing magnetic field in the core to induce a voltage in the secondary coil, so it needs alternating current.

Vp/Vs = Np/Ns. More turns on the secondary means a step-up transformer.""")
t("physics", SCI, "Momentum: pick a positive direction first",
"""Momentum is a vector. Before using conservation of momentum, decide which direction is positive and give velocities in the other direction a minus sign.

Most wrong answers in collision questions come from mixing up directions.""")
t("physics", SCI, "Practical physics: repeat, average, spot the anomaly",
"""Take repeat readings, calculate a mean, and leave out obvious anomalies (say why). Check instruments for zero error before you start.

These are exactly the points practical and alternative-to-practical papers reward.""")
t("physics", SCI, "Explain questions: use the physics words",
""""The particles get excited" earns nothing. "The particles gain kinetic energy and move faster" earns the mark.

Precise vocabulary is how examiners recognise understanding. Learn the phrasing used in mark schemes.""")
t("physics", ["alevel", "ib"], "Uncertainties: add percentages when you multiply",
"""When quantities are multiplied or divided, add their percentage uncertainties. When a quantity is squared, double its percentage uncertainty.

For addition and subtraction, add absolute uncertainties instead. Two rules, many marks.""")
t("physics", ADV, "Simple harmonic motion: a = −ω²x",
"""SHM means acceleration is proportional to displacement and directed toward equilibrium.

Maximum speed is at equilibrium (ωA); maximum acceleration is at the extremes (ω²A). Sketch the displacement, velocity and acceleration graphs together: they're a quarter-cycle apart.""")
t("physics", ADV, "Circular motion: centripetal force is not an extra force",
"""Centripetal force is the name for the resultant force toward the centre. It's provided by something real: tension, gravity, friction, or a normal force.

On a free-body diagram, never draw "centripetal force" as a separate arrow.""")
t("physics", ADV, "Kirchhoff's laws: current at junctions, voltage around loops",
"""First law: current into a junction = current out (conservation of charge). Second law: around any closed loop, the sum of e.m.f.s = the sum of potential drops (conservation of energy).

Choose loop directions clearly, then apply sign conventions consistently.""")
t("physics", ADV, "Gravitational fields: radial vs uniform",
"""Near Earth's surface, g is roughly uniform. Further out, use g = GM/r² with r measured from the centre of the planet, not from the surface.

Forgetting to add the planet's radius to the orbit height is a classic slip.""")
t("physics", ADV, "Photoelectric effect: intensity changes the number, frequency changes the energy",
"""Brighter light releases more electrons per second; higher frequency gives each electron more kinetic energy. Below the threshold frequency, no electrons are released, however bright the light.

hf = Φ + KEmax ties it together.""")
t("physics", ["ap"], "AP Physics: start every FRQ from a fundamental equation",
"""Graders want to see the principle you're using: Newton's second law, conservation of energy, conservation of momentum. Write it in symbols first, then substitute.

A clear starting equation often earns points even if the algebra later slips.""")
t("physics", ["fbise"], "FSc Physics: derivations are marks you can bank",
"""Derivations repeat year after year. Learn each one as a logical sequence of steps, not as text to memorise, and practise writing them out with neat diagrams.

They're among the most dependable marks in the paper.""")

# ============================ CHEMISTRY
t("chemistry", SCI, "Chemistry tip: always include state symbols",
"""(s), (l), (g), (aq). Many mark schemes require them in equations, and they show you understand what's actually happening.

Precipitate forming? That's (s). Gas given off? (g). Dissolved ions? (aq).""")
t("chemistry", ALL, "Mole calculations: write the ratio line",
"""Moles = mass ÷ Mr. Then write the mole ratio from the balanced equation as its own line, for example "1 mol CaCO₃ : 1 mol CO₂".

That single line prevents most errors in multi-step mole questions.""")
t("chemistry", SCI, "Ionic equations: cancel the spectator ions",
"""Write the full equation, split the aqueous ionic compounds into ions, then cancel ions that appear unchanged on both sides.

Neutralisation always reduces to H⁺(aq) + OH⁻(aq) → H₂O(l).""")
t("chemistry", SCI, "Electrolysis: OIL RIG and where each ion goes",
"""Oxidation Is Loss, Reduction Is Gain (of electrons). Positive ions move to the cathode and are reduced; negative ions move to the anode and are oxidised.

Half-equations must balance in both atoms and charge.""")
t("chemistry", SCI, "Rates of reaction: say 'successful collisions'",
"""Higher temperature, concentration or surface area increases the frequency of successful collisions. Temperature also gives more particles at least the activation energy.

"More collisions" alone often doesn't earn the full mark.""")
t("chemistry", ALL, "Le Chatelier: state the shift, then the reason",
"""If a change is made to a system at equilibrium, the position shifts to oppose the change.

Raise the pressure: shifts toward fewer moles of gas. Raise the temperature: shifts in the endothermic direction. Always name the direction and give the reason.""")
t("chemistry", SCI, "Gas tests: learn the exact observation",
"""Hydrogen: lighted splint gives a squeaky pop. Oxygen: relights a glowing splint. Carbon dioxide: turns limewater milky. Ammonia: turns damp red litmus blue. Chlorine: bleaches damp litmus.

The test and the result must both be stated.""")
t("chemistry", SCI, "Ionic vs covalent: explain melting points properly",
"""Ionic compounds have high melting points because of strong electrostatic attraction between oppositely charged ions throughout a giant lattice.

Simple molecular substances melt easily because the intermolecular forces are weak, not because the covalent bonds break.""")
t("chemistry", SCI, "Isotopes: same chemistry, different mass",
"""Isotopes have the same number of protons, different numbers of neutrons. Same electron arrangement, so same chemical properties.

Relative atomic mass is the weighted average of the isotopes' masses.""")
t("chemistry", SCI, "Exothermic and endothermic: bonds explained",
"""Breaking bonds takes in energy; making bonds releases energy. A reaction is exothermic overall when more energy is released making bonds than is taken in breaking them.

On energy profile diagrams, exothermic products sit lower than reactants.""")
t("chemistry", SCI, "Titrations: concordant means within 0.10 cm³",
"""Use concordant titres (usually within 0.10 cm³ of each other) to calculate the mean. Don't include the rough titre.

Read the burette at eye level, from the bottom of the meniscus, to two decimal places ending in 0 or 5.""")
t("chemistry", SCI, "Organic chemistry: learn functional groups first",
"""Alkanes, alkenes, alcohols, carboxylic acids, esters. Once you can spot the functional group, the reactions, names and properties follow a pattern.

Bromine water decolourises with alkenes, not alkanes: a favourite exam test.""")
t("chemistry", SCI, "Percentage yield vs atom economy",
"""Percentage yield compares the product you actually got with the maximum possible. Atom economy compares the mass of the useful product with the total mass of all products.

Different questions, different formulas. Read carefully.""")
t("chemistry", ADV, "Curly arrows: start at electrons",
"""A curly arrow shows movement of an electron pair. It must start from a lone pair or a bond and point to where the pair ends up.

Arrows starting from atoms or positive charges lose marks in mechanism questions.""")
t("chemistry", ADV, "Hess's law: route A equals route B",
"""The enthalpy change from reactants to products is the same whatever the route. Draw the cycle, mark the arrows, and reverse the sign when you go against an arrow.

Neat cycles prevent sign errors.""")
t("chemistry", ADV, "Buffer solutions: what actually resists the change",
"""An acidic buffer contains a weak acid and its conjugate base in significant amounts. Added H⁺ reacts with the conjugate base; added OH⁻ reacts with the weak acid.

Explain with equations, not just "it resists pH change".""")
t("chemistry", ADV, "Intermolecular forces: rank them correctly",
"""London (induced dipole) forces < permanent dipole-dipole < hydrogen bonding, for molecules of similar size. But London forces grow with the number of electrons, so large non-polar molecules can still have high boiling points.

Context decides.""")
t("chemistry", ADV, "Transition metals: why their compounds are coloured",
"""Ligands split the d-orbitals into two energy levels. Electrons absorb light of a particular frequency to move to the higher level; the colour we see is the complementary light.

No partially filled d-subshell, no colour.""")
t("chemistry", ["fbise"], "FSc Chemistry: numericals and reactions both need daily practice",
"""Students often focus on theory and leave numericals for later. Practise a few numericals and a few reaction equations every day.

Short, steady practice beats long weekend sessions.""")

# ============================ MATHS
t("maths", ALL, "Maths tip: show your working, always",
"""Method marks are awarded for correct steps even if the final answer is wrong. A bare wrong answer scores zero.

Write each step clearly enough that an examiner can follow it in seconds.""")
t("maths", ALL, "Check your calculator mode: degrees or radians",
"""A trig answer that's wildly off often means the calculator is in the wrong mode.

Degrees for most school trigonometry; radians when the question uses π or calculus with trig functions. Check before every paper.""")
t("maths", ALL, "Round only at the very end",
"""Rounding in the middle of a calculation lets errors grow. Keep full calculator values (use the memory or ANS key) and round once, at the end, to the accuracy asked for.""")
t("maths", SCI, "Percentage change: divide by the original",
"""Percentage change = (change ÷ original) × 100. Not divided by the new value.

A price going from 80 to 100 is a 25% increase; going from 100 back to 80 is a 20% decrease.""")
t("maths", SCI, "Reverse percentages: divide by the multiplier",
"""After a 20% increase, a price is 240. The original isn't 240 − 20%. It's 240 ÷ 1.2 = 200.

Find the multiplier, then divide.""")
t("maths", SCI, "Upper and lower bounds in one rule",
"""A length of 7 cm to the nearest cm lies between 6.5 and 7.5.

For a maximum division, take the largest numerator over the smallest denominator. For a maximum subtraction, take the largest minus the smallest.""")
t("maths", SCI, "Similar shapes: k, k², k³",
"""If lengths scale by k, areas scale by k² and volumes by k³.

If two similar bottles have heights 10 cm and 20 cm, the larger holds 8 times as much, not twice as much.""")
t("maths", SCI, "Circle theorems: the reason earns the mark",
"""Calculating the angle is half the job. Many papers also give a mark for stating the theorem: "angle in a semicircle is 90°", "angles in the same segment are equal".

Learn the exact wording.""")
t("maths", SCI, "Probability trees: multiply along, add between",
"""Multiply along branches for "A and then B". Add the results of different paths for "either this or that".

For "without replacement", the second-stage fractions change. Check every branch pair adds to 1.""")
t("maths", SCI, "Simultaneous equations: check by substituting back",
"""After solving, substitute your x and y into the equation you didn't use last. If it works, you're right.

Thirty seconds of checking saves several marks.""")
t("maths", SCI, "Standard form: a quick check",
"""In standard form, A × 10ⁿ, the number A must be at least 1 and less than 10.

45 × 10³ is not standard form; 4.5 × 10⁴ is.""")
t("maths", SCI, "Quadratics: three methods, choose wisely",
"""Factorise if it factorises easily. Use the formula if it doesn't. Complete the square when you need the turning point.

The discriminant b² − 4ac tells you how many real roots before you start.""")
t("maths", SCI, "Vectors: describe the route",
"""To find a vector between two points, follow any route you know: AB = AO + OB = −a + b.

For parallel vectors, show one is a scalar multiple of the other, and say so.""")
t("maths", SCI, "Rearranging formulae: do the same to both sides",
"""Undo operations in reverse order. If the subject appears twice, gather those terms on one side and factorise it out.

Check by substituting simple numbers.""")
t("maths", SCI, "Straight lines: y = mx + c",
"""m is the gradient (rise over run), c the y-intercept. Parallel lines share a gradient. Perpendicular gradients multiply to −1.

Find the gradient first; most line questions follow from it.""")
t("maths", SCI, "Sequences: find the nth term in two steps",
"""For a linear sequence, the common difference is the coefficient of n. Then adjust: 5, 8, 11, 14 → 3n + 2.

For a quadratic sequence, half the second difference is the coefficient of n².""")
t("maths", SCI, "Pythagoras or trigonometry?",
"""Right-angled triangle, two sides known, third side needed: Pythagoras. A side and an angle involved: SOH CAH TOA.

Non-right-angled: sine rule or cosine rule.""")
t("maths", SCI, "Ratio problems: find one part first",
"""Share 300 in the ratio 2:3. Total parts = 5, one part = 60, so 120 and 180.

If you're given the difference or one share instead of the total, find one part from that.""")
t("maths", ADV, "Differentiation: stationary points in three steps",
"""Set dy/dx = 0 and solve for x. Find y. Use the second derivative to classify: positive means minimum, negative means maximum.

If the second derivative is zero, test the gradient on either side.""")
t("maths", ADV, "Integration: never forget + C",
"""Indefinite integrals need a constant of integration. Missing "+ C" costs marks, and in differential equations it decides the particular solution.

Definite integrals don't need it; the constants cancel.""")
t("maths", ADV, "Logarithms: three rules do most of the work",
"""log(ab) = log a + log b. log(a/b) = log a − log b. log(aⁿ) = n log a.

To solve for an exponent, take logs of both sides and bring the power down.""")
t("maths", ADV, "Binomial expansion: state when it's valid",
"""For (1 + x)ⁿ with n not a positive integer, the expansion is valid only for |x| < 1. For (1 + bx)ⁿ, it's |bx| < 1.

Questions often award a mark just for stating the validity condition.""")
t("maths", ADV, "Chain, product, quotient: which rule when?",
"""A function inside a function: chain rule. Two functions multiplied: product rule. One divided by another: quotient rule (or product rule with a negative power).

Many questions need two rules together.""")
t("maths", ADV, "Trig identities: start from the messier side",
"""When proving an identity, start with the more complicated side and simplify toward the other. Convert to sin and cos if you're stuck.

Never work on both sides at once.""")
t("maths", ADV, "Mechanics: draw the force diagram first",
"""Every mechanics question starts with a clear diagram: weight, normal reaction, friction, tension, applied forces, with directions.

Resolve parallel and perpendicular to the motion. Most errors start with a missing force.""")
t("maths", ADV, "Statistics: normal distribution, standardise first",
"""Convert to Z = (X − μ) ÷ σ before using tables. Sketch the curve and shade the region; it shows whether you need the probability or 1 minus it.

A quick sketch prevents most errors.""")
t("maths", ADV, "Proof by contradiction: assume the opposite",
"""Assume the statement is false, follow the logic, and reach something impossible. Therefore the original statement is true.

The classic: √2 is irrational.""")
t("maths", ADV, "Parametric equations: dy/dx = (dy/dt) ÷ (dx/dt)",
"""When x and y are both given in terms of t, differentiate each with respect to t and divide.

To find a Cartesian equation, eliminate t, often using a trig identity.""")
t("maths", ["ib", "alevel"], "Mathematical induction: the structure is the marks",
"""Basis step, assumption for n = k, inductive step to n = k + 1, conclusion. Examiners mark each stage.

Write the final conclusion sentence fully; it carries marks.""")
t("maths", ["fbise"], "FSc Maths: solve every exercise, not just the examples",
"""Board questions often come straight from textbook exercises. Students who solve every exercise question, not just the worked examples, rarely meet a surprise in the exam.""")

# ============================ BIOLOGY
t("biology", SCI, "Biology tip: enzymes are denatured, not killed",
"""Enzymes are proteins, not living things. High temperature or extreme pH changes the shape of the active site, so the substrate no longer fits.

"Denatured" earns the mark; "killed" doesn't.""")
t("biology", SCI, "Osmosis: always say 'partially permeable membrane'",
"""Osmosis is the net movement of water molecules from a dilute solution to a more concentrated solution through a partially permeable membrane.

All three parts of that definition can carry marks.""")
t("biology", SCI, "Diffusion is net movement",
"""Particles move randomly in all directions. Diffusion is the net movement from a region of higher concentration to lower, down a concentration gradient.

"Net" is the word students forget.""")
t("biology", SCI, "Graph questions: describe, then quote data",
"""For "describe", state the trend and support it with numbers from the graph: "rate increases from 2 to 8 units between 10 and 40 °C, then falls".

Without data, you rarely get full marks.""")
t("biology", SCI, "Describe vs explain: two different jobs",
"""Describe = say what happens. Explain = say why it happens, using biology.

Many students describe when asked to explain. Read the command word first.""")
t("biology", SCI, "Photosynthesis: limiting factors",
"""Light intensity, carbon dioxide concentration and temperature can each limit the rate. On a graph, the factor on the x-axis is limiting where the line rises; once it levels off, something else is limiting.""")
t("biology", SCI, "Why the left ventricle has a thicker wall",
"""It pumps blood around the whole body at high pressure. The right ventricle only pumps to the nearby lungs.

Thicker muscle, more force: structure matches function.""")
t("biology", SCI, "Aerobic vs anaerobic respiration",
"""Aerobic: glucose + oxygen → carbon dioxide + water, lots of energy. Anaerobic in muscles: glucose → lactic acid, less energy. In yeast: glucose → ethanol + carbon dioxide.

Know all three.""")
t("biology", SCI, "Genetics: genotype vs phenotype",
"""Genotype is the alleles (Bb). Phenotype is the observable feature (brown eyes).

In genetic diagrams, show parental genotypes, gametes, offspring genotypes and phenotypes, with the ratio.""")
t("biology", SCI, "Mitosis vs meiosis in one line each",
"""Mitosis: one division, two genetically identical diploid cells, for growth and repair. Meiosis: two divisions, four genetically different haploid gametes.""")
t("biology", SCI, "Natural selection: the five-step answer",
"""Variation exists. Some variants are better adapted. They survive and reproduce more. They pass on their alleles. Over generations, the allele frequency changes.

Use all five steps.""")
t("biology", SCI, "Surface area to volume ratio explains a lot",
"""Small organisms rely on diffusion because their surface area to volume ratio is large. Larger organisms need lungs, gills, villi and transport systems.

It's a recurring idea worth understanding properly.""")
t("biology", ADV, "Water potential: from high to low",
"""Water moves from a region of higher (less negative) water potential to lower (more negative) water potential. Pure water has a water potential of zero.

Use "water potential" language consistently at A Level.""")
t("biology", ADV, "Protein synthesis: transcription then translation",
"""Transcription: DNA → mRNA in the nucleus. Translation: mRNA → polypeptide at the ribosome, with tRNA bringing amino acids matched by anticodon to codon.

Order and location both matter.""")
t("biology", ADV, "Statistical tests in biology: choose by question",
"""Comparing means: t-test. Testing association between categories: chi-squared. Correlation between two variables: Spearman's rank.

Then compare the calculated value with the critical value at p = 0.05.""")
t("biology", ADV, "Immunity: B cells and T cells",
"""B cells produce antibodies; T helper cells coordinate the response; T killer cells destroy infected cells. Memory cells make the secondary response faster and stronger.

Vaccination works by creating memory cells without the disease.""")
t("biology", ["fbise"], "FSc Biology: diagrams are worth practising",
"""Labelled diagrams appear often and are easy marks when practised: neat, labelled lines, no shading.

Draw each major diagram a few times before the exams.""")
t("biology", ADV, "Homeostasis: negative feedback",
"""A change from the norm is detected, a response brings conditions back. Blood glucose, body temperature and water balance all work this way.

Name the receptor, the coordinator and the effector.""")

# ============================ COMPUTER SCIENCE
t("cs", ["olevel", "igcse", "alevel"], "Computer Science tip: trace tables catch logic errors",
"""Before trusting an algorithm, dry-run it with a trace table: one column per variable, one row per step.

Exam papers set trace-table questions often, and the same habit debugs your own code.""")
t("cs", ["olevel", "igcse", "alevel"], "Pseudocode: follow your board's conventions",
"""Cambridge uses specific keywords: DECLARE, INPUT, OUTPUT, IF...THEN...ENDIF, FOR...NEXT. Writing in the expected style makes answers clear to examiners.""")
t("cs", ["olevel", "igcse", "gcse"], "Binary and hex: convert through denary",
"""Hex digit = 4 bits. To convert hex to binary, write each hex digit as 4 bits: 3F → 0011 1111.

Know the place values 128, 64, 32, 16, 8, 4, 2, 1 by heart.""")
t("cs", ["olevel", "igcse", "gcse"], "Logic gates: write the truth table first",
"""For any circuit, list all input combinations and work through each gate column by column.

Two inputs: 4 rows. Three inputs: 8 rows.""")
t("cs", ["olevel", "igcse", "alevel", "gcse"], "Linear search vs binary search",
"""Linear search checks items one by one and works on any list. Binary search halves the search each step but needs a sorted list.

The "needs a sorted list" point is a common exam mark.""")
t("cs", ["alevel", "olevel", "igcse"], "Validation vs verification",
"""Validation checks data is reasonable (range check, length check, type check). Verification checks data was entered correctly (double entry, visual check).

Different purposes, often confused.""")
t("cs", ["alevel"], "A Level CS: practise writing code by hand",
"""In the paper, there's no IDE to catch syntax or logic errors. Practise writing functions on paper, then type and test them.

The habit makes exam answers much cleaner.""")
