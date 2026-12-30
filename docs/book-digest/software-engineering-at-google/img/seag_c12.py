import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 26, "Which changes should touch existing tests?", 12, bold=True)
items = [("pure refactoring", "no test changes", "good"), ("new feature", "add new tests only", "good"), ("bug fix", "add the missing case", "good"), ("behaviour change", "update tests (costly)", "warn")]
for i, (a, b, r) in enumerate(items):
    s.box(20 + i * 245, 80, 225, 100, [a, b], r)
T(s, 500, 220, "first three: a needed change means an unintended contract broke", 10)
T(s, 500, 250, "only behaviour changes break an explicit contract", 10)
s.save("seag-12-unchanging.svg")

s = Svg(1000, 380)
T(s, 500, 26, "State versus interaction testing", 12, bold=True)
s.line(260, 140, 260, 200); s.line(260, 260, 260, 300)
s.box(110, 70, 300, 70, ["createUser(\"foobar\")"], "core")
s.box(60, 200, 400, 60, ["verify(database).put(...)"], "bad")
s.box(60, 300, 400, 60, ["checks HOW: brittle"], "bad")
s.line(740, 140, 740, 200); s.line(740, 260, 740, 300)
s.box(590, 70, 300, 70, ["createUser(\"foobar\")"], "core")
s.box(540, 200, 400, 60, ["getUser(\"foobar\") is not null"], "good")
s.box(540, 300, 400, 60, ["checks WHAT: robust"], "good")
s.save("seag-12-state.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Methods and behaviours are many-to-many", 12, bold=True)
s.line(330, 145, 640, 110); s.line(330, 145, 640, 200)
s.line(330, 145, 640, 280); s.line(330, 265, 640, 290)
s.box(40, 110, 290, 70, ["displayTransactionResults()"], "core")
s.box(40, 230, 290, 70, ["another method"], "core")
s.box(640, 80, 320, 60, ["shows item name"], "good")
s.box(640, 170, 320, 60, ["warns on low balance"], "good")
s.box(640, 260, 320, 60, ["behaviour using both"], "good")
T(s, 500, 345, "one test per behaviour: given, when, then", 10)
s.save("seag-12-behaviours.svg")

s = Svg(1000, 330)
T(s, 500, 26, "DRY versus DAMP in tests", 12, bold=True)
s.box(40, 70, 440, 200, ["too DRY", "tiny bodies, logic in helpers", "details off-screen", "bugs hide in loops"], "bad")
s.box(520, 70, 440, 200, ["DAMP", "each test readable alone", "values stated in the body", "some duplication accepted"], "good")
T(s, 500, 310, "helpers stay welcome when they make tests more descriptive", 10)
s.save("seag-12-damp.svg")
