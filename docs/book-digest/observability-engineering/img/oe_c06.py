import os, random
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *
random.seed(6)

def axes(s, x, y, w, h, xl, yl):
    s.line(x, y + h, x + w, y + h, arrow=False)
    s.line(x, y + h, x, y, arrow=False)
    T(s, x + w / 2, y + h + 18, xl, 9)
    T(s, x - 12, y - 8, yl, 9)

# attribute map
s = Svg(1000, 340)
T(s, 500, 26, "Families of attributes in one wide event (examples)", 12, bold=True)
fam = [("service and code", "owner, instance, k8s, build, flags, versions", "core"),
       ("request and flow", "HTTP, user agent, route, timings, roll-ups, errors", "info"),
       ("user and business", "user type, org, auth, rate limits, cache, locale", "good"),
       ("operational", "uptime, memory, CPU, GC, main = true", "warn"),
       ("your domain", "the attributes no framework can guess", "pink")]
for i, (a, b, r) in enumerate(fam):
    x = 40 + (i % 3) * 320
    y = 60 if i < 3 else 190
    s.box(x, y, 290, 90, [a, b], r)
T(s, 500, 320, "a well-instrumented codebase: hundreds of attributes", 10)
s.save("oe-06-attribute-map.svg")

# deploy 500s
s = Svg(1000, 330)
T(s, 500, 26, "Requests by status and version during a deploy (schematic)", 12, bold=True)
axes(s, 80, 50, 840, 220, "time", "requests")
s.line(80, 90, 450, 90, arrow=False); s.line(450, 90, 560, 250, arrow=False)
s.line(450, 250, 560, 90, arrow=False); s.line(560, 90, 920, 90, arrow=False)
s.line(430, 265, 480, 180, arrow=False); s.line(480, 180, 540, 265, arrow=False)
T(s, 260, 78, "v1: 200 OK", 10, bold=True)
T(s, 740, 78, "v2: 200 OK", 10, bold=True)
T(s, 250, 225, "brief spike of 500s, all from v1 shutting down", 10, bold=True)
s.line(380, 225, 455, 225)
s.save("oe-06-deploy-500s.svg")

# heatmap shapes
s = Svg(1000, 320)
T(s, 500, 26, "Three heatmap shapes from the chapter (schematic)", 12, bold=True)
titles = ["6-2 response size: band + outliers", "6-4 DB queries: bimodal + outliers", "6-5 one user: sudden spike on one route"]
for p in range(3):
    x0 = 40 + p * 320
    axes(s, x0 + 20, 60, 260, 190, "time", "")
    T(s, x0 + 150, 290, titles[p], 9, bold=True)
    for i in range(40):
        x = x0 + 30 + random.random() * 240
        if p == 0:
            y = 200 + random.random() * 30
        elif p == 1:
            y = (200 if i % 2 else 150) + random.random() * 20
        else:
            y = 230 + random.random() * 15
        s.circle(x, y, 3, [], "info")
    for i in range(5):
        x = x0 + 30 + random.random() * 240 if p < 2 else x0 + 250 + random.random() * 25
        y = 70 + random.random() * 60 if p < 2 else 70 + random.random() * 150
        s.circle(x, y, 3, [], "bad")
s.save("oe-06-heatmap-shapes.svg")

# p99 by route
s = Svg(1000, 320)
T(s, 500, 26, "P99 latency grouped by route (schematic)", 12, bold=True)
axes(s, 80, 50, 840, 220, "time", "P99 ms")
s.line(80, 230, 920, 230, arrow=False); s.line(80, 215, 920, 215, arrow=False)
s.line(80, 200, 550, 200, arrow=False); s.line(550, 200, 620, 80, arrow=False); s.line(620, 80, 920, 90, arrow=False)
s.line(80, 190, 550, 190, arrow=False); s.line(550, 190, 620, 110, arrow=False); s.line(620, 110, 920, 115, arrow=False)
T(s, 780, 70, "POST /checkout", 10, bold=True)
T(s, 780, 135, "POST /signup", 10, bold=True)
T(s, 300, 250, "other routes unchanged", 10)
s.save("oe-06-p99-by-route.svg")

# timing vs join
s = Svg(1000, 300)
T(s, 500, 26, "Timing on the main span versus in a child span", 12, bold=True)
s.box(40, 60, 420, 150, ["main span (main = true)", "user.type, cloud.region,", "auth.duration_ms,", "payload_parse.duration_ms"], "good")
T(s, 250, 240, "one row: filter and group directly", 10, bold=True)
s.box(540, 60, 420, 60, ["main span: user.type, cloud.region"], "info")
s.box(600, 150, 360, 60, ["child span: payload-parse"], "warn")
s.line(750, 120, 750, 150, both=True)
T(s, 750, 240, "two rows: JOIN on trace_id first", 10, bold=True)
s.save("oe-06-timing-vs-join.svg")

# uptime
import math
s = Svg(1000, 330)
T(s, 500, 26, "Uptime when instances crash-loop: linear versus log10 (schematic)", 12, bold=True)
for p, lab in enumerate(["uptime_sec", "log10(uptime_sec)"]):
    x0 = 60 + p * 470
    axes(s, x0, 60, 400, 190, "time", lab)
    for i in range(32):
        x = x0 + 10 + i * 12
        healthy = 80000 + i * 2000
        crash = 1 + (i % 4) * 3
        for v, r in ((healthy, "info"), (crash, "bad")):
            if p == 0:
                y = 245 - v / 150000 * 180
            else:
                y = 245 - math.log10(v) / 5.2 * 180
            s.circle(x, y, 3, [], r)
T(s, 260, 300, "crash-looping instances (red) squashed at zero", 10, bold=True)
T(s, 730, 300, "their restarts every few seconds stand out", 10, bold=True)
s.save("oe-06-uptime-log.svg")

# metrics context
s = Svg(1000, 400)
T(s, 500, 26, "System metrics stamped on events (figure 6-7, schematic)", 12, bold=True)
labs = ["request duration: rising", "CPU load: unchanged", "memory: two instances climb and max out"]
for p in range(3):
    y0 = 50 + p * 115
    axes(s, 150, y0, 780, 80, "", "")
    T(s, 80, y0 + 45, labs[p].split(":")[0], 10, bold=True)
    T(s, 760, y0 + 10, labs[p], 9)
    if p == 0:
        s.line(150, y0 + 65, 500, y0 + 60, arrow=False); s.line(500, y0 + 60, 930, y0 + 20, arrow=False)
    elif p == 1:
        s.line(150, y0 + 45, 930, y0 + 45, arrow=False)
    else:
        s.line(150, y0 + 72, 930, y0 + 72, arrow=False)
        s.line(400, y0 + 72, 520, y0 + 15, arrow=False); s.line(520, y0 + 15, 930, y0 + 15, arrow=False)
s.save("oe-06-metrics-context.svg")
