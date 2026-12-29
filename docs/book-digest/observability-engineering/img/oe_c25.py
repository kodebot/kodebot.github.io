import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

def cyc(cx, cy, items, role, r=110):
    import math
    n = len(items)
    pts = []
    for i, a in enumerate(items):
        ang = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + r * math.cos(ang), cy + r * math.sin(ang)
        pts.append((x, y))
        s.box(x - 70, y - 22, 140, 44, [a], role)
    for i in range(n):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1
        L = (dx * dx + dy * dy) ** 0.5
        s.line(x1 + dx * 0.35, y1 + dy * 0.35, x1 + dx * 0.65, y1 + dy * 0.65)

s = Svg(1000, 380)
T(s, 500, 26, "Two loops; only one sees production (figures 25-1, 25-2)", 12, bold=True)
T(s, 250, 60, "developer loop", 10, bold=True)
cyc(250, 210, ["build", "run tests", "iterate", "merge"], "core")
T(s, 750, 60, "operational loop", 10, bold=True)
cyc(750, 210, ["alert", "investigate", "fix"], "warn")
s.save("oe-25-two-loops.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Cause long ago, alert today (figures 25-3, 25-4)", 12, bold=True)
s.line(40, 200, 960, 200)
for x, a, r in [(60, "change shipped", "core"), (300, "data grows", "plain"), (520, "timeouts", "warn"), (700, "threads pile up", "warn"), (840, "alert / complaint", "bad")]:
    s.box(x, 110, 130 if x < 840 else 140, 50, [a], r)
    s.line(x + 60, 160, x + 60, 200, arrow=False, dashed=True)
T(s, 500, 240, "weeks, months, or years: hard to connect back to the source", 10)
s.save("oe-25-timeline.svg")

s = Svg(1000, 300)
T(s, 500, 26, "The missing loop (figure 25-5)", 12, bold=True)
s.box(40, 100, 250, 70, ["developer loop", "stops at merge"], "core")
s.box(710, 100, 250, 70, ["operational loop", "starts at breakage"], "warn")
s.frame(330, 90, 340, 90)
T(s, 500, 130, "the gap: production", 10, bold=True)
T(s, 500, 152, "nobody validates intent here", 9)
T(s, 500, 240, "where velocity goes to die", 10)
s.save("oe-25-gap.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Value loop closed versus open (figures 25-6 to 25-8)", 12, bold=True)
T(s, 250, 60, "closed", 10, bold=True)
cyc(250, 210, ["build", "deploy", "observe", "learn"], "good")
T(s, 750, 60, "open: deploy, deploy, deploy", 10, bold=True)
for i in range(4):
    s.box(620, 90 + i * 60, 140, 44, ["deploy"], "core")
    s.box(800, 90 + i * 60, 140, 44, ["?"], "plain")
    s.line(760, 112 + i * 60, 800, 112 + i * 60, dashed=True)
T(s, 750, 355, "learning lost", 10)
s.save("oe-25-value-loop.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Tracking intent into production (figure 25-9)", 12, bold=True)
st = [("intent encoded", "in instrumentation", "core"), ("deploy", "canary vs baseline", "info"), ("validate", "small issues fixed", "good"), ("explore", "Finland sign-ups?", "pink")]
for i, (a, b, r) in enumerate(st):
    s.box(30 + i * 245, 100, 210, 70, [a, b], r)
    if i < 3:
        s.line(240 + i * 245, 135, 275 + i * 245, 135)
s.line(870, 170, 870, 220, arrow=False); s.line(870, 220, 135, 220, arrow=False); s.line(135, 220, 135, 170)
T(s, 500, 250, "redeploy and look again", 10)
s.save("oe-25-intent.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Three pillars versus unified storage", 12, bold=True)
T(s, 250, 60, "three pillars", 10, bold=True)
s.box(60, 80, 380, 40, ["telemetry"], "plain")
for i, a in enumerate(["metrics store", "log store", "trace store"]):
    s.box(60 + i * 130, 180, 120, 50, [a], "warn")
    s.line(250, 120, 120 + i * 130, 180)
T(s, 250, 270, "relationships cut at write time", 9)
T(s, 250, 290, "manual correlation", 9)
T(s, 750, 60, "unified storage", 10, bold=True)
s.box(560, 80, 380, 40, ["wide structured events"], "plain")
s.box(560, 180, 380, 50, ["one columnar store"], "good")
s.line(750, 120, 750, 180)
T(s, 750, 270, "relationships preserved", 9)
T(s, 750, 290, "high cardinality, ad hoc questions", 9)
s.save("oe-25-models.svg")
