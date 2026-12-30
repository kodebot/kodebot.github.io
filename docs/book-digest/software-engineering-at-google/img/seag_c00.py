import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 380)
T(s, 500, 26, "Programming integrated over time", 12, bold=True)
for i, (a, b, r) in enumerate([("Time and change", "how code adapts over its life", "core"),
                               ("Scale and growth", "how the organisation adapts", "info"),
                               ("Trade-offs and costs", "decide using both lessons", "warn")]):
    s.box(40 + i * 320, 60, 280, 80, [a, b], r)
s.line(320, 100, 360, 100); s.line(640, 100, 680, 100)
T(s, 500, 180, "applied in three parts of the book", 10)
for i, (a, b) in enumerate([("Culture", "ch 2 to 7"), ("Processes", "ch 8 to 15"), ("Tools", "ch 16 to 25")]):
    s.box(100 + i * 290, 215, 220, 80, [a, b], "plain")
    s.line(500, 200, 210 + i * 290, 215)
T(s, 500, 345, "thesis: ch 1   conclusion: afterword", 10)
s.save("seag-00-principles.svg")
