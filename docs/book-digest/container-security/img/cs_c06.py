import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 300)
T(s, 500, 28, "An image is a root filesystem plus configuration", 12, bold=True)
s.box(30, 70, 300, 180, ["Dockerfile", "FROM, ADD, COPY, RUN", "", "USER, PORT, ENV"], "info")
s.box(430, 60, 260, 90, ["root filesystem", "(layers)"], "good")
s.box(430, 170, 260, 90, ["config", "env, user, ports..."], "warn")
s.line(330, 125, 430, 105, arrow=True); s.line(330, 210, 430, 215, arrow=True)
s.box(760, 170, 210, 90, ["override at run time", "docker run -e, --user", "pod env, runAsUser"], "core")
s.line(760, 215, 690, 215, arrow=True)
s.save("cs-06-image-parts.svg")

s = Svg(1000, 300)
T(s, 500, 28, "From registry image to running container (OCI)", 12, bold=True)
st = [("OCI image", "index.json, blobs/", "info"), ("runtime bundle", "rootfs/ + config.json", "good"), ("runc", "mounts, namespaces", "core"), ("container", "", "warn")]
for i, (a, b, r) in enumerate(st):
    s.box(20 + i * 245, 90, 215, 90, [a, b] if b else [a], r)
    if i < 3: s.line(235 + i * 245, 135, 265 + i * 245, 135, arrow=True)
T(s, 382, 205, "umoci unpack", 10); T(s, 627, 205, "create", 10)
T(s, 500, 260, "skopeo copy docker://alpine:latest oci:alpine:latest makes the OCI layout", 10)
s.save("cs-06-oci.svg")

s = Svg(1000, 300)
T(s, 500, 28, "docker build through a root daemon", 12, bold=True)
s.box(30, 90, 230, 90, ["any user", "docker build / run"], "info")
s.box(330, 90, 230, 90, ["Docker socket", "API requests"], "warn")
s.box(630, 90, 340, 90, ["dockerd, running as root", "executes RUN steps"], "bad")
s.line(260, 135, 330, 135, arrow=True); s.line(560, 135, 630, 135, arrow=True)
T(s, 500, 225, "can build = effectively root on the machine; audit logs record the daemon, not the user", 10)
T(s, 500, 250, "alternatives: BuildKit container driver, rootless buildkitd, podman, buildah, Bazel, Nix, ko, jib", 10)
s.save("cs-06-docker-build.svg")

s = Svg(1000, 330)
T(s, 500, 28, "A file deleted in a later layer is still in the image", 12, bold=True)
L = [("FROM alpine", "base layer", "plain"), ("RUN echo top-secret > /password.txt", "layer contains password.txt", "bad"), ("RUN rm /password.txt", "layer records the deletion", "good")]
for i, (a, b, r) in enumerate(L):
    s.box(60, 230 - i * 75, 520, 60, [a, b], r)
s.box(650, 90, 320, 150, ["docker save + tar -xf", "history shows the echo", "tar -xvf the layer:", "password.txt = top-secret"], "warn")
s.line(580, 185, 650, 165, arrow=True)
s.save("cs-06-layers.svg")

s = Svg(1000, 300)
T(s, 500, 28, "BuildKit secret mount: available to one step, never in a layer", 12, bold=True)
s.box(30, 80, 270, 90, ["docker build", "--secret id=<id>,src=file"], "info")
s.box(370, 80, 270, 90, ["RUN --mount=type=secret", "file in memory for this step"], "good")
s.box(710, 80, 260, 90, ["image layers", "no secret"], "good")
s.line(300, 125, 370, 125, arrow=True); s.line(640, 125, 710, 125, arrow=True)
s.box(200, 210, 600, 60, ["trap: cat the secret > out.txt writes it into the image"], "bad")
s.save("cs-06-secret-mount.svg")

s = Svg(1000, 300)
T(s, 500, 28, "Anatomy of an image reference (Figure 6-1 shows aquasec/trivy:0.66.0 on Docker Hub)", 12, bold=True)
parts = [("docker.io/", "registry (default)", "plain"), ("aquasec/", "user or org", "info"), ("trivy", "repository", "core"), (":0.66.0", "tag: movable label", "warn"), ("@sha256:08697...", "digest: content hash", "good")]
x = 20
for a, b, r in parts:
    w = 180
    s.box(x, 90, w, 90, [a, b], r); x += w + 15
T(s, 500, 230, "tag or digest; production and admission checks should use the digest, which changes if any content changes", 10)
s.save("cs-06-reference.svg")
