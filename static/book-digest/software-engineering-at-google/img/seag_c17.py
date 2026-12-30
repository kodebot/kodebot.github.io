import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 400)
T(s, 500, 26, "What developers ask Code Search (approximate shares)", 12, bold=True)
data = [("How?", 33, "good"), ("What?", 25, "core"), ("Where?", 16, "info"), ("Why?", 16, "warn"), ("Who / when?", 8, "plain")]
for i, (lab, v, r) in enumerate(data):
    y = 70 + i * 60
    T(s, 120, y + 28, lab, 11, bold=True)
    s.box(200, y, int(v * 21), 44, [f"{v}%"], r)
T(s, 500, 385, "shares as given in the chapter (one third shown as 33%)", 9)
s.save("seag-17-questions.svg")

s = Svg(1000, 400)
T(s, 500, 26, "Code Search as the canonical location of code", 12, bold=True)
s.line(170, 120, 400, 185); s.line(170, 230, 400, 210); s.line(170, 330, 400, 235)
s.line(830, 120, 600, 185); s.line(830, 230, 600, 210); s.line(830, 330, 600, 235)
s.box(400, 165, 200, 90, ["Code Search"], "core")
s.box(20, 90, 150, 60, ["log viewer"], "info")
s.box(20, 200, 150, 60, ["crash stacks"], "info")
s.box(20, 300, 150, 60, ["compile errors"], "info")
s.box(830, 90, 150, 60, ["docs, codelabs"], "good")
s.box(830, 200, 150, 60, ["code reviews"], "good")
s.box(830, 300, 150, 60, ["IDE plug-ins"], "good")
T(s, 500, 385, "tools link in; analyses (such as dead code) surface out", 9)
s.save("seag-17-hub.svg")

s = Svg(1000, 330)
T(s, 500, 26, "How the search index evolved", 12, bold=True)
s.line(300, 130, 360, 130); s.line(640, 130, 700, 130)
s.box(40, 85, 260, 90, ["trigram", "first index;", "Russ Cox open-sourced one"], "plain")
s.box(360, 85, 280, 90, ["suffix array", "custom; hard to build", "and distribute"], "info")
s.box(700, 85, 260, 90, ["sparse n-gram", "standard search stack;", "500x brute force"], "good")
T(s, 500, 230, "today: about 1.5 TB, 200 queries/s, under 50 ms median, indexed in under 10 s", 10)
s.save("seag-17-index.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Search expressiveness", 12, bold=True)
s.line(320, 130, 360, 130); s.line(640, 130, 680, 130)
s.box(20, 80, 300, 100, ["token index", "small, standard;", "misses code punctuation"], "warn")
s.box(360, 80, 280, 100, ["substring index", "any characters;", "tune size vs latency"], "info")
s.box(680, 80, 300, 100, ["regex on substrings", "full power; rare", "queries brute-force"], "good")
T(s, 500, 240, "Code Search supports regular expressions", 10)
s.save("seag-17-expressive.svg")
