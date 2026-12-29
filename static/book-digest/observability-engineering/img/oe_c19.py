import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 26, "Crash + RUM joined by session (illustrative)", 12, bold=True)
for i, (a, b, r) in enumerate([("crash reports", "NPE in view-tree traversal", "bad"),
                                ("RUM in same sessions", "tap on button with non-ASCII label", "info"),
                                ("read the code", "label assumed ASCII", "warn"),
                                ("reproduce locally", "root cause found", "good")]):
    s.box(20 + i * 245, 90, 225, 90, [a, b], r)
    if i < 3:
        s.line(245 + i * 245, 135, 265 + i * 245, 135)
T(s, 500, 240, "most loads of those screens succeed: the crash is a minority case", 10)
s.save("oe-19-crash-rum.svg")

s = Svg(1000, 360)
T(s, 500, 26, "One trace per request versus disconnected app chunks", 12, bold=True)
T(s, 250, 62, "backend service", 10, bold=True)
s.box(40, 80, 420, 50, ["request span"], "core")
s.box(70, 145, 180, 40, ["db call"], "info"); s.box(270, 145, 160, 40, ["cache"], "info")
T(s, 250, 220, "same thread context ties it together", 9)
T(s, 750, 62, "mobile workflow (payment)", 10, bold=True)
s.box(540, 80, 150, 50, ["screen A", "main thread"], "warn")
s.box(720, 150, 150, 50, ["validation", "worker thread"], "warn")
s.box(560, 230, 150, 50, ["screen B", "main thread"], "warn")
s.box(800, 280, 150, 50, ["network", "callback"], "warn")
s.line(690, 105, 720, 165, dashed=True); s.line(720, 185, 710, 240, dashed=True); s.line(710, 265, 800, 300, dashed=True)
T(s, 750, 350, "no shared context: where does the span start and end?", 9)
s.save("oe-19-architecture.svg")

s = Svg(1000, 320)
T(s, 500, 26, "Telemetry loss is skewed (schematic)", 12, bold=True)
s.box(60, 80, 260, 60, ["healthy sessions"], "good"); s.box(60, 200, 260, 60, ["struggling sessions", "low memory, GC, force-quit"], "bad")
s.box(680, 140, 260, 70, ["what reaches", "the server"], "core")
s.line(320, 110, 680, 160); T(s, 500, 115, "most data arrives", 9)
s.line(320, 230, 680, 195, dashed=True); T(s, 500, 245, "much is lost", 9)
T(s, 500, 300, "result: dashboards look healthier than users' reality", 10, bold=True)
s.save("oe-19-loss-bias.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Local storage + real-time control plane", 12, bold=True)
s.frame(30, 60, 440, 290); T(s, 250, 82, "device", 10, bold=True)
s.box(60, 100, 380, 50, ["app logs everything (wide events)"], "info")
s.circle(250, 250, 60, ["ring buffer", "on disk"], "core")
s.line(250, 150, 250, 190)
s.box(620, 100, 340, 70, ["control plane", "rules + state machines"], "warn")
s.line(620, 125, 440, 125, dashed=True); T(s, 530, 112, "what to send", 9)
s.box(620, 220, 160, 70, ["derived", "metrics"], "good"); s.box(800, 220, 160, 70, ["session", "dump on match"], "pink")
s.line(310, 240, 620, 255); T(s, 470, 230, "only on instruction", 9)
s.save("oe-19-ring-buffer.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Flipping the order of investigation", 12, bold=True)
T(s, 500, 62, "traditional", 10, bold=True)
s.box(150, 75, 300, 55, ["detect app anomaly"], "warn"); s.box(550, 75, 300, 55, ["guess user impact"], "plain")
s.line(450, 102, 550, 102)
T(s, 500, 172, "user-focused", 10, bold=True)
s.box(150, 185, 300, 55, ["detect user impact", "(checkout rate drops)"], "good"); s.box(550, 185, 300, 55, ["isolate app anomaly", "by cohort and context"], "core")
s.line(450, 212, 550, 212)
s.save("oe-19-flip.svg")
