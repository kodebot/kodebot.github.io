import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 380)
T(s, 500, 28, "Layered defences: an attacker who breaches one wall meets the next", 12, bold=True)
L = [("supply chain: signed images, SBOMs, scanning, admission control", "info"), ("image: minimal base, non-root, immutable, no baked secrets", "core"), ("isolation: capabilities, seccomp/AppArmor/SELinux, sandboxes", "warn"), ("network: policies, mTLS / WireGuard / IPSec", "good"), ("runtime: eBPF detection and enforcement, central logs", "bad")]
for i, (a, r) in enumerate(L):
    s.box(60 + i * 25, 55 + i * 60, 880 - i * 50, 50, [a], r)
T(s, 500, 360, "the more layers, the less likely an attack succeeds", 10)
s.save("cs-17-layers.svg")

s = Svg(1000, 420)
T(s, 500, 28, "The security checklist, grouped", 12, bold=True)
G = [("build", ["signed images, SBOMs, attestations", "vulnerability scanning + rebuild", "minimal / distroless base", "CI/CD out of production"]),
     ("deploy", ["admission control", "GitOps repo security", "non-root, no --privileged", "read-only, no sensitive mounts"]),
     ("run", ["seccomp / AppArmor / SELinux", "resource limits (cgroups)", "network policies + encryption", "secrets on tmpfs, managed"]),
     ("operate", ["dedicated, patched hosts", "CIS Benchmarks", "runtime security tool", "remote logs for forensics"])]
for i, (t, items) in enumerate(G):
    x = 20 + i * 245
    s.box(x, 60, 225, 320, [""], ["info", "core", "warn", "good"][i]); T(s, x + 112, 90, t, 11, bold=True)
    for j, it in enumerate(items): T(s, x + 112, 140 + j * 60, it, 9)
s.save("cs-17-checklist.svg")
