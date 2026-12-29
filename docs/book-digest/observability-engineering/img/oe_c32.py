import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 360)
T(s, 500, 26, "The great unbundling", 12, bold=True)
T(s, 230, 62, "today", 10, bold=True)
s.box(60, 80, 340, 200, ["code", "+ implicit intent", "+ user expectations", "+ forgotten fixes"], "warn")
T(s, 730, 62, "unbundled", 10, bold=True)
s.box(540, 80, 400, 90, ["explicit commitments", "specs, evals, contracts, telemetry"], "good")
s.box(620, 210, 240, 70, ["code = cache", "regenerable"], "info")
s.line(400, 180, 540, 125); T(s, 470, 140, "extract", 9)
s.line(740, 170, 740, 210); T(s, 790, 195, "generates", 9)
T(s, 500, 325, "test: could you delete the code and keep every promise?", 10)
s.save("oe-32-unbundling.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Exponential growth ends (schematic)", 12, bold=True)
s.line(100, 300, 900, 300); s.line(100, 300, 100, 60)
T(s, 500, 330, "time", 10)
pts = [(100, 295), (250, 285), (380, 255), (470, 200), (540, 140), (620, 105), (720, 92), (880, 88)]
for a, b in zip(pts, pts[1:]):
    s.line(a[0], a[1], b[0], b[1], arrow=False)
T(s, 800, 75, "S-curve: flattens", 10)
cr = [(470, 200), (540, 130), (580, 90), (610, 75), (640, 160), (670, 260)]
for a, b in zip(cr, cr[1:]):
    s.line(a[0], a[1], b[0], b[1], arrow=False, dashed=True)
T(s, 730, 250, "or: exhausts resources, crashes", 10)
s.save("oe-32-scurve.svg")

s = Svg(1000, 320)
T(s, 500, 26, "This has happened before", 12, bold=True)
for i, (a, b, r) in enumerate([("weaving", "powered loom", "plain"), ("scribing", "press to Google Docs", "plain"), ("server pets", "immutable cattle", "info"), ("handcrafted code", "code as cache?", "warn")]):
    s.box(20 + i * 245, 90, 220, 80, [a, b], r)
    if i < 3:
        s.line(240 + i * 245, 130, 265 + i * 245, 130)
T(s, 500, 230, "the sysadmins adapted: learned to code, automated their old jobs, ran the new systems", 10)
s.save("oe-32-precedents.svg")
