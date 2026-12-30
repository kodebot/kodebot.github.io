import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 360)
T(s, 500, 26, "Why deprecation is hard", 12, bold=True)
items = [("Hyrum's Law", "uses that happen to work"), ("imperfect replacement", "every use re-evaluated"), ("attachment", "\"I like this code!\""),
         ("two ways", "deprecated or not-yet-ready"), ("politics", "doing nothing looks free"), ("cost", "migrations underestimated")]
for i, (a, b) in enumerate(items):
    x = 40 + (i % 3) * 320; y = 70 + (i // 3) * 120
    s.box(x, y, 280, 90, [a, b], "warn")
T(s, 500, 335, "so evolving in place, incrementally, is often cheaper", 10)
s.save("seag-15-hard.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Advisory versus compulsory deprecation", 12, bold=True)
s.line(260, 160, 260, 230); s.line(740, 160, 740, 230)
s.box(40, 70, 440, 90, ["advisory", "warning, no deadline, no team"], "info")
s.box(40, 230, 440, 90, ["slightly fewer new uses;", "old uses pull in more"], "bad")
s.box(520, 70, 440, 90, ["compulsory", "deadline, enforcement, staffed team"], "core")
s.box(520, 230, 440, 90, ["migrations done by experts;", "old system removed"], "good")
T(s, 500, 360, "\"Hope is not a strategy\"", 10)
s.save("seag-15-types.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Deprecation tooling", 12, bold=True)
s.line(320, 130, 360, 130); s.line(640, 130, 680, 130)
s.box(20, 80, 300, 100, ["discovery", "Code Search, Kythe, logs,", "global tests as oracle"], "info")
s.box(360, 80, 280, 100, ["migration", "LSC tooling,", "code review"], "core")
s.box(680, 80, 300, 100, ["prevent backsliding", "Tricorder on @deprecated,", "visibility whitelists"], "good")
T(s, 500, 240, "discovery continues throughout to track progress", 10)
s.save("seag-15-tooling.svg")
