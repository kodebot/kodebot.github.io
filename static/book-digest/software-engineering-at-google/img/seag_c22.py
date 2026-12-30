import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 26, "The LSC process (schematic)", 12, bold=True)
xs = [20, 265, 510, 755]
lab = [["1 authorisation", "doc, committee"], ["2 change creation", "automated tools"], ["3 shard management", "Rosie"], ["4 cleanup", "stop backsliding"]]
for i in range(3):
    s.line(xs[i] + 225, 120, xs[i + 1], 120)
for x, l, r in zip(xs, lab, ["core", "info", "warn", "good"]):
    s.box(x, 80, 225, 80, l, r)
T(s, 500, 218, "regenerate when users backslide", 9)
s.line(622, 160, 622, 200, arrow=False); s.line(622, 200, 377, 200, arrow=False); s.line(377, 200, 377, 160)
T(s, 500, 260, "design the successor with the migration path in mind", 10)
s.save("seag-22-process.svg")

s = Svg(1000, 330)
T(s, 500, 26, "A shard's pipeline in Rosie (schematic)", 12, bold=True)
s.line(220, 120, 270, 120); s.line(450, 120, 500, 120); s.line(680, 120, 730, 120)
s.box(30, 80, 190, 80, ["shard", "by owners"], "core")
s.box(270, 80, 180, 80, ["test", "TAP"], "info")
s.box(500, 80, 180, 80, ["mail", "reviewer"], "warn")
s.box(730, 80, 240, 80, ["review, then", "submit"], "good")
T(s, 500, 210, "caps outstanding shards, low priority; ignores pre-existing failures", 10)
T(s, 500, 235, "global approver auto-approves expected patterns", 10)
s.save("seag-22-rosie.svg")

s = Svg(1000, 360)
T(s, 500, 26, "The TAP train (schematic)", 12, bold=True)
xs = [15, 213, 411, 609, 807]
lab = [["1 per change:", "1,000 random tests"], ["2 board the", "train"], ["3 run union of", "affected tests"], ["4 rerun failures", "per change"], ["5 report", "per change"]]
for i in range(4):
    s.line(xs[i] + 178, 125, xs[i + 1], 125)
for x, l in zip(xs, lab):
    s.box(x, 85, 178, 80, l, "core")
T(s, 500, 230, "restarts every three hours; step 3 can take more than six hours", 10)
T(s, 500, 255, "works because LSCs rarely interact and most tests pass", 10)
s.save("seag-22-train.svg")

s = Svg(1000, 320)
T(s, 500, 26, "Removing scoped_ptr (schematic)", 12, bold=True)
s.line(300, 120, 370, 120); s.line(630, 120, 700, 120)
s.box(40, 80, 260, 80, ["1 make scoped_ptr", "an alias of unique_ptr"], "core")
s.box(370, 80, 260, 80, ["2 substitute", "the alias textually"], "warn")
s.box(700, 80, 260, 80, ["3 delete", "the alias"], "good")
T(s, 500, 220, "more than 500,000 references; peak 700+ changes and 15,000+ files a day", 10)
s.save("seag-22-alias.svg")
