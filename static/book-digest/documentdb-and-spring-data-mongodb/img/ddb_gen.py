import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

# 1 cluster
s = Svg(1000, 440)
T(s, 500, 26, "A DocumentDB cluster: compute separate from storage", 12, bold=True)
s.box(60, 60, 220, 70, ["primary instance", "all writes"], "core")
s.box(390, 60, 220, 70, ["replica (AZ b)", "reads, failover"], "info")
s.box(720, 60, 220, 70, ["replica (AZ c)", "reads, failover"], "info")
s.frame(40, 200, 920, 190)
T(s, 500, 222, "cluster volume: six copies across three Availability Zones", 11, bold=True)
for i, az in enumerate(["AZ a", "AZ b", "AZ c"]):
    x = 80 + i * 300
    s.box(x, 245, 240, 60, [az + ": copy 1 and 2"], "good")
T(s, 500, 345, "a write is acknowledged once a majority of copies hold it (effectively w:3, j:true)", 10)
s.line(170, 130, 200, 245); T(s, 230, 180, "durable write", 9, bold=True)
s.line(280, 95, 390, 95); s.line(610, 95, 720, 95)
T(s, 335, 85, "write state", 9)
T(s, 335, 115, "not data", 9)
s.line(500, 245, 500, 130, dashed=True); s.line(830, 245, 830, 130, dashed=True)
T(s, 655, 190, "replicas read the same volume (lag usually < 100 ms)", 9)
s.save("ddb-01-cluster.svg")

# 2 read preference
s = Svg(1000, 380)
T(s, 500, 26, "Where a read goes (cluster endpoint, replicaSet=rs0)", 12, bold=True)
s.box(40, 150, 180, 70, ["Spring app", "MongoClient"], "plain")
s.box(560, 60, 220, 60, ["primary"], "core")
s.box(560, 260, 220, 60, ["replicas"], "info")
s.line(220, 175, 560, 90); T(s, 380, 105, "primary, primaryPreferred", 9, bold=True)
s.line(220, 195, 560, 290); T(s, 380, 275, "secondary, secondaryPreferred", 9, bold=True)
T(s, 880, 85, "read-after-write", 10, bold=True)
T(s, 880, 285, "eventually consistent", 10, bold=True)
T(s, 500, 360, "nearest: lowest latency, either; reader endpoint balances connections, not requests", 9)
s.save("ddb-01-read-preference.svg")

# 3 gaps
s = Svg(1000, 380)
T(s, 500, 26, "Same driver and wire protocol, a different engine", 12, bold=True)
s.box(40, 70, 260, 70, ["Spring Data MongoDB", "+ MongoDB Java driver"], "plain")
s.box(370, 70, 260, 70, ["MongoDB API", "3.6 / 4.0 / 5.0 / 8.0"], "core")
s.box(700, 70, 260, 70, ["AWS's own engine", "and storage"], "warn")
s.line(300, 105, 370, 105); s.line(630, 105, 700, 105)
s.box(40, 200, 920, 140, ["where it differs", "no implicit order; no causal consistency; retryable writes only from 8.0.2;", "plans and explain() differ; one index build per collection;", "some operators missing by version ($facet, $graphLookup from 8.0.2; no capped collections)"], "bad")
s.save("ddb-02-gaps.svg")

# 4 transaction
s = Svg(1000, 330)
T(s, 500, 26, "A DocumentDB transaction and its limits", 12, bold=True)
steps = [("startTransaction", "core"), ("debit Alice", "plain"), ("credit Bob", "plain"), ("commit", "good")]
for i, (t, r) in enumerate(steps):
    x = 40 + i * 240
    s.box(x, 70, 200, 60, [t], r)
    if i < 3:
        s.line(x + 200, 100, x + 240, 100)
s.box(40, 180, 440, 110, ["snapshot isolation", "majority write (4 of 6 copies)", "all or nothing"], "info")
s.box(520, 180, 440, 110, ["limits: 1 minute, < 32 MB log,", "no cursors, no new collections,", "no causal consistency"], "bad")
s.save("ddb-03-transaction.svg")

# 5 auth
s = Svg(1000, 360)
T(s, 500, 26, "Two ways for the app to authenticate", 12, bold=True)
s.box(40, 70, 260, 70, ["pod with", "IAM role"], "core")
s.box(370, 70, 260, 70, ["AWS STS", "temporary credentials"], "info")
s.box(700, 70, 260, 70, ["DocumentDB", "user in $external"], "good")
s.line(300, 105, 370, 105); s.line(630, 105, 700, 105)
T(s, 500, 165, "MONGODB-AWS: no password exists to leak", 10, bold=True)
s.box(40, 220, 260, 70, ["Secrets Manager", "(rotated)"], "warn")
s.box(370, 220, 260, 70, ["app reads", "password"], "plain")
s.box(700, 220, 260, 70, ["DocumentDB", "SCRAM-SHA-256 user"], "good")
s.line(300, 255, 370, 255); s.line(630, 255, 700, 255)
T(s, 500, 320, "either way: least-privilege role, TLS, audit_logs on", 10)
s.save("ddb-04-auth.svg")

# 6 working set
s = Svg(1000, 360)
T(s, 500, 26, "Instance memory and the cost of indexes", 12, bold=True)
s.box(40, 70, 160, 120, ["1/3 RAM", "DocumentDB", "services"], "plain")
s.box(200, 70, 320, 120, ["2/3 RAM: cache", "working set =", "hot data + indexes"], "good")
T(s, 280, 225, "watch BufferCacheHitRatio", 10, bold=True)
s.box(600, 70, 360, 60, ["insert one document"], "core")
for i in range(5):
    s.box(600 + i * 74, 170, 64, 40, ["idx"], "warn")
    s.line(780, 130, 632 + i * 74, 170)
T(s, 780, 245, "1 write + 1 per index: keep to 5 or fewer,", 10)
T(s, 780, 265, "on selective fields (<= ~1% share a value)", 10)
s.save("ddb-05-working-set.svg")

# 7 connect
s = Svg(1000, 360)
T(s, 500, 26, "From Spring Boot to the cluster", 12, bold=True)
s.box(30, 70, 250, 110, ["application.yaml", "spring.mongodb.uri", "spring.mongodb.ssl.bundle"], "plain")
s.box(360, 70, 250, 110, ["Boot auto-config", "MongoClient,", "MongoTemplate"], "core")
s.box(690, 70, 280, 110, ["cluster endpoint:27017", "tls=true, replicaSet=rs0,", "readPreference, retryWrites"], "good")
s.line(280, 125, 360, 125); s.line(610, 125, 690, 125)
s.box(30, 230, 250, 80, ["AWS CA bundle", "(global-bundle.pem)"], "info")
s.line(155, 230, 155, 180)
s.box(360, 230, 280, 80, ["you add: MongoTransactionManager,", "explicit index creation"], "warn")
s.line(500, 230, 500, 180)
s.save("ddb-06-connect.svg")
