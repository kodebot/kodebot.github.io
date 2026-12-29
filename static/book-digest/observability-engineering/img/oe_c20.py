import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

def flame(s, x0, y0, rows):
    for k, row in enumerate(rows):
        for (x, w, label, role) in row:
            s.box(x0 + x, y0 - k * 44, w, 40, [label], role)

s = Svg(1000, 350)
T(s, 500, 26, "Router rebuilt per request (figure 20-1, schematic)", 12, bold=True)
flame(s, 20, 270, [
    [(0, 960, "net/http serve", "plain")],
    [(0, 960, "App.ServeHTTP", "plain")],
    [(0, 470, "mux.NewRouter / newRouteRegexp", "warn"), (490, 470, "endpoint handler code", "info")],
    [(0, 400, "regexp.Compile (~17% CPU)", "bad")],
])
T(s, 500, 335, "width = share of CPU samples; the router should be built once", 10)
s.save("oe-20-flame-router.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Compute models: control and unit cost versus elasticity", 12, bold=True)
labels = [("own hardware", "capex"), ("reserved", "commitments"), ("VMs", "persistent"), ("spot VMs", "interruptible"), ("containers", "Fargate, Run"), ("functions", "Lambda")]
for i, (a, b) in enumerate(labels):
    s.box(20 + i * 162, 90, 150, 70, [a, b], ["core", "core", "info", "warn", "good", "pink"][i])
s.line(40, 200, 960, 200, both=True)
T(s, 150, 230, "lowest unit cost, most ops work", 10)
T(s, 850, 230, "pay per use, higher unit price", 10)
s.save("oe-20-compute-models.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Kubernetes views (figures 20-2, 20-3, schematic)", 12, bold=True)
T(s, 250, 60, "node CPU heatmap over a week", 10, bold=True)
import random
random.seed(3)
roles = ["plain", "info", "core", "warn", "bad"]
for c in range(10):
    for r in range(6):
        v = random.choice([0, 1, 1, 2, 2, 3, 4]) if r < 5 else 0
        s.box(40 + c * 42, 80 + r * 40, 40, 38, [""], roles[min(v + (1 if r == 0 else 0), 4)])
T(s, 250, 335, "red cells = nodes clipping 100% CPU", 9)
T(s, 750, 60, "per workload: used vs reserved", 10, bold=True)
for i, (n, u, rr) in enumerate([("ingest", 300, 360), ("query", 200, 330), ("otel ds", 60, 90), ("other", 90, 200)]):
    y = 90 + i * 60
    T(s, 560, y + 22, n, 9)
    s.box(600, y, rr, 24, [""], "plain"); s.box(600, y, u, 24, [""], "core")
T(s, 760, 345, "dark = used, light = reserved but idle", 9)
s.save("oe-20-k8s-views.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Bin-packing 20-vCPU pods (DaemonSets ~1 vCPU)", 12, bold=True)
U = 13
def node(y, cores, pods, label):
    T(s, 500, y - 10, label, 10, bold=True)
    s.frame(100, y, cores * U, 56)
    px = 100
    for p in pods:
        s.box(px + 2, y + 4, p * U - 4, 48, [str(p) + " vCPU"], "core")
        px += p * U
    s.box(px + 2, y + 4, 1 * U, 48, [""], "warn")
node(75, 32, [20], "32-core node: one 20-vCPU pod, 11 to 12 cores idle")
node(175, 64, [20, 20, 20], "64-core node: three 20-vCPU pods")
node(275, 32, [15, 15], "32-core node, 15-vCPU pods: two fit")
s.save("oe-20-binpack.svg")

s = Svg(1000, 260)
T(s, 500, 26, "Tracing a serverless lifecycle", 12, bold=True)
s.box(30, 90, 250, 55, ["init span", "main -> setup done"], "warn")
s.box(300, 90, 170, 55, ["running", "invocation 1"], "core")
s.box(490, 90, 230, 55, ["sleeping (frozen)", "sent after thaw"], "plain")
s.box(740, 90, 170, 55, ["running", "invocation 2"], "core")
T(s, 155, 180, "billed on cold start", 10)
T(s, 500, 220, "the cold-start cost becomes visible and reducible", 10, bold=True)
s.save("oe-20-serverless-spans.svg")

s = Svg(1000, 350)
T(s, 500, 26, "Query hotspots (figures 20-4, 20-5, schematic)", 12, bold=True)
T(s, 250, 62, "Retriever query frontend", 10, bold=True)
flame(s, 20, 260, [
    [(0, 440, "dispatch Lambda invocations", "plain")],
    [(0, 300, "jsonpb.Marshal(query spec)", "bad"), (310, 130, "other", "info")],
    [(0, 280, "nested derived columns", "warn")],
])
T(s, 250, 330, "fix: cache the serialised JSON", 10)
T(s, 750, 62, "Lambda evaluator", 10, bold=True)
flame(s, 520, 260, [
    [(0, 440, "evaluate calculated field", "plain")],
    [(0, 400, "IF", "warn")],
    [(20, 360, "IF", "warn")],
    [(40, 320, "IF ... (deep nesting)", "bad")],
])
T(s, 750, 330, "fix: add a switch statement", 10)
s.save("oe-20-flame-query.svg")
