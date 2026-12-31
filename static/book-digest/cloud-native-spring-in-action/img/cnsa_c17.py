import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 400)
T(s, 500, 26, "The book's local toolchain, by layer (appendix A)", 12, bold=True)
s.box(20, 60, 960, 60, ["Java 17 (Eclipse Temurin), switched with sdkman"], "core")
s.box(20, 140, 960, 60, ["Docker (OCI images): Docker CE on Linux, Docker Desktop on macOS and Windows"], "info")
s.box(20, 220, 960, 60, ["Kubernetes: minikube (Docker driver) + kubectl; alternatives kind, k3d"], "warn")
s.box(20, 300, 960, 70, ["helpers: HTTPie, Grype, Tilt, Octant, Kubeval, Knative CLI (kn)"], "good")
s.save("cnsa-17-toolchain.svg")
