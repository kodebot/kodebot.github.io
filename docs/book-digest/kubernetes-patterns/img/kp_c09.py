import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 380)
T(s, 500, 26, "ReplicaSet counts Pods; DaemonSet counts nodes", 12, bold=True)
s.nest(20, 60, 460, 240, "ReplicaSet: replicas 3", "driven by load and availability", "core")
s.box(40, 140, 130, 60, ["node 1", "Pod, Pod"], "info")
s.box(185, 140, 130, 60, ["node 2", "Pod"], "info")
s.box(330, 140, 130, 60, ["node 3", "(none)"], "plain")
T(s, 250, 250, "any node, any count per node", 10)
s.nest(520, 60, 460, 240, "DaemonSet, nodeSelector hw-rng", "driven by the node list", "good")
s.box(540, 140, 130, 60, ["node 1 (hw-rng)", "1 Pod"], "info")
s.box(685, 140, 130, 60, ["node 2 (hw-rng)", "1 Pod"], "info")
s.box(830, 140, 130, 60, ["node 3", "no label: none"], "plain")
T(s, 750, 250, "one Pod per matching node; new node, new Pod", 10)
T(s, 500, 345, "typical daemons: storage providers, log collectors, metric exporters, kube-proxy", 10)
s.save("kp-09-vs-replicaset.svg")

s = Svg(1000, 340)
T(s, 500, 26, "How DaemonSet Pods reach their node, before and after Kubernetes 1.17", 12, bold=True)
s.box(30, 80, 440, 160, ["before v1.17", "controller sets nodeName;", "no scheduler needed, can run first;", "ignores unschedulable; no preemption"], "warn")
s.box(530, 80, 440, 160, ["v1.17 and later", "controller sets node affinity;", "the default scheduler binds;", "taints, priority, preemption apply"], "good")
s.line(470, 160, 530, 160)
T(s, 500, 290, "several of the book's bullet points describe the older behaviour (see note)", 10)
s.save("kp-09-scheduling.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Four ways to reach (or not need to reach) daemon Pods", 12, bold=True)
w = [
    (["Service", "same selector;", "load-balanced to", "some node"], "core"),
    (["headless Service", "DNS returns", "A records for", "every Pod"], "info"),
    (["node IP + hostPort", "unique per node,", "limits placement"], "warn"),
    (["push", "daemon sends data", "to a known external", "service"], "good"),
]
x = 20
for l, r in w:
    s.box(x, 80, 225, 170, l, r)
    x += 245
s.save("kp-09-access.svg")
