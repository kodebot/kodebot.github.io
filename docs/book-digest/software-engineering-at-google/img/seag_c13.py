import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 340)
T(s, 500, 26, "Preference order for a dependency in a test", 12, bold=True)
items = [("1. real implementation", "highest fidelity", "good"), ("2. fake", "working stand-in", "good"), ("3. stub", "hardcoded returns", "warn"), ("4. interaction test", "checks calls only", "bad")]
for i, (a, b, r) in enumerate(items):
    s.box(20 + i * 245, 90, 225, 100, [a, b], r)
    if i < 3:
        s.line(245 + i * 245, 140, 265 + i * 245, 140)
T(s, 500, 240, "move right only when the option to the left is not feasible", 10)
s.save("seag-13-ladder.svg")

s = Svg(1000, 400)
T(s, 500, 26, "Real implementation or a double?", 12, bold=True)
qs = [("fast?", "ms per test, times test count"), ("deterministic?", "threads, clock, external services"), ("simple to construct?", "whole dependency tree")]
for i, (a, b) in enumerate(qs):
    s.box(30 + i * 325, 70, 290, 90, [a, b], "info")
    s.line(175 + i * 325, 160, 175 + i * 325, 220)
    s.box(30 + i * 325, 220, 290, 70, ["if not: weigh a double", "(a fake first)"], "warn")
T(s, 500, 330, "all yes (e.g. value objects: money, dates, lists): use the real one", 10)
s.save("seag-13-decide.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Contract tests keep a fake honest", 12, bold=True)
s.line(500, 130, 250, 220); s.line(500, 130, 750, 220)
s.box(330, 60, 340, 70, ["tests of the public API"], "core")
s.box(80, 220, 340, 80, ["real implementation", "slower; run by fake's owners"], "info")
s.box(580, 220, 340, 80, ["fake", "fast; used by API users"], "good")
T(s, 500, 340, "same tests, both pass: the fake keeps fidelity to the contract", 10)
s.save("seag-13-contract.svg")
