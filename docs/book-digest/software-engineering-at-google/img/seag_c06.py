import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 26, "The three Always of leadership", 12, bold=True)
for i, (a, b, r) in enumerate([("Always Be Deciding", "trade-offs of the moment, iterate", "core"),
                               ("Always Be Leaving", "a self-driving organisation", "good"),
                               ("Always Be Scaling", "protect time, attention, energy", "warn")]):
    s.box(30 + i * 325, 80, 290, 110, [a, b], r)
T(s, 500, 250, "serve a larger group: broad rather than deep", 10)
s.save("seag-06-always.svg")

s = Svg(1000, 420)
T(s, 500, 26, "Web Search: pick two", 12, bold=True)
A, B, C = (500, 80), (200, 330), (800, 330)
s.line(A[0], A[1], B[0], B[1], arrow=False); s.line(B[0], B[1], C[0], C[1], arrow=False); s.line(C[0], C[1], A[0], A[1], arrow=False)
s.box(390, 50, 220, 60, ["Good", "quality"], "good")
s.box(90, 310, 220, 60, ["Fast", "latency"], "info")
s.box(690, 310, 220, 60, ["Cheap", "capacity"], "warn")
T(s, 270, 190, "more data on page:", 9); T(s, 270, 205, "quality up, latency worse", 9)
T(s, 500, 395, "more load per cluster: capacity up, latency worse", 9)
s.save("seag-06-triangle.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Subdividing Search latency", 12, bold=True)
s.box(340, 60, 320, 60, ["latency problem"], "bad")
s.box(60, 170, 380, 110, ["symptoms", "optimise the codebase for speed"], "warn")
s.box(560, 170, 380, 110, ["causes", "metrics, analysis tools,", "education, docs"], "core")
s.line(450, 120, 250, 170); s.line(550, 120, 750, 170)
T(s, 500, 325, "teams own problems, not specific solutions", 10)
s.save("seag-06-latency.svg")

s = Svg(1000, 460)
T(s, 500, 26, "The spiral of success", 12, bold=True)
st = [("analysis", 500, 90), ("struggle", 800, 200), ("traction", 500, 310), ("reward", 200, 200)]
for t, x, y in st:
    s.box(x - 90, y - 30, 180, 60, [t], "core")
s.line(590, 90, 790, 170); s.line(800, 230, 590, 310); s.line(410, 310, 210, 230); s.line(200, 170, 410, 95)
s.box(380, 380, 240, 60, ["compression", "half the people, half the time"], "warn")
s.line(200, 230, 380, 400)
T(s, 500, 205, "new problem, rarely", 10); T(s, 500, 222, "more people", 10)
s.save("seag-06-spiral.svg")

s = Svg(1000, 420)
T(s, 500, 26, "Important versus urgent", 12, bold=True)
s.line(150, 370, 900, 370); s.line(150, 370, 150, 60)
T(s, 525, 400, "urgent", 10); T(s, 90, 215, "important", 10)
s.box(180, 70, 340, 130, ["important, not urgent", "strategy, careers, neighbours", "schedule 2h+ blocks"], "good")
s.box(540, 70, 340, 130, ["important and urgent"], "core")
s.box(180, 220, 340, 130, ["neither", "bottom 20%: drop it"], "plain")
s.box(540, 220, 340, 130, ["urgent, not important", "delegate"], "warn")
s.save("seag-06-urgent.svg")
