import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 28, "Root in a Docker container is root on the host (without user namespaces)", 12, bold=True)
s.box(30, 80, 220, 90, ["liz (non-root)", "runs docker run"], "info")
s.box(320, 80, 260, 90, ["dockerd (root)", "creates the container"], "warn")
s.box(650, 80, 320, 90, ["container: whoami = root", "host ps: sleep owned by root"], "bad")
s.line(250, 125, 320, 125, arrow=True); s.line(580, 125, 650, 125, arrow=True)
T(s, 500, 220, "fixes: USER in the Dockerfile, --user, runAsNonRoot, user namespaces / rootless containers", 10)
s.save("cs-11-root.svg")

s = Svg(1000, 300)
T(s, 500, 28, "A setuid entry point overrides USER, unless no-new-privileges", 12, bold=True)
s.box(30, 70, 280, 110, ["image: USER myuser", "entry point /tmp/mybash", "-rwsr-xr-x root"], "info")
s.box(390, 60, 280, 70, ["docker run nopriv -p", "euid=0 (root)"], "bad")
s.box(390, 150, 280, 70, ["--security-opt", "no-new-privileges: myuser"], "good")
s.line(310, 110, 390, 95, arrow=True); s.line(310, 140, 390, 185, arrow=True)
s.box(730, 90, 240, 110, ["Kubernetes:", "allowPrivilege", "Escalation: false"], "good")
s.save("cs-11-nonewprivs.svg")

s = Svg(1000, 330)
T(s, 500, 28, "Capabilities: drop all, Docker default, --privileged", 12, bold=True)
s.box(30, 70, 290, 200, ["--cap-drop=all", "--cap-add=...", "", "only what you add", "(recommended)"], "good")
s.box(355, 70, 290, 200, ["default (14)", "chown, dac_override, fowner,", "fsetid, kill, setgid, setuid,", "setpcap, net_bind_service,", "net_raw, sys_chroot, mknod,", "audit_write, setfcap"], "warn")
s.box(680, 70, 290, 200, ["--privileged", "every capability, incl.", "sys_admin, net_admin, bpf,", "sys_module ...", "'the most dangerous flag'"], "bad")
T(s, 500, 305, "find what an app needs with capable (libbpf-tools), then grant exactly that", 10)
s.save("cs-11-capabilities.svg")

s = Svg(1000, 330)
T(s, 500, 28, "Host mounts that undo isolation", 12, bold=True)
m = [("-v /:/hostroot", "whole host filesystem", "bad"), ("/etc", "shadow, cron, systemd", "bad"), ("/bin, /usr/bin, /usr/sbin", "overwrite executables", "bad"), ("host logs, /var/log", "erase traces; symlink escape", "warn"), ("/var/run/docker.sock", "talk to root daemon = root", "bad")]
for i, (a, b, r) in enumerate(m):
    s.box(30 + (i % 3) * 320, 70 + (i // 3) * 110, 290, 90, [a, b], r)
T(s, 500, 305, "worst when the container runs as root; readOnly + recursiveReadOnly, runAsNonRoot help", 10)
s.save("cs-11-mounts.svg")

s = Svg(1000, 320)
T(s, 500, 28, "Sidecars: shared tooling in any language (after Figure 11-1)", 12, bold=True)
for i, (lang, r) in enumerate([("app in Go", "info"), ("app in Python", "info"), ("app in Java", "info")]):
    x = 30 + i * 320
    s.box(x, 70, 290, 180, [""], "good"); T(s, x + 145, 92, "pod", 10, bold=True)
    s.box(x + 20, 110, 120, 110, [lang], r); s.box(x + 150, 110, 120, 110, ["sidecar", "(one tool,", "any language)"], "warn")
T(s, 500, 285, "shares the app's namespaces: service mesh (mTLS), observability, security; costs resources and coupled restarts", 10)
s.save("cs-11-sidecar.svg")

s = Svg(1000, 300)
T(s, 500, 28, "Sharing a host namespace: --pid=host", 12, bold=True)
s.box(30, 80, 280, 90, ["container A", "sleep 1000"], "good")
s.box(380, 80, 280, 90, ["container B --pid=host", "ps sees PID 30575"], "warn")
s.box(730, 80, 240, 90, ["kill -9 30575", "kills A's sleep"], "bad")
s.line(380, 125, 310, 125, arrow=True); s.line(660, 125, 730, 125, arrow=True)
s.save("cs-11-pidhost.svg")
