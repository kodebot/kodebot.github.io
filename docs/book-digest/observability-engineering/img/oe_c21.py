import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 380)
T(s, 500, 26, "Independent evaluation loops (figure 21-1)", 12, bold=True)
T(s, 250, 62, "question evals", 10, bold=True)
s.box(40, 80, 190, 60, ["golden data", "known facts"], "info")
s.box(270, 80, 190, 60, ["task function", "extract a fact"], "core")
s.box(155, 190, 190, 60, ["scoring", "string match"], "good")
s.line(230, 110, 270, 110); s.line(365, 140, 300, 190); s.line(200, 190, 135, 140, dashed=True)
T(s, 750, 62, "task evals", 10, bold=True)
s.box(540, 80, 190, 60, ["production", "telemetry"], "info")
s.box(770, 80, 190, 60, ["task function", "investigate"], "core")
s.box(655, 190, 190, 60, ["scoring", "steps taken"], "warn")
s.line(730, 110, 770, 110); s.line(865, 140, 800, 190); s.line(700, 190, 635, 140, dashed=True)
T(s, 500, 320, "each loop iterates on its own; new failures in production become new task evals", 10)
s.save("oe-21-eval-loops.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Trace the agent's connections, not just the model call", 12, bold=True)
s.box(380, 60, 240, 55, ["agent loop span"], "core")
for i, (a, r) in enumerate([("auth", "plain"), ("LLM call", "pink"), ("tool: query API", "info"), ("history DB", "plain"), ("knowledge base", "good")]):
    x = 20 + i * 196
    s.box(x, 200, 176, 60, [a], r)
    s.line(500, 115, x + 88, 200)
T(s, 500, 300, "LLM span: model, tokens in/out, cache hits, prompt version, feedback", 10)
s.save("oe-21-agent-trace.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Query Assistant error rate (schematic of reported figures)", 12, bold=True)
base = 270
for i, (lab, v, r) in enumerate([("launch", 25, "bad"), ("code fixes", 14, "warn"), ("prompt work", 1, "good")]):
    h = v * 8
    x = 150 + i * 260
    s.box(x, base - h, 160, max(h, 6), [""] if v < 5 else [str(v) + "%"], r)
    T(s, x + 80, base + 24, lab, 10, bold=True)
    if v < 5:
        T(s, x + 80, base - 20, "< 1%", 10)
s.line(100, base, 900, base, arrow=False)
s.save("oe-21-error-rate.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Growing the golden dataset from production", 12, bold=True)
st = [("new prod inputs", "info"), ("ideal output?", "warn"), ("fix expected output", "core"), ("prune unrepresentative", "plain"), ("rerun + compare", "good")]
for i, (a, r) in enumerate(st):
    s.box(15 + i * 197, 100, 180, 70, [a], r)
    if i < 4:
        s.line(195 + i * 197, 135, 212 + i * 197, 135)
s.line(895, 170, 895, 230, arrow=False); s.line(895, 230, 105, 230, arrow=False); s.line(105, 230, 105, 170)
T(s, 500, 260, "expect a dip on a new workflow: real use finds the unexpected", 10)
s.save("oe-21-golden-loop.svg")
