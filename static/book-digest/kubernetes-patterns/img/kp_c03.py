import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

def pods(s, x, y, labels):
    for i, (t, r) in enumerate(labels):
        s.box(x + i * 62, y, 54, 44, [t], r)

s = Svg(1000, 430)
T(s, 500, 26, "Rolling update: 3 replicas, maxSurge 1, maxUnavailable 1 (simplified, after figure 3-1)", 12, bold=True)
steps = [
    ("start", [("v1", "info")] * 3),
    ("surge one v2, stop one v1", [("v1", "info"), ("v1", "info"), ("v2", "good")]),
    ("v2 ready: replace the next", [("v1", "info"), ("v2", "good"), ("v2", "good")]),
    ("done", [("v2", "good")] * 3),
]
y = 60
for label, ps in steps:
    T(s, 40, y + 28, label, 10, anchor="start")
    pods(s, 330, y, ps)
    y += 80
s.box(600, 70, 370, 250, ["rules during the rollout", "at most replicas + maxSurge = 4 Pods", "at least replicas - maxUnavailable = 2 ready",
      "a new Pod counts only after its", "readiness probe passes for minReadySeconds", "old and new versions serve together"], "plain")
T(s, 500, 400, "zero downtime, but consumers may see v1 and v2 at the same time", 10)
s.save("kp-03-rolling.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Recreate (fixed deployment): stop all, then start all (after figure 3-2)", 12, bold=True)
s.box(40, 80, 240, 110, ["v1 v1 v1", "serving"], "info")
s.box(380, 80, 240, 110, ["no Pods", "downtime"], "bad")
s.box(720, 80, 240, 110, ["v2 v2 v2", "serving"], "good")
s.line(280, 135, 380, 135, label="kill all v1", lx=330, ly=123)
s.line(620, 135, 720, 135, label="start all v2", lx=670, ly=123)
T(s, 500, 250, "acts like maxUnavailable = replicas; never two versions at once", 10)
s.save("kp-03-recreate.svg")

s = Svg(1000, 400)
T(s, 500, 26, "Blue-green: switch the Service selector (after figure 3-3)", 12, bold=True)
s.box(380, 60, 240, 80, ["Service", "selector: version=green"], "core")
s.box(60, 230, 300, 110, ["Deployment blue (v1.0)", "still running, no traffic,", "delete when confident"], "info")
s.box(640, 230, 300, 110, ["Deployment green (v1.1)", "receives all traffic"], "good")
s.line(500, 140, 790, 230, label="after the switch", lx=700, ly=175)
s.line(500, 140, 210, 230, dashed=True, label="before", lx=320, ly=175)
T(s, 500, 380, "one version serves at a time; needs double capacity during the switch", 10)
s.save("kp-03-bluegreen.svg")

s = Svg(1000, 400)
T(s, 500, 26, "Canary: a small new Deployment behind the same Service (after figure 3-4)", 12, bold=True)
s.box(380, 60, 240, 80, ["Service", "selector: app=shop"], "core")
s.box(60, 230, 360, 110, ["Deployment v1", "4 replicas: most consumers"], "info")
s.box(580, 230, 360, 110, ["Deployment v2 (canary)", "1 replica: a few consumers"], "warn")
s.line(470, 140, 240, 230)
s.line(530, 140, 760, 230)
T(s, 500, 375, "happy? scale v2 up and v1 to zero (illustrative replica counts)", 10)
s.save("kp-03-canary.svg")
