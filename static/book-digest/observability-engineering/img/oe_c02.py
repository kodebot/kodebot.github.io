import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 26, "Two models for changing code", 12, bold=True)
s.box(40, 60, 420, 170, ["Durable code", "baseline assumed good", "+ small, contained diff", "+ small, contained diff ...", "every change gated on understanding"], "core")
s.box(540, 60, 420, 170, ["Disposable code", "spec: add a sentence", "regenerate the whole thing", "no maintenance; still tested", "if it runs in production"], "good")
s.line(540, 260, 460, 260)
T(s, 500, 285, "a 'quick hack' that becomes load-bearing graduates: tests, review, instrumentation", 10)
s.save("oe-02-durable-disposable.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Grading code: frequency, criticality, visibility, blast radius", 12, bold=True)
s.box(40, 70, 280, 120, ["Scaffolding", "rare or invisible,", "little business impact"], "plain")
s.box(360, 70, 280, 120, ["Post office", "rare and invisible, but", "core (payroll, security)"], "info")
s.box(680, 70, 280, 120, ["Cathedral", "runs constantly, carries", "the business"], "core")

s.box(200, 225, 600, 55, ["anything that can take down critical code is critical"], "warn")
s.save("oe-02-critical-path.svg")

s = Svg(1000, 420)
T(s, 500, 26, "The test-in-prod flywheel: each practice unlocks the next", 12, bold=True)
s.box(350, 170, 300, 80, ["0: rich data and", "precision tooling (keystone)"], "core")
pts = [(380, 55, "1: dev-to-prod feedback loop"), (720, 130, "2: test before deploy"),
       (720, 290, "3: instrument, validate in prod"), (380, 345, "4: flags split deploy/release"),
       (40, 210, "5: progressive delivery, rollback")]
for x, y, t in pts:
    s.box(x, y, 240, 55, [t], "good")
s.line(620, 83, 720, 150); s.line(840, 185, 840, 290); s.line(720, 320, 620, 365)
s.line(380, 372, 160, 265); s.line(160, 210, 380, 90)
T(s, 500, 410, "rollback is only as safe as its signal, which brings you back to practice 0", 10)
s.save("oe-02-flywheel.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Feature flags separate deploy from release", 12, bold=True)
s.box(40, 70, 260, 70, ["merge"], "plain")
s.box(370, 70, 260, 70, ["deploy (engineering)", "constant, one change set"], "core")
s.box(700, 70, 260, 70, ["code in production,", "flag off"], "info")
s.line(300, 105, 370, 105); s.line(630, 105, 700, 105)
s.box(700, 200, 260, 70, ["release (product)", "flip the flag at 10:00"], "good")
s.line(830, 140, 830, 200)
s.box(370, 200, 260, 70, ["targeted slices: internal,", "1% of a region, a plan"], "warn")
s.line(700, 235, 630, 235)
s.save("oe-02-deploy-release.svg")
