import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 320)
T(s, 500, 26, "One word, three meanings (figure 17-1)", 12, bold=True)
s.box(380, 60, 240, 60, ["\"reliability\""], "warn")
for i, (a, b, r) in enumerate([("dev", "the server is up", "info"), ("ops / SRE", "latency is low", "core"), ("business", "the bill is accurate", "good")]):
    x = 40 + i * 320
    s.box(x, 190, 280, 70, [a, b], r)
    s.line(500, 120, x + 140, 190, both=True)
T(s, 500, 300, "contradictory signals: dashboards disagree, nobody trusts the truth", 10)
s.save("oe-17-chaos.svg")

s = Svg(1000, 340)
T(s, 500, 22, "Ontology graph: nouns and invariants (figure 17-2)", 12, bold=True)
s.box(40, 70, 230, 70, ["IntervalSeries", "physical truth (input)"], "info")
s.box(40, 200, 230, 70, ["Tariff", "logic (versioned rules)"], "core")
s.box(420, 135, 230, 70, ["BillSet", "financial truth (output)"], "good")
s.box(760, 250, 210, 70, ["ActionPlan", "AI intent (untrusted)"], "warn")
s.line(270, 105, 420, 160); s.line(270, 235, 420, 180)
s.line(865, 250, 865, 55, arrow=False, dashed=True); s.line(865, 55, 155, 55, arrow=False, dashed=True); s.line(155, 55, 155, 70, dashed=True)
s.line(760, 285, 270, 250, dashed=True)
T(s, 560, 72, "proposes changes", 9); T(s, 450, 320, "invariants: coverage, arithmetic, determinism", 10, bold=True)
s.save("oe-17-ontology-graph.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Three CI gates", 12, bold=True)
for i, (a, b, r) in enumerate([("deterministic", "hash, sum, coverage", "core"), ("simulation", "savings reproduce?", "info"), ("semantic", "golden dialogs, confidence", "pink")]):
    s.box(40 + i * 320, 80, 280, 90, [a, b], r)
    if i < 2:
        s.line(320 + i * 320, 125, 360 + i * 320, 125)
s.box(40, 210, 920, 50, ["same JSON payload in CI and production: fixing the build = fixing the system"], "plain")
s.save("oe-17-ci-gates.svg")

s = Svg(1000, 410)
T(s, 500, 26, "The AI sandwich (figure 17-3)", 12, bold=True)
T(s, 500, 58, "deterministic workflow", 10, bold=True)
s.box(40, 70, 220, 60, ["IntervalSeries"], "info"); s.box(300, 70, 160, 60, ["Tariff"], "core")
s.box(500, 70, 200, 60, ["BillSet"], "good"); s.box(740, 70, 220, 60, ["invariant checks"], "core")
s.line(260, 100, 300, 100); s.line(460, 100, 500, 100); s.line(700, 100, 740, 100)
T(s, 150, 205, "dynamic AI workflow", 10, bold=True)
s.box(40, 220, 220, 60, ["user intent"], "plain"); s.box(300, 220, 220, 60, ["LLM -> ActionPlan"], "warn")
s.line(260, 250, 300, 250)
s.line(410, 220, 560, 130); T(s, 530, 175, "simulate", 9)
s.box(600, 300, 170, 55, ["pass: execute"], "good"); s.box(800, 300, 170, 55, ["fail: reject"], "bad")
s.line(850, 130, 685, 300); s.line(850, 130, 885, 300)
s.line(885, 355, 885, 385, arrow=False, dashed=True); s.line(885, 385, 410, 385, arrow=False, dashed=True); s.line(410, 385, 410, 280, dashed=True)
T(s, 650, 375, "retry", 9)
s.save("oe-17-ai-sandwich.svg")

s = Svg(1000, 320)
T(s, 500, 26, "Closing the loop: production drives tests", 12, bold=True)
st = [("production", "proposal rejected", "bad"), ("capture inputs", "prompt, series, tariff", "warn"),
      ("scrub PII", "promote to golden dialog", "info"), ("CI eval suite", "blocks deploys until pass", "core")]
for i, (a, b, r) in enumerate(st):
    s.box(30 + i * 245, 80, 210, 80, [a, b], r)
    if i < 3:
        s.line(240 + i * 245, 120, 275 + i * 245, 120)
s.line(870, 160, 870, 210, arrow=False); s.line(870, 210, 135, 210, arrow=False); s.line(135, 210, 135, 160)
T(s, 500, 240, "eval pass rate tracked as an SLI", 10, bold=True)
s.save("oe-17-flywheel.svg")
