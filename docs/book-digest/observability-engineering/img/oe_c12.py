import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

def axes(s, x0, y0, w, h, xl, yl):
    s.line(x0, y0 + h, x0 + w, y0 + h, arrow=False)
    s.line(x0, y0 + h, x0, y0, arrow=False)
    T(s, x0 + w / 2, y0 + h + 20, xl, 9)
    T(s, x0 + 10, y0 - 10, yl, 9)

def poly(s, pts, dashed=False):
    for a, b in zip(pts, pts[1:]):
        s.line(a[0], a[1], b[0], b[1], arrow=False, dashed=dashed)

# 12-1
s = Svg(1000, 330)
T(s, 500, 26, "Error budget burning over about three weeks (figure 12-1, schematic)", 12, bold=True)
axes(s, 80, 60, 840, 200, "days", "budget remaining")
poly(s, [(80, 70), (200, 85), (330, 95), (420, 140), (520, 150), (650, 170), (760, 205), (900, 220)])
T(s, 120, 60, "100%", 9)
s.save("oe-12-burn.svg")

# 12-2
s = Svg(1000, 330)
T(s, 500, 26, "Rolling vs resetting three-day windows (figure 12-2)", 12, bold=True)
T(s, 250, 60, "rolling: always the trailing 3 days", 10, bold=True)
for i in range(6):
    s.box(40 + i * 70, 80, 60, 40, ["d%d" % (i + 1)], "plain")
for k, y in enumerate((140, 180, 220)):
    s.frame(40 + (k + 1) * 70 - 5, y, 205, 30)
    T(s, 40 + (k + 1) * 70 + 97, y + 19, "window on day %d" % (k + 4), 9)
T(s, 750, 60, "resetting: days 1-3, then 4-6", 10, bold=True)
for i in range(6):
    s.box(540 + i * 70, 80, 60, 40, ["d%d" % (i + 1)], "plain")
s.frame(535, 140, 205, 30); T(s, 637, 159, "window 1", 9)
s.frame(745, 140, 205, 30); T(s, 847, 159, "window 2 (budget reset)", 9)
T(s, 500, 290, "sliding windows burn and restore gradually; fixed windows reset abruptly", 10)
s.save("oe-12-windows.svg")

# 12-3
s = Svg(1000, 320)
T(s, 500, 26, "Threshold-crossing burn alert (figure 12-3, schematic)", 12, bold=True)
axes(s, 80, 60, 840, 200, "time", "budget remaining")
poly(s, [(80, 70), (300, 110), (500, 150), (640, 215), (900, 235)])
s.line(80, 200, 920, 200, arrow=False, dashed=True)
T(s, 860, 190, "30% threshold", 9)
s.circle(600, 200, 7, [], "bad"); T(s, 600, 182, "alert", 9, bold=True)
s.save("oe-12-threshold.svg")

# 12-4
s = Svg(1000, 330)
T(s, 500, 26, "Relative burn: slope in the baseline window (figure 12-4, schematic)", 12, bold=True)
axes(s, 80, 60, 840, 210, "time (baseline window)", "budget remaining")
poly(s, [(80, 80), (900, 130)]); T(s, 930, 130, "1x normal", 9)
poly(s, [(80, 80), (900, 185)]); T(s, 930, 185, "2x ticket", 9)
poly(s, [(80, 80), (700, 268)]); T(s, 720, 252, "4x+ page", 9, bold=True)
s.save("oe-12-relative.svg")

# 12-5 / 12-6
s = Svg(1000, 360)
T(s, 500, 26, "Predictive burn: baseline + lookahead (figures 12-5, 12-6, schematic)", 12, bold=True)
axes(s, 80, 60, 840, 220, "time", "budget remaining")
poly(s, [(80, 80), (300, 100), (460, 120), (560, 170)])
poly(s, [(560, 170), (760, 270)], dashed=True)
s.line(460, 60, 460, 280, arrow=False, dashed=True); s.line(560, 60, 560, 280, arrow=False, dashed=True)
T(s, 510, 75, "baseline", 9, bold=True)
T(s, 680, 75, "lookahead (up to 4x baseline)", 9, bold=True)
s.circle(760, 270, 7, [], "bad"); T(s, 800, 255, "predicted empty", 9)
s.save("oe-12-predictive.svg")

# 12-7
s = Svg(1000, 260)
T(s, 500, 26, "Adjusted 30-day window when projecting four days (figure 12-7)", 12, bold=True)
s.box(40, 70, 700, 60, ["lookback: 26 days of actual data (285 / 37,960 failed)"], "info")
s.box(740, 70, 220, 60, ["+4 projected days"], "warn")
s.frame(620, 60, 120, 80)
T(s, 680, 180, "1-day baseline, replicated x4", 9, bold=True)
s.line(680, 140, 680, 155, arrow=False)
s.line(680, 155, 850, 155, arrow=False)
s.line(850, 155, 850, 132)
T(s, 500, 210, "26 + 4 = the 30-day sliding window as it will look in four days", 10)
s.save("oe-12-adjusted-window.svg")

# 12-8
s = Svg(1000, 330)
T(s, 500, 26, "Context-aware projection (figure 12-8, schematic)", 12, bold=True)
axes(s, 80, 60, 840, 210, "days", "budget remaining")
poly(s, [(80, 80), (520, 133), (640, 196)])
poly(s, [(640, 196), (790, 270)], dashed=True)
s.circle(520, 133, 7, [], "warn"); T(s, 520, 112, "1 day ago: 65%", 9, bold=True)
s.circle(640, 196, 7, [], "bad"); T(s, 660, 180, "now: 35%", 9, bold=True)
T(s, 840, 255, "empty in < 2 days", 9)
s.save("oe-12-context-aware.svg")

# 12-9..11
s = Svg(1000, 300)
T(s, 500, 26, "Burn patterns (figures 12-9 to 12-11, schematic)", 12, bold=True)
for k, (title, pts, rem) in enumerate([
    ("gradual", [(0, 0), (280, 110)], "51.4% left"),
    ("bursty", [(0, 0), (60, 10), (80, 60), (160, 70), (180, 120), (280, 150)], "31.4% left"),
    ("one incident", [(0, 0), (150, 30), (165, 185), (280, 195)], "1.3% left")]):
    x0 = 40 + k * 320
    axes(s, x0, 70, 280, 200, "30-day window", "")
    T(s, x0 + 140, 58, title + ": " + rem, 10, bold=True)
    poly(s, [(x0 + a, 72 + b) for a, b in pts])
s.save("oe-12-patterns.svg")

# 12-12
s = Svg(1000, 320)
T(s, 500, 26, "Each day's 30-day SLO value across 90 days (figure 12-12, schematic)", 12, bold=True)
axes(s, 80, 60, 840, 200, "90 days", "30-day compliance")
s.line(80, 140, 920, 140, arrow=False, dashed=True); T(s, 880, 130, "99% target", 9)
poly(s, [(80, 120), (250, 150), (400, 210), (560, 205), (680, 160), (760, 130), (920, 110)])
T(s, 760, 110, "early Feb: back above target", 9, bold=True)
s.save("oe-12-ninety-day.svg")

# minute vs event
s = Svg(1000, 300)
T(s, 500, 26, "One minute with 94% of requests under 300 ms", 12, bold=True)
s.box(40, 70, 420, 120, ["time-series SLI (P95 < 300 ms)", "whole minute = bad", "about 1/4 of a 4.38-min", "four-nines budget"], "bad")
s.box(540, 70, 420, 120, ["event-based SLI", "each request judged", "only the 6% failures", "charged to the budget"], "good")
s.box(40, 225, 920, 50, ["1% brownout at 99.99% burns like a full outage at 99%: about 7.3 hours to empty"], "info")
s.save("oe-12-minute-vs-event.svg")
