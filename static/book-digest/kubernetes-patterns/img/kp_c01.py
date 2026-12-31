import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 500)
T(s, 500, 26, "The path to cloud native: skills stacked from code to platform (after figure 1-1)", 12, bold=True)
layers = [
    (["Clean code", "naming, tests, refactoring, craftsmanship"], "plain"),
    (["Domain-driven design", "business and transaction boundaries"], "info"),
    (["Hexagonal architecture", "core logic decoupled from infrastructure"], "core"),
    (["Microservices and twelve-factor", "scale, resilience, pace of change"], "good"),
    (["Containers", "modular, reusable images"], "warn"),
    (["Kubernetes patterns (this book)", "automate containers at scale"], "pink"),
]
y = 390
for l, r in layers:
    s.box(200, y, 600, 56, l, r)
    y -= 64
T(s, 500, 482, "the book covers only the top layer; it works only if the layers below are done well", 10)
s.save("kp-01-path.svg")

s = Svg(1000, 380)
T(s, 500, 26, "A microservice: an image at build time, a Pod at runtime (after figure 1-2)", 12, bold=True)
s.box(30, 130, 200, 100, ["one team", "develops, releases"], "plain")
s.box(300, 130, 200, 100, ["container image", "service + deps"], "core")
s.line(230, 180, 300, 180, label="builds", lx=265, ly=168)
s.nest(570, 60, 400, 270, "Pod", "unit of deployment, placement, scaling", "good")
s.box(600, 130, 160, 90, ["main container", "the microservice"], "core")
s.box(790, 130, 160, 90, ["helper container", "(Sidecar, ch 16)"], "info")
T(s, 770, 260, "shared: host, IP address, ports,", 10)
T(s, 770, 282, "volumes, lifecycle", 10)
s.line(500, 180, 600, 180, label="runs as", lx=550, ly=168)
s.save("kp-01-pod.svg")

s = Svg(1000, 400)
T(s, 500, 26, "Labels give independent Pods an application identity (after figure 1-3)", 12, bold=True)
s.nest(30, 60, 560, 220, "app: shop", "three microservices", "core")
s.box(50, 140, 160, 90, ["frontend Pod", "tier: frontend"], "info")
s.box(230, 140, 160, 90, ["backend Pod", "tier: backend"], "info")
s.box(410, 140, 160, 90, ["backend Pod", "tier: backend"], "info")
s.nest(630, 60, 340, 220, "app: billing", "two microservices", "warn")
s.box(650, 140, 140, 90, ["api Pod"], "info")
s.box(810, 140, 140, 90, ["worker Pod"], "info")
T(s, 500, 320, "a label selector (app=shop) picks out a set of Pods to manage as one unit", 10)
T(s, 500, 345, "used by ReplicaSets, the scheduler, Services and kubectl", 10)
T(s, 500, 370, "(illustrative names)", 10)
s.save("kp-01-labels.svg")

s = Svg(1000, 430)
T(s, 500, 26, "Namespaces scope names and quotas, but do not isolate traffic", 12, bold=True)
s.nest(30, 60, 940, 300, "cluster: 32 GB RAM, 16 cores (the book's example)", None, "plain")
ns = [("production", "16 GB, 8 cores", "good"), ("staging", "8 GB, 4 cores", "info"),
      ("development", "4 GB, 2 cores", "warn"), ("testing", "4 GB, 2 cores", "core")]
x = 55
for n, q, r in ns:
    s.box(x, 120, 210, 100, ["namespace " + n, "ResourceQuota " + q], r)
    x += 228
s.line(400, 270, 160, 270, both=True, dashed=True)
T(s, 280, 255, "Pod-to-Pod traffic allowed by default", 10)
T(s, 750, 270, "fix: NetworkPolicy (ch 24)", 10)
T(s, 500, 320, "Service DNS name: <service>.<namespace>.svc.cluster.local", 10)
T(s, 500, 400, "nodes, PersistentVolumes and namespaces themselves are cluster-wide, not namespaced", 10)
s.save("kp-01-namespaces.svg")
