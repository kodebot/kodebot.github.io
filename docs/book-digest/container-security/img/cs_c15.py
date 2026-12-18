import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 360)
T(s, 500, 28, "Containerised applications share one kernel (after Figure 15-1)", 12, bold=True)
for i, a in enumerate(["container A", "container B", "container C"]):
    s.box(60 + i * 300, 60, 260, 80, [a], "info")
    s.line(190 + i * 300, 140, 190 + i * 300, 200, arrow=True)
T(s, 500, 330, "syscalls: files, network, memory, processes, privileges", 10)
s.box(60, 200, 860, 100, ["kernel: coordinates processes, checks permissions, handles file, network and memory access", "eBPF runtime security here sees every container, with its own life cycle"], "core")
s.save("cs-15-kernel.svg")

s = Svg(1000, 520)
T(s, 500, 28, "Falco components (after Figure 15-2, adapted by the book from Falco)", 12, bold=True)
L = [("Falco", ""), ("rule engine", "rule evaluation and management"), ("libsinsp", "event parsing and filtering"), ("libscap", "capture control and event enrichment")]
for i, (a, b) in enumerate(L):
    y = 60 + i * 85
    s.box(330, y, 200, 55, [a], "core")
    if b: T(s, 550, y + 32, b, 10, anchor="start")
    if i: s.line(430, y, 430, y - 30, arrow=True)
s.line(60, 380, 940, 380, arrow=False, dashed=True); T(s, 70, 372, "user", 10, anchor="start"); T(s, 70, 400, "kernel", 10, anchor="start")
s.box(200, 420, 200, 55, ["kernel module"], "warn"); s.box(460, 420, 200, 55, ["eBPF probe"], "good")
s.line(300, 420, 400, 370, arrow=True); s.line(560, 420, 460, 370, arrow=True)
s.line(100, 447, 200, 447, arrow=True); T(s, 150, 437, "syscalls", 9)
T(s, 680, 440, "non-blocking collection, typed packing,", 9, anchor="start"); T(s, 680, 458, "memory-mapped buffers", 9, anchor="start")
T(s, 500, 505, "events collected in the kernel, matched against rules in user space", 10)
s.save("cs-15-falco.svg")

s = Svg(1000, 340)
T(s, 500, 28, "Tetragon enforces synchronously in the kernel (after Figure 15-3)", 12, bold=True)
s.box(30, 70, 220, 80, ["compromised app", "opens /tmp/liz"], "bad")
s.box(330, 70, 300, 80, ["security_file_permission()", "(LSM hook)"], "core")
s.box(710, 70, 260, 80, ["Tetragon eBPF program", "matches policy"], "good")
s.line(250, 110, 330, 110, arrow=True); s.line(630, 110, 710, 110, arrow=True)
s.box(330, 210, 300, 80, ["SIGKILL: access never", "completes"], "bad")
s.line(840, 150, 630, 240, arrow=True)
s.box(710, 210, 260, 80, ["event reported to", "user space agent"], "info")
s.line(840, 150, 840, 210, arrow=True, dashed=True)
T(s, 140, 260, "no user-space round trip", 10)
s.save("cs-15-tetragon.svg")

s = Svg(1000, 350)
T(s, 500, 28, "A runtime profile for the product search image", 12, bold=True)
s.box(380, 130, 240, 90, ["productsearch", "container"], "core")
P = [(30, 60, "network", "in: ingress only; out: product DB"), (30, 230, "executables", "only productsearch; no shells"), (720, 60, "files", "logs, secrets, libraries; guard /etc/shadow"), (720, 230, "user IDs", "one non-root identity")]
for x, y, a, b in P:
    s.box(x, y, 250, 70, [a, b], "good")
s.line(280, 95, 380, 150, both=True); s.line(280, 265, 380, 200, both=True); s.line(720, 95, 620, 150, both=True); s.line(720, 265, 620, 200, both=True)
T(s, 500, 320, "drift prevention: only executables fingerprinted in the scanned image may run", 10)
s.save("cs-15-profile.svg")

s = Svg(1000, 320)
T(s, 500, 28, "Older runtime-security techniques and their weakness", 12, bold=True)
opts = [("LD_PRELOAD", ["misses static binaries", "(Go, Rust); bypassable;", "glibc vs musl"], "bad"), ("ptrace", ["context switch per event;", "detectable; needs", "CAP_SYS_PTRACE"], "bad"), ("seccomp, AppArmor,", ["SELinux: static, not", "container-aware, no", "observability"], "warn"), ("eBPF", ["in kernel, verified,", "dynamic, container-", "aware, can enforce"], "good")]
for i, (t, lines, r) in enumerate(opts):
    s.box(20 + i * 245, 70, 225, 180, [t] + lines, r)
s.save("cs-15-techniques.svg")

s = Svg(1000, 300)
T(s, 500, 28, "Quarantine instead of kill, to keep forensic evidence", 12, bold=True)
s.box(30, 70, 450, 170, [""], "info"); T(s, 255, 95, "Docker", 11, bold=True)
for i, a in enumerate(["docker pause: freeze processes", "docker commit: copy the filesystem", "snapshot mounted volumes"]): T(s, 255, 135 + i * 35, a, 10)
s.box(520, 70, 450, 170, [""], "warn"); T(s, 745, 95, "Kubernetes (no native pause)", 11, bold=True)
for i, a in enumerate(["network policy to isolate the pod", "kubectl debug to investigate", "Kubelet Checkpoint API (beta)", "taint the node"]): T(s, 745, 130 + i * 30, a, 10)
s.save("cs-15-quarantine.svg")
