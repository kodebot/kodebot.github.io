import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

# Figure 3-1
s = Svg(1000, 470)
T(s, 500, 28, "Asset management pipeline and its four leaks (Figure 3-1)", 12, bold=True)
for i, p in enumerate(["provider A", "provider B", "provider C"]):
    s.box(30, 60 + i * 55, 150, 42, [p], "info")
    s.line(180, 81 + i * 55, 260, 136)
s.box(260, 110, 110, 52, ["inventory"], "core")
s.line(370, 136, 420, 136)
for i, t in enumerate(["network vulnerability scanner", "web application scanner", "health checking/baselining", "antivirus"]):
    s.box(420, 55 + i * 50, 280, 40, [t], "core")
s.line(700, 136, 790, 136)
s.box(790, 100, 180, 80, ["known risk", "avoided, transferred,", "mitigated, accepted"], "good")
L = [(105, "procurement leak", "spending you didn't see"), (315, "processing leak", "assets you didn't list"),
     (560, "tooling leak", "assets you didn't check"), (745, "findings leak", "findings you didn't address")]
for x, a, b in L:
    s.line(x, 260, x, 370, dashed=True, arrow=True)
    T(s, x, 285, a, 9, bold=True); T(s, x, 302, b, 8)
s.box(80, 380, 720, 55, ["unknown risk"], "bad")
s.save("pcs-03-pipeline.svg")

# Figure 3-2
s = Svg(1000, 470)
T(s, 500, 28, "Sample application with tags (Figure 3-2)", 12, bold=True)
s.box(20, 170, 90, 45, ["user"], "plain")
s.box(20, 390, 130, 45, ["administrator"], "plain")
tags = [("web servers", ["function:webserver", "environment:prod", "application:appA", "dept:abc", "version:2", "automation:webscan,", "  networkscan", "regulatory:gdpr", "dataclass:moderate"]),
        ("application servers", ["function:appserver", "environment:prod", "application:appA", "dept:abc", "version:3", "automation:networkscan", "regulatory:gdpr", "dataclass:moderate"]),
        ("database servers", ["function:dbserver", "environment:prod", "application:appA", "dept:abc", "version:1", "automation:backups", "regulatory:gdpr", "dataclass:high"])]
for i, (t, ls) in enumerate(tags):
    x = 170 + i * 280
    s.frame(x - 10, 50, 240, 310, stroke="#1e1e1e")
    s.box(x, 60, 220, 290, [""], "core")
    T(s, x + 110, 85, t, 10, bold=True)
    for j, l in enumerate(ls): T(s, x + 15, 112 + j * 25, l, 9, anchor="start")
    s.line(150, 412, x + 110, 350 + 10)
for x in [110, 390, 670]:
    pass
s.line(110, 192, 170, 192); T(s, 140, 182, "HTTPS", 8, bold=True)
s.line(390, 192, 450, 192); T(s, 420, 182, "HTTPS", 8, bold=True)
s.line(670, 192, 730, 192); T(s, 700, 182, "DB/TLS", 8, bold=True)
T(s, 300, 450, "SSH", 9, bold=True)
s.save("pcs-03-tags.svg")

# asset types
s = Svg(1000, 420)
T(s, 500, 28, "Cloud asset types (Dotson's three categories)", 12, bold=True)
G = [("compute", ["virtual machines (+ bare metal, dedicated)", "containers", "orchestration (Kubernetes)", "aPaaS", "serverless functions"], "core"),
     ("storage", ["block, file, object", "images", "databases, message queues", "config, secrets, keys, certificates", "source repos, pipelines"], "warn"),
     ("network", ["VPCs and subnets", "content delivery networks", "DNS records", "TLS certificates", "load balancers, proxies, WAFs"], "info")]
for i, (t, items, r) in enumerate(G):
    x = 30 + i * 320
    s.box(x, 60, 300, 320, [""], r); T(s, x + 150, 90, t, 11, bold=True)
    for j, it in enumerate(items): T(s, x + 150, 140 + j * 50, it, 9)
T(s, 500, 405, "start with the most security-relevant: a few kinds of data storage and compute", 10)
s.save("pcs-03-asset-types.svg")

# VM and container attack surface
s = Svg(1000, 420)
T(s, 500, 28, "Neighbours on shared hardware: three ways in", 12, bold=True)
s.box(40, 60, 280, 120, ["front channel", "stolen credentials,", "software vulnerabilities", "(your job)"], "warn")
s.box(360, 60, 280, 120, ["back channel", "VM escape through the", "hypervisor: only two", "'mail slots', network and storage"], "bad")
s.box(680, 60, 280, 120, ["side channel", "timing of instructions or", "cache reveals keys,", "passwords (Spectre, Meltdown)"], "bad")
T(s, 500, 210, "back and side channels: almost always the provider's to fix; dedicated VMs or bare metal avoid them, at a price", 9)
s.box(40, 250, 440, 130, ["VM: hypervisor", "very small attack surface", "(paravirtualized storage and network)"], "good")
s.box(520, 250, 440, 130, ["container: shared kernel", "300+ system calls, much larger surface;", "narrow with seccomp, or use Firecracker"], "warn")
T(s, 500, 405, "do not make containers the only boundary between wildly different trust levels", 10)
s.save("pcs-03-attack-surface.svg")

# container models + k8s
s = Svg(1000, 400)
T(s, 500, 28, "Two ways to run containers, and what to inventory", 12, bold=True)
s.box(30, 60, 450, 190, ["native container model", "minimal OS parts, one concern each", "immutable; replaced, never patched in place", "no routine logins", "inventory: the images"], "good")
s.box(520, 60, 450, 190, ["mini-VM model", "full user-mode OS, several concerns", "admin logins, change over time", "", "inventory: like VMs (agents, users, software)"], "warn")
T(s, 500, 280, "Kubernetes assets", 11, bold=True)
for i, (t, r) in enumerate([("cluster", "info"), ("pod", "core"), ("container", "core"), ("image", "warn")]):
    s.box(60 + i * 230, 310, 170, 56, [t], r)
for i, l in enumerate(["holds", "holds", "created from"]):
    s.line(230 + i * 230, 338, 290 + i * 230, 338); T(s, 260 + i * 230, 328, l, 8)
s.save("pcs-03-containers.svg")
