import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 26, "The code review flow (Figure 19-1, schematic)", 12, bold=True)
xs = [20, 185, 350, 515, 680, 845]
labels = [["1 create", "snapshot"], ["2 request", "review"], ["3 comment"], ["4 modify,", "reply"], ["5 approve", "LGTM"], ["6 commit"]]
for i in range(5):
    s.line(xs[i] + 135, 120, xs[i + 1], 120)
s.line(582, 155, 582, 220, arrow=False); s.line(582, 220, 417, 220, arrow=False); s.line(417, 220, 417, 155)
for i, (x, l) in enumerate(zip(xs, labels)):
    role = "good" if i == 5 else ("warn" if i in (2, 3) else "core")
    s.box(x, 85, 135, 70, l, role)
T(s, 500, 240, "steps 3 and 4 repeat", 10)
T(s, 87, 185, "analysers run", 9); T(s, 912, 185, "if presubmits pass", 9)
T(s, 500, 295, "emergency: force commit, review afterwards", 10)
s.save("seag-19-flow.svg")

s = Svg(1000, 340)
T(s, 500, 26, "The attention set (schematic)", 12, bold=True)
s.line(330, 120, 420, 120); s.line(580, 120, 670, 120)
s.line(670, 160, 580, 160)
s.line(420, 160, 330, 160)
s.box(70, 80, 260, 90, ["author", "uploads snapshot"], "core")
s.box(420, 80, 160, 90, ["change"], "plain")
s.box(670, 80, 260, 90, ["reviewers", "shown in bold"], "warn")
T(s, 625, 100, "now their turn", 9); T(s, 625, 180, "publish comments", 9); T(s, 375, 180, "author's turn", 9)
T(s, 500, 250, "the change is blocked on the people in the set; Critique moves it", 10)
T(s, 500, 275, "as comments are published, and users can edit it", 10)
s.save("seag-19-attention.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Scoring a change (schematic)", 12, bold=True)
s.line(260, 105, 420, 165); s.line(260, 180, 420, 180); s.line(260, 255, 420, 195)
s.line(620, 180, 720, 180)
s.box(30, 75, 230, 60, ["at least one LGTM"], "core")
s.box(30, 150, 230, 60, ["sufficient approvals"], "core")
s.box(30, 225, 230, 60, ["no unresolved comments"], "warn")
s.box(420, 140, 200, 80, ["ready to commit"], "good")
s.box(720, 140, 240, 80, ["green header", "commit button"], "good")
T(s, 500, 305, "LGTM and approvals are hard (only reviewers grant); comments are soft (the author resolves)", 10)
s.save("seag-19-scoring.svg")
