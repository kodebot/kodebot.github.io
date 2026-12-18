import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

# Figure 2-1
s = Svg(1000, 470)
T(s, 500, 28, "Sample application with data assets (Figure 2-1)", 12, bold=True)
s.frame(140, 50, 840, 390, stroke="#1971c2")
T(s, 960, 425, "whole application trust boundary", 10, bold=True, anchor="end")
s.box(20, 160, 100, 50, ["user"], "plain")
s.box(20, 330, 120, 50, ["administrator"], "plain")
B = [(240, "DMZ trust", ["web servers", "logs,", "TLS private key"]), (490, "App trust", ["application servers", "database password,", "password hashes"]), (740, "DB trust", ["database servers", "customer data"])]
for x, t, lines in B:
    s.frame(x - 20, 90, 230, 170)
    T(s, x + 95, 80, t, 10, bold=True)
    s.box(x, 115, 190, 120, lines, "core")
s.line(120, 185, 240, 180); T(s, 180, 165, "HTTPS", 9, bold=True)
s.line(430, 175, 490, 175); T(s, 460, 150, "HTTPS", 9, bold=True)
s.line(680, 175, 740, 175); T(s, 710, 150, "DB/TLS", 9, bold=True)
s.line(140, 345, 300, 235); T(s, 205, 280, "SSH", 9, bold=True)
s.line(140, 350, 560, 235); T(s, 400, 280, "SSH", 9, bold=True)
s.line(140, 360, 800, 235); T(s, 640, 315, "SSH", 9, bold=True)
T(s, 560, 465, "the non-obvious assets: logs, TLS key, password hashes, database credentials", 10)
s.save("pcs-02-data-assets.svg")

# CIA
s = Svg(1000, 260)
T(s, 500, 28, "What an attacker wants, by CIA property", 12, bold=True)
C = [("confidentiality", "steal the data", "to sell it or embarrass you", "core"),
     ("integrity", "change the data", "e.g. alter a bank balance", "warn"),
     ("availability", "take you offline", "for fun, profit or ransomware", "bad")]
for i, (a, b, c, r) in enumerate(C):
    s.box(40 + i * 320, 60, 280, 130, [a, b, c], r)
T(s, 500, 230, "ransomware breaches integrity and availability: unauthorised changes make data unusable", 10)
s.save("pcs-02-cia.svg")

# envelope encryption
s = Svg(1000, 430)
T(s, 500, 28, "Two levels of keys: the KEK wraps the DEKs", 12, bold=True)
s.box(40, 70, 260, 140, ["key management service", "(HSM behind it)", "holds the KEK;", "it never leaves"], "info")
s.box(380, 70, 260, 140, ["your service", "unwraps a DEK when needed,", "uses it in memory,", "never writes it, then forgets"], "core")
s.box(720, 70, 240, 140, ["storage", "encrypted data", "+ wrapped DEK", "stored side by side"], "warn")
s.line(380, 110, 300, 110); T(s, 340, 100, "wrapped DEK", 9)
s.line(300, 170, 380, 170); T(s, 340, 190, "plain DEK", 9)
s.line(640, 140, 720, 140, both=True); T(s, 680, 130, "read/write", 9)
T(s, 500, 250, "Realtor analogy", 11, bold=True)
A = [("house key", "DEK"), ("key box on the door", "wrapped DEK"), ("box code", "KEK"), ("realtor service", "KMS")]
for i, (a, b) in enumerate(A):
    s.box(40 + i * 235, 275, 215, 70, [a, b], "plain")
T(s, 500, 380, "the hammer on the box = brute force or a dictionary attack on the key or password", 10)
T(s, 500, 400, "correct algorithm and implementation: longer than the expected lifetime of the universe", 9)
s.save("pcs-02-envelope.svg")

# encryption layers
s = Svg(1000, 430)
T(s, 500, 28, "Where you encrypt decides who only sees a bag of bits", 12, bold=True)
L = [("application-level", "blocks: database and storage admins/attackers", "cost: no DB search, sort, reports", "good"),
     ("platform-level (database)", "blocks: storage layer admins/attackers", "cost: no compression/dedup, maybe slower", "core"),
     ("disk-level (storage)", "blocks: stolen disks or tapes", "cost: little; usually done for you", "warn")]
for i, (a, b, c, r) in enumerate(L):
    s.box(80, 60 + i * 105, 620, 90, [a, b, c], r)
s.line(760, 330, 760, 70); T(s, 860, 200, "closer to the top:", 10, bold=True); T(s, 860, 220, "more attacks blocked,", 9); T(s, 860, 238, "more work for you", 9)
T(s, 500, 400, "still exposed at every layer: anyone who gets in at the layer that decrypts, or above", 10)
s.save("pcs-02-encryption-layers.svg")

# crypto erasure
s = Svg(1000, 340)
T(s, 500, 28, "Cryptographic erasure", 12, bold=True)
s.box(380, 60, 240, 60, ["KEK in the KMS"], "info")
for i in range(3):
    s.box(80 + i * 300, 190, 240, 70, ["wrapped DEK " + str(i + 1), "+ encrypted object"], "core")
    s.line(500, 120, 200 + i * 300, 190)
T(s, 500, 290, "revoke or wipe the KEK: every DEK it wrapped is useless, wherever it is", 10)
T(s, 500, 312, "wipe one 256-bit wrapped DEK: that one multiterabyte object is unrecoverable", 10)
s.save("pcs-02-crypto-erasure.svg")
