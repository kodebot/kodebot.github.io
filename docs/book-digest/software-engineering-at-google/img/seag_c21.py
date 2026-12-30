import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 400)
T(s, 500, 26, "The diamond dependency problem (Figure 21-1, schematic)", 12, bold=True)
s.line(440, 120, 260, 180); s.line(560, 120, 740, 180)
s.line(240, 240, 420, 300); s.line(760, 240, 580, 300)
s.box(400, 60, 200, 60, ["libuser (your code)"], "core")
s.box(140, 180, 220, 60, ["liba"], "info")
s.box(640, 180, 220, 60, ["libb"], "info")
s.box(380, 300, 240, 60, ["libbase v1 or v2?"], "bad")
T(s, 250, 290, "needs v2", 10); T(s, 750, 290, "still on v1", 10)
T(s, 500, 385, "two paths, two incompatible versions: no general way to combine", 10)
s.save("seag-21-diamond.svg")

s = Svg(1000, 330)
T(s, 500, 26, "How a third_party import becomes critical (schematic)", 12, bold=True)
xs = [20, 265, 510, 755]
lab = [["1 Alice imports", "for a demo"], ["2 others depend", "transitively"], ["3 years pass", "no upgrades"], ["4 security fix", "forced, owners gone"]]
roles = ["core", "info", "warn", "bad"]
for i in range(3):
    s.line(xs[i] + 225, 120, xs[i + 1], 120)
for x, l, r in zip(xs, lab, roles):
    s.box(x, 80, 225, 80, l, r)
T(s, 500, 220, "two OWNERS sign up; usage grows unseen; Hyrum's Law reliance accrues", 10)
T(s, 500, 245, "the upgrade spans every release since the import", 10)
s.save("seag-21-thirdparty.svg")

s = Svg(1000, 380)
T(s, 500, 26, "SemVer overconstrains (schematic)", 12, bold=True)
s.line(280, 120, 430, 230); s.line(720, 120, 570, 230)
s.box(160, 60, 220, 60, ["liba: libbase 1.x"], "info")
s.box(620, 60, 220, 60, ["libb: libbase 1.x"], "info")
s.nest(330, 200, 340, 120, "libbase 2.0", role="warn")
s.box(350, 240, 140, 60, ["Foo", "unchanged"], "good")
s.box(510, 240, 140, 60, ["Bar", "broken"], "bad")
T(s, 500, 155, "both use only Foo", 10)
T(s, 500, 355, "the solver rejects 2.0, though everything would work", 10)
s.save("seag-21-overconstrain.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Minimum Version Selection (schematic)", 12, bold=True)
s.line(300, 140, 420, 140)
s.box(60, 100, 240, 80, ["liba requires", "libbase >= 1.7"], "core")
s.box(420, 100, 160, 80, ["1.7", "chosen by MVS"], "good")
s.box(620, 100, 160, 80, ["1.8"], "plain")
s.box(800, 100, 160, 80, ["1.9 (newest)", "typical solver"], "warn")
T(s, 500, 240, "1.7 is what liba's author most likely built and tested against", 10)
T(s, 500, 265, "walk forward only as far as required, then run the tests", 10)
s.save("seag-21-mvs.svg")
