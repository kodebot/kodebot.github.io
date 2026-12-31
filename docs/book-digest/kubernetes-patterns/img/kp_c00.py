import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 420)
T(s, 500, 26, "The book's road map: 6 parts, 30 patterns after an introduction", 12, bold=True)
parts = [
    (["Part I", "Foundational", "ch 2-6"], "info", ["demands,", "deployment,", "probes,", "placement"]),
    (["Part II", "Behavioural", "ch 7-14"], "core", ["jobs,", "daemons,", "singletons,", "discovery"]),
    (["Part III", "Structural", "ch 15-18"], "good", ["init container,", "sidecar,", "adapter,", "ambassador"]),
    (["Part IV", "Configuration", "ch 19-22"], "warn", ["env vars,", "ConfigMaps,", "immutable,", "templates"]),
    (["Part V", "Security", "ch 23-26"], "bad", ["containment,", "network,", "secrets,", "access"]),
    (["Part VI", "Advanced", "ch 27-30"], "pink", ["controller,", "operator,", "elastic scale,", "image builder"]),
]
w, g = 150, 20
x0 = (1000 - (6 * w + 5 * g)) / 2
for i, (l, r, d) in enumerate(parts):
    x = x0 + i * (w + g)
    s.box(x, 70, w, 100, l, r)
    s.box(x, 200, w, 110, d, "plain")
    s.line(x + w / 2, 170, x + w / 2, 200)
T(s, 500, 360, "each chapter is self-contained: read in any order", 10)
T(s, 500, 385, "Part V (security) is new in the second edition; ch 29 and 30 were largely rewritten", 10)
s.save("kp-00-roadmap.svg")

s = Svg(1000, 300)
T(s, 500, 26, "The shape of every pattern chapter", 12, bold=True)
steps = [
    (["Name", "the chapter title"], "core"),
    (["Problem", "context and forces"], "bad"),
    (["Solution", "the Kubernetes way"], "good"),
    (["Discussion", "pros and cons"], "warn"),
    (["More Information", "links, examples"], "info"),
]
w, g = 170, 22
x0 = (1000 - (5 * w + 4 * g)) / 2
for i, (l, r) in enumerate(steps):
    x = x0 + i * (w + g)
    s.box(x, 90, w, 90, l, r)
    if i:
        s.line(x - g, 135, x, 135)
T(s, 500, 240, "a pattern is a blueprint for a class of problems, not a step-by-step recipe", 10)
s.save("kp-00-format.svg")
