import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 320)
T(s, 500, 26, "Five tests: legacy or modern?", 12, bold=True)
for i, (a, b) in enumerate([("ownership", "do I know it works?"), ("2-3 people", "who can investigate?"), ("mystery", "what do we accept?"), ("arbitrary Q", "answer in 60 s?"), ("deploy fear", "how scared to ship?")]):
    s.box(20 + i * 196, 90, 176, 80, [a, b], ["core", "info", "warn", "good", "pink"][i])
T(s, 500, 230, "evidence, not feelings: rerun after six months", 10)
s.save("oe-28-five-tests.svg")

s = Svg(1000, 320)
T(s, 500, 26, "Pitching for a mandate", 12, bold=True)
T(s, 330, 62, "lead with", 10, bold=True)
for i, (a, r) in enumerate([("risk reduction", "core"), ("capability building", "good"), ("burden reduction", "info")]):
    s.box(60 + i * 180, 80, 165, 60, [a], r)
T(s, 830, 62, "avoid leading with", 10, bold=True)
s.box(700, 80, 120, 60, ["consolidation"], "bad"); s.box(840, 80, 120, 60, ["cost savings"], "bad")
s.box(200, 200, 600, 55, ["open standards answer the fear of another dead-end cheque"], "plain")
s.save("oe-28-pitch.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Roadmap", 12, bold=True)
st = [("one domain", "full depth", "core"), ("pave the path", "golden libraries", "info"), ("platform mindset", "devs as customers", "good"), ("rerun the tests", "show wins", "warn"), ("expand", "incrementally", "pink")]
for i, (a, b, r) in enumerate(st):
    s.box(15 + i * 197, 100, 180, 70, [a, b], r)
    if i < 4:
        s.line(195 + i * 197, 135, 212 + i * 197, 135)
T(s, 500, 230, "e.g. 10% of budget shifted in year one, 40% by year three", 10)
s.save("oe-28-roadmap.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Wardley's archetypes across the transition", 12, bold=True)
for i, (a, b, r) in enumerate([("pioneers", "prove new approaches", "pink"), ("settlers", "make it robust, scale", "info"), ("town planners", "optimise, run legacy", "good")]):
    s.box(40 + i * 320, 100, 280, 80, [a, b], r)
    if i < 2:
        s.line(320 + i * 320, 140, 360 + i * 320, 140)
T(s, 500, 240, "match people to phases; do not force pioneers to town-plan", 10)
s.save("oe-28-wardley.svg")
