import os, random
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *
random.seed(8)

s = Svg(1000, 360)
T(s, 500, 26, "The core analysis loop", 12, bold=True)
s.box(40, 60, 280, 80, ["1. start from the signal", "alert, customer, anomaly"], "plain")
s.box(360, 60, 280, 80, ["2. verify the change", "is the curve really different?"], "info")
s.box(680, 60, 280, 80, ["3. find what differs", "inside vs baseline dimensions"], "core")
s.box(680, 230, 280, 80, ["4. know enough?", "yes: done"], "good")
s.box(360, 230, 280, 80, ["no: filter to isolate", "the area further"], "warn")
s.line(320, 100, 360, 100); s.line(640, 100, 680, 100); s.line(820, 140, 820, 230)
s.line(680, 270, 640, 270); s.line(500, 230, 700, 140)
s.save("oe-08-core-loop.svg")

s = Svg(1000, 360)
T(s, 500, 26, "BubbleUp: select the anomaly, rank dimensions by difference (schematic)", 12, bold=True)
s.line(50, 300, 470, 300, arrow=False); s.line(50, 300, 50, 60, arrow=False)
T(s, 260, 322, "time", 9); T(s, 40, 50, "latency", 9)
for i in range(110):
    x = 60 + random.random() * 400
    y = 250 + random.random() * 40
    s.circle(x, y, 3, [], "info")
for i in range(18):
    s.circle(320 + random.random() * 100, 90 + random.random() * 70, 3, [], "warn")
s.frame(305, 75, 130, 100)
T(s, 370, 195, "selected area", 9, bold=True)
T(s, 740, 60, "ranked by % difference", 10, bold=True)
rows = [("global.availability_zone", 98, 17), ("dimension 2", 70, 30), ("dimension 3", 55, 40)]
for i, (n, a, b) in enumerate(rows):
    y = 90 + i * 70
    T(s, 600, y, n, 9, bold=(i == 0))
    s.box(540, y + 10, a * 3.6, 16, [""], "warn")
    s.box(540, y + 30, b * 3.6, 16, [""], "info")
T(s, 740, 320, "orange: selection; blue: baseline", 9)
s.save("oe-08-bubbleup.svg")

s = Svg(1000, 220)
T(s, 500, 26, "global.availability_zone = us-east-1a", 12, bold=True)
T(s, 110, 85, "selected", 10, bold=True)
s.box(180, 65, 98 * 7, 35, ["98%"], "warn")
T(s, 110, 145, "baseline", 10, bold=True)
s.box(180, 125, 17 * 7 + 30, 35, ["17%"], "info")
T(s, 500, 200, "one AZ dominates the slow events: an unreported provider network issue", 10)
s.save("oe-08-az-bars.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Agent personas: autonomy rises, so does compounding error", 12, bold=True)
p = [("Copilot", "beside you; you steer", "good"), ("Commander", "you set goals; it acts", "warn"), ("Caretaker", "autonomous, in the path", "bad")]
for i, (a, b, r) in enumerate(p):
    s.box(40 + i * 320, 70, 280, 90, [a, b], r)
    if i < 2:
        s.line(320 + i * 320, 115, 360 + i * 320, 115)
s.box(40, 200, 920, 55, ["humans own outcomes; agents need consistent, described telemetry and guardrails"], "core")
s.save("oe-08-personas.svg")
