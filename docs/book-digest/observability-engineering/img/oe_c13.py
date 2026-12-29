import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

def table(s, x, y, cols, rows, cw, rh=34, roles=None):
    for j, c in enumerate(cols):
        s.box(x + j * cw, y, cw, rh, [c], "core")
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            s.box(x + j * cw, y + (i + 1) * rh, cw, rh, [v], (roles[i] if roles else "plain"))

s = Svg(1000, 330)
T(s, 500, 26, "A TSDB: few tags, values bucketed by time (figure 13-1; values illustrative)", 12, bold=True)
table(s, 80, 60, ["series (tags)", "10:00", "10:01", "10:02"],
      [["GET 200", "1,204", "1,187", "1,250"], ["GET 500", "3", "9", "2"], ["POST 200", "310", "298", "305"], ["POST 500", "1", "0", "4"]], 210)
T(s, 500, 300, "creating a series is costly; appending a number to it is cheap", 10)
s.save("oe-13-tsdb.svg")

s = Svg(1000, 360)
T(s, 500, 26, "Add a userid tag: one series per user (figure 13-2)", 12, bold=True)
table(s, 80, 60, ["series (tags)", "10:00", "10:01", "10:02"],
      [["GET 200 user=1", "1", "", ""], ["GET 200 user=2", "", "1", ""], ["GET 200 user=3", "1", "", ""],
       ["... millions", "", "", "1"]], 210, roles=["warn", "warn", "warn", "bad"])
T(s, 500, 260, "each row gets one value and then stays empty:", 10)
T(s, 500, 280, "row creation grows linearly with events (cardinality explosion)", 10, bold=True)
s.save("oe-13-tsdb-explosion.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Row store: contiguous rows sharded into tablets (figure 13-3)", 12, bold=True)
for k in range(3):
    x = 40 + k * 320
    s.frame(x, 55, 290, 190)
    T(s, x + 145, 75, "tablet %d (key range)" % (k + 1), 10, bold=True)
    for i in range(4):
        s.box(x + 15, 90 + i * 37, 260, 30, ["row: ts | trace | f1 | f2 ..."], "info")
T(s, 500, 280, "one row = one tablet read; one field = read whole rows", 10)
s.save("oe-13-row-store.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Column store: each column in its own file (figure 13-4)", 12, bold=True)
for k, c in enumerate(["id", "timestamp", "trace_id", "field1", "field2"]):
    x = 40 + k * 190
    s.box(x, 60, 170, 40, [c], "core")
    for i in range(4):
        s.box(x, 105 + i * 32, 170, 28, ["%s[%d]" % (c, i)], "plain")
s.frame(30, 165, 940, 36)
T(s, 500, 260, "one column = one file; one full row = touch every column file", 10)
s.save("oe-13-column-store.svg")

s = Svg(1000, 340)
T(s, 500, 26, "Segments overlapping the query window are read (figure 13-5)", 12, bold=True)
s.line(40, 280, 960, 280)
T(s, 940, 300, "time", 9)
s.frame(380, 50, 330, 240)
T(s, 545, 70, "query window", 10, bold=True)
segs = [(60, 260, 90, "skip"), (230, 430, 130, "read"), (420, 620, 170, "read"), (600, 760, 210, "read"), (780, 940, 250, "skip")]
for a, b, y, v in segs:
    s.box(a, y - 25, b - a, 30, ["segment: " + v], "good" if v == "read" else "plain")
s.save("oe-13-segments.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Query flow in Retriever", 12, bold=True)
st = [("1. segments", "overlapping time", "info"), ("2-3. scan", "only needed columns", "info"),
      ("4. aggregate", "per segment", "core"), ("5. merge", "per group", "core"), ("6. top K", "sort, limit", "good")]
for i, (a, b, r) in enumerate(st):
    s.box(30 + i * 192, 90, 170, 80, [a, b], r)
    if i < 4:
        s.line(200 + i * 192, 130, 222 + i * 192, 130)
T(s, 500, 220, "rows processed one at a time and discarded; no dimension privileged except time and service", 10)
s.save("oe-13-query-flow.svg")

s = Svg(1000, 340)
T(s, 500, 26, "MapReduce on serverless, with RPC impatience", 12, bold=True)
s.box(400, 50, 200, 50, ["query"], "plain")
for i in range(5):
    r = "warn" if i == 4 else "info"
    s.box(40 + i * 190, 140, 160, 55, ["Lambda mapper", "slow tail" if i == 4 else "segments"], r)
    s.line(500, 100, 120 + i * 190, 140)
s.box(800, 215, 160, 45, ["retry in parallel"], "good")
s.line(880, 195, 880, 215)
s.box(300, 280, 400, 45, ["merges -> reducer: first answer wins"], "core")
for i in range(4):
    s.line(120 + i * 190, 195, 360 + i * 60, 280)
s.line(800, 245, 700, 295)
s.save("oe-13-impatience.svg")

s = Svg(1000, 380)
T(s, 500, 26, "The life of a wide event (figure 13-6, redrawn)", 12, bold=True)
s.box(30, 150, 170, 70, ["stateless", "receivers"], "plain")
s.frame(260, 60, 250, 260)
T(s, 385, 80, "Kafka (replicated)", 10, bold=True)
for i in range(3):
    s.box(285, 100 + i * 70, 200, 50, ["partition %d" % i], "info")
s.box(580, 100, 180, 50, ["indexer A"], "core")
s.box(580, 170, 180, 50, ["indexer A' (peer)"], "core")
s.box(580, 240, 180, 50, ["indexer B"], "core")
s.box(820, 150, 150, 70, ["S3", "segments"], "good")
s.line(200, 185, 285, 125); s.line(200, 185, 285, 195); s.line(200, 185, 285, 265)
s.line(485, 125, 580, 125); s.line(485, 125, 580, 195); s.line(485, 195, 580, 265)
s.line(760, 125, 820, 175); s.line(760, 265, 820, 200)
T(s, 500, 350, "deterministic indexers: identical output; one uploads, the peer spot-checks; restart from offset", 9)
s.save("oe-13-kafka.svg")
