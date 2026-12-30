import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 26, "Taming the compute environment (schematic)", 12, bold=True)
xs = [15, 213, 411, 609, 807]
lab = [["SFTP and SSH", "by hand"], ["scripts, health", "checks, restarts"], ["automated", "scheduling"], ["containers,", "bin-packing"], ["rightsizing,", "autoscaling"]]
roles = ["bad", "warn", "info", "core", "good"]
for i in range(4):
    s.line(xs[i] + 178, 120, xs[i + 1], 120)
for x, l, r in zip(xs, lab, roles):
    s.box(x, 80, 178, 80, l, r)
T(s, 500, 220, "each step automates toil that stops scaling as machines, apps and replicas grow", 10)
s.save("seag-25-ladder.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Static versus dynamic work assignment (schematic)", 12, bold=True)
s.nest(30, 60, 440, 220, "static: 5,000 docs per worker", role="bad")
s.box(60, 110, 180, 60, ["worker 17", "killed"], "bad")
s.box(260, 110, 180, 60, ["its share redone", "about 50 more min"], "warn")
s.line(240, 140, 260, 140)
s.nest(530, 60, 440, 220, "dynamic: 1,000 chunks of 1,000", role="good")
s.box(560, 110, 180, 60, ["chunk queue"], "plain")
s.box(760, 110, 180, 60, ["any worker", "takes next chunk"], "good")
s.line(740, 140, 760, 140)
T(s, 750, 220, "a failure loses at most one chunk", 10)
T(s, 500, 330, "1 million docs at 1 s each: 12 days on one machine, 100 minutes on 200", 10)
s.save("seag-25-chunks.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Batch soaks up serving slack (schematic)", 12, bold=True)
s.nest(250, 60, 500, 220, "one machine, fully reserved by serving jobs", role="core")
s.box(280, 110, 140, 140, ["serving", "in use", "about 30%"], "info")
s.box(440, 110, 280, 140, ["reserved slack", "filled by batch jobs", "about 70%"], "good")
T(s, 500, 310, "serving needs it back: batch is frozen (CPU) or killed (RAM)", 10)
T(s, 500, 335, "result: batch runs effectively for free most of the time", 10)
s.save("seag-25-pool.svg")
