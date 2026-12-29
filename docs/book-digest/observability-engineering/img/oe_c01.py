import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

# dependability
s = Svg(1000, 300)
T(s, 500, 26, "Software dependability: Laprie's six properties (1995) plus a proposed seventh", 12, bold=True)
props = ["Availability", "Reliability", "Maintainability", "Safety", "Confidentiality", "Integrity"]
for i, p in enumerate(props):
    s.box(30 + i * 158, 60, 145, 60, [p], "info")
s.box(300, 170, 400, 70, ["Observability (proposed)", "understand or debug any system state"], "core")
s.frame(20, 50, 960, 80)
T(s, 500, 275, "all judged qualitatively, across function, behaviour and structure, people included", 10)
s.save("oe-01-dependability.svg")

# three pillars
s = Svg(1000, 330)
T(s, 500, 26, "Three pillars: each signal type goes to its own silo", 12, bold=True)
s.box(380, 60, 240, 60, ["your code"], "plain")
silos = [("metrics", "time-series DB"), ("logs", "log aggregator"), ("traces", "tracing service"), ("errors, profiles...", "more silos")]
for i, (a, b) in enumerate(silos):
    x = 40 + i * 240
    s.box(x, 210, 200, 70, [a, b], "warn" if i < 3 else "plain")
    s.line(500, 120, x + 100, 210)
T(s, 500, 315, "the request's context is split; joining it back needs a human leap", 10)
s.save("oe-01-three-pillars.svg")

# metrics and logs
s = Svg(1000, 330)
T(s, 500, 26, "The same checkout request as metrics and as logs (abridged)", 12, bold=True)
s.box(30, 60, 450, 230, ["METRICS: aggregates across all requests", "http_requests_total (route, 200): 48,291", "request duration p50: 98 ms", "request duration p99: 380 ms", "error rate (route): 0.3%", "db query duration p50: 61 ms"], "info")
s.box(520, 60, 450, 230, ["LOGS: lines emitted during this request", "14:23:01.042 incoming request GET /api/checkout", "user_id=u_8821", "14:23:01.044 auth token verified", "db query SELECT ... rows=4 duration=89ms", "cache miss key=cart_totals_u_8821", "request complete status=200 duration=142ms"], "plain")
T(s, 255, 315, "something is wrong, but for whom?", 10, bold=True)
T(s, 745, 315, "what was slow? rebuild it from timestamps", 10, bold=True)
s.save("oe-01-metrics-logs.svg")

# trace
s = Svg(1000, 330)
T(s, 500, 26, "The trace: where the 142 ms went", 12, bold=True)
spans = [("GET /api/checkout", 0, 142, "core"), ("auth.verify_token", 2, 12, "good"),
         ("db.query_cart", 14, 89, "info"), ("db.connect", 16, 10, "plain"),
         ("db.execute", 27, 79, "info"), ("cache.get_pricing", 105, 13, "good"),
         ("render.checkout_page", 119, 23, "good")]
x0, scale = 260, 4.6
for i, (n, st, d, r) in enumerate(spans):
    y = 55 + i * 36
    T(s, 140, y + 18, n, 10, bold=(i == 0))
    s.box(x0 + st * scale, y, max(d * scale, 30), 26, [""], r)
    T(s, 950, y + 18, str(d) + " ms", 10)
T(s, 600, 315, "spans nest; the query (89 ms, mostly db.execute 79 ms) dominates", 10)
s.save("oe-01-trace.svg")

# unified
s = Svg(1000, 260)
T(s, 500, 26, "Unified model: store each request once, wide and raw", 12, bold=True)
s.box(40, 90, 220, 70, ["your code"], "plain")
s.box(350, 80, 300, 90, ["wide structured events", "(canonical logs) or traces", "high cardinality, many fields"], "good")
s.box(740, 90, 220, 70, ["columnar database", "aggregate at query time"], "core")
s.line(260, 125, 350, 125); s.line(650, 125, 740, 125)
T(s, 500, 220, "any slice, any group-by, from aggregate down to one request", 10)
s.save("oe-01-unified.svg")
