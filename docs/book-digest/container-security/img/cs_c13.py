import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 28, "An X.509 certificate (after Figure 13-1)", 12, bold=True)
s.box(300, 55, 400, 240, [""], "core"); T(s, 500, 80, "certificate", 11, bold=True)
for i, (a, r) in enumerate([("subject name (Subject Alternative Names)", "info"), ("subject's public key", "good"), ("issuer: the CA that signed it", "warn"), ("validity: expiry date and time", "plain")]):
    s.box(320, 95 + i * 48, 360, 40, [a], r)
s.box(760, 150, 200, 70, ["private key", "kept by the owner"], "bad")
s.line(760, 185, 680, 165, arrow=True, dashed=True); T(s, 735, 140, "derives", 9)
s.save("cs-13-certificate.svg")

s = Svg(1000, 520)
T(s, 500, 28, "Two uses of a key pair (after Figures 13-2 and 13-3)", 12, bold=True)
T(s, 500, 70, "encryption: anyone encrypts with the public key, only the private key decrypts", 10)
s.box(30, 90, 200, 70, ["message"], "plain"); s.box(290, 90, 200, 70, ["encrypt with", "public key"], "good")
s.box(550, 90, 160, 70, ["ciphertext"], "warn"); s.box(770, 90, 200, 70, ["decrypt with", "private key"], "bad")
for x in (230, 490, 710): s.line(x, 125, x + 60, 125, arrow=True)
T(s, 500, 290, "signing: the owner signs with the private key, anyone verifies with the public key", 10)
s.box(30, 310, 200, 70, ["message"], "plain"); s.box(290, 310, 200, 70, ["sign with", "private key"], "bad")
s.box(550, 310, 160, 70, ["message +", "signature"], "warn"); s.box(770, 310, 200, 70, ["verify with", "public key"], "good")
for x in (230, 490, 710): s.line(x, 345, x + 60, 345, arrow=True)
s.save("cs-13-keypair.svg")

s = Svg(1000, 300)
T(s, 500, 28, "A certificate chain ends in a self-signed root (after Figure 13-4)", 12, bold=True)
s.box(30, 90, 250, 90, ["Ann's certificate", "signed by Bob"], "info")
s.box(375, 90, 250, 90, ["Bob's certificate", "signed by Carol"], "warn")
s.box(720, 90, 250, 90, ["Carol's certificate", "self-signed (root CA)"], "good")
s.line(280, 135, 375, 135, arrow=True); s.line(625, 135, 720, 135, arrow=True)
T(s, 500, 230, "browsers trust a set of root CAs; private systems (Kubernetes, etcd) can use their own CAs", 10)
s.save("cs-13-chain.svg")

s = Svg(1000, 620)
T(s, 500, 28, "A TLS handshake with client certificates (after Figure 13-5, simplified, TLS 1.2 style)", 12, bold=True)
T(s, 330, 62, "client", 11, bold=True); T(s, 670, 62, "server", 11, bold=True)
s.line(330, 72, 330, 600); s.line(670, 72, 670, 600)
msgs = [("SYN", 1), ("ACK", -1), ("HELLO <server name>", 1), ("HELLO", -1), ("<server certificate>", -1), ("HELLO DONE", -1), ("<client certificate>", 1), ("pre-master secret (encrypted with server key)", 1), ("change cipher <session key>", 1), ("FINISHED", 1), ("FINISHED", -1), ("symmetric encryption: application data", 0)]
for i, (m, d) in enumerate(msgs):
    y = 95 + i * 42
    if d == 1: s.line(330, y, 670, y, arrow=True)
    elif d == -1: s.line(670, y, 330, y, arrow=True)
    else: s.line(330, y, 670, y, both=True)
    T(s, 500, y - 6, m, 10)
notes = [(4, "verify server certificate", 320, "end"), (6, "verify client certificate", 680, "start"), (7, "generate pre-master secret", 320, "end"), (8, "derive session key", 320, "end"), (8, "derive session key", 680, "start")]
for i, t, x, a in notes: T(s, x, 95 + i * 42 - 6, t, 10, anchor=a)
T(s, 150, 117, "TCP", 9); T(s, 150, 300, "TLS handshake", 9)
s.save("cs-13-tls.svg")

s = Svg(1000, 360)
T(s, 500, 28, "SPIRE issues workload identities (SVIDs)", 12, bold=True)
s.box(30, 80, 200, 90, ["workload (pod)"], "info")
s.box(380, 80, 240, 90, ["SPIRE agent (node)", "Workload API socket"], "core")
s.box(760, 80, 210, 90, ["SPIRE server", "(acts as the CA)"], "good")
s.line(230, 110, 380, 110, arrow=True); T(s, 305, 102, "1 request", 9)
s.line(500, 170, 500, 230, arrow=True); s.box(380, 230, 240, 70, ["2 attest: pid, cgroups,", "Kubernetes API metadata"], "warn")
s.line(620, 110, 760, 110, arrow=True); T(s, 690, 102, "3 key pair + CSR", 9)
s.line(760, 150, 620, 150, arrow=True); T(s, 690, 168, "4 SVID (X.509)", 9)
s.line(380, 150, 230, 150, arrow=True); T(s, 305, 168, "5 cert + private key", 9)
T(s, 500, 335, "the workload (or a service mesh for it) uses them for TLS or mTLS; rotated automatically", 10)
s.save("cs-13-spire.svg")

s = Svg(1000, 320)
T(s, 500, 28, "Ingress TLS options", 12, bold=True)
opts = [("terminate at ingress", "plain HTTP inside", "(WireGuard/IPSec still protects it)", "warn"), ("TLS passthrough", "TLS reaches the container", "or its mesh proxy (multitenant)", "good"), ("terminate + re-encrypt", "mTLS from ingress", "to containers", "good")]
for i, (a, b, c, r) in enumerate(opts):
    s.box(30 + i * 320, 70, 290, 130, [a, b, c], r)
T(s, 500, 250, "egress: deny by default, egress policies or Security Groups; egress gateway gives a predictable source IP", 10)
s.save("cs-13-ingress.svg")
