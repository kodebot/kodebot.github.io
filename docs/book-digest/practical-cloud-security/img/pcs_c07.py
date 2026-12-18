import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

# 7-1 chain
s = Svg(1000, 220)
T(s, 500, 28, "Logging and alerting chain (Figure 7-1)", 12, bold=True)
L = [["aggregate centrally", "and retain", "(e.g. one year)"], ["parse the logs", "to pull important", "fields out"], ["search and", "correlate across", "log sources"], ["alert on (and", "optionally auto-respond", "to) important events"]]
for i, t in enumerate(L):
    x = 20 + i * 245
    s.box(x, 60, 215, 95, t, "core")
    if i < 3:
        s.line(x + 215, 107, x + 245, 107)
T(s, 500, 190, "one product (a SIEM) or several together; NTP-synced clocks and time zones in every timestamp", 10)
s.save("pcs-07-chain.svg")

# 7-2 sample application with detection
s = Svg(1000, 640)
T(s, 500, 24, "Sample application with detection capabilities (Figure 7-2)", 12, bold=True)
s.box(230, 45, 110, 38, ["user"], "plain")
s.box(400, 45, 150, 38, ["administrator"], "plain")
s.box(790, 45, 180, 38, ["security operator"], "plain")
s.box(205, 115, 160, 60, ["IDS/IPS, WAF,", "firewall"], "core")
s.line(285, 83, 285, 115)
s.box(205, 210, 160, 60, ["web servers", "(object storage)"], "core")
s.line(285, 175, 285, 210)
s.box(205, 305, 160, 60, ["application servers", "(containers)"], "core")
s.line(285, 270, 285, 305); T(s, 315, 292, "HTTPS", 8, bold=True)
s.box(205, 410, 160, 60, ["database", "(as a service)"], "core")
s.line(285, 365, 285, 410); T(s, 320, 395, "DB/TLS", 8, bold=True)
s.box(20, 140, 140, 55, ["log", "aggregator"], "good")
s.box(20, 415, 140, 55, ["metrics", "aggregator"], "good")
for y in (145, 240, 335):
    s.line(205, y, 160, 167)
s.line(205, 440, 160, 442)
s.box(400, 305, 160, 75, ["SSH/RDP bastion", "(records", "sessions)"], "good")
s.line(440, 83, 440, 305); T(s, 425, 200, "SSH", 8, bold=True)
s.line(400, 335, 365, 335)
s.box(590, 120, 170, 60, ["cloud provider", "console/API"], "warn")
s.box(590, 215, 170, 70, ["orchestration", "console/API", "(e.g. Kubernetes)"], "warn")
s.line(520, 83, 620, 120); s.line(500, 83, 600, 215)
s.box(590, 305, 170, 75, ["privileged session", "store (access", "tightly restricted)"], "good")
s.line(560, 342, 590, 342)
s.line(760, 250, 760, 330, arrow=False); s.line(760, 330, 762, 340)
s.box(790, 115, 180, 60, ["incident response", "process/software"], "good")
s.line(880, 83, 880, 115); T(s, 935, 100, "oh, no", 8, bold=True)
s.box(700, 520, 230, 80, ["security information", "and event management", "(SIEM)"], "good")
s.line(90, 195, 90, 600, arrow=False); s.line(90, 600, 700, 575)
s.line(90, 470, 90, 560, arrow=False)
s.line(760, 180, 790, 520); T(s, 660, 470, "administrator created/changed something", 8)
s.line(930, 560, 960, 175, dashed=True); T(s, 965, 380, "alert", 8, bold=True)
s.line(870, 83, 870, 90, arrow=False)
s.line(850, 175, 850, 520, dashed=True); T(s, 860, 470, "what's going on today?", 8)
s.save("pcs-07-sample-detection.svg")

# kill chain vs ATT&CK
s = Svg(1000, 470)
T(s, 500, 26, "Two ways to describe what an attacker does", 12, bold=True)
T(s, 240, 60, "Lockheed Martin Cyber Kill Chain (ordered phases)", 10, bold=True)
K = ["reconnaissance", "weaponization", "delivery", "exploitation", "installation (persistence)", "command and control", "actions on objective"]
for i, t in enumerate(K):
    s.box(80, 75 + i * 52, 320, 40, [t], "bad")
    if i < 6:
        s.line(240, 115 + i * 52, 240, 127 + i * 52)
T(s, 740, 60, "MITRE ATT&CK tactics (less linear, more detailed)", 10, bold=True)
A = ["initial access", "execution", "persistence", "privilege escalation", "defense evasion", "credential access", "discovery", "lateral movement", "collection", "exfiltration", "impact"]
for i, t in enumerate(A):
    c, r = i % 2, i // 2
    s.box(530 + c * 215, 75 + r * 60, 200, 44, [t], "warn")
T(s, 740, 445, "each tactic lists concrete techniques (TTPs), with a cloud matrix", 9)
s.save("pcs-07-killchain.svg")

# OODA
s = Svg(1000, 430)
T(s, 500, 26, "The OODA loop during a response", 12, bold=True)
O = [(500, 110, ["observe", "logs, firewalls,", "metrics"], "core"),
     (780, 230, ["orient", "assets + threat intel", "(e.g. CISA alerts)"], "info"),
     (500, 350, ["decide", "offline, revoke,", "quarantine, rebuild"], "warn"),
     (220, 230, ["act", "rebuild from images,", "script SG/NACL lockdown"], "good")]
for x, y, t, r in O:
    s.box(x - 120, y - 45, 240, 90, t, r)
s.line(620, 130, 720, 185); s.line(720, 275, 620, 330); s.line(380, 330, 280, 275); s.line(280, 185, 380, 130)
T(s, 500, 232, "repeat quickly until resolved;", 10, bold=True)
T(s, 500, 250, "jot down lessons as you go", 10)
s.save("pcs-07-ooda.svg")

# toxic vs sanitized logs
s = Svg(1000, 330)
T(s, 500, 26, "Two kinds of administrative activity log", 12, bold=True)
s.box(40, 55, 440, 240, ["toxic logs (may hold secrets)", "SSH session logs with commands", "EC2 Run Command text", "kubectl exec commands", "read only in an incident or by a", "small monitored team; access", "notifies a second person"], "bad")
s.box(520, 55, 440, 240, ["sanitized logs (no secrets)", "cloud API or console actions", "Kubernetes console actions", "authn and authz successes", "and failures, every component", "the vast majority of logs"], "good")
s.save("pcs-07-toxic.svg")
