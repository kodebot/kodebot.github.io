import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

# process old vs new
s = Svg(1000, 400)
T(s, 500, 28, "Vulnerability management: traditional versus cloud and CI/CD", 12, bold=True)
T(s, 250, 60, "traditional", 11, bold=True); T(s, 750, 60, "cloud, IaC, CI/CD, microservices", 11, bold=True)
old = ["1. discover updates", "2. prioritise by risk", "3. test in a test environment", "4. schedule for production", "5. deploy", "6. verify production"]
new = ["1. pull updates automatically in normal development", "2. test them with the app's normal tests", "3. deploy a new environment; send it a slice of traffic", "4. find leftovers in test or prod; add to backlog"]
for i, t in enumerate(old): s.box(60, 80 + i * 50, 380, 40, [t], "warn")
for i, t in enumerate(new): s.box(520, 80 + i * 75, 440, 62, [t], "good")
T(s, 500, 385, "smaller, isolated, rollback-able changes lower outage risk, so security fixes can ship faster", 10)
s.save("pcs-05-process.svg")

# Figure 5-4
s = Svg(1000, 640)
T(s, 500, 24, "Sample microservice application with vulnerability tooling (Figure 5-4)", 12, bold=True)
for x, t in [(40, "code reviewer"), (200, "admin/developer"), (500, "user"), (680, "pentester")]:
    s.box(x, 45, 140, 38, [t], "plain")
s.box(40, 150, 160, 55, ["source code", "repository + issues"], "warn")
s.box(240, 150, 170, 55, ["deployment", "pipeline automation"], "warn")
s.box(40, 260, 170, 60, ["static scanner +", "SCA"], "good")
s.box(40, 380, 170, 80, ["DAST against", "/dashboard,", "/widget1, /widget2"], "good")
s.frame(430, 120, 300, 480, stroke="#1e1e1e")
T(s, 580, 590, "Kubernetes test and production clusters", 9, bold=True)
s.box(470, 135, 220, 50, ["ingress controllers", "(web servers)"], "core")
s.box(450, 215, 260, 120, [""], "core"); T(s, 580, 235, "application microservices", 9, bold=True)
for i, t in enumerate(["/dashboard", "/widget1", "/widget2"]):
    s.box(460 + i * 83, 255, 78, 65, [t, "IAST +", "RASP"], "info")
s.box(450, 370, 120, 50, ["database", "containers"], "core")
s.box(590, 370, 120, 50, ["container", "scanner"], "good")
s.box(450, 470, 120, 60, ["persistent", "volume claim"], "warn")
s.box(590, 460, 120, 80, ["agent scanner", "on each", "worker node"], "good")
s.box(800, 215, 170, 70, ["network", "vulnerability", "scanner"], "good")
s.box(800, 470, 170, 60, ["agent scanner", "console"], "good")
s.line(270, 83, 120, 150); T(s, 175, 130, "1. commit", 8, bold=True)
s.line(110, 83, 110, 150); T(s, 75, 120, "review", 8)
s.line(200, 177, 240, 177); T(s, 220, 225, "on commit", 8)
s.line(260, 205, 150, 260); T(s, 230, 245, "2. bugs or bad deps?", 8, bold=True)
s.line(330, 205, 430, 300); T(s, 360, 290, "3. test cluster,", 8, bold=True); T(s, 360, 305, "run tests", 8)
s.line(330, 205, 210, 400); T(s, 300, 375, "4. dynamic test", 8, bold=True)
s.line(340, 205, 430, 520); T(s, 380, 470, "5. deploy to", 8, bold=True); T(s, 380, 485, "production", 8)
s.line(580, 83, 580, 135); T(s, 600, 110, "HTTPS", 8, bold=True)
s.line(740, 83, 720, 120); T(s, 870, 105, "I'm gonna break in!", 8)
s.line(580, 185, 580, 215)
s.line(510, 335, 510, 370); T(s, 540, 355, "DB/TLS", 8)
s.line(590, 395, 570, 395); T(s, 650, 445, "vulnerable?", 8)
s.line(510, 420, 510, 470)
s.line(710, 500, 800, 500)
s.line(800, 250, 730, 300); T(s, 885, 310, "daily: addresses from", 8); T(s, 885, 325, "inventory, all ports", 8)
s.line(885, 470, 885, 620, arrow=False); s.line(885, 620, 20, 620, arrow=False); s.line(20, 620, 20, 180, arrow=False); s.line(20, 180, 40, 180)
T(s, 885, 445, "found one: open a ticket", 8)
s.save("pcs-05-microservice.svg")

# tool map
s = Svg(1000, 470)
T(s, 500, 28, "What each tool family looks at", 12, bold=True)
rows = [("network vulnerability scanner", "what answers on each port, from outside; anything with an IP", "info"),
        ("agentless / agent-based scanner", "inside the OS: packages, local privilege escalation, config", "core"),
        ("container scanner", "image contents, or running containers via a host agent", "core"),
        ("DAST", "the running app or API, used like a user (XSS, SQLi)", "warn"),
        ("SAST", "your source code, at commit (high false positives)", "warn"),
        ("SCA", "open source dependencies and licences; can emit an SBOM", "warn"),
        ("IAST / RASP", "agent inside the app: watch while it runs / block attacks", "good"),
        ("code review, pentest, user reports", "people: understanding, real exploitation, the unexpected", "plain")]
for i, (a, b, r) in enumerate(rows):
    s.box(30, 55 + i * 50, 300, 42, [a], r)
    T(s, 350, 80 + i * 50, b, 9, anchor="start")
s.save("pcs-05-tools.svg")

# agent vs agentless
s = Svg(1000, 330)
T(s, 500, 28, "Agentless (pull) versus agent-based (push) scanning", 12, bold=True)
s.box(40, 60, 180, 60, ["scanner", "(holds credentials)"], "bad")
for i in range(3):
    s.box(300, 50 + i * 50, 150, 40, ["system " + str(i + 1)], "plain")
    s.line(220, 90, 300, 70 + i * 50)
T(s, 245, 200, "inbound access, privileged credentials:", 9); T(s, 245, 217, "the scanner is a prized target", 9)
s.box(780, 60, 180, 60, ["console", "(receives reports)"], "good")
for i in range(3):
    s.box(550, 50 + i * 50, 150, 40, ["agent " + str(i + 1)], "core")
    s.line(700, 70 + i * 50, 780, 90)
T(s, 755, 200, "outbound only; but agents must be", 9); T(s, 755, 217, "deployed, updated, and trusted", 9)
T(s, 500, 270, "network scanners stay useful: they need no login and see appliances, IoT, containers", 10)
T(s, 500, 292, "Dotson usually favours agents; either way, limit privilege (SELinux or AppArmor can cap agents)", 9)
s.save("pcs-05-agents.svg")
