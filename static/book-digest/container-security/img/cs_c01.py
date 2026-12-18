import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

# Figure 1-1
s = Svg(1000, 330)
T(s, 500, 28, "A containerised application (after Figure 1-1)", 12, bold=True)
s.box(40, 50, 920, 260, [""], "plain"); T(s, 500, 72, "Physical host", 10, bold=True)
s.box(80, 85, 840, 205, [""], "info"); T(s, 500, 106, "Virtual machine host (optional)", 10, bold=True)
s.box(110, 125, 500, 150, [""], "good"); T(s, 360, 148, "Container", 10, bold=True)
s.box(135, 185, 210, 60, ["Application"], "core")
s.box(375, 185, 210, 60, ["Dependencies"], "core")
s.box(710, 140, 180, 130, ["Orchestrator", "Kubernetes or", "AWS ECS"], "warn")
s.line(710, 205, 610, 205, arrow=True); T(s, 660, 195, "runs", 9)
s.save("cs-01-containerised-app.svg")

# Figure 1-2
s = Svg(1000, 470)
T(s, 500, 24, "Containerised deployment attack vectors (after Figure 1-2)", 12, bold=True)
cols = [("Git", 150), ("Build machines", 340), ("Image registry", 530), ("Host machines", 720)]
for n, x in cols:
    s.box(x - 85, 110, 170, 220, [""], "plain"); T(s, x, 132, n, 10, bold=True)
s.box(85, 155, 130, 44, ["Configuration"], "core")
s.box(85, 250, 130, 50, ["App source code"], "core")
s.box(275, 250, 130, 50, ["CI/CD build"], "core")
s.box(475, 250, 110, 50, ["Image"], "core")
s.box(655, 250, 130, 50, ["Running container"], "core")
s.box(275, 360, 130, 44, ["Dependencies"], "core")
s.line(215, 275, 275, 275, arrow=True); s.line(405, 275, 475, 275, arrow=True); s.line(585, 275, 655, 275, arrow=True)
s.line(215, 177, 340, 177); s.line(340, 177, 340, 250, arrow=True)
s.line(340, 177, 720, 177); s.line(720, 177, 720, 250, arrow=True)
s.line(340, 360, 340, 300, arrow=True)
top = [("compromised source control", 150), ("compromised build machines", 340), ("compromised registry", 530), ("vulnerable hosts", 720)]
for t, x in top:
    T(s, x, 66, t, 9); s.line(x, 74, x, 110, arrow=True)
T(s, 40, 150, "bad config", 9); T(s, 40, 255, "vulnerable code", 9)
s.line(20, 177, 85, 177, arrow=True); s.line(20, 285, 85, 285, arrow=True)
for i, t in enumerate(["modify deployment config", "network attacks", "secret exposure", "container escapes"]):
    y = 150 + i * 45
    T(s, 900, y - 6, t, 9); s.line(960, y + 4, 805, y + 4, arrow=True)
T(s, 230, 425, "modify source/build config,", 9); T(s, 230, 440, "dependency confusion", 9)
T(s, 340, 455, "vulnerable dependencies", 9); T(s, 470, 420, "CI/CD attack", 9)
T(s, 530, 335, "image tampering", 9); T(s, 720, 335, "runtime exploit", 9)
s.save("cs-01-attack-vectors.svg")

# Risk / threat / mitigation
s = Svg(1000, 250)
T(s, 500, 28, "Risk, threat, mitigation: the car keys example", 12, bold=True)
s.box(20, 70, 260, 120, ["Risk", "keys stolen,", "car driven off"], "bad")
s.box(360, 60, 290, 140, ["Threats (paths to it)", "break a window", "fishing rod via letter box", "distract you at the door"], "warn")
s.box(720, 70, 260, 120, ["Mitigation", "keep the keys", "out of sight"], "good")
s.line(360, 130, 280, 130, arrow=True); T(s, 320, 120, "lead to", 9)
s.line(720, 130, 650, 130, arrow=True); T(s, 685, 120, "counters", 9)
s.save("cs-01-risk-threat.svg")

# Chained boundaries
s = Svg(1000, 260)
T(s, 500, 28, "Chaining attack vectors to cross security boundaries", 12, bold=True)
st = [("Remote code exec", "via vulnerable dependency"), ("Leave the container", "escape bug or bad config"), ("Root on host", "trivial if app runs as root"), ("Reach everything", "the host or its containers can")]
for i, (a, b) in enumerate(st):
    s.box(20 + i * 245, 90, 215, 90, [a, b], "bad" if i == 3 else "warn")
    if i < 3: s.line(235 + i * 245, 135, 265 + i * 245, 135, arrow=True)
T(s, 500, 220, "each added or strengthened boundary makes a step harder", 10)
s.save("cs-01-chain.svg")

# Kubernetes namespaces vs host
s = Svg(1000, 300)
T(s, 500, 28, "Kubernetes namespaces divide the API, not the host", 12, bold=True)
s.box(40, 50, 920, 220, [""], "plain"); T(s, 500, 74, "One host: one shared kernel", 10, bold=True)
s.box(80, 95, 380, 150, [""], "info"); T(s, 270, 118, "Kubernetes namespace A", 10, bold=True)
s.box(540, 95, 380, 150, [""], "info"); T(s, 730, 118, "Kubernetes namespace B", 10, bold=True)
s.box(120, 160, 300, 55, ["container"], "good"); s.box(580, 160, 300, 55, ["container"], "good"); s.line(420, 188, 580, 188, both=True, dashed=True); T(s, 500, 178, "only container isolation", 9)
T(s, 500, 288, "RBAC limits API actions only; between containers on a host, only container isolation applies", 10)
s.save("cs-01-k8s-namespaces.svg")
