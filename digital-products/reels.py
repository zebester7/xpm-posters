"""Digital package reels. Same renderer as ../global-reels, own scripts, drawings and offers.
Framework: hook = a claim that feels wrong; loop = answer held through a countdown; interruption = tempting answer struck out;
payoff at about 70 %; offer only after the payoff.   python3 reels.py [--stills] [IDs]"""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parent/"global-reels"))
import render as V, heroes as Q
from scripts import R
T,rr,svg=Q.T,Q.rr,Q.svg; W,N,O,Y,RR,B=Q.W,Q.N,Q.O,Q.Y,Q.RR,Q.B
def board(a,b): return svg(900,430,rr(60,20,780,390,40,W)+T(450,190,110 if len(a)>11 else 150,a,N)+T(450,350,120,b,RR))
def hero(k):
    if k=="neg": return board("−3²","≠ 9")
    if k=="root": return board("√(9 + 16)","≠ 7")
    if k=="prod": return board("x² · sin x","≠ 2x · cos x")
    if k=="log": return board("log 2 + log 5","≠ log 7")
    if k=="temp":
        th=lambda x,h,l:rr(x-34,30,68,330,34,W)+f"<circle cx='{x}' cy='390' r='66' fill='{W}'/><circle cx='{x}' cy='390' r='46' fill='{RR}'/>"+rr(x-15,370-h,30,h+20,15,RR)+T(x+150,220,84,l)
        return svg(900,470,th(130,110,"10 °C")+f"<path d='M425 200 H510' stroke='{Y}' stroke-width='14'/><path d='M500 168 L548 200 L500 232Z' fill='{Y}'/>"+th(610,220,"20 °C"))
    if k=="ball": return svg(900,480,f"<path d='M300 460 C330 60 570 60 600 460' stroke='{W}' stroke-width='10' stroke-dasharray='24 18' fill='none'/><circle cx='450' cy='150' r='62' fill='{O}'/><path d='M405 110 Q450 150 405 192 M495 110 Q450 150 495 192' stroke='{N}' stroke-width='7' fill='none'/>"+T(450,60,56,"v = 0",Y)+T(450,330,80,"a = ?")+f"<path d='M190 460 H710' stroke='{W}' stroke-width='10'/>")
    if k=="square": return svg(900,430,rr(60,20,780,390,40,W)+T(450,185,140,"(x + 5)²",N)+T(450,345,110,"≠ x² + 25",RR))
    if k=="cat": return svg(900,480,rr(60,10,780,460,36,W)+f"<path d='M140 60 V400 H790' stroke='{N}' stroke-width='10' fill='none'/><path d='M140 400 C230 220 380 150 780 145' stroke='{B}' stroke-width='16' fill='none'/>"+T(630,235,48,"no catalyst",B)+T(300,110,54,"+ catalyst?",O)+T(465,448,36,"time",N)+f"<text x='108' y='240' font-size='36' font-weight='800' font-family='Inter' text-anchor='middle' fill='{N}' transform='rotate(-90 108 240)'>product</text>")
    raise KeyError(k)
V.hero=hero
def D(id,theme,label,*a,**k): V.THEME[id]=theme; V.REG[id]=label; V.VOICE[id]=("af_heart","en-us") if id in("SAT","AP") else ("bf_emma","en-gb"); return R("DP-"+id,id,*a,**k)
REELS=[
D("SAT","#0B3C8C","DIGITAL SAT · PRACTICE","SAT MATH","(x + 5)² is NOT x² + 25","(x + 5)² is *not x² + 25*","X plus five, all squared. If you wrote x squared plus twenty five, you just lost something.","square",
 "(x + 5)² = x² + bx + 25. What is b?","X plus five, squared, equals x squared, plus b x, plus twenty five. What's b? Lock it in.",["0","10","5"],0,1,"You squared each piece. The middle vanished.","Zero? That's what you're saying when you skip the middle term. And it's not zero.",
 "Squared means *times itself*","Squared just means, multiply it by itself.",[("(x + 5)(x + 5)","So write it out twice."),("5x + 5x = 10x","Five x, and another five x. There's your missing piece.")],
 "b = 10","Double the product: 2 · x · 5","Ten. Whenever you square a sum, there's a middle term.","squaring a binomial","#SATMath #Algebra"),
D("IGCSE","#0B5A75","IGCSE · PRACTICE","IGCSE PHYSICS","20 °C is NOT twice as hot as 10 °C","20 °C is not *twice* 10 °C","Twenty degrees is not twice as hot as ten degrees. And that mistake costs real marks.","temp",
 "A gas goes from 10 °C to 20 °C at constant volume. Its pressure…","A sealed gas goes from ten to twenty degrees Celsius. What happens to its pressure?",["doubles","rises about 3.5%","stays the same"],0,1,"Celsius doesn't start at zero energy.","Doubles? That only works if your scale starts at absolute zero. Celsius doesn't.",
 "Change it to *kelvin*","So before anything else, change to kelvin.",[("10 °C = 283 K","Ten degrees is two hundred and eighty three."),("20 °C = 293 K","Twenty is two hundred and ninety three."),("293 ÷ 283 = 1.035","Divide them. It barely moves.")],
 "+3.5%","Gas question? Kelvin first","About three and a half percent. Gas question? Kelvin first.","gas pressure and temperature","#IGCSEPhysics #GasLaws"),
D("OCR","#5B2A86","OCR · GCSE & A LEVEL","GCSE MATHS","√(9 + 16) is NOT 3 + 4","√(9 + 16) is *not 7*","Root nine is three. Root sixteen is four. So the answer's seven, right? No.","root",
 "What is √(9 + 16) ?","The square root of, nine plus sixteen. What do you get?",["7","5","12"],0,1,"You can't split a root over a plus.","Seven means you split the root across a plus sign. That's never allowed.",
 "Add first, *then root*","Treat the root like a bracket. Do the inside first.",[("9 + 16 = 25","Nine plus sixteen is twenty five."),("√25","Now take the root.")],
 "5","Roots split over ×, never over +","Five. Roots split over times. Never over plus.","surds and roots","#GCSEMaths #Surds"),
D("AP","#8C2F1B","AP SCIENCE & MATH","AP CALCULUS","The derivative of x² sin x is NOT 2x cos x","It's not *2x cos x*","The derivative of x squared, times sine x. Most people's first answer is wrong.","prod",
 "d/dx ( x² · sin x ) = ?","Differentiate x squared, times sine x. Which one?",["2x cos x","2x sin x + x² cos x","2x sin x"],0,1,"You can't just multiply the derivatives.","Two x cosine x? You differentiated each piece and multiplied. That's the trap.",
 "One at a time: *product rule*","Two functions multiplied means product rule. Take turns.",[("2x · sin x","Differentiate the first, keep the second."),("x² · cos x","Keep the first, differentiate the second.")],
 "Add them","2x sin x + x² cos x","Then add them. Two x sine x, plus x squared cosine x.","the product rule","#APCalculus #ProductRule"),
D("AL","#0B3C8C","A LEVEL · PRACTICE","A LEVEL PHYSICS","At the top of a throw, acceleration is NOT zero","At the top, acceleration *isn't zero*","Throw a ball straight up. At the very top it stops. But its acceleration is not zero.","ball",
 "A ball is at the top of its flight. Its acceleration is…","Ignore air resistance. At the very top, what is the ball's acceleration?",["zero","9.81 m/s² down","9.81 m/s² up"],0,1,"Velocity is zero. Acceleration isn't.","Zero is its velocity. You've mixed up two different things.",
 "What force *is still there?*","Ask yourself. Did gravity switch off?",[("Only force: its weight, down","No. Weight is still pulling it down."),("a = F ÷ m = mg ÷ m = g","So the acceleration is still g.")],
 "9.81 m/s²","Downwards, the whole way","Nine point eight one, downwards, for the whole flight.","projectiles and free fall","#ALevelPhysics #Mechanics"),
D("AQA","#0B6B53","AQA · GCSE & A LEVEL","GCSE CHEMISTRY","A catalyst does NOT give you more product","A catalyst won't give you *more product*","Add a catalyst, and the reaction flies. But you don't get any more product. So what are you paying for?","cat",
 "Same reactants, plus a catalyst. The amount of product…","Same reactants, one catalyst added. What happens to the amount of product you end up with?",["goes up","stays the same","goes down"],0,1,"Faster isn't more.","Goes up? That mixes up faster with more. They're not the same thing.",
 "What sets the *amount?*","So what decides how much you make?",[("Amount: how much reactant you start with","Only how much reactant you started with."),("Catalyst: lower activation energy","The catalyst just gives it an easier route, with a lower activation energy.")],
 "Same","Same amount, reached sooner","The same amount. You just get there sooner.","catalysts and rate of reaction","#GCSEChemistry #Catalysts"),
D("IB","#5B2A86","IB DIPLOMA & MYP","IB MATHS","log 2 + log 5 is NOT log 7","log\u00a02\u00a0+\u00a0log\u00a05 *isn't log\u00a07*","Log two plus log five. It looks like log seven. It's something much nicer.","log",
 "log₁₀ 2 + log₁₀ 5 = ?","Log two, plus log five, both base ten. What's the answer?",["log 7","1","10"],0,1,"Adding logs never adds the numbers.","Log seven? Adding logs does not add the numbers inside.",
 "Adding logs *multiplies*","Here's the rule. When you add logs, you multiply the insides.",[("log (2 × 5)","Two times five."),("log₁₀ 10","That's log ten, base ten.")],
 "1","Add logs = multiply inside","Exactly one. No calculator needed.","laws of logarithms","#IBMath #Logarithms"),
]
# Spread the right answer over A / B / C (all written as option B)
for r in REELS:
    j={"DP-IGCSE":2,"DP-AP":0,"DP-AL":2,"DP-IB":0}.get(r["id"])
    if j is not None: r["opts"][1],r["opts"][j]=r["opts"][j],r["opts"][1]; r["wrong"]=1 if r["wrong"]==j else r["wrong"]; r["right"]=j
def C(h,c,p,say): return (h,c,p,"xpmtutors.com/practice",say)
END=" At X P M tutors dot com."
V.CTA.update({
"SAT":C("Fix it before *test day*","360+ timed SAT tests",["Every question explained","$15 a month · no auto-renewal"],"Want to catch more of these? Our SAT plan has over three hundred and sixty timed tests, and every answer is explained. Fifteen dollars for a month."+END),
"IGCSE":C("Find your *weak chapter*","100 tests per subject",["Cambridge or Edexcel","$25 a month, per board"],"Find your weak chapters now, not in the exam. One hundred tests in every IGCSE subject. Twenty five dollars a month, for your board."+END),
"OCR":C("Practise for *your board*","1,000 OCR tests",["GCSE and A Level, all explained","$25 a month · no auto-renewal"],"Sitting OCR? Practise for OCR. One thousand tests, every answer explained. Twenty five dollars for a month."+END),
"AP":C("10 AP courses, *one plan*","1,000 AP tests",["Physics, Chem, Bio, Calc, Stats","$25 a month · no auto-renewal"],"Taking more than one AP? All ten of our courses are in one plan. Twenty five dollars for a month."+END),
"AL":C("Start the chapter *you avoid*","A Level tests by topic",["Cambridge or Edexcel","$25 a month, per board"],"Got a chapter you keep avoiding? Start with one short test. Twenty five dollars a month, for your board."+END),
"AQA":C("Turn revision *into marks*","1,000 AQA tests",["GCSE and A Level, all explained","$25 a month · no auto-renewal"],"Stop rereading. Start testing. One thousand AQA tests, every answer explained. Twenty five dollars for a month."+END),
"IB":C("Spend time where *it counts*","700 IB tests",["Sciences, Maths AA and AI","$25 a month · no auto-renewal"],"Seven hundred IB tests, every answer explained, so you only revise what you get wrong. Twenty five dollars for a month."+END),
})
if __name__=="__main__":
    a=sys.argv[1:]; st="--stills" in a; want={x for x in a if x[0]!="-"}; V.OUT=H; kok=None
    if not st:
        from kokoro_onnx import Kokoro; kok=Kokoro(str(V.TTS/"kokoro-v1.0.onnx"),str(V.TTS/"voices-v1.0.bin"))
    with V.sync_playwright() as p:
        pg=p.chromium.launch().new_page(viewport=dict(width=V.W,height=V.H))
        for r in REELS:
            if not want or r["id"] in want: print(r["id"],f"{V.build(r,kok,pg,st):.1f}s",flush=True)
