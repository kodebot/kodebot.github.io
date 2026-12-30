import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 26, "Life of a code change (Figure 23-1, schematic)", 12, bold=True)
xs = [15, 180, 345, 510, 675, 840]
lab = [["local", "dev"], ["presubmit"], ["post-submit"], ["staging"], ["internal", "users"], ["production"]]
roles = ["good", "good", "info", "warn", "warn", "bad"]
for i in range(5):
    s.line(xs[i] + 145, 120, xs[i + 1], 120)
for x, l, r in zip(xs, lab, roles):
    s.box(x, 85, 145, 70, l, r)
s.line(80, 210, 920, 210)
T(s, 500, 235, "cost of a bug grows the later it is caught", 10)
T(s, 500, 285, "later: unfamiliar triager, author must recall, others affected", 10)
s.save("seag-23-life.svg")

s = Svg(1000, 330)
T(s, 500, 26, "True head and green head (schematic)", 12, bold=True)
s.line(60, 150, 940, 150, arrow=False)
for i, x in enumerate([120, 270, 420, 570, 720, 870]):
    s.circle(x, 150, 14, [], "good" if i < 3 else "plain")
s.box(345, 200, 150, 50, ["green head"], "good")
s.box(795, 200, 150, 50, ["true head"], "warn")
s.line(420, 200, 420, 168); s.line(870, 200, 870, 168)
T(s, 645, 110, "submitted, not yet verified by CB", 10)
T(s, 270, 110, "verified by CB", 10)
T(s, 500, 300, "sync to green head while coding; sync to true head before submitting", 10)
s.save("seag-23-heads.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Life of a code change with CB and CD (Figure 23-2, schematic)", 12, bold=True)
s.nest(20, 60, 300, 150, "presubmit", role="good")
s.nest(350, 60, 300, 150, "Continuous Build", role="info")
s.nest(680, 60, 300, 150, "Continuous Delivery", role="warn")
s.box(45, 110, 250, 70, ["fast, reliable", "small tests"], "plain")
s.box(375, 110, 250, 70, ["all affected tests", "marks green"], "plain")
s.box(705, 110, 250, 70, ["RC promoted: sandbox,", "dev, staging, prod"], "plain")
s.line(295, 145, 375, 145); s.line(625, 145, 705, 145)
s.line(60, 260, 940, 260)
T(s, 500, 285, "progressively larger-scoped tests", 10)
T(s, 500, 335, "production probers rerun the RC suite", 10)
s.save("seag-23-cbcd.svg")

s = Svg(1000, 380)
T(s, 500, 26, "TAP's flow (schematic)", 12, bold=True)
s.line(240, 110, 330, 110); s.line(560, 110, 650, 110); s.line(770, 145, 770, 220); s.line(650, 255, 560, 255)
s.box(20, 75, 220, 70, ["presubmit", "fast subset"], "good")
s.box(330, 75, 230, 70, ["submit", "about 11 min wait"], "core")
s.box(650, 75, 240, 70, ["TAP: all affected", "tests, async"], "info")
s.box(650, 220, 240, 70, ["failure: split batch,", "find culprit"], "bad")
s.box(330, 220, 230, 70, ["Build Cop", "rolls back"], "warn")
T(s, 285, 170, "95%+ then pass", 9); T(s, 285, 185, "the rest", 9)
T(s, 500, 345, "50,000+ changes and 4 billion+ test cases a day", 10)
s.save("seag-23-tap.svg")

s = Svg(1000, 400)
T(s, 500, 26, "Hotswapping for failure isolation (schematic)", 12, bold=True)
for i, x in enumerate([90, 400, 710]):
    s.line(x + 100, 140, 500, 260)
s.box(90, 70, 200, 70, ["service A", "built at head"], "core")
s.box(400, 70, 200, 70, ["service B", "built at head"], "core")
s.box(710, 70, 200, 70, ["service N", "built at head"], "core")
s.box(300, 260, 400, 70, ["one shared set of", "production backends"], "good")
T(s, 500, 200, "each request swaps in backend addresses", 10)
T(s, 500, 370, "N servers instead of N environments of N services: O(N) not O(N squared)", 10)
s.save("seag-23-hotswap.svg")
