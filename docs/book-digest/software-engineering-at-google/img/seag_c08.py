import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 320)
T(s, 500, 26, "Rules versus guidance", 12, bold=True)
s.box(60, 70, 400, 130, ["Rules: the musts", "mandatory laws in the style guide", "waived only with arbiter approval"], "core")
s.box(540, 70, 400, 130, ["Guidance: the shoulds", "primers, tips of the week, 101 courses", "room for variance"], "info")
T(s, 500, 260, "rules record their reasoning so they can be revisited", 10)
s.save("seag-08-rules.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Rules must ...", 12, bold=True)
items = [("pull their weight", "no rule for goto"), ("optimise for the reader", "unique_ptr + std::move"), ("be consistent", "one answer, not the best"),
         ("avoid surprising constructs", "no getattr tricks"), ("concede to practicalities", "noexcept, interop")]
for i, (a, b) in enumerate(items):
    x = 40 + (i % 3) * 320; y = 70 + (i // 3) * 140
    if i >= 3:
        x += 160
    s.box(x, y, 280, 90, [a, b], "good" if i < 4 else "warn")
T(s, 500, 355, "goal: manage complexity, keep engineers productive", 10)
s.save("seag-08-principles.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Changing a rule", 12, bold=True)
st = [("problem", "proven in real code"), ("proposal", "style mailing list"), ("community", "discuss, filter"), ("arbiters", "trade-off, consensus"), ("guide updated", "or waiver/reject")]
for i, (a, b) in enumerate(st):
    s.box(15 + i * 198, 100, 180, 80, [a, b], "good" if i == 4 else "info")
    if i < 4:
        s.line(195 + i * 198, 140, 213 + i * 198, 140)
T(s, 500, 250, "re-check when: new language version, people work around it,", 10)
T(s, 500, 270, "or its tooling becomes a burden", 10)
s.save("seag-08-change.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Who enforces what", 12, bold=True)
s.box(40, 70, 440, 150, ["tools (preferred)", "formatters in presubmit", "clang-tidy, Error Prone", "about 90% of C++ rules checkable"], "good")
s.box(520, 70, 440, 150, ["humans", "judgement rules (templates, composition)", "social rules (small changes)", "training, readability reviews"], "info")
T(s, 260, 260, "fixed interpretation, flat cost as org grows", 10)
T(s, 740, 260, "no line-count auto-reject", 10)
s.save("seag-08-enforce.svg")
