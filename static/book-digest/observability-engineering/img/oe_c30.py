import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 420)
T(s, 500, 26, "Stakeholders around a purchase", 12, bold=True)
s.circle(500, 220, 70, ["you:", "the sheepdog"], "core")
pos = [(130, 90, "engineering", "daily pain", "good"), (680, 90, "management", "roadmap, adoption", "info"),
       (40, 300, "finance", "ROI, predictability", "warn"), (380, 330, "IT/ops, security", "data, compliance", "bad"),
       (720, 300, "procurement", "process, wins", "plain"), (400, 50, "C-level", "no surprises", "pink")]
for x, y, a, b, r in pos:
    s.box(x, y, 200 if a != "C-level" else 200, 60, [a, b], r)
s.line(330, 130, 440, 180, arrow=False); s.line(680, 130, 560, 180, arrow=False)
s.line(240, 300, 440, 250, arrow=False); s.line(500, 330, 500, 290, arrow=False)
s.line(720, 310, 565, 250, arrow=False); s.line(500, 110, 500, 150, arrow=False)
s.save("oe-30-stakeholders.svg")

s = Svg(1000, 320)
T(s, 500, 26, "Two currencies", 12, bold=True)
s.box(60, 70, 380, 130, ["credibility", "claims that prove true", "be conservative"], "info")
s.box(560, 70, 380, 130, ["trust", "actions that prove good intent", "extend yourself first"], "good")
s.box(250, 240, 500, 55, ["surprises break trust"], "bad")
s.save("oe-30-trust.svg")

s = Svg(1000, 360)
T(s, 500, 26, "A meaningful POC", 12, bold=True)
for i, (a, b, r) in enumerate([("1. your pain", "precipitating events", "bad"), ("2. success", "outcomes, agreed near budget", "good"), ("3. capabilities", "questions, not solutions", "info"), ("4. scope", "teams, hard cases, timebound", "warn")]):
    s.box(20 + i * 245, 80, 225, 75, [a, b], r)
T(s, 500, 200, "run it on real production load, each vendor instrumented at its best", 10)
s.box(60, 240, 260, 60, ["dual writes via", "OTel exporters"], "plain")
s.box(370, 240, 260, 60, ["price from a sample", "plus peer customers"], "plain")
s.box(680, 240, 260, 60, ["champions and", "a brag list"], "plain")
s.save("oe-30-poc.svg")

s = Svg(1000, 330)
T(s, 500, 26, "After the signature", 12, bold=True)
st = [("hand off", "explicitly", "plain"), ("de-risk", "one real example", "core"), ("bulk migrate", "accept mess", "info"), ("clean up", "service by service", "good"), ("decommission", "last 10% hardest", "warn")]
for i, (a, b, r) in enumerate(st):
    s.box(15 + i * 197, 90, 180, 70, [a, b], r)
    if i < 4:
        s.line(195 + i * 197, 125, 212 + i * 197, 125)
s.line(900, 160, 900, 250, arrow=False); s.line(900, 250, 105, 250); s.line(105, 250, 105, 160)
T(s, 500, 238, "requalify on a cadence: cost against value; plan the next transition", 10)
s.save("oe-30-migration.svg")
