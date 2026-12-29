import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 420)
T(s, 500, 26, "An observability agent's multistep investigation (figure 10-1, redrawn)", 12, bold=True)
s.box(40, 60, 260, 70, ["P1 alert", "checkout error rate high"], "bad")
s.box(370, 60, 260, 70, ["query telemetry", "error rate + latency trends"], "info")
s.box(700, 60, 260, 70, ["pull slow / failing", "traces"], "info")
s.box(700, 180, 260, 70, ["correlate logs", "from affected services"], "info")
s.box(370, 180, 260, 70, ["check codebase", "configuration"], "info")
s.box(40, 180, 260, 70, ["finding: stripe-client", "retry timeout < upstream SLA"], "warn")
s.line(300, 95, 370, 95); s.line(630, 95, 700, 95); s.line(830, 130, 830, 180)
s.line(700, 215, 630, 215); s.line(370, 215, 300, 215)
s.box(40, 300, 920, 70, ["root-cause summary + suggested fix, handed to the on-call engineer"], "good")
s.line(170, 250, 170, 300)
s.save("oe-10-incident-agent.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Same question, different context (figure 10-2, redrawn)", 12, bold=True)
s.box(350, 50, 300, 55, ["alert or question"], "plain")
s.box(40, 150, 420, 55, ["poor context: generic queries"], "bad")
s.box(40, 225, 420, 55, ["incomplete picture"], "bad")
s.box(40, 300, 420, 55, ["shallow or wrong conclusion"], "bad")
s.box(540, 150, 420, 55, ["rich context: targeted queries"], "good")
s.box(540, 225, 420, 55, ["relevant signals"], "good")
s.box(540, 300, 420, 55, ["accurate diagnosis"], "good")
s.line(420, 105, 250, 150); s.line(580, 105, 750, 150)
s.line(250, 205, 250, 225); s.line(250, 280, 250, 300)
s.line(750, 205, 750, 225); s.line(750, 280, 750, 300)
s.save("oe-10-context-flow.svg")

s = Svg(1000, 335)
T(s, 500, 26, "The operational context layer: the senior engineer's model, made explicit", 12, bold=True)
L = [("service topology", "core"), ("naming conventions", "info"), ("deployment context", "warn"),
     ("known issues", "bad"), ("recent incidents", "pink"), ("business context", "good")]
for i, (a, r) in enumerate(L):
    x = 40 + (i % 3) * 315
    y = 60 + (i // 3) * 90
    s.box(x, y, 290, 65, [a], r)
s.frame(25, 48, 950, 190)
s.box(200, 265, 600, 50, ["agent: targeted queries, fewer false causes"], "plain")
s.line(500, 238, 500, 265)
s.save("oe-10-context-layers.svg")
