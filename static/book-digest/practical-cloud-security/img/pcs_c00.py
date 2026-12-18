import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 28, "How the book is laid out", 12, bold=True)
s.box(30, 60, 290, 210, [""], "info"); T(s, 175, 90, "Chapters 1 to 3: foundations", 11, bold=True)
for j, t in enumerate(["1. principles and concepts", "2. data assets", "3. cloud assets"]): T(s, 175, 140 + j * 45, t, 10)
s.box(355, 60, 290, 210, [""], "core"); T(s, 500, 90, "Chapters 4 to 6: controls", 11, bold=True)
T(s, 500, 112, "in priority order", 9)
for j, t in enumerate(["4. identity and access", "5. vulnerability management", "6. network security"]): T(s, 500, 150 + j * 40, t, 10)
s.box(680, 60, 290, 210, [""], "bad"); T(s, 825, 90, "Chapter 7: when it goes wrong", 11, bold=True)
for j, t in enumerate(["detect", "respond", "recover"]): T(s, 825, 140 + j * 45, t, 10)
s.line(320, 165, 355, 165); s.line(645, 165, 680, 165)
T(s, 500, 305, "each chapter ends with exercises; answers in appendix A (folded into each note here)", 9)
s.save("pcs-00-map.svg")
