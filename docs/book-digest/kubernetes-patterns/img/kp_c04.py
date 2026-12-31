import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 400)
T(s, 500, 26, "Four health checks, three corrective actions", 12, bold=True)
cols = [
    (["process check", "is the process running?"], "plain", ["restart the", "container"], "bad"),
    (["liveness probe", "is it still working?", "(deadlock, OOM, loop)"], "core", ["restart the", "container"], "bad"),
    (["readiness probe", "can it take traffic now?"], "info", ["remove from Service", "endpoints, no restart"], "warn"),
    (["startup probe", "has slow start-up finished?"], "good", ["holds back liveness and", "readiness; restart if it", "never succeeds"], "plain"),
]
x = 20
for top, r1, act, r2 in cols:
    s.box(x, 70, 225, 120, top, r1)
    s.box(x, 250, 225, 100, act, r2)
    s.line(x + 112, 190, x + 112, 250, label="on failure", lx=x + 112, ly=222)
    x += 245
T(s, 500, 385, "probe methods: HTTP GET (200-399), TCP connect, exec (exit 0), gRPC health", 10)
s.save("kp-04-probes.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Startup probe for a slow server, then a fast liveness probe (example 4-4)", 12, bold=True)
s.box(20, 90, 180, 90, ["container starts"], "plain")
s.box(250, 90, 330, 90, ["startup probe", "first check after 60 s, then every 60 s,", "up to 15 failures"], "good")
s.box(630, 90, 340, 90, ["liveness probe", "every 10 s; 3 failures", "in a row: restart"], "core")
s.line(200, 135, 250, 135)
s.line(580, 135, 630, 135, label="success", lx=605, ly=123)
s.box(250, 230, 330, 80, ["never succeeds within ~16 min:", "container restarted"], "bad")
s.line(415, 180, 415, 230, dashed=True)
T(s, 800, 270, "fast restarts after start-up stay possible", 10)
s.save("kp-04-startup.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Pod readiness gate: containers ready is not enough", 12, bold=True)
s.box(30, 80, 270, 100, ["every container's", "readiness probe passes"], "info")
s.box(30, 200, 270, 100, ["condition load-balancer-ready", "set True by a controller"], "warn")
s.box(420, 130, 220, 110, ["Pod condition", "Ready = True"], "good")
s.box(740, 130, 230, 110, ["Service sends", "traffic"], "core")
s.line(300, 130, 420, 170, label="and", lx=360, ly=140)
s.line(300, 250, 420, 200)
s.line(640, 185, 740, 185)
T(s, 500, 320, "readinessGates are meant for add-ons and controllers, not application code", 10)
s.save("kp-04-gates.svg")

s = Svg(1000, 380)
T(s, 500, 26, "How a container tells the platform about itself (after figure 4-1)", 12, bold=True)
s.nest(340, 60, 320, 290, "container", "an opaque box with APIs", "core")
s.box(360, 130, 280, 50, ["liveness and readiness endpoints"], "good")
s.box(360, 190, 280, 50, ["stdout and stderr logs"], "info")
s.box(360, 250, 280, 50, ["/dev/termination-log"], "warn")
s.box(360, 310, 280, 30, ["metrics and traces"], "plain")
s.box(740, 115, 230, 80, ["kubelet: restart", "or remove from Service"], "good")
s.box(740, 215, 230, 80, ["log collection:", "alerts, post-mortems"], "info")
s.box(30, 230, 230, 80, ["termination message", "in the Pod status"], "warn")
s.line(640, 155, 740, 155)
s.line(640, 215, 740, 250)
s.line(360, 275, 260, 270)
s.save("kp-04-observability.svg")
