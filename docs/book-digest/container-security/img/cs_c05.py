import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 340)
T(s, 500, 28, "Privilege rings: normal, under a hypervisor, with VT-x (after Figures 5-1 and 5-3)", 12, bold=True)
cols = [("No VMs (Figure 5-1)", [("Ring 0", "kernel", "core"), ("Ring 3", "user space", "good")]),
        ("Hypervisor (Figure 5-3)", [("Ring 0", "hypervisor", "warn"), ("Ring 1", "guest kernel", "core"), ("Ring 3", "user space", "good")]),
        ("Hardware virtualisation", [("Ring -1 (VMX root)", "hypervisor", "warn"), ("Ring 0 (non-root)", "guest kernel", "core"), ("Ring 3", "user space", "good")])]
for i, (t, rows) in enumerate(cols):
    x = 30 + i * 325
    T(s, x + 140, 70, t, 10, bold=True)
    for j, (a, b, r) in enumerate(rows):
        s.box(x, 90 + j * 75, 280, 60, [a, b], r)
T(s, 500, 325, "lower ring number = more privilege", 10)
s.save("cs-05-rings.svg")

def stack(fname, title, layers):
    s = Svg(1000, 60 + 70 * len(layers) + 20)
    T(s, 500, 28, title, 12, bold=True)
    y = 55
    for row in layers:
        n = len(row); w = (940 - (n - 1) * 20) / n
        for k, (lab, r) in enumerate(row):
            if lab: s.box(30 + k * (w + 20), y, w, 55, [lab], r)
        y += 70
    s.save(fname)

stack("cs-05-type1.svg", "Type 1 VMM, a hypervisor, on bare metal (after Figure 5-2)",
      [[("guest apps", "good"), ("guest apps", "good")], [("guest OS kernel", "core"), ("guest OS kernel", "core")], [("hypervisor (Hyper-V, Xen, ESX/ESXi)", "warn")], [("hardware", "plain")]])
stack("cs-05-type2.svg", "Type 2 VMM, hosted on an OS (after Figure 5-4)",
      [[("guest apps", "good"), ("", "plain")], [("guest OS kernel (e.g. Linux)", "core"), ("host apps", "good")], [("VMM app: QEMU, Parallels, VirtualBox", "warn"), ("", "plain")], [("host OS kernel (e.g. macOS) + VMM privileged parts", "info")], [("hardware", "plain")]])
stack("cs-05-kvm.svg", "KVM: a VMM inside the host Linux kernel (after Figure 5-5)",
      [[("guest apps", "good"), ("", "plain")], [("guest OS kernel", "core"), ("host apps, QEMU", "good")], [("Linux kernel with the KVM module", "warn")], [("hardware", "plain")]])

s = Svg(1000, 290)
T(s, 500, 28, "Trap-and-emulate, and the x86 gap", 12, bold=True)
s.box(30, 80, 270, 80, ["guest kernel runs", "privileged instruction"], "core")
s.box(370, 80, 260, 80, ["CPU traps", "(not in Ring 0)"], "warn")
s.box(700, 80, 270, 80, ["VMM handler", "emulates it safely"], "good")
s.line(300, 120, 370, 120, arrow=True); s.line(630, 120, 700, 120, arrow=True)
s.box(30, 200, 940, 70, ["sensitive but not privileged = 'non-virtualisable': no trap, so use binary translation,", "paravirtualisation (Xen) or hardware virtualisation (Intel VT-x)"], "bad")
s.save("cs-05-trap.svg")

s = Svg(1000, 290)
T(s, 500, 28, "Why a hypervisor isolates more strongly than a kernel", 12, bold=True)
s.box(30, 70, 440, 170, ["Linux kernel, 20M+ lines", "processes may see each other:", "ps, /proc, IPC, shared memory", "more code, more ways in"], "warn")
s.box(530, 70, 440, 170, ["Xen hypervisor, about 50,000 lines", "VMs cannot see each other's", "processes or share memory", "smaller attack surface"], "good")
s.save("cs-05-isolation.svg")
