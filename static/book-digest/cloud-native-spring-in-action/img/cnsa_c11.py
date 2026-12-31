import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

s = Svg(1000, 330)
T(s, 500, 26, "After login, a session cookie carries the session (after figure 11.1)", 12, bold=True)
s.box(20, 110, 170, 90, ["browser", "holds session cookie"], "plain")
s.box(330, 100, 240, 110, ["Edge Service", "session ID -> user"], "core")
s.box(720, 110, 240, 90, ["Redis", "session data (chapter 9)"], "warn")
s.line(190, 140, 330, 140, label="request + cookie", lx=260, ly=128)
s.line(330, 180, 190, 180, dashed=True, label="response", lx=260, ly=198)
s.line(570, 155, 720, 155, both=True, label="SecurityContext", lx=645, ly=143)
T(s, 500, 290, "HTTP is stateless, so the cookie identifies the session on every request", 10)
s.save("cnsa-11-session-cookie.svg")

seq(1000, 470, [("browser", 130), ("Edge Service", 500), ("Keycloak", 870)], [
    ("browser", "Edge Service", 110, "1 request a protected page"),
    ("Edge Service", "browser", 160, "2 redirect to Keycloak", True),
    ("browser", "Keycloak", 210, "3 log in (credentials only here)"),
    ("Keycloak", "browser", 260, "4 redirect back + Authorization Code", True),
    ("browser", "Edge Service", 310, "5 deliver the code"),
    ("Edge Service", "Keycloak", 360, "6 exchange code (+ client secret)"),
    ("Keycloak", "Edge Service", 410, "7 ID Token (a JWT)", True),
    ("Edge Service", "browser", 450, "8 session cookie; no token sent", True),
], "cnsa-11-oidc-flow.svg")

s = Svg(1000, 330)
T(s, 500, 26, "A signed JWT (JWS): three Base64 parts joined by dots (section 11.3.2)", 12, bold=True)
s.box(20, 80, 300, 130, ["header (JOSE)", "alg: HS256", "typ: JWT"], "info")
s.box(350, 80, 300, 130, ["payload (claims)", "iss: issuer", "sub: user, exp: expiry"], "core")
s.box(680, 80, 300, 130, ["signature", "proves claims", "were not changed"], "good")
T(s, 335, 150, ".", 20, bold=True)
T(s, 665, 150, ".", 20, bold=True)
T(s, 500, 260, "signed, not encrypted: anyone can read the claims; JWE adds confidentiality", 10)
T(s, 500, 290, "trust requires knowing and checking the issuer", 10)
s.save("cnsa-11-jwt.svg")

s = Svg(1000, 380)
T(s, 500, 26, "Where Spring Security keeps the authenticated user (after figure 11.5)", 12, bold=True)
s.nest(150, 55, 700, 290, "SecurityContext (from ReactiveSecurityContextHolder)", role="info")
s.nest(190, 105, 620, 215, "Authentication", role="core")
s.nest(230, 155, 540, 140, "principal: OidcUser", role="good")
s.box(300, 210, 400, 60, ["ID Token: preferred_username, given_name, ..."], "plain")
T(s, 500, 368, "inject directly with @AuthenticationPrincipal OidcUser or @CurrentSecurityContext", 10)
s.save("cnsa-11-security-context.svg")

seq(1000, 380, [("browser", 130), ("Edge Service", 500), ("Keycloak", 870)], [
    ("browser", "Edge Service", 110, "1 POST /logout + CSRF token"),
    ("Edge Service", "Edge Service", 160, "2 delete session and tokens"),
    ("Edge Service", "browser", 210, "3 redirect to Keycloak logout", True),
    ("browser", "Keycloak", 260, "4 end the Keycloak session"),
    ("Keycloak", "browser", 310, "5 redirect to {baseUrl}", True),
    ("browser", "Edge Service", 355, "6 home page, logged out"),
], "cnsa-11-logout.svg")
