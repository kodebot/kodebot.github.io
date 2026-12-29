import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

def axes(s, title):
    T(s, 500, 26, title, 12, bold=True)
    s.line(150, 460, 900, 460); s.line(150, 460, 150, 60)
    T(s, 525, 490, "business value: none  ->  differentiator", 10)
    T(s, 95, 75, "bespoke", 9); T(s, 95, 450, "commodity", 9)
    T(s, 80, 260, "ubiquity", 10, bold=True)

s = Svg(1000, 510)
axes(s, "Build versus buy (Rick Clark)")
s.box(170, 75, 350, 175, ["should not exist", "low value, bespoke"], "bad")
s.box(540, 75, 350, 175, ["build", "high value, bespoke"], "good")
s.box(170, 270, 350, 175, ["buy", "low value, commodity"], "info")
s.box(540, 270, 350, 175, ["decide", "high value, commodity"], "warn")
s.save("oe-29-matrix.svg")

s = Svg(1000, 510)
axes(s, "Expanded with open source (Peter Corless)")
s.box(170, 75, 350, 175, ["avoid", "should not exist"], "bad")
s.box(540, 75, 350, 175, ["create", "build"], "good")
s.box(170, 270, 350, 175, ["adopt", "integrate OSS or", "source available"], "info")
s.box(540, 270, 350, 175, ["acquire", "buy COTS, SaaS"], "warn")
s.box(620, 225, 190, 70, ["commission", "consultants"], "pink")
s.save("oe-29-corless.svg")

s = Svg(1000, 360)
T(s, 500, 26, "The \"free\" ELK stack (as reported)", 12, bold=True)
s.box(60, 80, 300, 70, ["vendor quote", "$80k / month (~$960k / yr)"], "info")
T(s, 650, 62, "uncounted costs", 10, bold=True)
for i, (a, r) in enumerate([("hardware: $80k / month", "warn"), ("3 engineers: $250k-300k each / yr", "warn"), ("recruiting: ~$75k each, one-off", "plain"), ("hiring and training time", "plain")]):
    s.box(450, 80 + i * 62, 400, 50, [a], r)
T(s, 500, 340, "chapter's total: over $2M a year (see the arithmetic note)", 10)
s.save("oe-29-elk.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Buy and build", 12, bold=True)
s.frame(40, 60, 420, 230); T(s, 250, 85, "keep in house", 10, bold=True)
s.box(70, 110, 360, 60, ["instrumentation libraries, wrappers"], "good")
s.box(70, 200, 360, 60, ["telemetry pipeline"], "good")
s.frame(540, 60, 420, 230); T(s, 750, 85, "outsource to the vendor", 10, bold=True)
s.box(570, 105, 170, 55, ["hosting"], "info"); s.box(760, 105, 170, 55, ["query speed"], "info")
s.box(570, 195, 170, 55, ["features"], "info"); s.box(760, 195, 170, 55, ["product direction"], "info")
s.line(460, 230, 540, 230); T(s, 500, 218, "telemetry", 9)
s.save("oe-29-buy-and-build.svg")
