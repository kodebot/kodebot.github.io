import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 320)
T(s, 500, 26, "OpenTelemetry: emit once, choose destinations by configuration", 12, bold=True)
s.box(40, 70, 250, 70, ["your code and libraries", "call the OTel API"], "plain")
s.box(375, 70, 250, 70, ["OTel SDK and exporters", "(configuration)"], "core")
s.line(290, 105, 375, 105)
for i, t in enumerate(["backend A", "backend B (trial)", "pipeline"]):
    s.box(720, 50 + i * 70, 240, 55, [t], "good")
    s.line(625, 105, 720, 77 + i * 70)
s.box(40, 220, 585, 60, ["not configured: the API does nothing, so libraries pay no overhead"], "info")
s.save("oe-04-otel-separation.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Automatic instrumentation is the skeleton; custom adds the muscle", 12, bold=True)
s.box(40, 60, 440, 160, ["Automatic", "HTTP requests, DB queries,", "external calls, errors", "'the query took 200 ms'"], "info")
s.box(520, 60, 440, 160, ["Custom", "registration, checkout, jobs,", "domain errors, flags, segments", "'failed: email already in use'"], "good")
T(s, 500, 260, "and prune: many tiny DB or Redis spans can cost real performance in production", 10)
s.save("oe-04-auto-custom.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Head sampling decides early; tail sampling decides with the whole trace", 12, bold=True)
s.box(40, 60, 200, 60, ["request starts"], "plain")
s.box(300, 60, 240, 60, ["head: keep 1%?", "(error not known yet)"], "warn")
s.line(240, 90, 300, 90)
T(s, 760, 92, "a 0.1% error is likely never kept", 10, bold=True)
s.line(540, 90, 620, 90)
s.box(40, 200, 200, 60, ["all spans emitted"], "plain")
s.box(300, 200, 240, 60, ["buffer whole trace"], "info")
s.box(600, 200, 340, 60, ["tail: error or slow? keep", "another boring 200 OK? drop"], "good")
s.line(240, 230, 300, 230); s.line(540, 230, 600, 230)
s.save("oe-04-head-tail.svg")
