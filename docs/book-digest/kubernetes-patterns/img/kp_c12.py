import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 440)
T(s, 500, 26, "StatefulSet rg with 2 replicas: stable names, own storage, own DNS (after figure 12-1)", 12, bold=True)
s.box(330, 55, 340, 70, ["headless Service random-generator", "clusterIP: None"], "core")
for i, x in enumerate([120, 560]):
    s.box(x, 170, 320, 80, ["Pod rg-" + str(i), "rg-" + str(i) + ".random-generator", ".default.svc.cluster.local"], "good")
    s.box(x, 300, 320, 70, ["PVC logs-rg-" + str(i), "from volumeClaimTemplates"], "warn")
    s.line(x + 160, 250, x + 160, 300)
s.line(450, 125, 280, 170)
s.line(550, 125, 720, 170)
T(s, 500, 405, "PVs are not managed by the StatefulSet: pre-provisioned or provisioned by a storage class", 10)
s.save("kp-12-statefulset.svg")

s = Svg(1000, 360)
T(s, 500, 26, "ReplicaSet with a PVC versus StatefulSet with volumeClaimTemplates", 12, bold=True)
s.nest(20, 60, 460, 230, "ReplicaSet, replicas 3", None, "bad")
for i, x in enumerate([40, 185, 330]):
    s.box(x, 120, 130, 50, ["Pod (random)"], "info")
    s.line(x + 65, 170, 250, 220)
s.box(130, 220, 240, 50, ["one shared PVC and PV"], "warn")
s.nest(520, 60, 460, 230, "StatefulSet, replicas 3", None, "good")
for i, x in enumerate([540, 685, 830]):
    s.box(x, 120, 130, 50, ["rg-" + str(i)], "info")
    s.box(x, 220, 130, 50, ["PVC " + str(i)], "warn")
    s.line(x + 65, 170, x + 65, 220)
T(s, 500, 330, "scale down deletes Pods but keeps their PVCs, so data survives an accidental scale-down", 10)
s.save("kp-12-storage.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Ordered start-up and reverse shut-down (default OrderedReady)", 12, bold=True)
for i, x in enumerate([60, 380, 700]):
    s.box(x, 80, 240, 70, ["rg-" + str(i)], "good")
s.line(300, 115, 380, 115, label="ready, then", lx=340, ly=103)
s.line(620, 115, 700, 115, label="ready, then", lx=660, ly=103)
s.line(700, 220, 620, 220, label="gone, then", lx=660, ly=208)
s.line(380, 220, 300, 220, label="gone, then", lx=340, ly=208)
T(s, 180, 225, "stops last", 10)
T(s, 820, 225, "stops first", 10)
T(s, 500, 290, "podManagementPolicy: Parallel skips the waiting; partition holds Pods below an ordinal back", 10)
s.save("kp-12-ordinality.svg")
