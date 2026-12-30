import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 360)
T(s, 500, 26, "Google Photos, 2015: why it failed (per the chapter)", 12, bold=True)
for i, (a, b) in enumerate([("incomplete data", "did not represent the population"), ("low representation", "shaped design and data choices"), ("narrow target market", "tests missed it; users found it")]):
    s.box(30 + i * 320, 70, 300, 90, [a, b], "warn")
    s.line(180 + i * 320, 160, 500, 220)
s.box(330, 220, 340, 70, ["harmful mislabelling", "users hurt, trust lost"], "bad")
T(s, 500, 330, "still not adequately fixed by 2018", 10)
s.save("seag-04-photos.svg")

s = Svg(1000, 340)
T(s, 500, 26, "Representation is a whole system", 12, bold=True)
for i, (a, b, r) in enumerate([("education", "disparities", "plain"), ("hiring pipeline", "the usual single fix", "warn"), ("progression", "who gets opportunities", "core"), ("retention", "who stays", "core")]):
    s.box(30 + i * 245, 90, 210, 80, [a, b], r)
    if i < 3:
        s.line(240 + i * 245, 130, 275 + i * 245, 130)
s.frame(20, 70, 960, 120)
T(s, 500, 240, "fixing only one stage does not fix representation", 10)
T(s, 500, 265, "attrition can undo hiring gains", 10)
s.save("seag-04-ecosystem.svg")

s = Svg(1000, 400)
T(s, 500, 26, "Questioning a requested feature", 12, bold=True)
s.box(330, 60, 340, 70, ["request: show low ratings", "when an internal candidate applies"], "warn")
qs = ["predictive of performance?", "free of individual bias?", "standardised across orgs?"]
for i, q in enumerate(qs):
    s.box(30 + i * 320, 170, 300, 60, [q], "info")
    s.line(500, 130, 180 + i * 320, 170)
s.box(300, 280, 400, 80, ["review: poor ratings not predictive", "movers did as well as others"], "good")
s.line(500, 230, 500, 280)
s.save("seag-04-requisition.svg")
