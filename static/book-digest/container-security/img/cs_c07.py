import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 380)
T(s, 500, 28, "Image attack vectors (after Figure 7-1)", 12, bold=True)
st = [("Source code", 90, "plain"), ("Code repo", 290, "info"), ("CI build", 500, "core"), ("Registry", 710, "warn"), ("Deployment", 900, "good")]
for n, x, r in st:
    s.box(x - 80, 170, 160, 60, [n], r)
for i in range(4):
    s.line(st[i][1] + 80, 200, st[i + 1][1] - 80, 200, arrow=True)
def vec(x, y, t, y2):
    lines = t.split("|")
    for k, l in enumerate(lines): T(s, x, y + k * 14, l, 9)
    s.line(x, y + len(lines) * 14 - 4 if y < 170 else y - 12, x, y2, arrow=True)
vec(290, 80, "tamper with|source code", 170)
vec(430, 60, "vulnerable|base images", 170)
vec(500, 110, "vulnerable|dependencies", 170)
vec(590, 60, "modify images|during build", 170)
vec(810, 100, "intercept image|pull requests", 170)
vec(290, 290, "tamper with|Dockerfile", 230)
vec(500, 290, "attack deployment via|build machine", 230)
vec(710, 290, "tamper with|stored images", 230)
vec(900, 290, "malicious deployment|definition", 230)
s.save("cs-07-attack-vectors.svg")

s = Svg(1000, 300)
T(s, 500, 28, "SLSA levels: rising confidence in provenance", 12, bold=True)
s.box(30, 70, 300, 170, ["SLSA 1", "a build config file", "(e.g. GitHub workflow):", "unsigned, unformatted", "provenance"], "warn")
s.box(350, 70, 300, 170, ["SLSA 2", "(between; not detailed", "in the book)"], "plain")
s.box(670, 70, 300, 170, ["SLSA 3", "hosted platform signs provenance,", "build runs cannot influence", "each other, signed provenance", "verifiable as authentic"], "good")
T(s, 500, 280, "SBOM = what went in; provenance = how it was built and by whom", 10)
s.save("cs-07-slsa.svg")

s = Svg(1000, 320)
T(s, 500, 28, "Multistage build: the compiler stays behind", 12, bold=True)
s.box(30, 70, 400, 200, [""], "warn"); T(s, 230, 94, "stage 1: build image", 10, bold=True)
s.box(60, 120, 340, 50, ["Go compiler, toolchain, tests"], "plain")
s.box(60, 190, 340, 50, ["binary"], "core")
s.box(570, 70, 400, 200, [""], "good"); T(s, 770, 94, "stage 2: scratch (empty)", 10, bold=True)
s.box(600, 190, 340, 50, ["binary only"], "core")
s.line(400, 215, 600, 215, arrow=True); T(s, 500, 205, "COPY", 10)
T(s, 500, 300, "deployed image: smaller attack surface, faster pulls", 10)
s.save("cs-07-multistage.svg")

s = Svg(1000, 320)
T(s, 500, 28, "Attach, sign, verify, admit", 12, bold=True)
st = [("Build", "SBOM, attestation", "info"), ("cosign attach", "sbom + attestation", "core"), ("cosign sign", "keyless via OIDC", "core"), ("Registry", "image + metadata", "warn"), ("Admission", "cosign verify, policy", "good")]
for i, (a, b, r) in enumerate(st):
    s.box(15 + i * 197, 90, 175, 90, [a, b], r)
    if i < 4: s.line(190 + i * 197, 135, 212 + i * 197, 135, arrow=True)
s.box(270, 220, 460, 70, ["sigstore: cosign signs, fulcio issues short-", "lived certificates, rekor logs every signing"], "plain")
s.save("cs-07-sign-verify.svg")

s = Svg(1000, 300)
T(s, 500, 28, "Admission control: the last gate before a container runs", 12, bold=True)
s.box(30, 100, 220, 80, ["deploy request", "(pod YAML)"], "info")
s.box(320, 60, 360, 170, ["Kyverno / OPA Gatekeeper", "scanned? trusted registry?", "signed by trusted party?", "approved? runs as root?"], "core")
s.box(750, 60, 220, 70, ["pass: runs"], "good"); s.box(750, 160, 220, 70, ["fail: does not run"], "bad")
s.line(250, 140, 320, 140, arrow=True); s.line(680, 110, 750, 95, arrow=True); s.line(680, 180, 750, 195, arrow=True)
T(s, 500, 275, "stops anyone bypassing earlier checks, such as deploying an unscanned image", 10)
s.save("cs-07-admission.svg")
