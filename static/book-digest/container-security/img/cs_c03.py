import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 28, "cgroups v1 versus v2: separate trees or one unified tree", 12, bold=True)
s.box(30, 60, 440, 210, [""], "plain"); T(s, 250, 82, "v1: one hierarchy per resource", 10, bold=True)
for i, t in enumerate(["cpu", "memory", "pids"]):
    s.box(55 + i * 140, 105, 120, 44, [t], "warn")
    s.box(55 + i * 140, 190, 120, 44, ["groups..."], "plain"); s.line(115 + i * 140, 149, 115 + i * 140, 190, arrow=True)
s.box(530, 60, 440, 210, [""], "plain"); T(s, 750, 82, "v2: one hierarchy, all controllers", 10, bold=True)
s.box(640, 105, 220, 44, ["/sys/fs/cgroup"], "core")
s.box(560, 190, 180, 50, ["system.slice", "cpu, memory, pids"], "good"); s.box(760, 190, 180, 50, ["liz", "cpu, memory, pids"], "good")
s.line(700, 149, 650, 190, arrow=True); s.line(800, 149, 850, 190, arrow=True)
s.save("cs-03-v1-v2.svg")

s = Svg(1000, 320)
T(s, 500, 28, "A cgroup is a directory; its files are the interface", 12, bold=True)
s.box(30, 60, 300, 230, [""], "core"); T(s, 180, 84, "/sys/fs/cgroup/liz/", 11, bold=True)
fs = [("cgroup.controllers", "available here"), ("cgroup.subtree_control", "enabled for children"), ("cgroup.procs", "member PIDs"), ("memory.max  pids.max", "limits you write"), ("memory.current", "usage you read")]
for i, (a, b) in enumerate(fs):
    T(s, 60, 118 + i * 36, a, 10, anchor="start"); T(s, 620, 118 + i * 36, b, 10, anchor="start")
    s.line(320, 114 + i * 36, 610, 114 + i * 36, arrow=True, dashed=True)
T(s, 500, 305, "mkdir makes a cgroup (the kernel fills in the files); a child may use a controller only if its parent enabled it", 9)
s.save("cs-03-cgroup-files.svg")

s = Svg(1000, 280)
T(s, 500, 28, "Limiting a shell to about 100 kB of memory", 12, bold=True)
st = [("mkdir liz", "new cgroup, memory.max = max", "info"), ("echo 100000 > memory.max", "reads back 98304", "warn"), ("echo 29903 > cgroup.procs", "shell joins liz", "core"), ("ls", "Killed: over the limit", "bad")]
for i, (a, b, r) in enumerate(st):
    s.box(20 + i * 245, 90, 215, 90, [a, b], r)
    if i < 3: s.line(235 + i * 245, 135, 265 + i * 245, 135, arrow=True)
T(s, 500, 225, "children inherit the parent's cgroup, so everything the shell starts is limited too", 10)
s.save("cs-03-assign.svg")

s = Svg(1000, 300)
T(s, 500, 28, "docker run --memory 100M: Docker writes the cgroup for you", 12, bold=True)
s.box(30, 90, 260, 90, ["docker run --rm", "--memory 100M -d", "alpine sleep 10000"], "info")
s.box(360, 70, 600, 200, [""], "core"); T(s, 660, 94, "/sys/fs/cgroup/system.slice/docker-68fb...scope/", 10, bold=True)
for i, (a, b) in enumerate([("memory.max", "104857600"), ("memory.current", "462848"), ("cgroup.procs", "19824 (the sleep process)")]):
    T(s, 400, 140 + i * 40, a, 10, anchor="start"); T(s, 620, 140 + i * 40, b, 10, anchor="start")
s.line(290, 135, 360, 135, arrow=True)
T(s, 500, 292, "system.slice: managed by the systemd driver (cgroupfs puts cgroups elsewhere)", 9)
s.save("cs-03-docker.svg")

s = Svg(1000, 300)
T(s, 500, 28, "A fork bomb against pids.max = 20", 12, bold=True)
s.circle(120, 150, 38, [":"], "bad")
for i, y in enumerate([90, 210]):
    s.circle(280, y, 32, [":"], "bad"); s.line(155, 150, 250, y, arrow=True)
    for j, dy in enumerate([-30, 30]):
        s.circle(420, y + dy, 26, [":"], "bad"); s.line(310, y, 395, y + dy, arrow=True)
T(s, 420, 280, "each call spawns two more: exponential", 10)
s.box(560, 80, 400, 70, ["fork: retry: Resource temporarily", "unavailable (limit reached)"], "warn")
s.box(560, 180, 400, 70, ["rest of the machine keeps working;", "echo 1 > cgroup.kill ends it"], "good")
s.save("cs-03-forkbomb.svg")
