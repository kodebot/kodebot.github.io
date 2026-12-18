import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 360)
T(s, 500, 28, "Five ways information gets into a container, judged for secrets", 12, bold=True)
s.box(380, 140, 240, 90, ["running", "container"], "core")
r = [(30, 60, "file in the image", "bad: visible, fixed at build"), (30, 250, "env in image config", "bad: docker inspect"), (720, 60, "over the network", "ok: needs a bootstrap credential"), (720, 250, "env at run time (-e)", "weak: logs, inspect, /proc"), (380, 280, "file in mounted volume", "best: in-memory, rotatable")]
for x, y, a, b in r:
    role = "bad" if b.startswith("bad") else "good" if b.startswith("best") or b.startswith("ok") else "warn"
    s.box(x, y, 250 if x == 30 or x == 720 else 240, 60, [a, b], role)
s.line(280, 90, 380, 160, arrow=True); s.line(280, 280, 380, 215, arrow=True)
s.line(720, 90, 620, 160, arrow=True); s.line(720, 280, 620, 215, arrow=True); s.line(500, 280, 500, 230, arrow=True)
s.save("cs-14-routes.svg")

s = Svg(1000, 300)
T(s, 500, 28, "Where an environment-variable secret leaks", 12, bold=True)
s.box(380, 100, 240, 80, ["SECRET=mysecret", "in the process environment"], "warn")
for i, (a, b) in enumerate([("crash dump", "into the logging system"), ("docker inspect", "{{.Config.Env}}"), ("host root", "/proc/<pid>/environ")]):
    s.box(30 + i * 350, 220, 240 if i != 1 else 240, 60, [a, b], "bad")
s.line(450, 180, 150, 220, arrow=True); s.line(500, 180, 500, 220, arrow=True); s.line(550, 180, 850, 220, arrow=True)
T(s, 500, 75, "also set once at process creation: it cannot be rotated from outside", 10)
s.save("cs-14-envleak.svg")

s = Svg(1000, 340)
T(s, 500, 28, "Kubernetes secret options", 12, bold=True)
opts = [("native Secret", ["base64 in etcd", "enable encryption at rest", "file (tmpfs) or env", "RBAC write-only"], "warn"),
        ("Secrets Store CSI Driver", ["pulled from Vault / KMS", "at run time as files", "never in etcd or env", "apps may need changes"], "good"),
        ("External Secrets Operator", ["syncs Vault / AWS / Google", "into native Secrets", "no app changes", "but stored in etcd"], "info")]
for i, (t, lines, r) in enumerate(opts):
    s.box(30 + i * 320, 60, 290, 230, [""], r); T(s, 175 + i * 320, 88, t, 11, bold=True)
    for j, l in enumerate(lines): T(s, 175 + i * 320, 130 + j * 36, l, 10)
s.save("cs-14-k8s.svg")

s = Svg(1000, 300)
T(s, 500, 28, "Rotating the etcd encryption key: two API server restarts", 12, bold=True)
st = [("1 add new key", "as second entry"), ("2 restart", "API servers"), ("3 swap: new", "key first"), ("4 restart", "API servers"), ("5 rewrite", "all Secrets"), ("6 remove", "old key")]
for i, (a, b) in enumerate(st):
    s.box(15 + i * 165, 100, 145, 90, [a, b], "warn" if "restart" in a else "core")
    if i < 5: s.line(160 + i * 165, 145, 180 + i * 165, 145, arrow=True)
T(s, 500, 240, "first the servers can decrypt with the new key; after the swap they encrypt with it", 10)
s.save("cs-14-keyrotation.svg")

s = Svg(1000, 300)
T(s, 500, 28, "Root on the host reads every container's secrets", 12, bold=True)
s.box(30, 80, 250, 100, ["host root"], "bad")
s.box(400, 60, 560, 60, ["tmpfs files: /var/lib/kubelet/pods/.../volumes/... (sudo cat)"], "warn")
s.box(400, 150, 560, 60, ["environment: sudo cat /proc/17322/environ"], "warn")
s.line(280, 115, 400, 90, arrow=True); s.line(280, 145, 400, 180, arrow=True)
T(s, 500, 260, "encrypting first only moves the problem: the decryption key is another secret", 10)
s.save("cs-14-root.svg")
