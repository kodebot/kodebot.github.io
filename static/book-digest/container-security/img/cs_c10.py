import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 28, "seccomp-bpf: a per-process filter on system calls", 12, bold=True)
s.box(30, 90, 220, 90, ["container process", "makes a syscall"], "info")
s.box(330, 70, 320, 130, ["seccomp profile (BPF filter)", "opcode + arguments", "e.g. Docker default blocks 40+:", "clock_settime, init_module, keyctl"], "core")
s.box(730, 60, 240, 70, ["allowed: kernel runs it"], "good")
s.box(730, 150, 240, 70, ["denied: error returned"], "bad")
s.line(250, 135, 330, 135, arrow=True); s.line(650, 110, 730, 95, arrow=True); s.line(650, 160, 730, 185, arrow=True)
T(s, 500, 260, "profiles: RuntimeDefault in Kubernetes, strace, Security Profiles Operator; update when kernels add syscalls", 10)
s.save("cs-10-seccomp.svg")

s = Svg(1000, 300)
T(s, 500, 28, "Discretionary versus mandatory access control", 12, bold=True)
s.box(30, 70, 440, 170, ["DAC: file permissions", "the owner decides and can", "grant access to others", "(chapter 2)"], "warn")
s.box(530, 70, 440, 170, ["MAC: Linux Security Modules", "AppArmor: profile per executable", "SELinux: labels (domain, type)", "set by the admin, users cannot override"], "good")
T(s, 500, 280, "an action must be allowed by both; AppArmor (complain mode) and SELinux can log violations instead of enforcing", 10)
s.save("cs-10-dac-mac.svg")

s = Svg(1000, 360)
T(s, 500, 28, "gVisor: a guest kernel in user space", 12, bold=True)
s.box(30, 60, 300, 80, ["application", "(sh, sleep)"], "info")
s.box(30, 180, 300, 100, ["Sentry (runsc-sandbox)", "reimplements syscalls,", "locked down by seccomp"], "core")
s.box(420, 180, 250, 100, ["Gofer", "does file access", "for the Sentry"], "warn")
s.box(30, 310, 940, 40, ["host kernel: sees only runsc processes, not sleep"], "plain")
s.line(180, 140, 180, 180, arrow=True); T(s, 240, 165, "syscalls", 9)
s.line(330, 230, 420, 230, arrow=True); T(s, 375, 220, "files", 9)
s.box(730, 60, 240, 150, ["trade-offs", "not every syscall", "implemented; slower;", "runsc exec still", "reaches inside"], "plain")
s.save("cs-10-gvisor.svg")

s = Svg(1000, 330)
T(s, 500, 28, "Kata Containers and micro-VMs: one kernel per container", 12, bold=True)
s.box(30, 60, 940, 200, [""], "plain"); T(s, 500, 82, "host", 10, bold=True)
for i in range(2):
    x = 70 + i * 450
    s.box(x, 100, 400, 140, [""], "good"); T(s, x + 200, 122, "micro-VM (Firecracker, QEMU, Cloud Hypervisor)", 9, bold=True)
    s.box(x + 30, 140, 160, 70, ["container", "(OCI image)"], "info"); s.box(x + 210, 140, 160, 70, ["guest", "kernel"], "core")
s.box(30, 270, 940, 45, ["escape needs a virtualisation escape; minimal device model gives about 100 ms starts; per-host eBPF tools lose visibility"], "warn")
s.save("cs-10-microvm.svg")

s = Svg(1000, 280)
T(s, 500, 28, "A spectrum of isolation", 12, bold=True)
st = [("container", "+ seccomp, AppArmor, SELinux", "info"), ("gVisor", "user-space kernel", "warn"), ("Kata / micro-VM", "own kernel per container", "good"), ("unikernel", "app + only the OS it needs", "plain")]
for i, (a, b, r) in enumerate(st):
    s.box(20 + i * 245, 90, 215, 90, [a, b], r)
    if i < 3: s.line(235 + i * 245, 135, 265 + i * 245, 135, arrow=True)
T(s, 500, 220, "stronger boundary to the right, usually at some cost in performance, features or manageability", 10)
s.save("cs-10-spectrum.svg")
