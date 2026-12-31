import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 400)
T(s, 500, 26, "The book's road map: 4 parts, 16 chapters", 12, bold=True)
xs = [15, 263, 511, 759]
parts = [
    (["Part 1", "Fundamentals", "ch 1-2"], "info"),
    (["Part 2", "Development", "ch 3-7"], "core"),
    (["Part 3", "Distributed systems", "ch 8-12"], "warn"),
    (["Part 4", "Production", "ch 13-16"], "good"),
]
for i in range(3):
    s.line(xs[i] + 226, 110, xs[i + 1], 110)
for x, (l, r) in zip(xs, parts):
    s.box(x, 60, 226, 100, l, r)
det = [
    ["what cloud native is,", "first app on Kubernetes"],
    ["REST, config, data,", "containers, Kubernetes"],
    ["reactive, gateway, events,", "security"],
    ["observability, secrets,", "GitOps, serverless"],
]
for x, d in zip(xs, det):
    s.box(x, 190, 226, 70, d, "plain")
    s.line(x + 113, 160, x + 113, 190)
T(s, 500, 310, "one running project: a fictitious online bookshop, built from chapter 2 on", 10)
T(s, 500, 335, "author's advice: read chapters 1 to 3 first; each chapter builds on the one before", 10)
s.save("cnsa-00-roadmap.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Versions: the book versus your stack", 12, bold=True)
s.box(30, 70, 260, 110, ["the book", "Java 17", "Spring Boot 2.7"], "warn")
s.box(370, 70, 260, 110, ["Spring Boot 3.0", "(Nov 2022)", "Java 17 minimum"], "info")
s.box(710, 70, 260, 110, ["your stack", "Java 25", "Spring Boot 4 (Spring 7)"], "good")
s.line(290, 125, 370, 125)
s.line(630, 125, 710, 125)
s.box(370, 220, 260, 120, ["javax to jakarta", "Micrometer Tracing", "GraalVM native built in"], "core")
s.line(500, 180, 500, 220, dashed=True)
T(s, 160, 230, "read for ideas,", 10)
T(s, 160, 250, "check APIs before copying", 10)
T(s, 840, 230, "author keeps 3.x samples", 10)
T(s, 840, 250, "on branch sb-3-main", 10)
s.save("cnsa-00-versions.svg")
