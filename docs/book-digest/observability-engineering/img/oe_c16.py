import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 26, "Core functions of a telemetry pipeline (figure 16-1)", 12, bold=True)
for i, (a, r) in enumerate([("collect", "info"), ("normalise + secure", "core"), ("enrich", "good"), ("reduce", "warn"), ("route", "pink")]):
    s.box(30 + i * 192, 70, 170, 70, [a], r)
    if i < 4:
        s.line(200 + i * 192, 105, 222 + i * 192, 105)
s.box(30, 170, 455, 55, ["data resilience: buffers, retries, failover"], "plain")
s.box(515, 170, 455, 55, ["control + observability: fleet, policy, config"], "plain")
s.save("oe-16-functions.svg")

s = Svg(1000, 340)
T(s, 500, 26, "Routing fans one clean stream out (figure 16-2)", 12, bold=True)
s.box(40, 140, 220, 70, ["pipeline", "(gateways)"], "core")
for i, (a, r) in enumerate([("observability platform", "info"), ("security analytics (SIEM)", "bad"), ("log analytics", "good"), ("archive (S3 / GCS)", "plain")]):
    y = 50 + i * 68
    s.box(600, y, 340, 52, [a], r)
    s.line(260, 175, 600, y + 26)
s.save("oe-16-fanout.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Agents, gateways, control plane (figure 16-3)", 12, bold=True)
for i in range(3):
    s.box(40, 60 + i * 80, 200, 60, ["agent (host/sidecar)"], "info")
    s.line(240, 90 + i * 80, 400, 170)
s.box(400, 130, 240, 80, ["gateway cluster", "reduce, comply, route"], "core")
s.box(760, 140, 200, 60, ["backends"], "good")
s.line(640, 170, 760, 170)
s.box(400, 280, 240, 55, ["control plane (OpAMP)"], "warn")
s.line(520, 280, 520, 210, dashed=True); s.line(400, 300, 240, 240, dashed=True)
s.save("oe-16-components.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Deployment patterns (figure 16-4)", 12, bold=True)
T(s, 160, 60, "agent-only", 10, bold=True)
s.box(60, 80, 200, 45, ["agent"], "info"); s.box(60, 200, 200, 45, ["backend"], "good"); s.line(160, 125, 160, 200)
T(s, 500, 60, "agent + gateway", 10, bold=True)
s.box(400, 80, 200, 45, ["agents"], "info"); s.box(400, 150, 200, 45, ["gateways"], "core"); s.box(400, 220, 200, 45, ["backends"], "good")
s.line(500, 125, 500, 150); s.line(500, 195, 500, 220)
T(s, 840, 60, "multi-tier", 10, bold=True)
s.box(740, 80, 200, 45, ["agents"], "info"); s.box(740, 140, 200, 45, ["local gateways"], "core")
s.box(740, 200, 200, 45, ["regional gateways"], "core"); s.box(740, 260, 200, 45, ["backends"], "good")
s.line(840, 125, 840, 140); s.line(840, 185, 840, 200); s.line(840, 245, 840, 260)
s.save("oe-16-patterns.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Phased adoption (figures 16-5 to 16-7)", 12, bold=True)
for i, (t, a, b, r) in enumerate([("phase 1: greenfield", "new app + OTel agent", "-> gateways", "good"),
                                   ("phase 2: redirect", "legacy agents", "-> pipeline gateways", "warn"),
                                   ("phase 3: replace", "legacy agents swapped", "for OTel Collectors", "core")]):
    x = 40 + i * 320
    T(s, x + 140, 70, t, 10, bold=True)
    s.box(x, 90, 280, 110, [a, b], r)
    if i < 2:
        s.line(x + 280, 145, x + 320, 145)
T(s, 500, 250, "orchestrated by the control plane throughout; fragile legacy may stay in phase 2", 10)
s.save("oe-16-phases.svg")
