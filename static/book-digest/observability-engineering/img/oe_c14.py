import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 320)
T(s, 500, 26, "A part: rows sorted by (ServiceName, Timestamp), stored in granules (figure 14-1)", 12, bold=True)
s.box(40, 60, 220, 200, ["sparse index", "g0: api, 10:00", "g1: api, 10:07", "g2: nginx, 09:58", "g3: nginx, 10:05"], "core")
for i, (a, r) in enumerate([("granule 0: ~8,192 rows (api)", "info"), ("granule 1: ~8,192 rows (api)", "info"),
                            ("granule 2: ~8,192 rows (nginx)", "good"), ("granule 3: ~8,192 rows (nginx)", "good")]):
    s.box(330, 60 + i * 52, 620, 44, [a], r)
    s.line(260, 100 + i * 40, 330, 82 + i * 52)
T(s, 500, 300, "one index entry per granule, small enough for memory (values illustrative)", 10)
s.save("oe-14-granules.svg")

s = Svg(1000, 300)
T(s, 500, 26, "How a query narrows the data it reads", 12, bold=True)
st = [("partitions", "by day", "plain"), ("parts", "min/max key", "info"), ("granules", "sparse index", "info"),
      ("filter columns", "exact rows", "core"), ("output column", "lazy read", "good")]
for i, (a, b, r) in enumerate(st):
    w = 180 - i * 12
    x = 30 + i * 195
    s.box(x, 80, w, 80, [a, b], r)
    if i < 4:
        s.line(x + w, 120, x + 195, 120)
T(s, 500, 210, "unqueried columns are never read; Message is read only for matched offsets", 10)
s.save("oe-14-pruning.svg")

s = Svg(1000, 320)
T(s, 500, 26, "ASOF JOIN: failure -> next ContainerReady (same container)", 12, bold=True)
s.line(60, 160, 940, 160)
s.box(60, 70, 230, 60, ["nginx exited", "10:00:00"], "bad")
s.box(640, 70, 260, 60, ["nginx ContainerReady", "10:16:01"], "good")
s.line(290, 100, 640, 100)
T(s, 465, 90, "961 s", 10, bold=True)
s.box(60, 200, 230, 60, ["apiserver exited"], "bad")
s.box(640, 200, 260, 60, ["apiserver ContainerReady"], "good")
s.line(290, 230, 640, 230)
T(s, 465, 220, "nearest later event", 10)
T(s, 500, 300, "links made at query time, not at ingest", 10)
s.save("oe-14-asof.svg")

s = Svg(1000, 320)
T(s, 500, 26, "MinMax skip index: WHERE Duration > 2000 ms (figure 14-2)", 12, bold=True)
for i, (mn, mx, skip) in enumerate([(3, 850, True), (12, 4100, False), (5, 900, True), (40, 2600, False), (8, 1200, True)]):
    s.box(40 + i * 190, 80, 170, 90, ["granule %d" % i, "min %d" % mn, "max %d" % mx], "plain" if skip else "warn")
    T(s, 125 + i * 190, 195, "skip" if skip else "read", 10, bold=True)
T(s, 500, 260, "one comparison per granule avoids scanning thousands of rows (values illustrative)", 10)
s.save("oe-14-minmax.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Materialised views on insert (figure 14-3)", 12, bold=True)
s.box(40, 150, 200, 60, ["logs_null", "(entry point)"], "plain")
s.box(360, 60, 240, 60, ["all_logs"], "info")
s.box(360, 240, 240, 60, ["error_logs"], "bad")
s.box(720, 240, 240, 60, ["error_aggregates"], "core")
s.line(240, 170, 360, 90); s.line(240, 190, 360, 270); s.line(600, 270, 720, 270)
T(s, 300, 115, "MV: copy all", 9); T(s, 300, 245, "MV: errors only", 9); T(s, 660, 255, "chained MV", 9)
T(s, 840, 330, "fast, cheap alerting queries", 9)
s.save("oe-14-mv-chain.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Merge table: query split tables as one (figure 14-4)", 12, bold=True)
s.box(40, 135, 200, 60, ["logs_null"], "plain")
s.box(360, 60, 260, 60, ["non_error_logs"], "info")
s.box(360, 210, 260, 60, ["error_logs"], "bad")
s.box(740, 135, 220, 60, ["merge(...) view"], "good")
s.line(240, 155, 360, 90); s.line(240, 175, 360, 240)
s.line(620, 90, 740, 155); s.line(620, 240, 740, 175)
s.save("oe-14-merge-table.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Storage tiers by access frequency (figure 14-5)", 12, bold=True)
for i, (a, b, r) in enumerate([("NVMe SSD", "hot: most queries", "bad"), ("spinning disk", "warm", "warn"), ("object storage", "cold, cheapest", "info")]):
    s.box(40 + i * 320, 90, 280, 90, [a, b], r)
    if i < 2:
        s.line(320 + i * 320, 135, 360 + i * 320, 135)
T(s, 500, 230, "TTL moves data by age or disk fill; queries stay the same", 10)
s.save("oe-14-tiers.svg")

s = Svg(1000, 520)
T(s, 500, 26, "ReplicatedMergeTree: parts and the Keeper log (figures 14-6 to 14-12)", 12, bold=True)
hdr = ["step", "Node 1", "Node 2", "Node 3", "Keeper log"]
xs = [40, 140, 340, 540, 740]; ws = [90, 190, 190, 190, 220]
for x, w, h in zip(xs, ws, hdr):
    s.box(x, 50, w, 36, [h], "core")
rows = [("1", "A, B", "", "", "+A, +B"), ("2", "A, B", "A", "", ""), ("3", "A, B", "A", "A, B", ""),
        ("4", "A, B", "A", "C", "+merge(A,B)=C"), ("5", "A, B", "A, B", "C", ""), ("6", "C", "C", "C", "")]
for i, r in enumerate(rows):
    for x, w, v in zip(xs, ws, r):
        role = "good" if v == "C" else ("info" if v and x not in (40, 740) else "plain")
        s.box(x, 92 + i * 62, w, 54, [v], role)
s.save("oe-14-replication.svg")

s = Svg(1000, 340)
T(s, 500, 26, "Two shards behind a Distributed table (figures 14-13, 14-14)", 12, bold=True)
s.box(330, 50, 340, 60, ["Distributed table", "routes by sharding key"], "core")
s.box(80, 190, 340, 80, ["shard 1 (node 1)", "local MergeTree"], "info")
s.box(580, 190, 340, 80, ["shard 2 (node 2)", "local MergeTree"], "info")
s.line(450, 110, 250, 190, both=True); s.line(550, 110, 750, 190, both=True)
T(s, 500, 310, "writes: one shard per row; reads: fan out, aggregate locally, merge at the initiator", 10)
s.save("oe-14-shards.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Single-region cluster (figure 14-15)", 12, bold=True)
s.box(380, 50, 240, 50, ["load balancer (writes)"], "plain")
s.box(120, 150, 300, 70, ["ClickHouse node 1", "ReplicatedMergeTree"], "info")
s.box(580, 150, 300, 70, ["ClickHouse node 2", "ReplicatedMergeTree"], "info")
s.line(450, 100, 270, 150); s.line(550, 100, 730, 150)
s.line(420, 185, 580, 185, both=True)
T(s, 500, 175, "replicate", 9)
for i in range(3):
    s.box(240 + i * 180, 270, 150, 50, ["Keeper %d" % (i + 1)], "warn")
s.line(270, 220, 315, 270); s.line(730, 220, 675, 270)
s.save("oe-14-single-region.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Multiregion cluster (figure 14-16)", 12, bold=True)
s.box(300, 50, 400, 60, ["Distributed table", "sharding key = Region"], "core")
for i, reg in enumerate(["region A", "region B", "region C"]):
    x = 40 + i * 320
    s.frame(x, 160, 280, 150)
    T(s, x + 140, 180, reg, 10, bold=True)
    s.box(x + 20, 195, 115, 50, ["replica"], "info"); s.box(x + 145, 195, 115, 50, ["replica"], "info")
    T(s, x + 140, 285, "local ingest", 9)
    s.line(500, 110, x + 140, 160)
s.save("oe-14-multi-region.svg")

s = Svg(1000, 360)
T(s, 500, 26, "HyperDX search view (figure 14-17, schematic)", 12, bold=True)
s.box(40, 50, 920, 40, ["search: ServiceName:nginx and Message:exited*      | last 1h"], "plain")
s.box(40, 100, 200, 220, ["facets", "service", "severity", "status"], "info")
s.box(260, 100, 700, 70, ["event histogram over time"], "core")
for i in range(3):
    s.box(260, 180 + i * 46, 700, 40, ["log / span row %d" % (i + 1)], "plain")
s.save("oe-14-hyperdx.svg")
