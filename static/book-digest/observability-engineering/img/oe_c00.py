import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 420)
T(s, 500, 26, "Observability Engineering, 2nd edition: parts by role", 12, bold=True)
s.box(40, 60, 920, 60, ["Part I: Introduction (ch 1-3): everyone"], "core")
s.box(40, 150, 445, 70, ["Part II: Instrumentation (ch 4-7)", "software engineers"], "good")
s.box(515, 150, 445, 70, ["Part III: Analysis workflows (ch 8-11)", "software engineers"], "good")
s.box(40, 250, 445, 70, ["Part IV: Deep dives (ch 12-17)", "teams at scale, tool builders"], "info")
s.box(515, 250, 445, 70, ["Part V: Use cases (ch 18-22)", "other domains"], "info")
s.box(40, 340, 920, 60, ["Part VI: Governance (ch 23-32): technical decision makers"], "warn")
s.save("oe-00-book-map.svg")
