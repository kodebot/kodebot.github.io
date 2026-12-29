import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 320)
T(s, 500, 26, "Two loops, two roles", 12, bold=True)
s.box(60, 80, 380, 100, ["developer learning loop", "upstream: prevention", "\"read the fire codes\""], "good")
s.box(560, 80, 380, 100, ["operational loop", "downstream: cure", "\"firefighting\""], "warn")
s.line(440, 130, 560, 130); T(s, 500, 118, "fewer fires", 9)
T(s, 500, 240, "most organisations need both; lead with the one that is your bottleneck", 10)
s.save("oe-26-two-roles.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Operational observability returns", 12, bold=True)
for i, (a, b, r) in enumerate([("revenue", "better uptime", "good"), ("faster response", "MTTD, MTTR", "info"), ("avoided incidents", "caught early", "core"), ("lower turnover", "less burnout", "pink")]):
    s.box(30 + i * 245, 100, 210, 80, [a, b], r)
T(s, 500, 240, "judge vendors on these, not on feature lists", 10)
s.save("oe-26-operational-roi.svg")

s = Svg(1000, 340)
T(s, 500, 26, "Closing the loop on delivery practices", 12, bold=True)
s.box(60, 140, 200, 60, ["change"], "core"); s.box(400, 140, 200, 60, ["observe precisely"], "good"); s.box(740, 140, 200, 60, ["act"], "info")
s.line(260, 170, 400, 170); s.line(600, 170, 740, 170)
s.line(840, 200, 840, 260, arrow=False); s.line(840, 260, 160, 260, arrow=False); s.line(160, 260, 160, 200)
T(s, 500, 80, "chaos engineering, feature flags, progressive delivery", 10, bold=True)
T(s, 500, 300, "without the middle box: activity, not learning", 10)
s.save("oe-26-closed-loop.svg")

s = Svg(1000, 320)
T(s, 500, 26, "Observability inherits the economics of what it observes", 12, bold=True)
for i, (a, b, c, r) in enumerate([("infrastructure", "cost centre", "run efficiently", "plain"), ("revenue code", "investment", "improve product, UX", "good"), ("delivery tooling", "force multiplier", "on salaries", "info")]):
    x = 40 + i * 320
    s.box(x, 80, 280, 60, [a], r)
    s.line(x + 140, 140, x + 140, 180)
    s.box(x, 180, 280, 70, [b, c], r)
s.save("oe-26-inherits.svg")
