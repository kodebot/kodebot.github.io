import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 26, "Counters add; gauges keep the latest value", 12, bold=True)
T(s, 90, 95, "counter", 11, bold=True)
s.box(150, 65, 180, 60, ["http.requests", "count = 112"], "info")
T(s, 355, 100, "+", 16, bold=True)
s.box(380, 65, 180, 60, ["http.requests", "count = 78"], "info")
T(s, 585, 100, "=", 16, bold=True)
s.box(610, 65, 180, 60, ["http.requests", "count = 190"], "core")
T(s, 90, 205, "gauge", 11, bold=True)
s.box(150, 175, 180, 60, ["cpu_temp", "value = 80.1"], "info")
T(s, 355, 210, "+", 16, bold=True)
s.box(380, 175, 180, 60, ["cpu_temp", "value = 83.8"], "info")
T(s, 585, 210, "=", 16, bold=True)
s.box(610, 175, 180, 60, ["cpu_temp", "value = 83.8"], "core")
T(s, 500, 280, "either way the individual measurements are gone", 10)
s.save("oe-05-counter-gauge.svg")

s = Svg(1000, 260)
T(s, 500, 26, "A waterfall: four spans of one saas-update request", 12, bold=True)
spans = [("start", 0, 86.063, "core"), ("UpdateIntercom", 0, 20.389, "warn"),
         ("UpdateSalesforce", 21, 64.097, "info"), ("UpdateStripe", 85, 1.576, "good")]
x0, sc = 260, 7.0
for i, (n, st, d, r) in enumerate(spans):
    y = 55 + i * 45
    T(s, 140, y + 17, n, 10, bold=(i == 0))
    s.box(x0 + st * sc, y, max(d * sc, 14), 30, [""], r)
    T(s, 950, y + 17, str(d) + " s", 10)
T(s, 500, 245, "each bar is a span placed by start time and sized by duration", 10)
s.save("oe-05-waterfall.svg")

s = Svg(1000, 280)
T(s, 500, 26, "Parent and child spans", 12, bold=True)
s.box(60, 60, 880, 50, ["span A: root (no parent ID), takes longest"], "core")
s.box(200, 130, 600, 50, ["span B: child of A, parent of C"], "info")
s.box(340, 200, 320, 50, ["span C: child of B"], "good")
s.line(500, 110, 500, 130); s.line(500, 180, 500, 200)
s.save("oe-05-parent-child.svg")

s = Svg(1000, 280)
T(s, 500, 26, "Trace context builds the tree (figure 5-5)", 12, bold=True)
s.box(60, 60, 880, 50, ["GET /profile/user  (root: no parent ID)"], "core")
s.box(60, 130, 420, 50, ["get-profile-photo  (parent: root)"], "info")
s.box(520, 130, 420, 50, ["get-profile-data  (parent: root)"], "info")
s.box(100, 200, 360, 50, ["get-photo-caption  (parent: photo)"], "good")
s.line(270, 110, 270, 130); s.line(730, 110, 730, 130); s.line(270, 180, 270, 200)
s.save("oe-05-profile-trace.svg")

s = Svg(1000, 320)
T(s, 500, 26, "Store the wide event once; derive the view you need", 12, bold=True)
s.box(40, 110, 280, 90, ["wide structured events", "(spans with many fields)"], "core")
views = [("metric: P99 per minute, by region", "info"), ("log narrative: one user's requests", "plain"),
         ("trace: stitched on trace IDs", "good")]
for i, (t, r) in enumerate(views):
    s.box(520, 50 + i * 85, 440, 60, [t], r)
    s.line(320, 155, 520, 80 + i * 85)
T(s, 420, 300, "query-time choice: no new metric, schema change or re-ingest", 10)
s.save("oe-05-derived-views.svg")
