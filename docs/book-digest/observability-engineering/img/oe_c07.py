import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 26, "Context propagation: between processes and within one", 12, bold=True)
s.frame(30, 50, 430, 240)
T(s, 245, 72, "service A (process)", 10, bold=True)
s.box(60, 90, 370, 55, ["span: checkout handler"], "core")
s.box(100, 175, 330, 55, ["child span in same scope"], "info")
s.line(245, 145, 245, 175)
T(s, 245, 260, "intraprocess: scope / thread-local / async context", 9)
s.frame(540, 50, 430, 240)
T(s, 755, 72, "service B (process)", 10, bold=True)
s.box(570, 120, 370, 60, ["extract context, start child span"], "good")
s.line(430, 117, 570, 150)
T(s, 500, 312, "interprocess: HTTP header traceparent (trace ID, parent span ID) + baggage", 10, bold=True)
s.save("oe-07-propagation.svg")

s = Svg(1000, 360)
T(s, 500, 26, "A streaming pipeline as linked traces", 12, bold=True)
stg = [("orders-api", "producer span", "core"), ("payment-svc", "process + produce", "info"),
       ("inventory-svc", "process + produce", "info"), ("shipping-svc", "process", "good")]
for i, (a, b, r) in enumerate(stg):
    x = 30 + i * 245
    s.box(x, 70, 210, 70, [a, b], r)
    if i < 3:
        s.line(x + 210, 105, x + 245, 105, dashed=True)
T(s, 500, 165, "dashed: span links via context in the message envelope (not parent-child)", 10)
s.box(30, 200, 940, 50, ["transaction ID hashed and propagated through every stage: pull the whole timeline"], "warn")
s.box(30, 280, 940, 50, ["metrics: processed_total / failed_total per stage; publish-to-process histogram + exemplars"], "plain")
s.save("oe-07-streaming.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Stateless Lambda tracing (figure 7-1, redrawn)", 12, bold=True)
s.frame(30, 50, 940, 230)
T(s, 500, 72, "Lambda execution environment", 10, bold=True)
s.box(60, 100, 380, 140, ["runtime layer", "function code +", "stateless SDK", "emits lightweight events"], "info")
s.box(560, 100, 380, 140, ["extension layer", "stateful SDK + Collector", "assembles events into spans"], "core")
s.line(440, 170, 560, 170)
s.box(600, 290, 300, 30, ["backend"], "good")
s.line(750, 240, 750, 290)
T(s, 250, 300, "short cold starts; shared Collector config", 10)
s.save("oe-07-serverless.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Layering signals: three questions", 12, bold=True)
rows = [("needs causality and full-request context?", "traces (glue at service boundaries)", "core"),
        ("needs cheap long-term storage or fast alerts?", "metrics (fewer dimensions, from spans)", "info"),
        ("rare versus common, or audited?", "logs or events (isolated pipelines for billing)", "good")]
for i, (q, a, r) in enumerate(rows):
    y = 60 + i * 75
    s.box(40, y, 420, 55, [q], "plain")
    s.box(540, y, 420, 55, [a], r)
    s.line(460, y + 27, 540, y + 27)
s.save("oe-07-layering.svg")

s = Svg(1000, 300)
T(s, 500, 26, "Agents for instrumentation: plan, then execute", 12, bold=True)
s.box(40, 70, 280, 110, ["planning mode", "specs, tickets, OTel docs", "-> schema + rules"], "core")
s.box(370, 70, 280, 110, ["execution mode", "small diffs, patterns,", "scripts that edit code"], "info")
s.box(700, 70, 260, 110, ["verify", "telemetry tests, diffs,", "code review"], "good")
s.line(320, 125, 370, 125); s.line(650, 125, 700, 125)
s.box(200, 220, 600, 50, ["shared, versioned, tested agent rules"], "warn")
s.save("oe-07-agent-modes.svg")
