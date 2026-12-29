import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 26, "What thresholds can and cannot catch", 12, bold=True)
s.box(40, 60, 420, 150, ["known-unknowns", "disk 95% full, queue > 70%,", "TLS cert expires in 10 days", "-> threshold + known remedy"], "info")
s.box(540, 60, 420, 150, ["unknown-unknowns", "emergent behaviour, retry storms,", "brownouts, cache eviction churn", "-> SLO symptom + debugging"], "warn")
s.box(40, 250, 920, 50, ["distributed systems: known-unknowns become a tiny fraction of possible failures"], "plain")
s.save("oe-11-unknowns.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Time-based vs event-based SLIs (illustrative)", 12, bold=True)
T(s, 250, 60, "time-based: 5-minute buckets", 10, bold=True)
for i in range(4):
    r = "bad" if i == 2 else "good"
    s.box(40 + i * 105, 80, 95, 60, ["bad" if i == 2 else "good"], r)
T(s, 250, 170, "one bad P95 marks the whole window bad;", 9)
T(s, 250, 188, "a bad minute under the line disappears", 9)
T(s, 750, 60, "event-based: every request judged", 10, bold=True)
import random
random.seed(11)
for i in range(60):
    x = 560 + (i % 15) * 26
    y = 95 + (i // 15) * 26
    s.circle(x, y, 7, [], "bad" if random.random() < 0.08 else "good")
T(s, 750, 220, "SLI = good events / eligible events", 10)
s.box(40, 260, 920, 60, ["event-based: finer granularity, fewer false positives and negatives"], "core")
s.save("oe-11-time-vs-event.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Event-based SLI: 'home page loads successfully and quickly'", 12, bold=True)
s.box(40, 70, 220, 70, ["event arrives"], "plain")
s.box(320, 70, 260, 70, ["path = /home ?"], "info")
s.box(320, 200, 260, 70, ["no: not eligible (null)"], "plain")
s.box(640, 40, 320, 60, ["success and < 100 ms: OK"], "good")
s.box(640, 120, 320, 70, ["100 ms or more: error,", "even with a success code"], "bad")
s.box(640, 230, 320, 60, ["errors spend error budget"], "warn")
s.line(260, 105, 320, 105); s.line(450, 140, 450, 200)
s.line(580, 95, 640, 70); s.line(580, 115, 640, 155); s.line(800, 190, 800, 230)
s.save("oe-11-event-sli.svg")

s = Svg(1000, 320)
T(s, 500, 26, "ANZ Bank: telemetry first (Mat Vine's account)", 12, bold=True)
s.line(60, 160, 940, 160)
for x, top, bot, r in [(80, "estimate", "12-18 months", "plain"), (320, "12 weeks", "confident beta launch", "good"),
                       (560, "a few months", "fairly full SLO monitoring", "info"), (800, "18 months", "SLOs in SDLC, hundreds of journeys", "core")]:
    s.box(x - 70, 70, 210, 70, [top, bot], r)
    s.line(x + 35, 140, x + 35, 160, arrow=False)
s.box(60, 200, 880, 80, ["enabler: early OTel bet + in-house SDK with domain semantic conventions;", "time saved went to journeys, SLI choice and consensus"], "warn")
s.save("oe-11-anz-timeline.svg")
