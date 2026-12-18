import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 560)
T(s, 500, 28, "OWASP Top 10 (2021) mapped to container controls in this book", 12, bold=True)
R = [("A01 broken access control", "non-root, few capabilities, RBAC, rootless (ch 11, 15)"),
     ("A02 cryptographic failures", "encrypt at rest and in transit; scoped secrets (ch 13, 14)"),
     ("A03 injection", "app code review; scanning finds vulnerable deps (ch 8)"),
     ("A04 insecure design", "microservices: threat model piece by piece"),
     ("A05 security misconfiguration", "CIS Benchmarks, CSPM, network policies (ch 6, 12)"),
     ("A06 vulnerable components", "scan, minimal bases, rebuild, replace (ch 8, 15)"),
     ("A07 identification and auth", "secrets at run time; mTLS or mesh (ch 13, 14)"),
     ("A08 software and data integrity", "signed images, SBOMs, secure CI/CD (ch 7)"),
     ("A09 logging and monitoring", "central logs, SIEM, runtime tools (ch 15)"),
     ("A10 SSRF", "network policies and runtime monitoring (ch 12, 15)")]
for i, (a, b) in enumerate(R):
    y = 55 + i * 49
    s.box(30, y, 330, 42, [a], "core"); s.box(380, y, 590, 42, [b], "good" if i not in (2, 3) else "plain")
    s.line(360, y + 21, 380, y + 21, arrow=True)
s.save("cs-16-owasp.svg")

s = Svg(1000, 320)
T(s, 500, 28, "SSRF in a container deployment", 12, bold=True)
s.box(30, 120, 200, 80, ["attacker"], "bad")
s.box(320, 110, 260, 100, ["app with an SSRF flaw", "makes requests for", "the attacker"], "warn")
for i, a in enumerate(["Kubernetes API", "cloud metadata service", "internal database"]):
    s.box(700, 50 + i * 85, 270, 65, [a], "core")
    s.line(580, 160, 700, 82 + i * 85, arrow=True)
s.line(230, 160, 320, 160, arrow=True)
T(s, 500, 300, "only trusted resources should reach these: network policies plus runtime monitoring", 10)
s.save("cs-16-ssrf.svg")

s = Svg(1000, 360)
T(s, 500, 28, "Container events to log (breaches took 181 days to identify, IBM 2025)", 12, bold=True)
E = ["start/stop, with image and user", "access to secrets", "privilege changes", "payload changes (code injection)", "inbound and outbound connections", "volume mounts", "failed actions (reconnaissance)"]
for i, a in enumerate(E):
    s.box(30 + (i % 2) * 330, 60 + (i // 2) * 65, 310, 52, [a], "info")
s.box(720, 130, 250, 110, ["central store:", "Fluentd, ELK, SIEM,", "cloud logging"], "good")
s.line(670, 185, 720, 185, arrow=True)
s.save("cs-16-logging.svg")
