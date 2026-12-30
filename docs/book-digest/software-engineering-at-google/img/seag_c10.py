import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 360)
T(s, 500, 26, "Documentation treated like code", 12, bold=True)
items = [("rules", "style, comment format"), ("source control", "beside the code"), ("owners", "someone maintains it"), ("review", "changes with the code"),
         ("bug tracking", "readers report errors"), ("evaluated", "freshness, accuracy")]
for i, (a, b) in enumerate(items):
    x = 40 + (i % 3) * 320; y = 70 + (i // 3) * 120
    s.box(x, y, 280, 80, [a, b], "core")
T(s, 500, 330, "GooWiki lacked these; quality became the top developer complaint", 10)
s.save("seag-10-ascode.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Who is reading?", 12, bold=True)
s.box(40, 70, 440, 110, ["seeker", "knows what they want", "give consistency: scannable comments"], "core")
s.box(520, 70, 440, 110, ["stumbler", "vague idea", "give clarity: overview, TL;DR at top"], "info")
s.box(40, 220, 440, 110, ["customer", "uses the API", "reference, no internals"], "good")
s.box(520, 220, 440, 110, ["provider", "maintains it", "design docs, implementation comments"], "warn")
s.save("seag-10-audience.svg")

s = Svg(1000, 330)
T(s, 500, 26, "One document, one purpose", 12, bold=True)
items = [("reference", "how to use it"), ("design doc", "decisions, trade-offs"), ("tutorial", "Hello World"), ("conceptual", "understanding"), ("landing page", "traffic cop")]
for i, (a, b) in enumerate(items):
    s.box(15 + i * 198, 90, 180, 90, [a, b], ["core", "info", "good", "warn", "plain"][i])
T(s, 500, 240, "comments are the unit tests of documentation;", 10)
T(s, 500, 260, "conceptual docs are the integration tests", 10)
s.save("seag-10-types.svg")

s = Svg(1000, 400)
T(s, 500, 26, "Completeness, accuracy, clarity: rarely all three", 12, bold=True)
A, B, C = (500, 90), (220, 320), (780, 320)
s.line(A[0], A[1], B[0], B[1], arrow=False); s.line(B[0], B[1], C[0], C[1], arrow=False); s.line(C[0], C[1], A[0], A[1], arrow=False)
s.box(390, 60, 220, 60, ["completeness"], "core")
s.box(110, 290, 220, 60, ["accuracy"], "info")
s.box(670, 290, 220, 60, ["clarity"], "good")
T(s, 270, 190, "reference:", 9); T(s, 270, 205, "complete, accurate", 9)
T(s, 730, 190, "conceptual:", 9); T(s, 730, 205, "clear, skips edge cases", 9)
T(s, 500, 380, "a good document is one doing its intended job", 10)
s.save("seag-10-cac.svg")
