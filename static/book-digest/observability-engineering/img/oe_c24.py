import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 26, "A sociotechnical system (figure 24-1)", 12, bold=True)
s.box(60, 90, 320, 110, ["social subsystem", "people, structure, incentives"], "pink")
s.box(620, 90, 320, 110, ["technical subsystem", "code, infra, tools"], "info")
s.line(380, 125, 620, 125); T(s, 500, 112, "shapes priorities, how work is done", 9)
s.line(620, 170, 380, 170); T(s, 500, 192, "shapes cognitive load, handoffs, failures", 9)
T(s, 500, 270, "reciprocal and continuous: outcomes are co-produced", 10, bold=True)
s.save("oe-24-sociotechnical.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Feedback loops (figures 24-2 to 24-4)", 12, bold=True)
T(s, 160, 62, "basic loop", 10, bold=True)
s.box(60, 90, 200, 50, ["action"], "core"); s.box(60, 230, 200, 50, ["outcome"], "good")
s.line(120, 140, 120, 230); s.line(200, 230, 200, 140); T(s, 160, 315, "both arrows = observability", 9)
T(s, 500, 62, "amplifying (snowball)", 10, bold=True)
s.circle(430, 120, 18, [""], "plain"); s.circle(500, 190, 34, [""], "plain"); s.circle(590, 275, 52, [""], "plain")
s.line(450, 135, 475, 165); s.line(525, 215, 550, 240)
T(s, 840, 62, "balancing (thermostat)", 10, bold=True)
s.box(740, 90, 200, 50, ["room temp"], "warn"); s.box(740, 230, 200, 50, ["heat / cool"], "info")
s.line(800, 140, 800, 230); s.line(880, 230, 880, 140)
T(s, 840, 315, "target 75F", 9)
s.save("oe-24-loop-types.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Splitting a monolith: same intent, different visibility", 12, bold=True)
T(s, 250, 62, "with observability", 10, bold=True)
for i, (a, r) in enumerate([("split services", "core"), ("8th service: timeouts", "warn"), ("traces show why", "info"), ("pause, invest, resume", "good")]):
    s.box(80, 80 + i * 62, 340, 48, [a], r)
    if i < 3:
        s.line(250, 128 + i * 62, 250, 142 + i * 62)
T(s, 750, 62, "without", 10, bold=True)
for i, (a, r) in enumerate([("split services", "core"), ("8th service: timeouts", "warn"), ("guess: more services", "bad"), ("rewrite in 2 years", "bad")]):
    s.box(580, 80 + i * 62, 340, 48, [a], r)
    if i < 3:
        s.line(750, 128 + i * 62, 750, 142 + i * 62)
s.save("oe-24-monolith.svg")

s = Svg(1000, 360)
T(s, 500, 26, "The learning loop, up or down (figures 24-5, 24-6)", 12, bold=True)
def ring(cx, items, role, title):
    T(s, cx, 62, title, 10, bold=True)
    pos = [(cx, 100), (cx + 130, 200), (cx, 300), (cx - 130, 200)]
    for (x, y), a in zip(pos, items):
        s.box(x - 95, y - 24, 190, 48, [a], role)
    s.line(cx + 70, 124, cx + 110, 176); s.line(cx + 110, 224, cx + 70, 276)
    s.line(cx - 70, 276, cx - 110, 224); s.line(cx - 110, 176, cx - 70, 124)
ring(250, ["easy answers", "more questions", "better models", "faster debugging"], "good", "virtuous")
ring(750, ["hard answers", "fewer questions", "opaque system", "knowledge silos"], "bad", "vicious")
s.save("oe-24-learning-loop.svg")

s = Svg(1000, 320)
T(s, 500, 26, "Observability spend, blind versus visible (schematic)", 12, bold=True)
s.line(60, 260, 470, 260, arrow=False); s.line(530, 260, 940, 260, arrow=False)
T(s, 265, 62, "no cost visibility (24-7)", 10, bold=True)
pts = [(70, 240), (150, 200), (230, 140), (290, 90), (300, 230), (360, 200), (420, 120), (440, 230)]
for a, b in zip(pts, pts[1:]):
    s.line(a[0], a[1], b[0], b[1], arrow=False)
T(s, 300, 290, "explode, panic cut, repeat", 9)
T(s, 735, 62, "real-time visibility (24-8)", 10, bold=True)
s.line(540, 150, 930, 150, arrow=False, dashed=True); T(s, 880, 140, "budget", 9)
q = [(540, 230), (620, 200), (700, 180), (780, 170), (860, 165), (930, 168)]
for a, b in zip(q, q[1:]):
    s.line(a[0], a[1], b[0], b[1], arrow=False)
T(s, 735, 290, "teams self-correct under budget", 9)
s.save("oe-24-cost-loop.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Leverage points (subset of Meadows, highest first)", 12, bold=True)
items = [("1 goals", "core"), ("2 self-organisation", "core"), ("3 rules", "core"), ("4 information flows", "good"), ("5 amplifying loops", "good"), ("6 balancing loops", "good")]
for i, (a, r) in enumerate(items):
    w = 600 - i * 60
    s.box(500 - w / 2, 60 + i * 48, w, 40, [a], r)
T(s, 500, 360, "green = observability's direct domain; it informs but cannot replace the blue", 10)
s.save("oe-24-leverage.svg")
