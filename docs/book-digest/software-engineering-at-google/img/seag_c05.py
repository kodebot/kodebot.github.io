import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 360)
T(s, 500, 26, "Two leadership roles", 12, bold=True)
s.box(60, 70, 360, 110, ["Engineering manager", "leads people", "performance, happiness, business needs"], "core")
s.box(580, 70, 360, 110, ["Tech lead (TL)", "leads technology", "architecture, priorities, velocity"], "info")
s.line(420, 125, 580, 125, arrow=False); T(s, 500, 115, "partners", 9)
s.box(300, 230, 400, 80, ["Tech lead manager (TLM)", "both roles: small or new teams"], "warn")
s.line(240, 180, 380, 230); s.line(760, 180, 620, 230)
s.save("seag-05-roles.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Coaching a low performer (example: two months)", 12, bold=True)
for i in range(8):
    s.box(40 + i * 115, 80, 100, 50, ["week " + str(i + 1)], "plain")
    if i < 7:
        s.line(140 + i * 115, 105, 155 + i * 115, 105)
T(s, 500, 165, "small, measurable goals; weekly check-ins; explicit milestones", 10)
s.box(120, 200, 320, 70, ["they up their game", "back to running with the team"], "good")
s.box(560, 200, 320, 70, ["clear early it isn't working", "often they choose to leave"], "warn")
s.save("seag-05-coaching.svg")

s = Svg(1000, 330)
T(s, 500, 26, "The leader is a gear", 12, bold=True)
for i, (r, t) in enumerate([(95, "CEO"), (70, "director"), (50, "manager"), (32, "IC")]):
    cx = 150 + i * 230
    s.circle(cx, 170, r, [t], "core" if i < 3 else "warn")
    if i < 3:
        s.line(cx + r, 170, cx + 230 - [70, 50, 32][i], 170)
T(s, 500, 300, "a small turn at the top spins the smallest gear fast: stay calm", 10)
s.save("seag-05-gears.svg")

s = Svg(1000, 420)
T(s, 500, 26, "People are like plants: motivation and direction", 12, bold=True)
s.line(200, 360, 900, 360); s.line(200, 360, 200, 60)
T(s, 550, 395, "needs direction", 10)
T(s, 120, 210, "needs", 10); T(s, 120, 225, "motivation", 10)
s.box(230, 80, 300, 110, ["in a rut", "give motivation"], "warn")
s.box(570, 80, 300, 110, ["adrift", "give both"], "bad")
s.box(230, 230, 300, 110, ["self-driven", "leave them be"], "good")
s.box(570, 230, 300, 110, ["distracted or unsure", "give direction"], "info")
s.save("seag-05-plants.svg")
