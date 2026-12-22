import re, os, sys, json, html, base64, subprocess, importlib, math
import numpy as np, soundfile as sf
LF='/home/claude/lf'
LOGO='data:image/png;base64,'+base64.b64encode(open(LF+'/logo.png','rb').read()).decode()
NAVY='#0d1f3c'; GOLD='#f7b733'; GREEN='#22c55e'; RED='#ef4444'
SR=24000; FPS=30; VOICE='af_heart'; SPEED=0.93

# ---------- text ----------
def disp(t):  return re.sub(r'\{([^|{}]*)\|[^{}]*\}', r'\1', t)
SAY_GLOBAL=[
 (r'\+92 300 9508592', 'plus nine two, three zero zero, nine five zero, eight five nine two'),
 (r'xpmtutors\.com/sat-tutors','x p m tutors dot com, slash S A T tutors'),
 (r'xpmtutors\.com/igcse-tutors','x p m tutors dot com, slash I G C S E tutors'),
 (r'xpmtutors\.com/a-level-tutors','x p m tutors dot com, slash A level tutors'),
 (r'xpmtutors\.com/uk','x p m tutors dot com, slash U K'),
 (r'xpmtutors\.com','x p m tutors dot com'),
 (r'\bXPM\b','X P M'),(r'\bPSAT\b','P S A T'),(r'\bSAT\b','S A T'),(r'\bIGCSEs\b','I G C S Es'),(r'\bIGCSE\b','I G C S E'),
 (r'\bGCSEs\b','G C S Es'),(r'\bGCSE\b','G C S E'),(r'\bAP\b','A P'),(r'\bIB\b','I B'),(r'\bLANTITE\b','LAN-tite'),
 (r'A\*s\b','A stars'),(r'A\*','A star'),(r'\bvs\.?','versus'),(r'\be\.g\.','for example'),(r'\bi\.e\.','that is'),
 (r'\bA\$(\d+)',r'\1 Australian dollars'),(r'\bQ(\d)\b',r'question \1'),(r'(\d)–(\d)',r'\1 to \2'),(r'—',', '),(r'–',', '),
 (r'\bUK\b','U K'),(r'\bUAE\b','U A E'),(r'\bUS\b','U S'),(r'\bUSA\b','U S A'),
]
def sat_score(m):
    n=int(m.group(0)); h,t=divmod(n,100)
    tens={10:'ten',11:'eleven',12:'twelve',13:'thirteen',14:'fourteen',15:'fifteen',16:'sixteen'}
    if h in tens and n<=1600:
        if t==0: return tens[h]+' hundred'
        return tens[h]+(' oh ' if t<10 else ' ')+str(t)
    return m.group(0)
def say(t, extra=(), satnums=False):
    t=re.sub(r'\{[^|{}]*\|([^{}]*)\}', r'\1', t)
    for a,b in list(extra)+SAY_GLOBAL: t=re.sub(a,b,t)
    if satnums: t=re.sub(r'\b1[0-6]\d0\b', sat_score, t)
    return t.replace('*','')
def emph(t): return re.sub(r'\*([^*]+)\*', r'<span class="g">\1</span>', html.escape(disp(t)))

# ---------- audio ----------
_k=None
def tts(text):
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k=Kokoro('/home/claude/tts/kokoro-v1.0.onnx','/home/claude/tts/voices-v1.0.bin')
    s,sr=_k.create(text,voice=VOICE,speed=SPEED,lang='en-us'); assert sr==SR
    # trim leading/trailing silence
    a=np.abs(s); idx=np.where(a>0.01)[0]
    if len(idx): s=s[max(0,idx[0]-240):idx[-1]+1200]
    return s.astype(np.float32)

# ---------- plan ----------
def plan(V):
    """returns list of states: dict(scene, reveal, answer, caption, sayt, gap)"""
    states=[]
    for si,S in enumerate(V['scenes']):
        rv=0; ans=False
        lines=S['lines']
        for li,L in enumerate(lines):
            if L.startswith('>'): rv+=1; L=L[1:].strip()
            if L.startswith('!'): ans=True; L=L[1:].strip()
            gap=1.0 if li==len(lines)-1 else 0.42
            if L.startswith('~'): L=L[1:].strip(); gap=max(gap,1.6)   # dramatic pause after
            states.append(dict(scene=si,reveal=rv,answer=ans,caption=disp(L).replace('*',''),sayt=say(L,V.get('say',()),V.get('satnums',False)),gap=gap))
    return states

# ---------- html ----------
CSS=f"""
*{{box-sizing:border-box}}html,body{{margin:0;width:1920px;height:1080px;background:{NAVY};font-family:'Poppins','Inter',sans-serif;color:#fff;overflow:hidden;position:relative}}
body:before{{content:'';position:absolute;inset:0;background:radial-gradient(1200px 700px at 85% 10%,rgba(247,183,51,.10),transparent 60%),radial-gradient(900px 600px at 0% 100%,rgba(80,130,220,.14),transparent 60%)}}
.g{{color:{GOLD}}}
.top{{position:absolute;top:34px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:center}}
.brand{{display:flex;align-items:center;gap:14px;font-weight:700;font-size:24px;letter-spacing:2px}}
.brand img{{width:58px;height:58px}}
.chap{{font-size:22px;letter-spacing:3px;color:#b9c6dd;font-weight:600;text-transform:uppercase;border:2px solid rgba(247,183,51,.5);padding:8px 20px;border-radius:40px}}
.stage{{position:absolute;left:110px;right:110px;top:130px;height:690px;display:flex;flex-direction:column;justify-content:center}}
.kick{{font-size:26px;letter-spacing:6px;color:{GOLD};font-weight:700;text-transform:uppercase;margin-bottom:14px}}
h1{{font-size:96px;line-height:1.05;margin:0;font-weight:800}}
h2{{font-size:64px;line-height:1.1;margin:0 0 34px;font-weight:800}}
.sub{{font-size:36px;color:#c9d4e8;margin-top:28px;font-weight:500;line-height:1.35}}
.items{{display:flex;flex-direction:column;gap:20px}}
.it{{display:flex;align-items:center;gap:26px;background:rgba(255,255,255,.06);border-left:6px solid {GOLD};border-radius:14px;padding:18px 28px;font-size:38px;font-weight:600;line-height:1.25}}
.it .n{{flex:none;width:58px;height:58px;border-radius:50%;background:{GOLD};color:{NAVY};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:30px}}
.it small{{display:block;font-size:28px;color:#c9d4e8;font-weight:500;margin-top:4px}}
.hid{{visibility:hidden}}
.dense .it{{font-size:32px;padding:12px 24px}} .dense .it small{{font-size:24px}} .dense .it .n{{width:46px;height:46px;font-size:24px}} .dense{{gap:14px}} .dense.math .it{{font-size:40px}}
.big{{text-align:center}} .big .b{{font-size:150px;font-weight:800;line-height:1.02;color:{GOLD}}} .big .s{{font-size:44px;color:#e6ecf5;margin-top:26px;font-weight:600;line-height:1.3}}
.opts{{display:grid;grid-template-columns:1fr 1fr;gap:22px}}
.op{{background:rgba(255,255,255,.07);border:3px solid rgba(255,255,255,.18);border-radius:16px;padding:22px 28px;font-size:38px;font-weight:600;display:flex;gap:20px;align-items:center}}
.op b{{color:{GOLD}}} .op.ok{{border-color:{GREEN};background:rgba(34,197,94,.18)}} .op.no{{opacity:.35}}
.q{{font-size:46px;font-weight:700;line-height:1.3;margin-bottom:30px}}
.qtag{{display:inline-block;background:{GOLD};color:{NAVY};font-weight:800;font-size:26px;letter-spacing:3px;padding:8px 18px;border-radius:8px;margin-bottom:18px}}
.math .it{{font-family:'DejaVu Serif',serif;font-size:48px;font-weight:700;justify-content:space-between;gap:30px}} .math .it .f{{flex:1}} .math .it small{{flex:none;width:40%;font-family:'Poppins';font-size:28px;text-align:right;margin:0;line-height:1.3}}
.dense.math .it{{font-size:44px;padding:20px 28px}} .dense.math .it small{{font-size:27px}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:40px}} .card{{background:rgba(255,255,255,.06);border-radius:20px;padding:34px;border-top:8px solid {GOLD}}} .card h3{{margin:0 0 16px;font-size:44px}} .card p{{margin:0;font-size:32px;line-height:1.4;color:#dfe7f3}}
.card.bad{{border-top-color:{RED}}} .card.good{{border-top-color:{GREEN}}}
.cta{{text-align:center;align-items:center}} .cta img{{width:170px;height:170px}} .cta .wa{{font-size:64px;font-weight:800;color:{GOLD};margin-top:18px}} .cta .site{{font-size:44px;font-weight:700;margin-top:8px}}
.cap{{position:absolute;left:150px;right:150px;bottom:58px;min-height:104px;display:flex;align-items:center;justify-content:center;text-align:center}}
.cap span{{background:rgba(5,12,26,.82);padding:12px 26px;border-radius:12px;font-size:36px;line-height:1.38;font-weight:600;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.prog{{position:absolute;left:0;bottom:0;height:8px;background:{GOLD}}}
"""
def items_html(S,rv,cls='it',numbered=True,math=False):
    out=[]
    for i,x in enumerate(S.get('items',[])):
        h,_,sm=x.partition('::')
        n=f'<div class="n">{i+1}</div>' if numbered else ''
        if math: out.append(f'<div class="{cls} {"" if i<rv else "hid"}"><div class="f">{emph(h)}</div>{f"<small>{emph(sm)}</small>" if sm else ""}</div>')
        else: out.append(f'<div class="{cls} {"" if i<rv else "hid"}">{n}<div>{emph(h)}{f"<small>{emph(sm)}</small>" if sm else ""}</div></div>')
    return ''.join(out)
def scene_html(V,S,st):
    L=S['layout']; rv=st['reveal']; k=f'<div class="kick">{emph(S["kicker"])}</div>' if S.get('kicker') else ''
    if L=='title':
        body=f'{k}<h1>{emph(S["title"])}</h1>'+(f'<div class="sub">{emph(S["sub"])}</div>' if S.get('sub') else '')
    elif L=='big':
        it=S['items']; body=f'<div class="big">{k}<div class="b">{emph(it[0])}</div>'+''.join(f'<div class="s {"" if i<rv else "hid"}">{emph(x)}</div>' for i,x in enumerate(it[1:]))+'</div>'
    elif L=='list':
        body=f'{k}<h2>{emph(S["title"])}</h2><div class="items {'dense' if len(S['items'])>4 else ''}">{items_html(S,rv,numbered=S.get("numbered",True))}</div>'
    elif L=='math':
        body=f'{k}<h2>{emph(S["title"])}</h2><div class="items math {'dense' if len(S['items'])>3 else ''}">{items_html(S,rv,numbered=False,math=True)}</div>'
    elif L=='quiz':
        ops=''
        for i,x in enumerate(S['items']):
            c='op'; 
            if st['answer']: c+=' ok' if i==S['answer'] else ' no'
            ops+=f'<div class="{c} {"" if i<max(rv,len(S["items"]) if S.get("allopts",True) else rv) else "hid"}"><b>{"ABCD"[i]}</b>{emph(x)}</div>'
        body=f'<div><span class="qtag">{emph(S.get("tag","QUICK QUIZ"))}</span></div><div class="q">{emph(S["title"])}</div><div class="opts">{ops}</div>'
    elif L=='two':
        cs=''
        for i,x in enumerate(S['items']):
            h,_,p=x.partition('::'); cls=['bad','good'][i] if S.get('verdict') else ''
            cs+=f'<div class="card {cls} {"" if i<rv else "hid"}"><h3>{emph(h)}</h3><p>{emph(p)}</p></div>'
        body=f'{k}<h2>{emph(S["title"])}</h2><div class="two">{cs}</div>'
    elif L=='cta':
        body=f'<div class="cta" style="display:flex;flex-direction:column"><img src="{LOGO}"><h2 style="margin:22px 0 6px">{emph(S["title"])}</h2><div class="sub" style="margin-top:6px">{emph(S.get("sub",""))}</div><div class="wa">WhatsApp +92 300 9508592</div><div class="site">{html.escape(V["site"])}</div></div>'
    chap=S.get('chapter','')
    return f'<html><head><style>{CSS}</style></head><body><div class="top"><div class="brand"><img src="{LOGO}">XPM TUTORS</div>{f"<div class=chap>{html.escape(chap)}</div>" if chap else ""}</div><div class="stage">{body}</div><div class="cap"><span>{html.escape(st["caption"])}</span></div><div class="prog" style="width:{st["prog"]*100:.2f}%"></div></body></html>'

def thumb_html(V):
    t=V['thumb']; words=t.split(); 
    return f"""<html><head><style>*{{box-sizing:border-box}}body{{margin:0;width:1280px;height:720px;background:{NAVY};font-family:Poppins;color:#fff;overflow:hidden;position:relative}}
body:before{{content:'';position:absolute;inset:0;background:radial-gradient(800px 500px at 90% 0%,rgba(247,183,51,.25),transparent 60%)}}
.t{{position:absolute;left:60px;top:70px;width:900px;font-size:{V.get('thumb_size',112)}px;font-weight:800;line-height:1.0;text-transform:uppercase}} .t span{{color:{GOLD}}}
.tag{{position:absolute;left:60px;bottom:60px;background:{GOLD};color:{NAVY};font-weight:800;font-size:40px;padding:10px 26px;border-radius:10px}}
img{{position:absolute;right:60px;bottom:50px;width:230px}} .bar{{position:absolute;right:0;top:0;width:24px;height:100%;background:{GOLD}}}</style></head>
<body><div class="t">{emph(t)}</div><div class="tag">{html.escape(V['thumb_tag'])}</div><img src="{LOGO}"><div class="bar"></div></body></html>"""

MUSIC='/home/claude/lf/music/bed_loop.wav'; MUSIC_ON=True
def music_bed(total, out):
    a,sr=sf.read(MUSIC,dtype='float32'); xf=int(0.6*sr); n=int((total+1)*sr)
    bed=a.copy()
    while len(bed)<n:
        ramp=np.linspace(0,1,xf)[:,None]
        bed=np.concatenate([bed[:-xf], bed[-xf:]*(1-ramp)+a[:xf]*ramp, a[xf:]])
    bed=bed[:n]; fi=int(1.5*sr); fo=int(3*sr)
    bed[:fi]*=np.linspace(0,1,fi)[:,None]; bed[-fo:]*=np.linspace(1,0,fo)[:,None]
    sf.write(out,bed,sr)
MIXF='[0:a]aresample=48000,asplit=2[v1][v2];[1:a]aresample=48000,volume=0.12[m];[m][v1]sidechaincompress=threshold=0.015:ratio=5:attack=25:release=450[md];[v2][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-16:TP=-1.5:LRA=11[a]'

def run(cmd):
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit('ffmpeg failed')

def build(vid, preview_only=False):
    V=importlib.import_module('scripts.'+vid).V
    W=f'{LF}/work/{vid}'; os.makedirs(W+'/png',exist_ok=True); os.makedirs(W+'/clips',exist_ok=True); os.makedirs(W+'/aud',exist_ok=True)
    states=plan(V)
    # audio per state (cached)
    durs=[]; chunks=[]
    for i,st in enumerate(states):
        f=f'{W}/aud/{i:04d}.wav'; key=f+'.txt'
        if not (os.path.exists(f) and open(key).read()==st['sayt']+f'|{SPEED}'):
            a=tts(st['sayt']); sf.write(f,a,SR); open(key,'w').write(st['sayt']+f'|{SPEED}')
        a,_=sf.read(f,dtype='float32')
        pad=np.zeros(int(SR*st['gap']),np.float32)
        lead=np.zeros(int(SR*0.6),np.float32) if i==0 else np.zeros(0,np.float32)
        seg=np.concatenate([lead,a,pad]); chunks.append(seg); durs.append(len(seg)/SR)
    audio=np.concatenate(chunks); total=len(audio)/SR
    sf.write(f'{W}/voice.wav',audio,SR)
    # frame allocation on cumulative times
    cum=np.cumsum([0]+durs); frames=[int(round(cum[i+1]*FPS))-int(round(cum[i]*FPS)) for i in range(len(states))]
    for i,st in enumerate(states): st['prog']=cum[i+1]/total
    # chapters
    chap=[]; 
    for i,st in enumerate(states):
        c=V['scenes'][st['scene']].get('chapter')
        if c and (not chap or chap[-1][1]!=c): chap.append((cum[i],c))
    json.dump(dict(total=total,chapters=chap),open(f'{W}/meta.json','w'))
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1920,'height':1080})
        idxs=range(len(states)) if not preview_only else preview_only
        for i in idxs:
            pg.set_content(scene_html(V,V['scenes'][states[i]['scene']],states[i]),wait_until='load'); pg.wait_for_timeout(30)
            pg.screenshot(path=f'{W}/png/{i:04d}.png')
        if not preview_only:
            pg2=b.new_page(viewport={'width':1280,'height':720}); pg2.set_content(thumb_html(V)); pg2.wait_for_timeout(60); pg2.screenshot(path=f'{LF}/out/{vid}_thumbnail.png')
        b.close()
    if preview_only: return states
    lst=open(f'{W}/list.txt','w')
    for i,n in enumerate(frames):
        out=f'{W}/clips/{i:04d}.mp4'; tmp=f'{W}/clips/tmp_{i:04d}.mp4'
        d=n/FPS
        run(['ffmpeg','-y','-v','error','-framerate',str(FPS),'-i',f'{W}/png/{i:04d}.png','-vf',f'format=yuv420p,loop=-1:1,trim=end_frame={n}','-r',str(FPS),'-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-g','300',tmp])
        os.replace(tmp,out); lst.write(f"file 'clips/{i:04d}.mp4'\n")
    lst.close()
    run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{W}/list.txt','-c','copy',f'{W}/video.mp4'])
    final=f'{LF}/out/{vid}.mp4'; tmp=f'{LF}/out/tmp_{vid}.mp4'
    if MUSIC_ON:
        music_bed(total,f'{W}/music.wav')
        run(['ffmpeg','-y','-v','error','-i',f'{W}/voice.wav','-i',f'{W}/music.wav','-filter_complex',MIXF,'-map','[a]','-ar','48000','-c:a','pcm_s16le',f'{W}/mix.wav'])
        run(['ffmpeg','-y','-v','error','-i',f'{W}/video.mp4','-i',f'{W}/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',tmp])
    else:
        run(['ffmpeg','-y','-v','error','-i',f'{W}/video.mp4','-i',f'{W}/voice.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',tmp])
    os.replace(tmp,final)
    return total,chap

if __name__=='__main__':
    sys.path.insert(0,LF)
    for v in sys.argv[1:]:
        t,c=build(v); print(v,'done',round(t/60,2),'min',[(round(a),b) for a,b in c])
