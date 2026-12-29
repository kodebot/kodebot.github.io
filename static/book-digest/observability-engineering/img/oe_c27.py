import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 340)
T(s, 500, 26, "Match governance to the loop", 12, bold=True)
T(s, 330, 70, "cost-centre governance", 10, bold=True); T(s, 700, 70, "investment governance", 10, bold=True)
T(s, 110, 125, "operational", 10, bold=True); T(s, 110, 225, "developer", 10, bold=True)
s.box(200, 90, 260, 70, ["fit"], "good"); s.box(570, 90, 260, 70, ["(not discussed)"], "plain")
s.box(200, 190, 260, 70, ["mismatch: no", "learning gains"], "bad"); s.box(570, 190, 260, 70, ["fit"], "good")
T(s, 515, 310, "the frustrating corner: paying strategic prices, governing like a cost centre", 10)
s.save("oe-27-governance.svg")

s = Svg(1000, 320)
T(s, 500, 26, "Activities become learning only with feedback", 12, bold=True)
for i, (a, b, c) in enumerate([("chaos engineering", "attribution", "disruption"), ("feature flags", "validation", "complexity"), ("progressive delivery", "detection", "slower pipeline")]):
    y = 70 + i * 80
    s.box(40, y, 240, 55, [a], "core")
    s.box(380, y, 220, 55, [b], "good"); s.line(280, y + 27, 380, y + 27)
    s.box(700, y, 260, 55, ["without it: " + c], "bad")
    s.line(600, y + 27, 700, y + 27, dashed=True)
s.save("oe-27-activities.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Is it working? Indicators per loop", 12, bold=True)
T(s, 250, 62, "operational", 10, bold=True)
for i, a in enumerate(["time to known cause falls", "alerts more actionable", "fewer escalations", "faster recovery"]):
    s.box(70, 80 + i * 60, 360, 46, [a], "warn")
T(s, 750, 62, "developer learning", 10, bold=True)
for i, a in enumerate(["novel questions answered", "more deploys, smaller batches", "more independent debuggers", "faster hypothesis to proof", "engineers find issues first"]):
    s.box(570, 80 + i * 52, 360, 42, [a], "good")
s.save("oe-27-indicators.svg")

s = Svg(1000, 320)
T(s, 500, 26, "Tiered telemetry via pipelines", 12, bold=True)
s.box(40, 80, 280, 160, ["high tier", "revenue, customer-facing,", "active development:", "wide traces, high tail rate"], "good")
s.box(360, 80, 280, 160, ["middle tier", "(most companies add one)"], "plain")
s.box(680, 80, 280, 160, ["low tier", "stable, decoupled,", "internal: health checks", "+ a synthetic"], "info")
T(s, 500, 280, "verbosity controlled by feature flags, no redeploy", 10)
s.save("oe-27-tiers.svg")
