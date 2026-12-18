import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 28, "Applications ask the kernel through system calls", 12, bold=True)
s.box(40, 60, 920, 90, [""], "info"); T(s, 500, 80, "User space (lower privilege)", 10, bold=True)
for i, t in enumerate(["container A", "container B", "plain process"]):
    s.box(90 + i * 290, 92, 240, 46, [t], "good")
s.box(40, 200, 920, 70, ["Linux kernel: one, shared by every container on the host"], "core")
for i in range(3):
    s.line(210 + i * 290, 138, 210 + i * 290, 200, arrow=True)
T(s, 500, 182, "read, write, open, execve, chown, clone ... (400+ syscalls)", 9)
s.save("cs-02-syscalls.svg")

s = Svg(1000, 260)
T(s, 500, 28, "Reading ls -l permissions (after Figure 2-1)", 12, bold=True)
T(s, 500, 80, "-rwxr-xr--   1   liz   staff   ...   myapp", 13, bold=True)
s.box(170, 120, 200, 80, ["rwx", "owner (liz)", "read, write, execute"], "core")
s.box(400, 120, 200, 80, ["r-x", "group (staff)", "read, execute"], "info")
s.box(630, 120, 200, 80, ["r--", "everyone else", "read only"], "plain")
T(s, 500, 235, "a dash means that bit is not set; only the owner can write", 10)
s.save("cs-02-permissions.svg")

s = Svg(1000, 300)
T(s, 500, 28, "setuid: the process takes the file owner's identity", 12, bold=True)
s.box(30, 70, 290, 80, ["./mysleep 10", "owned by liz, no setuid"], "plain")
s.box(30, 190, 290, 80, ["./mysleep 10", "owned by root, rwsr-sr-x"], "warn")
s.box(400, 70, 240, 80, ["process runs as liz"], "good")
s.box(400, 190, 240, 80, ["process runs as root"], "bad")
s.line(320, 110, 400, 110, arrow=True); s.line(320, 230, 400, 230, arrow=True)
s.box(700, 160, 270, 110, ["exception: bash, python,", "node, ruby reset their", "user ID back to the", "real user (liz)"], "info")
s.save("cs-02-setuid.svg")

s = Svg(1000, 300)
T(s, 500, 28, "ping raises CAP_NET_RAW only while it opens its sockets", 12, bold=True)
st = [("capget", "CAP_NET_RAW permitted?", "info"), ("capset", "make it effective", "warn"), ("socket x2", "raw ICMP, IPv4 and IPv6", "core"), ("capset", "drop from effective", "good")]
for i, (a, b, r) in enumerate(st):
    s.box(20 + i * 245, 90, 215, 90, [a, b], r)
    if i < 3: s.line(235 + i * 245, 135, 265 + i * 245, 135, arrow=True)
T(s, 500, 230, "the file carries cap_net_raw=ep, yet getpcaps on the running ping shows none", 10)
s.save("cs-02-ping-caps.svg")

s = Svg(1000, 280)
T(s, 500, 28, "Why containers running as root raise the stakes", 12, bold=True)
s.box(30, 80, 280, 110, ["Traditional host", "attacker exploits app", "running as non-root", "still needs escalation"], "good")
s.box(360, 80, 280, 110, ["Container (default root)", "attacker exploits app", "escapes the container", "is root on host"], "bad")
s.box(690, 80, 280, 110, ["Non-root container", "still at risk from", "setuid files in image,", "extra capabilities"], "warn")
s.save("cs-02-escalation.svg")
