import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 380)
T(s, 500, 26, "completions 5, parallelism 2: at most two Pods at a time (after figure 7-1)", 12, bold=True)
T(s, 500, 52, "illustrative timeline; the Job is complete after the fifth success", 10)
s.box(60, 90, 200, 60, ["Pod 1"], "good")
s.box(280, 90, 200, 60, ["Pod 3"], "good")
s.box(500, 90, 200, 60, ["Pod 5"], "good")
s.box(60, 180, 260, 60, ["Pod 2"], "good")
s.box(340, 180, 240, 60, ["Pod 4"], "good")
s.line(40, 280, 960, 280)
T(s, 960, 300, "time", 10, anchor="end")
s.box(740, 120, 230, 90, ["Job complete", "no more Pods started"], "core")
s.save("kp-07-parallel.svg")

s = Svg(1000, 400)
T(s, 500, 26, "Four kinds of Job, set by completions, parallelism and completionMode", 12, bold=True)
k = [
    (["single Pod", "both unset (1)", "done after one success"], "plain"),
    (["fixed completion count", "completions = N", "done after N successes;", "known number of items"], "info"),
    (["work queue", "completions unset,", "parallelism > 1;", "Pods pull from a queue"], "warn"),
    (["indexed", "completionMode: Indexed;", "each Pod gets an index", "0 to N-1"], "good"),
]
x = 20
for l, r in k:
    s.box(x, 70, 225, 170, l, r)
    x += 245
T(s, 500, 290, "work queue: complete when one Pod exits 0 and all others have ended", 10)
T(s, 500, 315, "indexed: index in JOB_COMPLETION_INDEX env var and a Pod annotation", 10)
T(s, 500, 340, "an endless stream of work belongs in a ReplicaSet, not a Job", 10)
s.save("kp-07-kinds.svg")

s = Svg(1000, 390)
T(s, 500, 26, "Indexed Job: each Pod takes its own slice of a 50,000-line file (example 7-2)", 12, bold=True)
s.box(30, 80, 200, 200, ["/logs/random.log", "50,000 lines", "on a shared volume"], "core")
for i in range(5):
    y = 60 + i * 56
    s.box(330, y, 220, 46, ["Pod index " + str(i)], "info")
    s.box(620, y, 340, 46, ["lines " + str(max(1, i * 10000)) + " to " + str(i * 10000 + 9999) + " -> random-" + str(i) + ".txt"], "good")
    s.line(230, 180, 330, y + 23)
    s.line(550, y + 23, 620, y + 23)
T(s, 500, 372, "awk counts from line 1, so index 0 gets 9,999 lines and line 50,000 is never written", 10)
s.save("kp-07-indexed.svg")
