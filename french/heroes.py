import html
F="font-family='Inter' font-weight='800' text-anchor='middle'"
W="#fff"; N="#0B1F3A"; O="#F7841E"; B="#0B4AA2"; RR="#D93B3B"; Y="#FFD24A"; LB="#C9D6EC"
def svg(w,h,b): return f"<svg width='{w}' height='{h}' viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg'>{b}</svg>"
def T(x,y,s,t,c=W,e=""): return f"<text x='{x}' y='{y}' font-size='{s}' fill='{c}' {F} {e}>{html.escape(t)}</text>"
def rr(x,y,w,h,r,f,e=""): return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{f}' {e}/>"
def bub(x,y,w,h,f,tail): return rr(x,y,w,h,44,f)+f"<path d='M{tail} {y+h-6} h70 l-60 62 Z' fill='{f}'/>"
def hero(k):
    if k=="cake":
        fl=lambda x:f"<path d='M{x} 20 q34 44 0 70 q-34 -26 0 -70' fill='{Y}'/>"
        return svg(700,520,fl(290)+fl(410)+T(290,205,140,"1",O)+T(410,205,140,"6",O)+rr(170,220,360,120,24,W)+f"<path d='M170 262 q30 50 60 0 q30 50 60 0 q30 50 60 0 q30 50 60 0 q30 50 60 0 q30 50 60 0 V244 q0 -24 -24 -24 H194 q-24 0 -24 24Z' fill='{RR}'/>"+rr(100,340,500,130,24,Y)+rr(100,385,500,22,0,O)+rr(60,470,580,22,11,W))
    if k=="shop":
        aw="".join(f"<path d='M{80+i*92} 150 h92 v60 a46 46 0 0 1 -92 0Z' fill='{RR if i%2 else W}'/>" for i in range(8))
        cols=[O,B,RR,"#1F9D55",N,Y,B]
        bk="".join(rr(142+i*40,430-h,34,h,5,cols[i]) for i,h in enumerate([120,95,130,105,125,90,115]))
        return svg(900,540,rr(80,40,736,470,20,"#F3E3C8")+rr(80,30,736,126,20,N)+T(448,118,76,"LIBRAIRIE",Y)+aw+rr(125,290,310,150,12,W)+bk+rr(560,280,170,230,14,B)+rr(585,305,120,100,8,LB)+f"<circle cx='705' cy='430' r='11' fill='{Y}'/>")
    if k=="sum":
        t=lambda x,w,a,b,c:rr(x,120,w,220,36,c)+T(x+w/2,245,96,a,N)+T(x+w/2,308,38,b,N)
        return svg(920,440,T(460,80,56,"quatre-vingt-dix-neuf",Y)+t(20,350,"4×20","quatre-vingt",W)+T(410,260,90,"+")+t(450,190,"10","dix",W)+T(680,260,90,"+")+t(720,180,"9","neuf",W)+T(460,430,76,"= 99",Y))
    if k=="ticket":
        return svg(900,420,f"<g transform='rotate(-4 450 210)'>"+rr(60,50,780,310,32,W)+f"<path d='M610 60 V350' stroke='{LB}' stroke-width='8' stroke-dasharray='20 16'/>"+rr(60,50,550,80,32,O)+T(330,107,46,"MON VOYAGE",N)+T(335,245,92,"J’ai allé",RR)+T(335,318,46,"à Paris",N)+T(725,190,54,"PARIS",B)+f"<path d='M725 215 l-34 110 h16 l10 -34 h16 l10 34 h16Z' fill='{B}'/></g>")
    if k=="silent":
        def w(y,a,z): return rr(130,y,640,136,34,W)+f"<text x='450' y='{y+98}' font-size='92' {F} fill='{N}'>{a}<tspan fill='{RR}' opacity='.45' text-decoration='line-through'>{z}</tspan></text>"
        return svg(900,480,w(10,"peti","t")+w(168,"gran","d")+w(326,"Pari","s"))
    if k=="tu":
        return svg(900,460,bub(60,20,400,230,W,120)+T(260,175,130,"tu ?",RR)+bub(420,190,430,200,Y,700)+T(635,325,110,"vous ?",N))
