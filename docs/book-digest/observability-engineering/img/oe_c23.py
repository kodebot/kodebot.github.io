import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 380)
T(s, 500, 26, "Wide SDLC loop versus tight agentic loop", 12, bold=True)
T(s, 250, 60, "old: linear, handoffs, gates", 10, bold=True)
st = ["requirements", "design", "code", "test", "review", "deploy", "monitor"]
for i, a in enumerate(st):
    s.box(150, 72 + i * 40, 200, 32, [a], "plain" if a != "monitor" else "info")
    if i < 6:
        s.line(250, 104 + i * 40, 250, 112 + i * 40)
T(s, 750, 60, "new: intent, build, observe, repeat", 10, bold=True)
s.circle(750, 120, 45, ["intent"], "core")
s.circle(860, 240, 45, ["build"], "warn")
s.circle(640, 240, 45, ["observe"], "good")
s.line(790, 140, 840, 200); s.line(815, 250, 685, 250); s.line(650, 195, 715, 150)
T(s, 750, 330, "context sets quality; observability is the last gate", 10)
s.save("oe-23-loops.svg")

s = Svg(1000, 340)
T(s, 500, 26, "The split-brain feedback problem", 12, bold=True)
s.box(40, 80, 200, 60, ["developer"], "core")
s.box(300, 80, 180, 60, ["tests, merge"], "info")
s.box(560, 80, 180, 60, ["production"], "plain")
s.box(800, 80, 160, 60, ["ops"], "warn")
s.line(240, 100, 300, 100); s.line(300, 125, 240, 125); T(s, 270, 160, "fast loop", 9)
s.line(480, 110, 560, 110)
s.line(740, 110, 800, 110); T(s, 870, 170, "alerts, tickets", 9)
s.line(880, 140, 880, 250, arrow=False, dashed=True); s.line(880, 250, 140, 250, arrow=False, dashed=True); s.line(140, 250, 140, 140, dashed=True)
T(s, 510, 275, "late, lossy, threshold-driven: weeks later, if at all", 10)
s.save("oe-23-split-brain.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Observability closes the delivery loops", 12, bold=True)
s.circle(500, 200, 70, ["observability", "sensemaking"], "core")
for (x, y, a, b) in [(120, 90, "deployments", "did it work?"), (880, 90, "code review", "safe, coherent?"), (120, 310, "incidents", "which assumptions?"), (880, 310, "product", "users get value?")]:
    s.box(x - 110, y - 32, 220, 64, [a, b], "info")
s.line(230, 105, 440, 165, both=True); s.line(770, 105, 560, 165, both=True)
s.line(230, 300, 440, 240, both=True); s.line(770, 300, 560, 240, both=True)
s.save("oe-23-feedback-hub.svg")
