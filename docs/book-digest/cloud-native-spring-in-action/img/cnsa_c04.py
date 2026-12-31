import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 400)
T(s, 500, 26, "A release is one build plus per-environment configuration (after figure 4.1)", 12, bold=True)
s.box(380, 50, 240, 60, ["one build: immutable JAR"], "core")
envs = [("test", "info"), ("staging", "warn"), ("production", "good")]
for i, (e, r) in enumerate(envs):
    y = 150 + i * 75
    s.box(40, y, 220, 55, [e + " config"], "plain")
    s.box(720, y, 240, 55, ["release for " + e], r)
    s.line(260, y + 27, 720, y + 27)
    s.line(500, 110, 720, y + 10)
T(s, 500, 385, "change configuration from outside; never rebuild per environment", 10)
s.save("cnsa-04-release.svg")

s = Svg(1000, 380)
T(s, 500, 26, "The Spring Environment: properties and profiles, three ways in (after figures 4.2 and 4.3)", 12, bold=True)
s.nest(30, 60, 450, 260, "Environment abstraction", role="core")
s.box(60, 110, 180, 120, ["properties", "key/value pairs", "from any source"], "info")
s.box(270, 110, 180, 120, ["profiles", "groups of beans", "or config data"], "warn")
T(s, 255, 280, "highest-priority source wins", 10)
s.box(570, 60, 390, 70, ["Environment.getProperty(\"key\")"], "plain")
s.box(570, 155, 390, 70, ["@Value(\"${key}\") field"], "plain")
s.box(570, 250, 390, 70, ["@ConfigurationProperties bean", "recommended: typed, no key strings"], "good")
s.line(480, 150, 570, 95)
s.line(480, 190, 570, 190)
s.line(480, 230, 570, 285)
s.save("cnsa-04-environment.svg")

s = Svg(1000, 470)
T(s, 500, 26, "Property source precedence, highest first (after figure 4.6, partial list)", 12, bold=True)
items = [("@TestPropertySource (tests)", "plain"),
         ("command-line arguments  --polar.greeting=...", "bad"),
         ("JVM system properties  -Dpolar.greeting=...", "warn"),
         ("OS environment variables  POLAR_GREETING=...", "warn"),
         ("profile-specific files outside the JAR, then plain files outside", "info"),
         ("profile-specific files inside the JAR, then plain files inside", "info"),
         ("@PropertySource on @Configuration classes", "plain"),
         ("SpringApplication default properties", "plain")]
for i, (l, r) in enumerate(items):
    w = 900 - i * 50
    s.box(500 - w // 2, 55 + i * 50, w, 40, [l], r)
s.save("cnsa-04-precedence.svg")

s = Svg(1000, 400)
T(s, 500, 26, "Centralised configuration with Spring Cloud Config (after figures 4.7 and 4.8)", 12, bold=True)
s.box(30, 150, 200, 90, ["config-repo", "Git: catalog-service.yml,", "catalog-service-prod.yml"], "plain")
s.box(330, 150, 220, 90, ["Config Service", "Spring Cloud Config Server", "port 8888, 2+ replicas"], "info")
for i, name in enumerate(["Catalog Service", "Order Service", "any app (REST API)"]):
    y = 60 + i * 100
    s.box(700, y, 260, 75, [name, "config client"], "core")
    s.line(550, 195, 700, y + 37)
s.line(230, 195, 330, 195)
T(s, 280, 180, "clone", 10)
T(s, 500, 370, "files chosen by {application}, {profile}, {label} (branch, tag or commit)", 10)
s.save("cnsa-04-config-server.svg")

s = Svg(1000, 330)
T(s, 500, 26, "Refreshing configuration at runtime (after figure 4.11)", 12, bold=True)
s.box(20, 110, 180, 80, ["1 push change", "to config-repo"], "plain")
s.box(260, 110, 200, 80, ["Config Service", "serves new value"], "info")
s.box(530, 110, 200, 80, ["2 POST", "/actuator/refresh"], "warn")
s.box(790, 110, 190, 80, ["Catalog Service", "reloads beans"], "good")
s.line(200, 150, 260, 150)
s.line(730, 150, 790, 150)
s.line(885, 110, 885, 70, arrow=False, dashed=True)
s.line(885, 70, 360, 70, arrow=False, dashed=True)
s.line(360, 70, 360, 110, dashed=True)
T(s, 620, 58, "3 refetch config", 10)
T(s, 500, 250, "RefreshScopeRefreshedEvent: @ConfigurationProperties and @RefreshScope beans reload", 10)
T(s, 500, 275, "production: Git webhook to the config server, then Spring Cloud Bus over RabbitMQ to all clients", 10)
s.save("cnsa-04-refresh.svg")
