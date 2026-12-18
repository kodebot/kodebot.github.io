import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 320)
T(s, 500, 28, "Microsegmentation in an ecommerce app (after Figure 12-1)", 12, bold=True)
s.box(30, 120, 180, 70, ["end users"], "plain")
s.box(290, 70, 220, 80, ["product search"], "core")
s.box(620, 70, 220, 80, ["product database"], "good")
s.box(290, 200, 220, 80, ["checkout"], "core")
s.box(620, 200, 220, 80, ["payment gateway"], "warn")
s.line(210, 145, 290, 115, arrow=True); s.line(510, 110, 620, 110, arrow=True)
s.line(210, 165, 290, 235, arrow=True); s.line(510, 240, 620, 240, arrow=True)
s.line(510, 135, 620, 215, dashed=True); T(s, 610, 175, "blocked: search has no reason to reach payment", 9, anchor="start")
s.save("cs-12-microseg.svg")

s = Svg(1000, 420)
T(s, 500, 28, "The OSI model and its IP equivalents (after Figure 12-2)", 12, bold=True)
L = [("7 Application", "HTTP, REST, DNS; URLs", "core"), ("6 Presentation", "no IP equivalent", "plain"), ("5 Session", "no IP equivalent", "plain"), ("4 Transport", "TCP, UDP; ports", "info"), ("3 Network", "IP addresses, routers", "info"), ("2 Data link", "Ethernet; MAC addresses", "warn"), ("1 Physical", "real or virtual interfaces", "warn")]
for i, (a, b, r) in enumerate(L):
    s.box(150, 50 + i * 50, 300, 42, [a], r); s.box(480, 50 + i * 50, 370, 42, [b], r)
s.save("cs-12-osi.svg")

s = Svg(1000, 260)
T(s, 500, 28, "Each layer wraps the data in its own header (after Figure 12-3)", 12, bold=True)
parts = [("Ethernet header", 160, "warn"), ("IP header", 150, "info"), ("TCP/UDP header", 170, "info"), ("application data", 300, "core")]
x = 50
for a, w, r in parts:
    s.box(x, 100, w, 70, [a], r); x += w + 10
T(s, 500, 215, "sending: DNS lookup, routing (next hop), ARP for the MAC, out via an interface or bridge", 10)
s.save("cs-12-headers.svg")

s = Svg(1000, 330)
T(s, 500, 28, "kube-proxy with iptables: service IP rewritten to a pod", 12, bold=True)
s.box(30, 120, 200, 80, ["packet to", "10.100.132.10:8080"], "info")
s.box(300, 110, 260, 100, ["KUBE-SERVICES", "-> KUBE-SVC-...", "random probability 0.5"], "core")
s.box(650, 60, 320, 80, ["KUBE-SEP-...: DNAT", "to 10.32.0.3:80"], "good")
s.box(650, 180, 320, 80, ["KUBE-SEP-...: DNAT", "to 10.32.0.4:80"], "good")
s.line(230, 160, 300, 160, arrow=True); s.line(560, 140, 650, 100, arrow=True); s.line(560, 180, 650, 220, arrow=True)
T(s, 500, 300, "rewritten on every node as pods change: 2,000 services x 10 pods = 20,000 extra rules per node", 10)
s.save("cs-12-kubeproxy.svg")

s = Svg(1000, 300)
T(s, 500, 28, "Cilium: eBPF programs and maps in the kernel", 12, bold=True)
st = [("intercept", "dest IP:port", "info"), ("eBPF map", "service -> pods", "core"), ("pick backend", "random, round-robin, Maglev", "warn"), ("rewrite", "dest pod IP:port", "good"), ("forward", "", "good")]
for i, (a, b, r) in enumerate(st):
    s.box(15 + i * 197, 90, 175, 90, [a, b] if b else [a], r)
    if i < 4: s.line(190 + i * 197, 135, 212 + i * 197, 135, arrow=True)
T(s, 500, 230, "no iptables rules, no trips to user space; cilium-dbg bpf lb list shows the map", 10)
s.save("cs-12-cilium.svg")

s = Svg(1000, 320)
T(s, 500, 28, "A network policy by labels, enforced by the CNI", 12, bold=True)
s.box(30, 70, 250, 80, ["pod access=true", "Cilium identity 45"], "good")
s.box(30, 190, 250, 80, ["any other pod"], "plain")
s.box(400, 120, 260, 100, ["policy access-nginx", "ingress to app=my-nginx", "(identity 123)"], "core")
s.box(760, 120, 210, 100, ["my-nginx pods"], "info")
s.line(280, 110, 400, 150, arrow=True); T(s, 340, 115, "ALLOW", 9)
s.line(280, 230, 400, 195, arrow=True, dashed=True); T(s, 340, 235, "DROP", 9)
s.line(660, 170, 760, 170, arrow=True)
T(s, 500, 300, "a CNI that does not support NetworkPolicy silently ignores it", 10)
s.save("cs-12-policy.svg")
