import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

# 6-1 encapsulation
s = Svg(1000, 330)
T(s, 500, 28, "Encapsulating IP packets between systems (Figure 6-1)", 12, bold=True)
s.box(30, 60, 300, 200, [""], "plain"); T(s, 180, 85, "host 1", 11, bold=True)
s.box(670, 60, 300, 200, [""], "plain"); T(s, 820, 85, "host 2", 11, bold=True)
s.box(60, 110, 240, 50, ["virtual machine A"], "core")
s.box(700, 110, 240, 50, ["virtual machine B"], "core")
s.box(360, 170, 280, 70, ["outer packet: host 1 to host 2", "inner packet: A to B"], "warn")
s.line(180, 160, 180, 205, arrow=False); s.line(180, 205, 360, 205)
s.line(640, 205, 820, 205, arrow=False); s.line(820, 205, 820, 160)
T(s, 500, 285, "A and B act as if on one switch or subnet, wherever they are; VXLAN, GRE, IP in IP", 10)
s.save("pcs-06-encapsulation.svg")

# 6-2 NAT
s = Svg(1000, 330)
T(s, 500, 28, "Network address translation in and out of a VPC (Figure 6-2)", 12, bold=True)
s.box(30, 90, 600, 45, ["DNAT: dest 198.51.100.15 port 443 changed to dest 10.0.0.10 port 443"], "core")
s.line(630, 112, 700, 112)
s.box(30, 190, 600, 45, ["SNAT: 10.0.0.11 source changed to 198.51.100.15 source"], "info")
s.line(700, 212, 630, 212)
s.box(700, 55, 270, 240, [""], "warn")
for i, t in enumerate(["system 10.0.0.10", "system 10.0.0.11", "system 10.0.0.12"]):
    s.box(730, 70 + i * 55, 210, 42, [t], "plain")
T(s, 835, 255, "VPC, public gateway", 9, bold=True); T(s, 835, 275, "198.51.100.15", 9)
T(s, 330, 290, "no DNAT rule: no way in. The security comes from the firewall's allowlist, not the translation", 9)
s.save("pcs-06-nat.svg")

# 6-3 sample app with network controls
s = Svg(1000, 640)
T(s, 500, 24, "Sample application with network controls (Figure 6-3)", 12, bold=True)
s.box(330, 45, 100, 38, ["user"], "plain")
s.box(560, 45, 150, 38, ["administrator"], "plain")
s.box(300, 110, 160, 45, ["WAF + anti-DDoS"], "bad")
s.line(380, 83, 380, 110); T(s, 410, 100, "HTTPS", 8, bold=True)
s.frame(20, 175, 900, 360, stroke="#1971c2"); T(s, 940, 350, "VPC", 10, bold=True)
s.frame(35, 190, 660, 130)
T(s, 120, 215, "DMZ subnet", 9, bold=True); T(s, 120, 232, "in: HTTPS, SSH", 8); T(s, 120, 247, "out: HTTPS to", 8); T(s, 120, 262, "proxy and app", 8)
s.box(230, 200, 230, 110, ["web servers", "SG DMZ: tcp/443 from", "anywhere, tcp/22", "from bastion"], "core")
s.box(490, 215, 190, 80, ["SSH/RDP bastion", "SG BH: tcp/22 only"], "warn")
s.line(380, 155, 380, 200); T(s, 410, 180, "HTTPS", 8, bold=True)
s.line(635, 83, 635, 215); T(s, 660, 150, "SSH", 8, bold=True)
s.line(490, 255, 460, 255); T(s, 475, 245, "SSH", 8)
s.frame(35, 340, 450, 180)
T(s, 120, 370, "App subnet", 9, bold=True); T(s, 120, 387, "in: HTTPS, SSH", 8); T(s, 120, 402, "out: HTTPS to", 8); T(s, 120, 417, "proxy", 8)
s.box(230, 355, 230, 120, ["application servers", "SG APP: tcp/443 from", "SG DMZ, tcp/22", "from bastion"], "core")
s.line(345, 310, 345, 355); T(s, 375, 335, "HTTPS", 8, bold=True)
s.line(540, 295, 440, 355); T(s, 500, 330, "SSH", 8)
s.frame(505, 340, 400, 180)
s.box(520, 380, 170, 80, ["egress proxy +", "data loss", "prevention"], "info")
T(s, 800, 380, "Egress subnet", 9, bold=True); T(s, 800, 397, "in: HTTPS from", 8); T(s, 800, 412, "DMZ and app", 8); T(s, 800, 427, "out: HTTPS to internet", 8)
s.line(460, 420, 520, 420, dashed=True); T(s, 490, 410, "out", 8)
s.line(440, 310, 560, 380, dashed=True); T(s, 520, 345, "out", 8)
s.line(605, 460, 605, 600, dashed=True); T(s, 640, 590, "outbound", 8)
s.box(260, 570, 200, 55, ["Database as a Service"], "warn")
s.line(345, 475, 345, 570); T(s, 250, 550, "DB/TLS to service endpoint", 8, bold=True)
s.save("pcs-06-sample-network.svg")

# 6-4 MITM
s = Svg(1000, 330)
T(s, 500, 28, "Man-in-the-middle attack (Figure 6-4)", 12, bold=True)
s.box(40, 60, 180, 70, ["system A"], "core")
s.box(780, 60, 180, 70, ["system B"], "core")
T(s, 500, 75, "expected traffic flow", 10, bold=True); s.line(240, 90, 760, 90, both=True, dashed=True)
s.box(300, 190, 400, 110, ["system M (run by an attacker)", "pretends to be B to A,", "and A to B"], "bad")
s.line(220, 120, 300, 230); T(s, 230, 175, "intercepted", 9, bold=True)
s.line(700, 230, 780, 120); T(s, 770, 175, "intercepted", 9, bold=True)
T(s, 500, 320, "TLS without certificate checking: A has an encrypted link, to M. Always verify the certificate.", 9)
s.save("pcs-06-mitm.svg")

# 6-5 container network controls
s = Svg(1000, 330)
T(s, 500, 28, "Sample container network controls (Figure 6-5)", 12, bold=True)
s.frame(160, 50, 820, 260, stroke="#1971c2"); T(s, 570, 300, "whole application trust boundary", 10, bold=True)
s.box(30, 80, 100, 40, ["user"], "plain"); s.box(20, 200, 130, 40, ["administrator"], "plain")
s.frame(190, 65, 260, 190); T(s, 320, 85, "DMZ trust", 10, bold=True)
s.box(205, 100, 230, 140, ["DMZ worker nodes", "(tainted: only web", "servers here)", "web  web"], "core")
s.line(130, 100, 205, 120); T(s, 165, 95, "HTTPS", 8, bold=True)
s.box(480, 70, 470, 190, [""], "warn"); T(s, 715, 92, "backend worker nodes", 10, bold=True)
s.line(715, 105, 715, 250, arrow=False, dashed=True)
T(s, 600, 120, "app trust boundary", 9, bold=True); T(s, 830, 120, "DB trust boundary", 9, bold=True)
for i in range(2):
    for j in range(2):
        s.box(520 + j * 90, 145 + i * 55, 70, 40, ["app"], "core")
        s.box(750 + j * 90, 145 + i * 55, 70, 40, ["DB"], "core")
s.save("pcs-06-containers.svg")

# priority
s = Svg(1000, 420)
T(s, 500, 28, "Network controls in Dotson's priority order", 12, bold=True)
P = [("1. diagram the application and its trust boundaries", "plain"),
     ("2. TLS inbound, and authenticated TLS between components that may cross a wire", "good"),
     ("3. perimeter, internal segmentation, secure admin access (bastion, VPN, provider tool)", "core"),
     ("4. WAF, RASP and/or IDS/IPS, if appropriate", "info"),
     ("5. DDoS protection, if your threat model needs it", "warn"),
     ("6. at least limited egress filtering; proxies for higher security", "warn"),
     ("then: recheck configurations regularly; review the logs", "bad")]
for i, (t, r) in enumerate(P):
    s.box(60 + i * 12, 50 + i * 50, 860 - i * 24, 42, [t], r)
T(s, 500, 405, "lock the ground-floor doors before barring the second-floor windows", 10)
s.save("pcs-06-priority.svg")
