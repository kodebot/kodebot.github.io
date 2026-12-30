import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 380)
T(s, 500, 26, "Life span and the importance of upgrades (schematic)", 12, bold=True)
s.line(100, 300, 900, 300); s.line(100, 300, 100, 60)
T(s, 500, 335, "expected life span: minutes ... decades (about 100,000x)", 10)
T(s, 60, 180, "upgrade", 9); T(s, 60, 195, "importance", 9)
pts = [(110, 290), (300, 285), (450, 270), (560, 220), (640, 150), (740, 100), (880, 85)]
for a, b in zip(pts, pts[1:]):
    s.line(a[0], a[1], b[0], b[1], arrow=False)
s.box(130, 200, 200, 60, ["one-off script", "upgrade not critical"], "good")
s.box(700, 190, 200, 60, ["Google Search", "1990s OS = problem"], "bad")
s.frame(470, 90, 160, 190)
T(s, 550, 80, "transition zone", 9)
s.save("seag-01-lifespan.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Hyrum's Law", 12, bold=True)
s.box(330, 60, 340, 70, ["your API", "documented contract"], "core")
s.box(330, 150, 340, 60, ["observable behaviour", "order, timing, error text ..."], "warn")
for i, t in enumerate(["user A: uses the contract", "user B: relies on hash order", "user C: parses error text"]):
    x = 40 + i * 330
    s.box(x, 260, 260, 60, [t], "good" if i == 0 else "bad")
s.line(170, 260, 335, 130); s.line(500, 260, 500, 210); s.line(830, 260, 600, 210)
T(s, 500, 345, "with enough users, every observable behaviour is depended on", 10)
s.save("seag-01-hyrum.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Who does the migration?", 12, bold=True)
T(s, 250, 60, "deadline pushed to users", 10, bold=True)
s.box(160, 75, 180, 50, ["infra team"], "core")
for i in range(4):
    s.box(30 + i * 115, 190, 105, 60, ["team", "ramps up"], "bad")
    s.line(250, 125, 82 + i * 115, 190)
T(s, 250, 290, "every team learns, fixes, forgets", 9)
T(s, 750, 60, "Churn Rule (2012)", 10, bold=True)
s.box(640, 75, 220, 60, ["infra experts", "migrate everyone"], "good")
for i in range(4):
    s.box(530 + i * 115, 190, 105, 60, ["team", "no work"], "plain")
    s.line(750, 135, 582 + i * 115, 190)
T(s, 750, 290, "learn once, apply everywhere", 9)
T(s, 500, 345, "expertise scales better than spreading the work", 10)
s.save("seag-01-churn.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Shifting left (schematic cost)", 12, bold=True)
st = ["concept", "design", "code", "review", "test", "commit", "canary", "production"]
for i, t in enumerate(st):
    s.box(20 + i * 122, 250, 110, 50, [t], "plain")
for i in range(len(st)):
    h = 20 + i * i * 4
    s.box(55 + i * 122, 240 - h, 40, h, [], "bad" if i > 5 else "warn")
T(s, 200, 90, "cheaper to fix", 10)
T(s, 820, 60, "more expensive", 10)
s.line(500, 330, 140, 330)
T(s, 600, 335, "move detection left", 9)
s.save("seag-01-shiftleft.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Inputs to a decision", 12, bold=True)
s.box(40, 60, 420, 90, ["measurable or estimable", "CPU vs RAM, engineer-weeks vs CPUs"], "good")
s.box(40, 180, 420, 90, ["conversion table", "every engineer does the maths"], "info")
s.line(250, 150, 250, 180)
s.box(540, 60, 420, 90, ["subtle or unmeasurable", "bad API cost, societal impact"], "warn")
s.box(540, 180, 420, 90, ["experience, leadership, precedent", "same priority, more care"], "info")
s.line(750, 150, 750, 180)
T(s, 500, 320, "never: because I said so", 11, bold=True)
T(s, 500, 345, "revisit when the data changes", 10)
s.save("seag-01-decide.svg")
