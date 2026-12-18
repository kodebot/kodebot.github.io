import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 28, "Eight Linux namespace types: each limits what a process can see", 12, bold=True)
ns = [("uts", "hostname, domain"), ("pid", "process IDs"), ("mnt", "mount points"), ("net", "interfaces, routes"), ("user", "user and group IDs"), ("ipc", "shared memory, queues"), ("cgroup", "cgroup hierarchy"), ("time", "boot and monotonic clocks")]
for i, (a, b) in enumerate(ns):
    x = 30 + (i % 4) * 240; y = 70 + (i // 4) * 110
    s.box(x, y, 210, 80, [a, b], "time" == a and "plain" or "info")
T(s, 500, 285, "every process is in exactly one namespace of each type; cgroups limit what it can use", 10)
s.save("cs-04-namespaces.svg")

s = Svg(1000, 330)
T(s, 500, 28, "chroot: the process sees only a subtree (after Figure 4-1)", 12, bold=True)
s.box(420, 60, 160, 44, ["/"], "plain")
for i, t in enumerate(["bin", "etc", "home"]):
    s.box(180 + i * 220, 140, 140, 44, [t], "plain"); s.line(500, 104, 250 + i * 220, 140, arrow=True)
s.box(590, 220, 160, 44, ["liz/alpine"], "good"); s.line(690, 184, 670, 220, arrow=True)
s.frame(560, 205, 400, 110)
for i, t in enumerate(["bin", "lib", "proc"]):
    s.box(770 + 0 * i, 0, 0, 0, [""], "plain") if False else None
T(s, 860, 240, "new / for the process:", 10); T(s, 860, 260, "bin etc lib proc ...", 10)
T(s, 860, 290, "nothing above it is reachable", 10)
s.save("cs-04-chroot.svg")

s = Svg(1000, 330)
T(s, 500, 28, "PID isolation needs a namespace, a new root and its own /proc", 12, bold=True)
st = [("unshare --pid", "'Cannot fork' after 1 command", "bad"), ("+ --fork", "ps lists host processes", "warn"), ("+ chroot alpine", "own root directory", "info"), ("+ mount -t proc", "ps: PID 1 sh, PID 5 ps", "good")]
for i, (a, b, r) in enumerate(st):
    s.box(20 + i * 245, 90, 215, 100, [a, b], r)
    if i < 3: s.line(235 + i * 245, 140, 265 + i * 245, 140, arrow=True)
T(s, 500, 240, "ps reads /proc, so a host /proc shows host processes", 10)
T(s, 500, 262, "shortcut: unshare --pid --fork --mount-proc", 10)
s.save("cs-04-pid.svg")

s = Svg(1000, 300)
T(s, 500, 28, "A veth pair: a virtual cable between namespaces", 12, bold=True)
s.box(30, 70, 380, 170, [""], "info"); T(s, 220, 92, "container net namespace (PID 28586)", 10, bold=True)
s.box(590, 70, 380, 170, [""], "plain"); T(s, 780, 92, "host net namespace (PID 1)", 10, bold=True)
s.box(230, 120, 160, 70, ["ve1", "192.168.1.100/24"], "core"); s.box(610, 120, 160, 70, ["ve2", "192.168.1.200/24"], "core")
s.box(50, 120, 140, 50, ["lo (only one", "at first)"], "plain")
s.line(390, 155, 610, 155, both=True)
T(s, 500, 145, "veth", 10)
T(s, 500, 275, "both ends must be set UP; IPv6 link-local addresses appear by themselves, IPv4 must be added", 9)
s.save("cs-04-veth.svg")

s = Svg(1000, 300)
T(s, 500, 28, "User namespace: root inside, unprivileged outside (after Figure 4-2)", 12, bold=True)
s.box(30, 70, 400, 150, [""], "good"); T(s, 230, 94, "inside the user namespace", 10, bold=True)
s.box(110, 130, 240, 60, ["uid 0 (root)"], "core")
s.box(570, 70, 400, 150, [""], "plain"); T(s, 770, 94, "host", 10, bold=True)
s.box(650, 130, 240, 60, ["uid 1001 (liz)"], "warn")
s.line(350, 160, 650, 160, both=True); T(s, 500, 150, "uid_map: 0 1001 1", 10)
T(s, 500, 260, "an escaped attacker is liz, not root; since kernel 5.8 it is only a 'namespace root'", 10)
s.save("cs-04-userns.svg")

s = Svg(1000, 330)
T(s, 500, 28, "Containers share the host's kernel (after Figure 4-3)", 12, bold=True)
s.box(30, 60, 940, 250, [""], "plain"); T(s, 500, 82, "Host machine", 10, bold=True)
for i in range(3):
    s.box(70 + i * 300, 100, 260, 110, [""], "good"); T(s, 200 + i * 300, 122, "container " + "ABC"[i], 10, bold=True)
    s.box(100 + i * 300, 140, 200, 50, ["app process"], "core")
s.box(70, 235, 860, 55, ["Host operating system kernel (one, shared)"], "info")
s.save("cs-04-shared-kernel.svg")

s = Svg(1000, 260)
T(s, 500, 28, "One process, two PIDs", 12, bold=True)
s.box(60, 80, 360, 100, ["inside the container", "ps shows sleep as PID 10"], "good")
s.box(580, 80, 360, 100, ["on the host", "ps -C sleep shows PID 30591"], "warn")
s.line(420, 130, 580, 130, both=True); T(s, 500, 120, "same process", 10)
T(s, 500, 225, "host can see and affect every container's processes", 10)
s.save("cs-04-two-pids.svg")
