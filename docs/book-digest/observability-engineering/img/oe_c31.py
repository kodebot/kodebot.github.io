import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 26, "Semantic conventions: vocabulary plus grammar", 12, bold=True)
T(s, 500, 70, "http . request . header . <key>", 14, bold=True)
s.line(330, 90, 670, 90)
T(s, 500, 112, "general  ->  specific  (left to right)", 10)
s.box(60, 160, 400, 120, ["vocabulary", "http.request.method", "db.system, exception.type"], "info")
s.box(540, 160, 400, 120, ["grammar", "namespaces, families,", "requirement and stability levels"], "good")
s.save("oe-31-semconv.svg")

s = Svg(1000, 330)
T(s, 500, 26, "One schema, checked at every stage", 12, bold=True)
s.box(400, 60, 200, 60, ["telemetry schema", "(registry)"], "core")
st = [("local hook", "Weaver live check", "plain"), ("CI build", "fail unknown attributes", "info"), ("pipeline", "drop mystery fields", "warn"), ("normalise", "before dashboards", "good")]
for i, (a, b, r) in enumerate(st):
    x = 30 + i * 245
    s.box(x, 200, 220, 70, [a, b], r)
    s.line(500, 120, x + 110, 200, dashed=True)
T(s, 500, 305, "also: evidence for auditors, context for AI assistants", 10)
s.save("oe-31-schema-lifecycle.svg")

s = Svg(1000, 320)
T(s, 500, 26, "Pave the path from where engineers already are", 12, bold=True)
s.box(40, 110, 200, 70, ["paged"], "bad")
s.box(320, 110, 260, 70, ["monitoring graphs", "they already open"], "info")
s.box(680, 110, 260, 70, ["Dapper traces"], "good")
s.line(240, 145, 320, 145); s.line(580, 145, 680, 145)
T(s, 630, 133, "one link", 9)
T(s, 500, 240, "usage doubled, then tripled (as told in the chapter)", 10)
s.save("oe-31-dapper.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Graduated environments", 12, bold=True)
for i, (a, r) in enumerate([("local", "good"), ("dev", "good"), ("test", "info"), ("staging", "warn"), ("production", "bad")]):
    s.box(20 + i * 197, 100, 180, 60, [a], r)
    if i < 4:
        s.line(200 + i * 197, 130, 217 + i * 197, 130)
s.line(100, 200, 900, 200); T(s, 500, 225, "stricter controls at each step", 10)
T(s, 500, 280, "let teams get useful data early; do not demand production-grade setup locally", 10)
s.save("oe-31-tiers.svg")
