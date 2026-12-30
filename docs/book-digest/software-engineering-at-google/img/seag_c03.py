import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 380)
T(s, 500, 26, "Challenges to learning", 12, bold=True)
items = [("no psychological safety", "fear of looking wrong"), ("information islands", "fragment, duplicate, skew"), ("SPOF", "one person knows"),
         ("all-or-nothing expertise", "experts vs novices"), ("parroting", "copy without why"), ("haunted graveyards", "code nobody touches")]
for i, (a, b) in enumerate(items):
    x = 40 + (i % 3) * 320; y = 60 + (i // 3) * 160
    s.box(x, y, 280, 80, [a, b], "bad" if i == 0 else "warn")
s.line(760, 140, 280, 220)
T(s, 540, 168, "feeds", 9)
T(s, 500, 350, "'let me do that for you': fast today, slow forever", 10)
s.save("seag-03-challenges.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Tribal and written knowledge complement each other", 12, bold=True)
s.box(40, 70, 400, 110, ["one-to-one expert", "tailored, synthesises, knows who knows", "does not scale; gone on holiday"], "core")
s.box(560, 70, 400, 110, ["written docs", "scale to the whole organisation", "generic; needs upkeep"], "info")
s.box(300, 230, 400, 80, ["tribal knowledge", "the gap: known but not written"], "warn")
s.line(240, 180, 380, 230, arrow=False); s.line(620, 230, 760, 180)
T(s, 230, 215, "held by", 9); T(s, 760, 215, "write it down", 9)
T(s, 500, 350, "write down what you learn one-to-one", 10)
s.save("seag-03-scale.svg")

s = Svg(1000, 340)
T(s, 500, 26, "Rewarding knowledge sharing", 12, bold=True)
s.box(60, 70, 380, 90, ["top-down: job ladder", "senior levels expect wider influence"], "core")
s.box(560, 70, 380, 90, ["bottom-up: peers", "peer bonuses, kudos"], "good")
s.box(300, 210, 400, 70, ["knowledge-sharing culture"], "info")
s.line(250, 160, 400, 210); s.line(750, 160, 600, 210)
T(s, 500, 315, "it's not the bonus: it's the peer acknowledgement", 10)
s.save("seag-03-recognition.svg")

s = Svg(1000, 400)
T(s, 500, 26, "Readability: mentorship through code review", 12, bold=True)
s.box(20, 80, 180, 70, ["author", "writes a CL"], "plain")
s.box(260, 80, 220, 70, ["readability reviewer", "1 to 2% of engineers"], "core")
s.box(540, 80, 180, 70, ["feedback", "cites the guide"], "info")
s.box(780, 80, 200, 70, ["graduates", "has readability"], "good")
s.line(200, 115, 260, 115); s.line(480, 115, 540, 115)
s.line(630, 150, 630, 210); s.line(630, 210, 110, 210, arrow=False); s.line(110, 210, 110, 150)
T(s, 370, 230, "next CL: fewer comments", 9)
s.line(720, 115, 780, 115)
s.box(780, 260, 200, 70, ["approves own CLs", "reviews others'"], "good")
s.line(880, 150, 880, 260)
T(s, 330, 300, "every CL needs readability approval", 10)
T(s, 330, 325, "about 20% take part at any time", 10)
s.save("seag-03-readability.svg")
