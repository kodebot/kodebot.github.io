import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 26, "How 'observability' travelled into software (as chapter 3 tells it)", 12, bold=True)
s.line(40, 150, 960, 150, arrow=True)
ev = [(70, "2003", "DTrace deck"), (190, "2010s", "Twitter team"), (310, "2016", "Honeycomb"),
      (430, "2017-18", "buzz"), (550, "2019-21", "vendors rebrand"), (670, "2022", "Gartner category"),
      (790, "2024", "1.0 vs 2.0"), (900, "2026", "'3.0' lakehouse")]
for i, (x, y, t) in enumerate(ev):
    s.box(x - 50, 160 if i % 2 else 60, 110, 70, [y, t], "warn" if y in ("2019-21", "2022") else "info")
    s.line(x + 5, 150, x + 5, 160 if i % 2 else 130)
s.save("oe-03-timeline.svg")

s = Svg(1000, 330)
T(s, 500, 26, "From the control theory definition to six requirements", 12, bold=True)
s.box(250, 50, 500, 60, ["infer internal state from external outputs"], "core")
req = ["high dimensionality", "high cardinality", "raw events, read-time aggregation",
       "zoom: one request to whole system", "exploratory interface", "queries in seconds"]
for i, r in enumerate(req):
    x = 40 + (i % 3) * 320
    y = 150 if i < 3 else 240
    s.box(x, y, 280, 60, [str(i + 1) + ". " + r], "good")
s.frame(25, 135, 950, 180)
s.line(500, 110, 500, 135)
s.save("oe-03-six-requirements.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Observability 1.0 stores a request many times; 2.0 stores it once", 12, bold=True)
s.box(40, 60, 200, 60, ["one request"], "plain")
for i, t in enumerate(["metrics TSDB", "log aggregator", "tracing tool", "profiling tool"]):
    s.box(330, 50 + i * 55, 200, 45, [t], "warn")
    s.line(240, 90, 330, 72 + i * 55)
T(s, 430, 285, "1.0: pay N times, join by hand", 10, bold=True)
s.box(620, 60, 160, 60, ["one request"], "plain")
s.box(820, 60, 150, 60, ["unified store"], "good")
s.line(780, 90, 820, 90)
T(s, 795, 150, "2.0: pay once, no dead ends", 10, bold=True)
s.save("oe-03-one-vs-many.svg")
