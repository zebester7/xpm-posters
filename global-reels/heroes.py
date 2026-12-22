import html
F="font-family='Inter' font-weight='800' text-anchor='middle'"
def svg(w,h,b): return f"<svg width='{w}' height='{h}' viewBox='0 0 {w} {h}' xmlns='http://www.w3.org/2000/svg'>{b}</svg>"
def T(x,y,s,t,c="#fff",e=""): return f"<text x='{x}' y='{y}' font-size='{s}' fill='{c}' {F} {e}>{html.escape(t)}</text>"
W="#fff"; N="#0B1F3A"; O="#F7841E"; B="#0B4AA2"; G="#1F9D55"; RR="#D93B3B"; Y="#FFD24A"
def rr(x,y,w,h,r,f,e=""): return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{f}' {e}/>"
def hero(k):
    k,_,a=k.partition(":")
    if k=="tags":
        tag=lambda x,t,c,tc:f"<g transform='translate({x},70)'><path d='M50 0 H250 Q270 0 270 20 V230 Q270 250 250 250 H50 L0 125 Z' fill='{c}'/><circle cx='48' cy='125' r='15' fill='{N}'/>{T(160,152,74,t,tc)}</g>"
        return svg(900,470,tag(60,"$80",W,N)+tag(560,"$100",Y,N)+f"<path d='M350 195 H520' stroke='{W}' stroke-width='14'/><path d='M505 165 L548 195 L505 225Z' fill='{W}'/>"+T(440,160,42,"+25%")+f"<path d='M700 350 C700 440 200 440 200 360' stroke='{Y}' stroke-width='14' fill='none' stroke-dasharray='26 18'/><path d='M168 372 L200 326 L232 372Z' fill='{Y}'/>"+rr(370,372,160,84,42,Y)+T(450,434,62,"?%",N))
    if k=="road":
        car=lambda x,y,c,f:f"<g transform='translate({x},{y}) scale({f},1)'><path d='M-90 30 V0 Q-88 -14 -60 -16 L-35 -50 H35 L62 -16 Q90 -12 90 8 V30Z' fill='{c}'/><path d='M-28 -42 H-2 V-16 H-46Z M8 -42 H30 L50 -16 H8Z' fill='{N}'/><circle cx='-50' cy='32' r='20' fill='{N}'/><circle cx='50' cy='32' r='20' fill='{N}'/><circle cx='-50' cy='32' r='8' fill='{W}'/><circle cx='50' cy='32' r='8' fill='{W}'/></g>"
        return svg(900,440,rr(0,60,900,320,40,"#22334F")+f"<path d='M30 220 H870' stroke='{Y}' stroke-width='10' stroke-dasharray='50 34'/>"+car(200,140,O,1)+T(560,170,92,"60 mph →")+car(700,300,W,-1)+T(330,335,92,"← 40 mph"))
    if k=="sentence": return f"<div style='background:#fff;color:{N};border-radius:36px;padding:60px 56px;font-size:70px;font-weight:800;line-height:1.3;width:900px;text-align:left'>“{html.escape(a).replace('____',f'<span style=color:{O}>have</span>')}”</div>"
    if k=="eq": return svg(900,430,rr(60,20,780,390,40,W)+T(450,170,120,a,N)+f"<path d='M130 220 H770' stroke='{N}' stroke-width='5' opacity='.25'/>"+T(300,340,86,"÷ x",RR)+T(600,340,86,"÷ x",RR)+f"<path d='M190 310 L410 310 M490 310 L710 310' stroke='{RR}' stroke-width='0'/>")
    if k=="cal":
        m,d=a.split(":"); return svg(560,520,rr(20,40,520,460,44,W)+f"<path d='M20 84 Q20 40 64 40 H496 Q540 40 540 84 V180 H20Z' fill='{RR}'/>"+T(280,140,84,m)+T(280,430,250,d,N)+"".join(rr(x,0,26,90,13,N) for x in (130,404)))
    if k=="calc":
        l,_,r=a.partition("="); keys="".join(rr(190+c*140,250+q*82,116,62,16,(O if c==3 else "#3B4E6E")) for c in range(4) for q in range(3))
        return svg(900,540,rr(130,0,640,520,50,"#16243C","stroke='#fff' stroke-width='6'")+rr(180,40,540,170,22,"#CFE8D5")+f"<text x='205' y='{112 if r else 150}' font-size='{60 if r else 100}' fill='{N}' font-family='Inter' font-weight='700'>{l}</text>"+(f"<text x='695' y='188' font-size='78' fill='{N}' font-family='Inter' font-weight='800' text-anchor='end'>{r}</text>" if r else f"<text x='695' y='155' font-size='96' fill='{RR}' font-family='Inter' font-weight='800' text-anchor='end'>= ?</text>")+keys)
    if k=="brake":
        def row(y,v,L,c,q): return T(110,y+58,64,v)+T(110,y+100,30,"mph")+rr(220,y+10,L,80,14,c)+T(220+L/2,y+66,48,q,N)
        return svg(900,420,row(40,"30",150,Y,"1×")+row(220,"60",620,O,"??? ×")+f"<path d='M220 340 H870' stroke='#fff' stroke-width='6' stroke-dasharray='20 14'/>"+T(545,400,40,"braking distance"))
    if k=="ruler":
        t="".join(f"<path d='M{60+i*39} 210 V{210+(70 if i%10==0 else 50 if i%5==0 else 30)}' stroke='{N}' stroke-width='{6 if i%10==0 else 3}'/>" for i in range(21))
        return svg(900,400,f"<path d='M60 120 H468' stroke='{W}' stroke-width='22' stroke-linecap='round'/><path d='M468 120 H640' stroke='{Y}' stroke-width='22' stroke-dasharray='16 12'/>"+T(690,140,70,"?",Y)+rr(20,210,860,150,16,Y)+t+T(60,340,50,"7",N)+T(450,340,50,"8",N)+T(840,340,50,"9",N))
    if k=="pan":
        import random; rnd=random.Random(4)
        b="".join(f"<circle cx='{rnd.randint(170,640)}' cy='{rnd.randint(190,350)}' r='{rnd.randint(14,34)}' fill='#fff' fill-opacity='.75' stroke='#fff' stroke-width='4'/>" for _ in range(17))
        return svg(900,500,"".join(f"<path d='M{x} 110 q-26 -30 0 -55 q26 -28 0 -52' stroke='#fff' stroke-width='12' fill='none' stroke-linecap='round' opacity='.7'/>" for x in (270,405,540))+f"<path d='M110 140 H700 V360 Q700 410 650 410 H160 Q110 410 110 360Z' fill='#4DA3FF' stroke='#fff' stroke-width='14'/>"+rr(700,190,180,36,18,W)+b+"".join(f"<path d='M{x} 485 q-22 -34 0 -62 q22 28 0 62' fill='{Y}'/>" for x in range(200,640,70)))
    if k=="bars": return svg(900,480,f"<path d='M120 420 H780' stroke='#fff' stroke-width='8'/>"+rr(190,180,190,240,18,W)+rr(520,120,190,300,18,Y)+T(285,320,80,"40%",N)+T(615,300,80,"50%",N)+T(285,470,40,"last year")+T(615,470,40,"this year")+f"<path d='M300 130 C360 50 480 40 560 90' stroke='#fff' stroke-width='10' fill='none'/>"+T(420,45,54,"+ ?%"))
    if k=="split":
        x,y=a.split(":"); hl=lambda s,o:s
        return svg(900,420,rr(20,20,860,170,40,W)+T(450,140,110,x,N)+rr(20,220,860,170,40,Y)+T(450,340,110,y,N))
    if k=="clock":
        import math; tk="".join(f"<path d='M{250+190*math.sin(i*math.pi/6)} {250-190*math.cos(i*math.pi/6)} L{250+212*math.sin(i*math.pi/6)} {250-212*math.cos(i*math.pi/6)}' stroke='{N}' stroke-width='9'/>" for i in range(12))
        hx,hy=250+110*math.sin(math.radians(262.5)),250-110*math.cos(math.radians(262.5))
        return svg(900,500,f"<circle cx='250' cy='250' r='235' fill='#fff'/>{tk}<path d='M250 250 L{hx} {hy}' stroke='{N}' stroke-width='20' stroke-linecap='round'/><path d='M250 250 L85 250' stroke='{O}' stroke-width='12' stroke-linecap='round'/><circle cx='250' cy='250' r='15' fill='{N}'/>"+T(690,200,96,"8:45")+T(690,290,62,"+ 1 h 50 min",Y)+T(690,410,96,"= ?"))
    if k=="map": return svg(900,480,rr(20,20,860,440,36,"#DDF0D8")+f"<path d='M20 330 C200 250 300 420 520 330 S800 240 880 300' stroke='#8CC7F5' stroke-width='46' fill='none'/><path d='M20 130 L880 230 M330 20 L420 460' stroke='#fff' stroke-width='20'/><path d='M230 190 L660 190' stroke='{RR}' stroke-width='10' stroke-dasharray='22 14'/>"+"".join(f"<path d='M{x} 190 C{x-62} 110 {x-48} 60 {x} 60 S{x+62} 110 {x} 190Z' fill='{c}'/><circle cx='{x}' cy='108' r='18' fill='#fff'/>" for x,c in ((230,RR),(660,B)))+rr(370,140,150,70,20,N)+T(445,190,46,"4 cm")+rr(560,370,290,66,18,N)+T(705,418,42,"1 : 25 000"))
    if k=="buckle": return svg(900,480,f"<circle cx='800' cy='90' r='64' fill='{Y}'/>"+"".join(f"<path d='M800 90 m0 -84 v-30' stroke='{Y}' stroke-width='12' transform='rotate({d} 800 90)'/>" for d in range(0,360,45))+f"<path d='M60 60 L300 400' stroke='#5A6B88' stroke-width='92'/><path d='M60 60 L300 400' stroke='#7F8FAA' stroke-width='60' stroke-dasharray='8 10'/><g transform='rotate(-35 330 330)'>"+rr(250,280,170,190,22,"#D7DEE8")+rr(290,320,90,60,14,"#9AA7B9")+"</g>"+rr(500,220,360,110,28,W)+T(680,295,58,"metal 60 °C",RR)+rr(500,352,360,110,28,W)+T(680,427,58,"fabric 60 °C",RR))
    if k=="nail":
        nl=lambda y,c,r:f"<g transform='translate(0,{y})'>"+rr(120,-44,30,88,8,c)+f"<path d='M150 -20 H600 L680 0 L600 20 H150Z' fill='{c}'/>{r}</g>"
        sp="".join(f"<circle cx='{170+i*37}' cy='{(-12,10,-4)[i%3]}' r='{(17,12,20)[i%3]}' fill='#8A3B12'/>" for i in range(12))
        return svg(900,420,nl(110,"#DCE3EC","")+T(790,130,56,"5.0 g")+nl(290,"#B5561C",sp)+T(790,310,56,"? g",Y))
    if k=="money":
        n=lambda x,y,t,c:rr(x,y,250,150,22,c)+f"<circle cx='{x+125}' cy='{y+75}' r='62' fill='#fff' fill-opacity='.35'/>"+T(x+125,y+94,54,t,N)
        return svg(900,400,n(10,190,"200",W)+n(325,120,"+10%",Y)+n(640,50,"+10%",Y)+f"<path d='M140 160 C200 60 280 50 380 100 M460 90 C520 0 600 -10 690 36' stroke='#fff' stroke-width='10' fill='none'/>"+T(135,390,44,"AED now")+T(450,325,44,"year 1")+T(765,255,44,"year 2"))
    if k=="moon": return svg(900,480,"".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='#fff'/>" for x,y,r in ((90,80,5),(230,40,4),(820,60,6),(700,140,4),(60,220,4),(860,220,5)))+f"<path d='M0 480 Q450 230 900 480Z' fill='#D9DDE6'/><ellipse cx='260' cy='430' rx='56' ry='15' fill='#B4BBC8'/><ellipse cx='650' cy='420' rx='70' ry='18' fill='#B4BBC8'/>"+f"<path d='M395 130 V92 Q395 72 415 72 H485 Q505 72 505 92 V130' stroke='{O}' stroke-width='18' fill='none'/>"+rr(310,125,280,230,34,O)+rr(350,125,20,230,0,"#C96611")+rr(530,125,20,230,0,"#C96611")+T(450,268,80,"10 kg"))
    if k=="plant": return svg(900,500,f"<path d='M0 0 H450 V500 H0Z' fill='#8FD0FF' /><path d='M450 0 H900 V500 H450Z' fill='#10203F'/><circle cx='130' cy='110' r='58' fill='{Y}'/><path d='M790 60 A62 62 0 1 0 830 160 A50 50 0 1 1 790 60' fill='#F4F1DE'/><path d='M450 400 V190' stroke='#2E8B45' stroke-width='18'/><path d='M450 300 C330 300 280 220 270 160 C380 160 440 210 450 300Z' fill='#35A653'/><path d='M450 260 C570 260 620 180 630 120 C520 120 460 170 450 260Z' fill='#35A653'/><path d='M360 390 H540 L515 490 H385Z' fill='{O}'/>")
    raise KeyError(k)
