#!/usr/bin/env python3
"""Zet twee aangeleverde, officiele logobestanden ONGEWIJZIGD op het eindscherm van een generaal-video.
Gebruik: zet_logos.py in.mp4 uit.mp4 logo1.png logo2.png
Alleen schalen met behoud van verhouding; geen kleur, effect of uitsnede. Tekent zelf geen logo's.
Plekken (1080x1920): 90x90 px op x=435 en x=558, y=1104."""
import subprocess, sys
import numpy as np
SLOT, YS, XS = 90, 1104, (435, 558)
def run(a): return subprocess.run(a, capture_output=True, check=True).stdout
def frames(p):
    return int(run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=nb_frames","-of","csv=p=0",p]).decode().strip().strip(","))
def start(p):
    """Eerste beeld waarop de twee oude icoontjes staan (harde overgang)."""
    n = frames(p); s = n - 160
    d = run(["ffmpeg","-v","error","-i",p,"-vf",f"select=gte(n\\,{s}),crop=270:110:405:1094","-vsync","0","-f","rawvideo","-pix_fmt","gray","-"])
    a = np.frombuffer(d, np.uint8).reshape(-1, 110, 270)
    ok = [x[15,60] > 120 and x[15,190] > 100 and x[50,5] < 20 and x[50,135] < 20 and x[50,265] < 20 for x in a]
    i = len(ok)
    while i and ok[i-1]: i -= 1
    if i == len(ok) or len(ok) - i < 25: raise SystemExit(f"eindscherm niet gevonden in {p}")
    return s + i
def main(inn, uit, l1, l2):
    f = start(inn); en = f"enable='gte(n,{f})'"
    g = f"[0]drawbox=x=425:y=1094:w=233:h=110:color=black:t=fill:{en}[b];"
    for k in (1, 2): g += f"[{k}]format=rgba,scale={SLOT}:{SLOT}:force_original_aspect_ratio=decrease:flags=lanczos[l{k}];"
    for k, (a, b) in enumerate((("b","c"),("c","v"))):
        g += f"[{a}][l{k+1}]overlay=x={XS[k]}+({SLOT}-w)/2:y={YS}+({SLOT}-h)/2:{en}[{b}];"
    run(["ffmpeg","-v","error","-y","-i",inn,"-i",l1,"-i",l2,"-filter_complex",g.rstrip(";"),"-map","[v]","-map","0:a","-c:v","libx264","-crf","16","-preset","medium","-pix_fmt","yuv420p","-c:a","copy","-movflags","+faststart",uit])
    print(uit, "logo's vanaf beeld", f, "van", frames(uit))
if __name__ == "__main__": main(*sys.argv[1:5])
