"""Render XPM LANTITE reels (1080x1920, 30 fps) in the light XPM reel theme with a female voice.

python3 render.py [L01 L02 ...]   (no args = all)
Needs: kokoro-onnx model files in ~/tts (kokoro-v1.0.onnx, voices-v1.0.bin), playwright, ffmpeg.
"""
import base64, csv, html, os, re, subprocess, sys
from pathlib import Path

import numpy as np
import soundfile as sf
from playwright.sync_api import sync_playwright

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from scripts import VIDEOS, caption

TTS_DIR = Path(os.environ.get("TTS_DIR", "/home/claude/tts"))
VOICE, SPEED, SR, FPS = "af_heart", 1.0, 24000, 30
GAP, SCENE_GAP, END_HOLD = 0.30, 0.25, 1.6
LOGO = base64.b64encode((HERE.parent / "sat-content-kit/XPM_Logo.png").read_bytes()).decode()
PILL = {"o": "#F7841E", "b": "#0B4AA2", "g": "#1F9D55", "r": "#D93B3B"}
WORK = Path("/tmp/lantite-reels")
GLYPH = {"o": "?", "b": "→", "g": "✓", "r": "!"}

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:#F5F7FB;font-family:Inter,sans-serif;color:#0B1F3A;position:relative;overflow:hidden}
.c1{position:absolute;right:-180px;top:-140px;width:560px;height:560px;border-radius:50%;background:#E6EEFB}
.c2{position:absolute;left:-260px;bottom:120px;width:620px;height:620px;border-radius:50%;background:#E6EEFB}
.r1{position:absolute;right:-120px;bottom:180px;width:420px;height:420px;border-radius:50%;border:4px solid #0B4AA2}
.r2{position:absolute;right:-60px;bottom:240px;width:300px;height:300px;border-radius:50%;border:4px solid #F7841E}
.bar{position:absolute;left:0;top:0;height:14px;background:#F7841E}
.hd{position:absolute;left:72px;top:96px;display:flex;align-items:center;gap:26px}
.hd img{width:118px;height:118px}
.hd b{display:block;font-size:44px;font-weight:800;letter-spacing:.5px}
.hd span{display:block;font-size:25px;font-weight:600;color:#4A5873;letter-spacing:1.5px;margin-top:4px}
.main{position:absolute;left:70px;right:70px;top:330px;display:flex;flex-direction:column;align-items:center;text-align:center}
.pill{padding:14px 34px;border-radius:40px;color:#fff;font-weight:800;font-size:30px;letter-spacing:2px}
h1{margin-top:38px;font-size:82px;line-height:1.12;font-weight:800;letter-spacing:-1.5px}
h1 em{font-style:normal;color:#0B4AA2}
.cards{margin-top:52px;width:100%;display:flex;flex-direction:column;gap:26px}
.card{background:#E9F0FC;border-radius:30px;padding:34px 40px;font-size:46px;font-weight:700;line-height:1.25}
.card.new{background:#fff;box-shadow:0 14px 40px rgba(11,31,58,.14);border:3px solid VAR}
.ft{position:absolute;left:70px;right:70px;top:1500px;background:#0B1F3A;color:#fff;border-radius:30px;padding:26px 30px;display:flex;align-items:center;justify-content:space-between;font-size:28px;font-weight:700;white-space:nowrap}
.big{margin-top:70px;width:300px;height:300px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#fff;font-size:190px;font-weight:800;box-shadow:0 20px 50px rgba(11,31,58,.18)}
.ft i{font-style:normal;background:#F7841E;color:#0B1F3A;border-radius:20px;padding:8px 16px}
"""


def hl(t):
    t = html.escape(t)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)


def page(scene, k, progress):
    pill, col, head, _, cards = scene
    cs = "".join(f'<div class="card{" new" if i == k - 1 else ""}">{html.escape(c[0])}</div>' for i, c in enumerate(cards[:k]))
    hs = 82 if len(head) < 34 else 72
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS.replace('VAR', PILL[col])}"
            f"h1{{font-size:{hs}px}}</style></head><body>"
            "<div class='c1'></div><div class='c2'></div><div class='r1'></div><div class='r2'></div>"
            f"<div class='bar' style='width:{progress*100:.1f}%'></div>"
            f"<div class='hd'><img src='data:image/png;base64,{LOGO}'><div><b>XPM TUTORS</b><span>LANTITE PREP · AUSTRALIA · ONLINE</span></div></div>"
            f"<div class='main'><div class='pill' style='background:{PILL[col]}'>{html.escape(pill)}</div><h1>{hl(head)}</h1>"
            + (f"<div class='cards'>{cs}</div>" if cards else f"<div class='big' style='background:{PILL[col]}'>{GLYPH[col]}</div>")
            + "</div><div class='ft'><span>1-on-1 · 20 sessions · A$550/mo</span><i>WhatsApp +92 300 9508592</i></div>"
            "</body></html>")


def tts(kok, text):
    s, sr = kok.create(text, voice=VOICE, speed=SPEED, lang="en-us")
    assert sr == SR
    return s.astype(np.float32)


def build(v, kok, pw_page):
    vid = v["id"]; d = WORK / vid; d.mkdir(parents=True, exist_ok=True)
    states = []  # (scene, k, audio)
    for si, sc in enumerate(v["scenes"]):
        lines = [sc[3]] + [c[1] for c in sc[4]]
        for k, line in enumerate(lines):
            a = tts(kok, line)
            pad = GAP + (SCENE_GAP if k == len(lines) - 1 else 0)
            if si == len(v["scenes"]) - 1 and k == len(lines) - 1:
                pad += END_HOLD
            frames = int(round((len(a) / SR + pad) * FPS))
            states.append((sc, k, a, frames))
    total = sum(s[3] for s in states)
    audio, parts, done = [], [], 0
    for i, (sc, k, a, frames) in enumerate(states):
        n = frames * SR // FPS
        seg = np.zeros(n, np.float32); seg[:min(n, len(a))] = a[:n]; audio.append(seg)
        pw_page.set_content(page(sc, k, done / total)); pw_page.wait_for_timeout(60)
        img = d / f"s{i:02d}.jpg"; pw_page.screenshot(path=str(img), type="jpeg", quality=92)
        out = d / f"p{i:02d}.mp4"; tmp = d / f"p{i:02d}.tmp.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(img), "-vf",
                        f"format=yuv420p,loop=-1:1,trim=end_frame={frames}", "-c:v", "libx264", "-crf", "20",
                        "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)], check=True)
        tmp.rename(out); parts.append(out); done += frames
    sf.write(d / "voice.wav", np.concatenate(audio), SR)
    (d / "list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(d / "list.txt"), "-c", "copy", str(d / "v.mp4")], check=True)
    final = HERE / f"{vid}.mp4"; tmp = HERE / f"{vid}.tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(d / "v.mp4"), "-i", str(d / "voice.wav"), "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-15:TP=-1.5", "-shortest",
                    "-movflags", "+faststart", str(tmp)], check=True)
    tmp.rename(final)
    return total / FPS


def main():
    from kokoro_onnx import Kokoro
    kok = Kokoro(str(TTS_DIR / "kokoro-v1.0.onnx"), str(TTS_DIR / "voices-v1.0.bin"))
    want = set(sys.argv[1:])
    with sync_playwright() as pw:
        br = pw.chromium.launch(); pg = br.new_page(viewport={"width": 1080, "height": 1920})
        for v in VIDEOS:
            if want and v["id"] not in want:
                continue
            print(v["id"], f"{build(v, kok, pg):.1f}s", flush=True)
        br.close()


if __name__ == "__main__":
    main()
