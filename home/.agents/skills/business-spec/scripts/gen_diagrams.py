"""Render every UC's use case and activity diagram to <content dir>/img/uc{N}_ucd.png, uc{N}_act.png.

Usage: python3 gen_diagrams.py <content.py>
"""
import os, subprocess, sys
from build import load
from diagrams import activity, usecase

HERE = os.path.dirname(os.path.abspath(__file__))
content = os.path.abspath(sys.argv[1])
work = os.path.dirname(content)
os.makedirs(f"{work}/svg", exist_ok=True)
os.makedirs(f"{work}/img", exist_ok=True)
for i, uc in enumerate(load(content).UCS, 1):
    for kind, (svg, w, h) in (("ucd", usecase(*uc["ucd"])), ("act", activity(*uc["act"]))):
        src = f"{work}/svg/uc{i}_{kind}.svg"
        open(src, "w").write(svg)
        subprocess.run([f"{HERE}/render.sh", src, f"{work}/img/uc{i}_{kind}.png", str(w), str(h)], check=True)
        print(f"img/uc{i}_{kind}.png", w, h)
