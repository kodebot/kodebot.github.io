import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 440)
T(s, 500, 26, "A stateless application from Kubernetes primitives (after figure 11-1)", 12, bold=True)
s.box(330, 55, 340, 60, ["Service: stable IP, routes to ready Pods"], "core")
s.box(30, 145, 260, 70, ["Deployment", "upgrades and rollbacks"], "info")
s.box(30, 245, 260, 70, ["ReplicaSet", "keeps N identical Pods"], "info")
s.line(160, 215, 160, 245)
xs = [360, 520, 680]
for x in xs:
    s.box(x, 220, 140, 80, ["Pod", "liveness, readiness"], "good")
    s.line(500, 115, x + 70, 220)
s.line(290, 280, 360, 260)
s.box(450, 345, 280, 60, ["PVC: shared storage (optional)"], "warn")
for x in xs:
    s.line(x + 70, 300, 590, 345, dashed=True)
T(s, 870, 360, "Kubernetes does not tie", 10)
T(s, 870, 380, "these together: you do", 10)
s.save("kp-11-stack.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Pods claim storage through a PVC, never a PV directly", 12, bold=True)
s.box(20, 100, 200, 100, ["Pod template", "volume: claimName", "random-generator-log"], "info")
s.box(290, 100, 220, 100, ["PersistentVolumeClaim", "1Gi, ReadWriteOnce,", "class manual"], "core")
s.box(580, 100, 180, 100, ["PersistentVolume", "set up by admin or", "provisioned"], "warn")
s.box(820, 100, 160, 100, ["real storage", "disk, NFS, cloud"], "plain")
s.line(220, 150, 290, 150, label="uses", lx=255, ly=138)
s.line(510, 150, 580, 150, label="binds", lx=545, ly=138)
s.line(760, 150, 820, 150)
T(s, 500, 250, "developer writes the claim; administrator owns provisioning", 10)
T(s, 500, 275, "delete the Pod and the claim still holds the volume", 10)
s.save("kp-11-pvc.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Access modes: who may mount the volume", 12, bold=True)
m = [
    (["ReadWriteOnce", "one node, read-write;", "many Pods on that node"], "info"),
    (["ReadOnlyMany", "many nodes,", "read-only"], "plain"),
    (["ReadWriteMany", "many nodes,", "read-write (e.g. NFS)"], "good"),
    (["ReadWriteOncePod", "exactly one Pod,", "read-write: a singleton"], "warn"),
]
x = 20
for l, r in m:
    s.box(x, 80, 225, 140, l, r)
    x += 245
T(s, 500, 270, "all ReplicaSet Pods share one PVC; StatefulSets give each Pod its own (ch 12)", 10)
T(s, 500, 295, "a second Pod using a ReadWriteOncePod claim fails to start", 10)
s.save("kp-11-access-modes.svg")
