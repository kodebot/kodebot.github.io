import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 26, "TDD and observability-driven development cover different ground", 12, bold=True)
s.box(40, 60, 420, 170, ["TDD", "controlled environment", "data reset, mocks, no variance", "verifies: the specification"], "info")
s.box(540, 60, 420, 170, ["Observability-driven", "production: real traffic, data,", "dependencies, long tail", "verifies: behaviour against reality"], "good")
T(s, 500, 270, "complements, not substitutes", 10, bold=True)
s.save("oe-09-tdd-odd.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Observability is the telescope that aims the microscope", 12, bold=True)
s.box(40, 70, 300, 80, ["latency spike", "group by endpoint, P90, P99"], "plain")
s.box(400, 40, 260, 70, ["trace a slow request:", "timeouts at service3"], "info")
s.box(720, 40, 250, 70, ["debugger or profiler", "with copied context"], "core")
s.box(400, 170, 260, 70, ["writes only; some DB", "primaries; one AZ/type"], "warn")
s.box(720, 170, 250, 70, ["infrastructure,", "not code"], "good")
s.line(340, 100, 400, 75); s.line(340, 120, 400, 205)
s.line(660, 75, 720, 75); s.line(660, 205, 720, 205)
T(s, 500, 300, "observability narrows where; the debugger explains why in code", 10)
s.save("oe-09-telescope.svg")

s = Svg(1000, 280)
T(s, 500, 26, "A short feedback loop: the author hears first", 12, bold=True)
st = [("PR: how will I know", "it works? + telemetry", "plain"), ("merge = deploy", "one change", "info"),
      ("30-60 min: alerts", "route to the author", "warn"), ("validate in prod", "vs previous version", "good")]
for i, (a, b, r) in enumerate(st):
    s.box(30 + i * 245, 80, 210, 80, [a, b], r)
    if i < 3:
        s.line(240 + i * 245, 120, 275 + i * 245, 120)
s.line(880, 160, 880, 195, arrow=False)
s.line(880, 195, 135, 195, arrow=False)
s.line(135, 195, 135, 160)
T(s, 500, 225, "learned gaps feed the next PR's instrumentation", 10)
s.save("oe-09-feedback-loop.svg")
