# Original lo-fi study bed, 76 BPM, 16-bar seamless loop. Fully synthesized (no samples) -> copyright-free.
import numpy as np, soundfile as sf
from scipy.signal import lfilter, butter
SR=44100; BPM=76; beat=60/BPM; bar=4*beat; BARS=16; N=int(round(BARS*bar*SR))
rng=np.random.default_rng(7)
def midi(m): return 440*2**((m-69)/12)
out=np.zeros((N,2),np.float32)
def add(sig,start,pan=0.0,g=1.0):
    i=int(start*SR); j=min(N,i+len(sig)); s=sig[:j-i]*g
    out[i:j,0]+=s*np.sqrt((1-pan)/2); out[i:j,1]+=s*np.sqrt((1+pan)/2)
# progression (Fmaj9, Em7, Dm9, Cmaj7) x4
chords=[[53,57,60,64,67],[52,55,59,62,67],[50,53,57,60,64],[48,52,55,59,62]]
bass=[41,40,38,36]
# pads: detuned saws, lowpassed, slow attack
b,a=butter(2,900/(SR/2))
for k in range(BARS):
    ch=chords[k%4]; t=np.arange(int(bar*SR*1.05))/SR
    env=np.minimum(1,t/1.2)*np.minimum(1,np.maximum(0,(bar*1.05-t)/0.6))
    s=np.zeros_like(t)
    for m in ch:
        for d in (-0.08,0.08):
            f=midi(m+d/1); s+=2*((t*f)%1)-1
    s=lfilter(b,a,s)*env*0.035
    add(s,k*bar,pan=0.0)
    # bass: sine + soft 2nd harmonic, on beats 1 and 3
    for bt in (0,2):
        tb=np.arange(int(beat*1.8*SR))/SR; f=midi(bass[k%4])
        e=np.exp(-tb*2.2)*np.minimum(1,tb/0.01)
        add((np.sin(2*np.pi*f*tb)+0.25*np.sin(4*np.pi*f*tb))*e*0.22,k*bar+bt*beat)
    # electric-piano plucks: arpeggio on 8ths with swing, some notes dropped
    for e8 in range(8):
        if rng.random()<0.35: continue
        m=ch[rng.integers(1,len(ch))]+12; f=midi(m)
        tp=np.arange(int(1.6*SR))/SR; env=np.exp(-tp*3.2)*np.minimum(1,tp/0.004)
        tone=(np.sin(2*np.pi*f*tp)+0.3*np.sin(2*np.pi*2*f*tp)*np.exp(-tp*6)+0.1*np.sin(2*np.pi*3.01*f*tp)*np.exp(-tp*9))
        sw=0.06*beat if e8%2 else 0
        add(tone*env*0.07,k*bar+e8*beat/2+sw,pan=rng.uniform(-0.5,0.5))
    # drums: soft kick 1 & 3(+), rim on 2 & 4, hats 8ths
    for bt in (0,2.5 if k%2 else 2):
        tk=np.arange(int(0.35*SR))/SR; f=50+70*np.exp(-tk*30)
        add(np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tk*9)*0.30,k*bar+bt*beat)
    hb,ha=butter(2,7000/(SR/2),'high')
    for bt in (1,3):
        tr=np.arange(int(0.12*SR))/SR; n=lfilter(*butter(2,[1500/(SR/2),4000/(SR/2)],'band'),rng.standard_normal(len(tr)))
        add(n*np.exp(-tr*40)*0.10,k*bar+bt*beat,pan=0.2)
    for e8 in range(8):
        th=np.arange(int(0.05*SR))/SR; n=lfilter(hb,ha,rng.standard_normal(len(th)))
        add(n*np.exp(-th*90)*(0.035 if e8%2 else 0.05),k*bar+e8*beat/2+(0.06*beat if e8%2 else 0),pan=-0.3)
# wrap tails into the start for a seamless loop
tail=out[N-int(2*SR):].copy()
# vinyl crackle + hiss
hiss=lfilter(*butter(1,3000/(SR/2)),rng.standard_normal(N))*0.004
crk=(rng.random(N)<0.00025)*rng.uniform(-0.15,0.15,N)
out[:,0]+=hiss+crk; out[:,1]+=hiss+np.roll(crk,7)
# soft master: tanh glue, normalise to -1 dBFS peak
out=np.tanh(out*1.6)/1.6; out/=np.abs(out).max()/0.89
sf.write('/home/claude/lf/music/bed_loop.wav',out,SR)
print('loop seconds',N/SR)
