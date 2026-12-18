import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

# Figures 1-1 to 1-5: the steps
s = Svg(1000, 300)
T(s, 500, 28, "Drawing the application diagram, step by step (Figures 1-1 to 1-5)", 12, bold=True)
steps = [("1. roles", "user and", "administrator"), ("2. first component", "what the user talks to;", "label the line"),
         ("3. components behind", "mark data stores", "and their data"), ("4. admin access", "portal, APIs,", "OS, app"),
         ("5. trust boundaries", "dotted lines; shrink", "them (zero trust)")]
for i, (a, b, c) in enumerate(steps):
    x = 20 + i * 196
    s.box(x, 70, 176, 150, [a, b, c], ["plain", "info", "core", "warn", "bad"][i])
    if i < 4: s.line(x + 176, 145, x + 196, 145)
T(s, 500, 260, "6. a boundary around the whole application, admins inside, users outside (Figure 1-6)", 10)
s.save("pcs-01-diagram-steps.svg")

# Figure 1-6
s = Svg(1000, 470)
T(s, 500, 28, "Whole application trust boundary (Figure 1-6)", 12, bold=True)
s.frame(140, 50, 840, 390, stroke="#1971c2")
T(s, 960, 425, "whole application trust boundary", 10, bold=True, anchor="end")
s.box(20, 150, 100, 50, ["user"], "plain")
s.box(20, 330, 120, 50, ["administrator"], "plain")
for x, t, b in [(250, "DMZ trust", "web servers"), (500, "App trust", "application servers"), (740, "DB trust", "database servers")]:
    s.frame(x - 20, 90, 210 if x < 740 else 230, 150)
    T(s, x + 85 if x < 740 else x + 95, 80, t, 10, bold=True)
    s.box(x, 130, 170, 60, [b], "core")
s.box(760, 200, 190, 30, ["customer data"], "warn")
s.line(120, 170, 250, 160); T(s, 185, 155, "HTTPS", 9, bold=True)
s.line(420, 160, 500, 160); T(s, 460, 150, "HTTPS", 9, bold=True)
s.line(670, 160, 740, 160); T(s, 705, 150, "DB", 9, bold=True)
s.line(140, 345, 300, 190); T(s, 200, 260, "SSH", 9, bold=True)
s.line(140, 350, 560, 190); T(s, 400, 250, "SSH", 9, bold=True)
s.line(140, 360, 790, 230); T(s, 620, 300, "SSH, DB", 9, bold=True)
T(s, 560, 465, "focus first where a line crosses a trust boundary", 10)
s.save("pcs-01-trust-boundaries.svg")

def grid(name, title, rows, cols, owner, foot, legend):
    s = Svg(1000, 110 + len(rows) * 42 + 60)
    T(s, 500, 28, title, 12, bold=True)
    for j, c in enumerate(cols):
        x = 30 + j * 240
        T(s, x + 110, 62, c, 10, bold=True)
        for i, r in enumerate(rows):
            role = {"c": "warn", "p": "core", "s": "info"}[owner[j][i]]
            s.box(x, 78 + i * 42, 220, 34, [r], role)
        if foot: T(s, x + 110, 78 + len(rows) * 42 + 18, foot[j], 10, bold=True)
    T(s, 500, 78 + len(rows) * 42 + 48, legend, 9)
    s.save(name)

grid("pcs-01-pizza.svg", "Pizza as a Service (Figure 1-7; after Albert Barron, 2014)",
     ["eating", "dining table", "soda", "oven", "toppings", "cheese", "tomato sauce", "pizza dough"],
     ["on-premises", "IaaS", "PaaS", "SaaS"],
     ["cccccccc", "ccccpppp", "cccppppp", "cppppppp"],
     ["make at home", "take and bake", "pizza delivery", "dining out"],
     "yellow: consumer responsibility    blue: provider responsibility")
grid("pcs-01-shared-responsibility.svg", "Cloud shared responsibility model (Figure 1-8)",
     ["data access security", "application security", "middleware security", "operating system security", "network security", "virtualized infra security", "physical infra security"],
     ["on-premises", "IaaS", "PaaS", "SaaS"],
     ["ccccccc", "ccccspp", "ccspppp", "cpppppp"], None,
     "yellow: consumer    blue: provider    teal: shared")

# risk
s = Svg(1000, 400)
T(s, 500, 28, "Risk = likelihood combined with impact, then one of four responses", 12, bold=True)
s.box(40, 60, 190, 120, ["likely, low impact", "medium"], "warn")
s.box(240, 60, 190, 120, ["likely, high impact", "e.g. password 1234", "losing customer files"], "bad")
s.box(40, 190, 190, 120, ["unlikely, low impact", "low"], "good")
s.box(240, 190, 190, 120, ["unlikely, high impact", "e.g. asteroid hits two", "regions: may be low"], "warn")
T(s, 235, 335, "impact increases to the right", 9); T(s, 235, 355, "likelihood increases upwards", 9)
R = [("avoid", "turn the system off; lose its benefits too"), ("mitigate", "lower likelihood or impact (store less data)"),
     ("transfer", "pay someone else, e.g. the cloud provider"), ("accept", "write it down; stakeholders agree")]
for i, (a, b) in enumerate(R):
    s.box(500, 60 + i * 65, 460, 55, [a, b], ["bad", "core", "info", "warn"][i])
T(s, 730, 345, "never: unknown risks, or accepting without weighing and buy-in", 9)
T(s, 730, 365, "keep a risk list: risk, action taken, approvals", 9)
s.save("pcs-01-risk.svg")

# defence in depth probability
s = Svg(1000, 300)
T(s, 500, 28, "Defence in depth: independent layers multiply (the book's example)", 12, bold=True)
s.box(40, 80, 220, 120, ["attack", "100 tries"], "bad")
s.box(320, 80, 220, 120, ["control A", "95% effective", "5 get through"], "core")
s.box(600, 80, 220, 120, ["control B", "95% effective", "0.25 get through"], "core")
s.line(260, 140, 320, 140); s.line(540, 140, 600, 140); s.line(820, 140, 900, 140)
T(s, 930, 145, "99.75%", 11, bold=True)
T(s, 500, 240, "ask of every control: what if this fails? Diminishing returns past a few layers in one area.", 10)
T(s, 500, 262, "layers must be independent: one inventory gap that blinds several tools is a single failure", 9)
s.save("pcs-01-defence-in-depth.svg")
