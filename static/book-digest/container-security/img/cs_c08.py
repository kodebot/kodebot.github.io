import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 28, "From discovery to CVE to your scanner", 12, bold=True)
st = [("researcher / AI", "finds a flaw", "info"), ("responsible", "disclosure to vendor", "warn"), ("CVE ID", "from MITRE or a CNA", "core"), ("NVD + distro", "advisories", "plain"), ("scanner", "matches images/SBOMs", "good")]
for i, (a, b, r) in enumerate(st):
    s.box(15 + i * 197, 90, 175, 90, [a, b], r)
    if i < 4: s.line(190 + i * 197, 135, 212 + i * 197, 135, arrow=True)
T(s, 500, 230, "e.g. Shellshock = CVE-2014-6271; Ubuntu 12.04's bash 4.2-2ubuntu2.2 is listed by NVD yet patched", 10)
s.save("cs-08-cve-flow.svg")

s = Svg(1000, 340)
T(s, 500, 28, "Packages on the host and in containers (after Figure 8-1)", 12, bold=True)
s.box(30, 60, 940, 260, [""], "plain"); T(s, 500, 84, "Host", 10, bold=True)
for i, (n, pk) in enumerate([("container X", "pkg A, pkg B"), ("container X", "pkg A, pkg B"), ("container Y", "pkg C")]):
    s.box(70 + i * 300, 105, 260, 110, [""], "good"); T(s, 200 + i * 300, 128, n, 10, bold=True)
    s.box(100 + i * 300, 150, 200, 45, [pk], "warn")
s.box(70, 240, 860, 55, ["packages installed directly on the host (patch by new machine image, not SSH)"], "info")
s.save("cs-08-packages.svg")

s = Svg(1000, 300)
T(s, 500, 28, "VEX: is a present CVE actually exploitable here?", 12, bold=True)
for i, (a, b, r) in enumerate([("affected", "present, exploitable", "bad"), ("not_affected", "not applicable here", "good"), ("fixed", "addressed in this version", "good"), ("under_investigation", "being checked", "warn")]):
    s.box(20 + i * 245, 80, 215, 90, [a, b], r)
T(s, 500, 220, "a library has decent_code() and poorly_written(); if the app never calls poorly_written(), its CVE is not reachable", 10)
T(s, 500, 245, "scanner + VEX input = fewer false positives", 10)
s.save("cs-08-vex.svg")

s = Svg(1000, 330)
T(s, 500, 28, "Scanning in the CI/CD pipeline (after Figure 8-2)", 12, bold=True)
st = [("Developer", "local build", "info"), ("CI build", "fail on High", "core"), ("Registry", "rescan every 24 h", "warn"), ("Admission", "only compliant images", "bad"), ("Deployment", "", "good")]
for i, (a, b, r) in enumerate(st):
    s.box(15 + i * 197, 80, 175, 80, [a, b] if b else [a], r)
    if i < 4: s.line(190 + i * 197, 120, 212 + i * 197, 120, arrow=True)
s.line(100, 190, 100, 210); s.line(495, 190, 495, 210); s.line(100, 210, 495, 210)
T(s, 297, 235, "scanning images for vulnerabilities", 10)
T(s, 690, 200, "admission enforces policy", 10)
T(s, 500, 290, "shift left: fix earlier, cheaper; scan images, not every running container", 10)
s.save("cs-08-pipeline.svg")

s = Svg(1000, 280)
T(s, 500, 28, "A build failed by a high-severity finding (Figure 8-3 is an AWS CodeBuild log)", 12, bold=True)
st = [("docker build", "image from Dockerfile", "info"), ("scan", "HIGH vulnerability found", "bad"), ("build FAILED", "never pushed or deployed", "bad")]
for i, (a, b, r) in enumerate(st):
    s.box(40 + i * 320, 90, 280, 90, [a, b], r)
    if i < 2: s.line(320 + i * 320, 135, 360 + i * 320, 135, arrow=True)
s.save("cs-08-build-fail.svg")

s = Svg(1000, 420)
T(s, 500, 28, "Why scanners disagree", 12, bold=True)
items = [("data source", "NVD only vs distro feeds (Red Hat OVAL, Security Data API)"), ("stale source", "Alpine secdb replaced by aports metadata"), ("won't fix", "unfixable CVEs shown or hidden"), ("VEX", "taken into account or not"), ("subpackages", "Ubuntu bind installed with docs only"), ("name differences", "Debian shadow ships login, passwd, uidmap"), ("static binaries", "ELF symbols, Go .note.go.buildinfo")]
for i, (a, b) in enumerate(items):
    y = 55 + i * 50
    s.box(30, y, 240, 40, [a], "warn"); s.box(290, y, 680, 40, [b], "plain")
s.save("cs-08-disagree.svg")
