import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

# 1.3 service models
s = Svg(1000, 400)
T(s, 500, 26, "Cloud service models: what the consumer manages (schematic, after figure 1.3)", 12, bold=True)
models = [("IaaS", "virtual machines", "compute, storage,", "network", "info"),
          ("CaaS", "containers", "VMs, networks,", "container runtime", "core"),
          ("PaaS", "applications (JAR)", "runtime, middleware,", "containers", "warn"),
          ("FaaS", "functions", "servers, scaling,", "everything else", "good"),
          ("SaaS", "nothing: just use it", "the whole stack", "", "plain")]
for i, (n, c, p1, p2, r) in enumerate(models):
    x = 15 + i * 197
    s.box(x, 60, 180, 50, [n], r)
    s.box(x, 130, 180, 70, ["consumer manages", c], "plain")
    s.box(x, 220, 180, 70, ["platform manages", p1] + ([p2] if p2 else []), r)
T(s, 500, 330, "left to right: more abstraction, less control for the consumer", 10)
T(s, 500, 355, "choose by the degree of control you need over the infrastructure", 10)
s.save("cnsa-01-service-models.svg")

# 1.5 scalability
s = Svg(1000, 360)
T(s, 500, 26, "Vertical versus horizontal scalability (after figure 1.5)", 12, bold=True)
s.nest(30, 60, 440, 230, "vertical: scale up or down", role="warn")
s.box(70, 110, 150, 80, ["VM", "2 CPU"], "plain")
s.box(290, 100, 150, 110, ["same VM", "8 CPU", "more memory"], "warn")
s.line(220, 150, 290, 150)
T(s, 250, 260, "limited: hardware cannot grow forever", 10)
s.nest(530, 60, 440, 230, "horizontal: scale out or in", role="good")
s.box(560, 110, 110, 80, ["VM 1"], "plain")
s.box(700, 110, 110, 80, ["VM 2"], "good")
s.box(840, 110, 110, 80, ["VM 3"], "good")
s.line(670, 150, 700, 150)
T(s, 750, 260, "needs stateless, scalable apps", 10)
T(s, 500, 330, "the cloud prefers horizontal: new instances are quick to start; scalability is a prerequisite for elasticity", 10)
s.save("cnsa-01-scalability.svg")

# 1.6 observability and manageability
s = Svg(1000, 330)
T(s, 500, 26, "Observability and manageability (after figure 1.6)", 12, bold=True)
s.box(380, 90, 240, 130, ["application", "immutable artifact", "internal state"], "core")
s.box(40, 110, 230, 90, ["external inputs", "configuration, flags,", "deploys"], "warn")
s.box(730, 110, 230, 90, ["external outputs", "metrics, logs,", "traces"], "info")
s.line(270, 155, 380, 155)
s.line(620, 155, 730, 155)
T(s, 325, 140, "manage", 10)
T(s, 675, 140, "observe", 10)
T(s, 500, 270, "manageability: change behaviour from outside; observability: infer state from outside", 10)
T(s, 500, 295, "in both cases the artifact itself is never changed", 10)
s.save("cnsa-01-observe-manage.svg")

# 1.10 VMs vs containers
s = Svg(1000, 400)
T(s, 500, 26, "Virtual machines versus containers (after figure 1.10)", 12, bold=True)
s.nest(30, 55, 440, 290, "virtualisation: share hardware", role="warn")
s.box(50, 95, 130, 50, ["app A"], "plain")
s.box(185, 95, 130, 50, ["app B"], "plain")
s.box(50, 150, 130, 50, ["guest OS"], "warn")
s.box(185, 150, 130, 50, ["guest OS"], "warn")
s.box(50, 210, 265, 50, ["hypervisor (type 1 or 2)"], "info")
s.box(50, 270, 400, 50, ["hardware"], "plain")
s.nest(530, 55, 440, 290, "containers: share hardware and kernel", role="good")
s.box(550, 95, 130, 50, ["app A"], "plain")
s.box(690, 95, 130, 50, ["app B"], "plain")
s.box(550, 150, 270, 50, ["container runtime"], "good")
s.box(550, 210, 400, 50, ["host OS kernel: namespaces, cgroups"], "core")
s.box(550, 270, 400, 50, ["hardware"], "plain")
T(s, 500, 380, "containers are lighter and more portable; the isolation is not the same degree", 10)
s.save("cnsa-01-vm-vs-container.svg")

# 1.11 machine vs cluster
s = Svg(1000, 330)
T(s, 500, 26, "Deployment target: a machine or a cluster (after figure 1.11)", 12, bold=True)
s.nest(30, 60, 400, 200, "container runtime: one machine", role="warn")
s.box(60, 110, 160, 60, ["container"], "plain")
s.box(240, 110, 160, 60, ["container"], "plain")
T(s, 230, 220, "you place containers yourself", 10)
s.nest(480, 60, 490, 200, "orchestrator: a cluster", role="good")
s.box(510, 100, 140, 50, ["node 1"], "plain")
s.box(665, 100, 140, 50, ["node 2"], "plain")
s.box(820, 100, 130, 50, ["node 3"], "plain")
s.box(560, 175, 340, 50, ["schedules, scales, networks, configures"], "good")
T(s, 500, 300, "orchestrators are told the desired state declaratively, e.g. three replicas exposed to the internet", 10)
s.save("cnsa-01-machine-vs-cluster.svg")

# 1.14 service-based
s = Svg(1000, 330)
T(s, 500, 26, "Service-based architecture (after figure 1.14)", 12, bold=True)
s.box(60, 100, 220, 80, ["application service", "stateless"], "core")
s.box(390, 100, 220, 80, ["application service", "stateless"], "core")
s.box(720, 100, 220, 80, ["data service", "stateful: PostgreSQL"], "warn")
s.line(280, 140, 390, 140)
s.line(610, 140, 720, 140)
T(s, 335, 125, "interaction", 10)
T(s, 665, 125, "interaction", 10)
T(s, 500, 240, "interactions: request/response (HTTP) or events (e.g. RabbitMQ)", 10)
T(s, 500, 265, "the choice changes how resilient the system is", 10)
s.save("cnsa-01-service-based.svg")
