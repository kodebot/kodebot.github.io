import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 360)
T(s, 500, 26, "Code review flow", 12, bold=True)
st = [("write change", "upload snapshot"), ("self-review", "then mail it"), ("reviewers", "comment on diff"), ("LGTM", "+ approvals"), ("commit", "comments resolved")]
for i, (a, b) in enumerate(st):
    s.box(15 + i * 198, 90, 180, 80, [a, b], "good" if i >= 3 else "core")
    if i < 4:
        s.line(195 + i * 198, 130, 213 + i * 198, 130)
s.box(300, 230, 400, 60, ["author updates, uploads new snapshot"], "info")
s.line(500, 170, 520, 230); s.line(450, 230, 430, 170)
T(s, 545, 205, "repeat", 9)
s.save("seag-09-flow.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Three approval bits", 12, bold=True)
for i, (a, b, c) in enumerate([("LGTM", "peer engineer", "correct, understandable"), ("Owner", "OWNERS of the directory", "fits this codebase"), ("Readability", "certified in the language", "style, best practice")]):
    s.box(30 + i * 325, 70, 290, 110, [a, b, c], ["good", "core", "info"][i])
    s.line(175 + i * 325, 180, 500, 240)
s.box(330, 240, 340, 60, ["submit allowed"], "good")
T(s, 500, 335, "one person often holds all three; authors may hold the last two", 10)
s.save("seag-09-bits.svg")

s = Svg(1000, 400)
T(s, 500, 26, "OWNERS: hierarchically additive", 12, bold=True)
s.box(380, 60, 240, 60, ["/ OWNERS", "global approvers"], "core")
s.box(160, 170, 260, 60, ["/search OWNERS", "search leads"], "info")
s.box(580, 170, 260, 60, ["/maps OWNERS", "maps leads"], "info")
s.box(140, 290, 300, 60, ["/search/ranking OWNERS", "ranking team"], "good")
s.line(460, 120, 300, 170); s.line(540, 120, 700, 170); s.line(290, 230, 290, 290)
T(s, 720, 300, "a ranking file is owned by", 10)
T(s, 720, 318, "ranking + search + root owners", 10)
T(s, 500, 380, "(illustrative directory names)", 9)
s.save("seag-09-owners.svg")

s = Svg(1000, 380)
T(s, 500, 26, "What a review focuses on, by type", 12, bold=True)
items = [("greenfield", "agreed design, full tests,", "OWNERS, docs, CI", "core"), ("behaviour change", "needed? tests updated,", "benchmarks for optimisations", "info"),
         ("bug fix / rollback", "only the bug + a test;", "small, atomic changes", "warn"), ("LSC / refactoring", "your code only;", "no scope creep, no veto", "plain")]
for i, (a, b, c, r) in enumerate(items):
    x = 40 + (i % 2) * 480; y = 60 + (i // 2) * 150
    s.box(x, y, 440, 120, [a, b, c], r)
s.save("seag-09-types.svg")
