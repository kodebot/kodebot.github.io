import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 380)
T(s, 500, 26, "Triage: is it worth measuring?", 12, bold=True)
qs = [("concrete question", "what do you want to know?"), ("expected result?", "name your bias"), ("action if yes?", "else no point"),
      ("action if no?", "stops most projects"), ("who decides, when?", "what evidence convinces?")]
for i, (a, b) in enumerate(qs):
    s.box(10 + i * 198, 80, 182, 80, [a, b], "info")
    if i < 4:
        s.line(192 + i * 198, 120, 208 + i * 198, 120)
s.box(310, 230, 380, 70, ["measure: a decision will follow"], "good")
s.line(500, 160, 500, 230)
T(s, 500, 345, "any 'no' answer: don't measure, and that's OK", 10)
s.save("seag-07-triage.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Goals, signals, metrics (traceable)", 12, bold=True)
s.box(340, 60, 320, 70, ["goal", "desired result, no measure named"], "core")
s.box(120, 170, 320, 70, ["signal", "how we'd know; may be unmeasurable"], "info")
s.box(560, 170, 320, 70, ["signal", "another view of the goal"], "info")
s.line(450, 130, 300, 170); s.line(550, 130, 700, 170)
s.box(20, 285, 230, 60, ["metric: survey"], "good"); s.box(290, 285, 230, 60, ["metric: logs"], "good")
s.box(620, 285, 260, 60, ["no metric yet", "coverage gap, visible"], "warn")
s.line(240, 240, 135, 285); s.line(320, 240, 405, 285); s.line(720, 240, 750, 285)
s.save("seag-07-gsm.svg")

s = Svg(1000, 400)
T(s, 500, 26, "QUANTS: five components in tension", 12, bold=True)
pos = [(500, 90), (790, 190), (690, 330), (310, 330), (210, 190)]
lab = [("Quality", "of the code"), ("Attention", "flow, distraction"), ("iNtellectual", "complexity"), ("Tempo", "and velocity"), ("Satisfaction", "tools, burnout")]
for i in range(5):
    a, b = pos[i], pos[(i + 1) % 5]
    s.line(a[0], a[1], b[0], b[1], arrow=False, dashed=True)
for (x, y), l in zip(pos, lab):
    s.box(x - 100, y - 35, 200, 70, list(l), "core")
T(s, 500, 215, "improve one,", 10); T(s, 500, 232, "check the rest", 10)
s.save("seag-07-quants.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Readability: three sources, one answer", 12, bold=True)
for i, (a, b) in enumerate([("readability survey", "right after: recency, sampling bias"), ("quarterly survey", "broad, not readability-specific"), ("tool logs", "review, shepherd, submit time")]):
    s.box(30 + i * 320, 70, 300, 80, [a, b], "info")
    s.line(180 + i * 320, 150, 500, 210)
s.box(300, 210, 400, 70, ["worthwhile: faster reviews,", "learning, satisfaction"], "good")
T(s, 500, 320, "disagreement means one source is wrong: usually the quantitative", 10)
s.save("seag-07-triangulate.svg")
