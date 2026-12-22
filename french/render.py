"""python3 render.py [IDs] | --stills ID   Renders 1080x1920 30 fps reels: animated scenes, female voice, original music bed, SFX.
Needs ~/tts Kokoro model files and BED (longform/make_bed.py output)."""
import base64, html, os, re, subprocess, sys
from pathlib import Path
import cv2, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from playwright.sync_api import sync_playwright
HERE=Path(__file__).parent; sys.path.insert(0,str(HERE))
from scripts import REELS, CTA; from heroes import hero
TTS=Path(os.environ.get("TTS_DIR","/home/claude/tts")); BED=os.environ.get("BED","/home/claude/lf/music/bed_loop.wav")
OUT=Path(os.environ.get("OUT",HERE)); SR=48000; FPS=30; W,H=1080,1920
LOGO=base64.b64encode((HERE.parent/"sat-content-kit/XPM_Logo.png").read_bytes()).decode()
VOICE={"US":("af_heart","en-us"),"UK":("bf_emma","en-gb"),"AU":("bf_emma","en-gb"),"GU":("bf_emma","en-gb"),"FR":("af_heart","en-us")}
REG={"US":"DIGITAL SAT · USA","UK":"GCSE & A LEVEL · UK","AU":"LANTITE · AUSTRALIA","GU":"IGCSE & A LEVEL · GULF","FR":"LEARN FRENCH · LIVE ONLINE"}
THEME={"US":"#0B3C8C","UK":"#5B2A86","AU":"#0B6B53","GU":"#0B5A75","FR":"#4A2C8F"}
CSS="""*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;font-family:Inter,sans-serif;color:FG;overflow:hidden;position:relative}
.hd{position:absolute;left:64px;top:150px;display:flex;align-items:center;gap:22px}.hd img{width:104px}.hd b{display:block;font-size:40px;font-weight:800}.hd span{font-size:25px;font-weight:700;letter-spacing:1.5px;opacity:.8}
.m{position:absolute;left:60px;right:60px;top:300px;height:1180px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:GAPpx}
.pill{padding:14px 34px;border-radius:40px;background:#F7841E;color:#0B1F3A;font-weight:800;font-size:34px;letter-spacing:1.5px}
h1{font-size:112px;line-height:1.06;font-weight:800;letter-spacing:-3px;text-wrap:balance}h1 em{font-style:normal;color:EM}
h2{font-size:80px;line-height:1.1;font-weight:800;letter-spacing:-2px;text-wrap:balance}h2 em{font-style:normal;color:EM}
.q{background:#fff;color:#0B1F3A;border-radius:36px;padding:46px 48px;font-size:62px;line-height:1.24;font-weight:800;width:100%;box-shadow:0 10px 30px rgba(11,31,58,.12);text-wrap:balance}
.o{width:100%;display:flex;align-items:center;gap:32px;background:#fff;color:#0B1F3A;border-radius:32px;padding:28px 36px;font-size:60px;font-weight:800;border:6px solid #C9D6EC;text-align:left}
.o i{font-style:normal;width:80px;height:80px;border-radius:50%;background:#0B4AA2;color:#fff;font-size:42px;display:flex;align-items:center;justify-content:center;flex:none}
.o.bad{background:#FDE4E4;border-color:#D93B3B}.o.bad span{text-decoration:line-through;text-decoration-thickness:6px}.o.bad i{background:#D93B3B}
.n{background:#0B1F3A;color:#fff;border-radius:32px;padding:38px 44px;font-size:52px;line-height:1.25;font-weight:700;width:100%;text-wrap:balance}
.s{background:#fff;color:#0B1F3A;border-radius:34px;padding:44px 44px;font-size:58px;line-height:1.22;font-weight:800;width:100%;border-left:18px solid #F7841E;text-align:left}
.big{font-weight:800;letter-spacing:-5px;line-height:1}.sub{background:#fff;color:#0B1F3A;border-radius:32px;padding:32px 44px;font-size:54px;font-weight:800;line-height:1.2;text-wrap:balance}
.card{background:#fff;color:#0B1F3A;border-radius:44px;padding:50px 44px;width:100%}.card b{display:block;font-size:66px;color:#0B4AA2;font-weight:800;letter-spacing:-1px;white-space:nowrap}.card p{font-size:43px;font-weight:600;margin-top:22px;white-space:nowrap}
.wa{background:#1F9D55;color:#fff;border-radius:36px;padding:32px 20px;width:100%;font-size:40px;font-weight:700}.wa b{display:block;font-size:84px;font-weight:800;letter-spacing:-1px}.url{font-size:58px;font-weight:800;letter-spacing:-1px;white-space:nowrap}"""
def hl(t):
    t=html.escape(t); t=re.sub(r"~~(.+?)~~",r"<s style='color:#D93B3B;opacity:.75'>\1</s>",t); return re.sub(r"\*(.+?)\*",r"<em>\1</em>",t)
def E(cls,inner,tag="div",st=""): return f"<{tag} class='{cls} el' style='{st}'>{inner}</{tag}>"
def scenes(r):
    """[(bg, fg, em, gap, [elements html], [cue]...)]; cue=(say, [element idx shown at start], sfx, opts)"""
    th=THEME[r["reg"]]; L="#EAF0FA"; S=[]
    S.append(dict(bg=th,fg="#fff",em="#FFD24A",gap=52,bob=2,els=[E("pill",html.escape(r["tag"])),E("",hl(r["hook"]),"h1"),E("",hero(r["hero"]))],cues=[(r["hook_say"],[0,1,2],None)],instant=True))
    if r["opts"]:
        fs="" if max(map(len,r["opts"]))<18 else "font-size:52px"
        opt=lambda bad:[E("o"+(" bad" if bad and i==r["wrong"] else ""),f"<i>{'✕' if bad and i==r['wrong'] else 'ABC'[i]}</i><span>{html.escape(o)}</span>",st=fs) for i,o in enumerate(r["opts"])]
        S.append(dict(bg=L,fg="#0B1F3A",em="#0B4AA2",gap=32,ring=True,els=[E("q",html.escape(r["q"]))]+opt(0)+[E("","","div","width:210px;height:210px;margin-top:10px")],cues=[(r["q_say"],[0,1,2,3],"pop"),("",[],"count")]))
        S.append(dict(bg="#F9D9D6",fg="#0B1F3A",em="#D93B3B",gap=32,instant=True,els=opt(1)+[E("n",html.escape(r["trap"]))],cues=[(r["trap_say"],[0,1,2,3],"buzz")]))
    else:
        S.append(dict(bg="#F9D9D6",fg="#0B1F3A",em="#D93B3B",gap=50,els=[E("","Practice tests are <em>step 3</em>","h2"),E("n",html.escape(r["trap"]))],cues=[(r["trap_say"],[0,1],"buzz")]))
    S.append(dict(bg=L,fg="#0B1F3A",em="#0B4AA2",gap=44,els=[E("",hl(r["fix"]),"h2")]+[E("s",hl(a)) for a,_ in r["steps"]],cues=[(r["fix_say"],[0],"whoosh")]+[(b,[i+1],"pop") for i,(_,b) in enumerate(r["steps"])]))
    n=len(r["big"]); fs=250 if n<=6 else 190 if n<=9 else 140 if n<=13 else 118
    S.append(dict(bg="#157A43",fg="#fff",em="#FFD24A",gap=60,bob=0,els=[E("big",html.escape(r["big"]),st=f"font-size:{fs}px"),E("sub",html.escape(r["sub"]))],cues=[(r["pay_say"],[0,1],"ding")]))
    h,c,ps,u,say=CTA[r["reg"]]
    S.append(dict(bg="#0B1F3A",fg="#fff",em="#FFD24A",gap=42,els=[E("",hl(h),"h2"),E("card",f"<b>{c}</b>"+"".join(f"<p>{html.escape(p)}</p>" for p in ps)),E("wa","WhatsApp<b>+92 300 9508592</b>"),E("url",u)],cues=[(say,[0,1,2,3],"whoosh")]))
    return S
def shots(pg,s,r):
    css=CSS.replace("FG",s["fg"]).replace("EM",s["em"]).replace("GAP",str(s["gap"]))
    dk=s["fg"]=="#fff"; dec=f"<svg style='position:absolute;inset:0' width='1080' height='1920'><circle cx='1010' cy='90' r='330' fill='{'#fff' if dk else '#0B4AA2'}' opacity='.06'/><circle cx='40' cy='1620' r='380' fill='{'#fff' if dk else '#0B4AA2'}' opacity='.06'/></svg>"
    pg.set_content(f"<html><head><meta charset='utf-8'><style>{css}</style></head><body>{dec}<div class='hd'><img src='data:image/png;base64,{LOGO}'><div><b>XPM TUTORS</b><span>{html.escape(REG[r['reg']])}</span></div></div><div class='m'>{''.join(s['els'])}</div></body></html>")
    pg.evaluate("document.fonts.ready")
    bx=pg.evaluate("[...document.querySelectorAll('.el')].map(e=>{const b=e.getBoundingClientRect();return [b.x,b.y,b.width,b.height]})")
    m=pg.evaluate("(()=>{const e=[...document.querySelectorAll('.el')];return [e[0].getBoundingClientRect().top,e.at(-1).getBoundingClientRect().bottom,Math.max(...e.map(x=>x.scrollWidth-x.clientWidth))]})()")
    if m[0]<275 or m[1]>1520 or m[2]>2 or any(b[0]<40 or b[0]+b[2]>1040 for b in bx): print("  LAYOUT",r["id"],s["bg"],[round(x) for x in m],flush=True)
    dec_=lambda b:cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_UNCHANGED)
    pg.add_style_tag(content=f"html{{background:{s['bg']}}} .el{{visibility:hidden}}"); base=dec_(pg.screenshot())[:,:,:3]
    pg.add_style_tag(content="html{background:transparent!important} .hd,body>svg{visibility:hidden}")
    out=[]
    for i,(x,y,w,h) in enumerate(bx):
        p=40; x0,y0=max(0,int(x)-p),max(0,int(y)-p); x1,y1=min(W,int(x+w)+p),min(H,int(y+h)+p)
        pg.evaluate("i=>document.querySelectorAll('.el').forEach((e,j)=>e.style.visibility=i==j?'visible':'hidden')",i)
        im=dec_(pg.screenshot(clip=dict(x=x0,y=y0,width=x1-x0,height=y1-y0),omit_background=True)); out.append((x0,y0,im))
    return base,out
def paste(fr,el,scale=1.,alpha=1.,dy=0):
    x,y,im=el
    if scale!=1.:
        h,w=im.shape[:2]; nw,nh=max(2,int(w*scale)),max(2,int(h*scale)); im=cv2.resize(im,(nw,nh),interpolation=cv2.INTER_LINEAR); x+=(w-nw)//2; y+=(h-nh)//2
    y+=int(dy); h,w=im.shape[:2]; a,b=max(0,-x),max(0,-y); c,d=min(w,W-x),min(h,H-y)
    im=im[b:d,a:c]; roi=fr[y+b:y+d,x+a:x+c]; al=im[:,:,3:].astype(np.uint16)*int(alpha*256)>>8
    roi[:]=((im[:,:,:3].astype(np.uint16)*al+roi.astype(np.uint16)*(255-al))//255).astype(np.uint8)
def env(n,d): return np.exp(-np.arange(n)/SR*d)
def sfx(k):
    t=lambda s:np.arange(int(s*SR))/SR
    if k=="pop": x=t(.09); return .22*np.sin(2*np.pi*(420+2600*x)*x)*env(len(x),35)
    if k=="tick": x=t(.06); return .35*np.sin(2*np.pi*1500*x)*env(len(x),70)
    if k=="buzz": x=t(.32); return .16*np.sign(np.sin(2*np.pi*130*x))*env(len(x),7)
    if k=="ding": x=t(1.0); return .2*(np.sin(2*np.pi*1046*x)+.6*np.sin(2*np.pi*1568*x))*env(len(x),5)
    if k=="whoosh": x=t(.3); n=np.random.default_rng(1).standard_normal(len(x)); n=np.convolve(n,np.ones(24)/24,"same"); return .5*n*np.sin(np.pi*x/.3)**2
def speak(kok,say,vo,lang):
    """English voice, with {French} parts spoken by the French voice at matched loudness."""
    fr=(.7*kok.get_voice_style("af_heart")+.3*kok.get_voice_style("ff_siwis")).astype(np.float32)  # Heart, with a French accent
    out=[]
    for i,seg in enumerate(re.split(r"\{(.+?)\}",say)):
        seg=seg.strip() if i%2 else seg.strip().lstrip(".,?! ")
        if not seg: continue
        a,_=kok.create(seg,voice=fr if i%2 else vo,speed=.9 if i%2 else 1.0,lang="fr-fr" if i%2 else lang)
        nz=np.where(np.abs(a)>.01)[0]; a=a[max(0,nz[0]-300):nz[-1]+900]
        a=a*(.09/max(1e-6,float(np.sqrt(np.mean(a[np.abs(a)>.02]**2)))))
        out+=[a,np.zeros(1900,np.float32)]
    return np.concatenate(out[:-1]).astype(np.float32),24000
def build(r,kok,pg,stills=False):
    vo,lang=VOICE[r["reg"]]; S=scenes(r); audio=[]; tl=[]; f=0; sf_ev=[]
    for si,s in enumerate(S):
        s["base"],s["im"]=shots(pg,s,r); s["f0"]=f; s["show"]={}; s["cnt"]=None
        for ci,(say,idx,fx) in enumerate(s["cues"]):
            for q,i in enumerate(idx): s["show"][i]=-99 if s.get("instant") else f+q*3
            if fx=="count":
                s["cnt"]=f; n=int(2.4*FPS); [sf_ev.append((f+int(k*.8*FPS),"tick")) for k in range(3)]
            else:
                a,_sr=speak(kok,say,vo,lang) if not stills else (np.zeros(24000*2,np.float32),24000)
                nz=np.where(np.abs(a)>.01)[0]; a=a[max(0,nz[0]-400):nz[-1]+1500] if len(nz) else a
                a=resample_poly(a,2,1); lead=0.03 if si==0 else .10; audio.append((f+int(lead*FPS),a)); n=int(np.ceil((len(a)/SR+lead+(.06 if ci<len(s["cues"])-1 else .16))*FPS))
                if fx: sf_ev.append((f,fx))
            f+=n
        s["f1"]=f
    f+=int(.45*FPS); S[-1]["f1"]=f; N=f
    if stills:
        for i,s in enumerate(S):
            fr=s["base"].copy(); [paste(fr,e) for e in s["im"]]; cv2.imwrite(f"/home/claude/work/{r['id']}_{i}.jpg",cv2.resize(fr,(432,768),interpolation=cv2.INTER_AREA))
        return 0
    mix=np.zeros(N*SR//FPS+SR,np.float32)
    for at,a in audio: i=at*SR//FPS; mix[i:i+len(a)]+=a[:len(mix)-i]
    v=mix/max(1e-6,np.abs(mix).max())*.85
    for at,k in sf_ev: x=sfx(k); i=at*SR//FPS; v[i:i+len(x)]+=x[:len(v)-i].astype(np.float32)
    bed,bs=sf.read(BED,dtype="float32"); bed=resample_poly(bed.mean(1),160,147)[:len(v)] if bs==44100 else bed.mean(1)
    bed=np.resize(bed,len(v)); duck=np.where(cv2.blur(np.abs(mix).reshape(-1,1),(1,9601)).ravel()>.008,.10,.24); duck=cv2.blur(duck.astype(np.float32).reshape(-1,1),(1,9601)).ravel()
    v=(v+bed*duck)[:N*SR//FPS]; wav=f"/home/claude/work/{r['id']}.wav"; sf.write(wav,np.clip(v,-1,1),SR)
    tmp=OUT/f"{r['id']}.tmp.mp4"
    ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r","30","-i","-","-i",wav,"-map","0:v","-map","1:a","-vf","scale=out_color_matrix=bt709:out_range=tv","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p","-g","60","-af","loudnorm=I=-14:TP=-1.5","-ar","48000","-c:a","aac","-b:a","160k","-movflags","+faststart",str(tmp)],stdin=subprocess.PIPE)
    prev=None; font=cv2.FONT_HERSHEY_DUPLEX
    for s in S:
        settled=s["base"].copy(); done=set(); bob=s.get("bob")
        for f in range(s["f0"],s["f1"]):
            for i,e in enumerate(s["im"]):
                if i in s["show"] and i not in done and i!=bob and f-s["show"][i]>=9: paste(settled,e); done.add(i)
            fr=settled.copy()
            for i,e in enumerate(s["im"]):
                if i in done or i not in s["show"] or f<s["show"][i]: continue
                k=min(1,(f-s["show"][i]+1)/9); u=k-1; sc=1+2.7*u**3+1.7*u**2 if k<1 else 1.
                if i==bob: p=(f-s["f0"])/FPS; sc*=1+.022*np.sin(p*4.2); paste(fr,e,sc,k,9*np.sin(p*2.6))
                else: paste(fr,e,.6+.4*sc,k)
            if s.get("ring") :
                x,y,im=s["im"][4]; cx,cy=x+im.shape[1]//2,y+im.shape[0]//2
                if s["cnt"] is not None and f>=s["cnt"]:
                    p=(f-s["cnt"])/(2.4*FPS); num=str(3-min(2,int(p*3)))
                    cv2.circle(fr,(cx,cy),92,(255,255,255),-1,cv2.LINE_AA); cv2.ellipse(fr,(cx,cy),(92,92),-90,0,360*(1-p),(30,132,247),18,cv2.LINE_AA)
                    (tw,th),_=cv2.getTextSize(num,font,3.6,9); cv2.putText(fr,num,(cx-tw//2,cy+th//2),font,3.6,(58,31,11),9,cv2.LINE_AA)
            j=f-s["f0"]
            if prev is not None and j<6:
                k=1-(1-(j+1)/6)**3; c=int(H*(1-k)); g=np.empty_like(fr); g[:c]=prev[H-c:] if c else 0; g[c:]=fr[:H-c]; g=g
                fr=g
            cv2.rectangle(fr,(0,0),(int(W*f/N),13),(30,132,247),-1)
            ff.stdin.write(fr.tobytes())
        prev=fr
    ff.stdin.close(); assert ff.wait()==0; tmp.rename(OUT/f"{r['id']}.mp4"); return N/FPS
if __name__=="__main__":
    a=sys.argv[1:]; st="--stills" in a; want={x for x in a if x[0]!="-"}; kok=None
    if not st:
        from kokoro_onnx import Kokoro; kok=Kokoro(str(TTS/"kokoro-v1.0.onnx"),str(TTS/"voices-v1.0.bin"))
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport=dict(width=W,height=H))
        for r in REELS:
            if not want or r["id"] in want: print(r["id"],f"{build(r,kok,pg,st):.1f}s",flush=True)
