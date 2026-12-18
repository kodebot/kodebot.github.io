import os
os.environ.setdefault("STYLE", "excalidraw")
from dlib import *

# Figure 4-1
s = Svg(1000, 470)
T(s, 500, 28, "IAM life cycle (Figure 4-1)", 12, bold=True)
s.circle(90, 120, 60, ["start", "a request"], "plain")
s.box(220, 70, 230, 100, ["request", "create or delete an identity,", "grant or revoke access"], "info")
s.box(640, 70, 300, 100, ["approve", "sometimes by default; often", "one or two people approve"], "warn")
s.box(640, 225, 300, 100, ["create / delete, grant / revoke", "the identities and", "their access to resources"], "core")
s.box(640, 365, 300, 90, ["use", "authentication and", "authorization happen here"], "good")
s.box(220, 365, 230, 90, ["revalidate", "continuing employment,", "continued need"], "warn")
s.circle(335, 260, 55, ["end", "access revoked"], "bad")
s.line(150, 120, 220, 120)
s.line(450, 120, 640, 120); T(s, 545, 110, "send for approval", 9)
s.line(790, 170, 790, 225); T(s, 870, 200, "send for action", 9)
s.line(790, 325, 790, 365); T(s, 870, 350, "steady state", 9)
s.line(640, 410, 450, 410); T(s, 545, 395, "at intervals, or on", 9); T(s, 545, 430, "transfer or separation", 9)
s.line(335, 365, 335, 315); T(s, 180, 335, "no longer needed:", 9); T(s, 180, 352, "revoke or delete", 9)
s.save("pcs-04-lifecycle.svg")

# Figure 4-2
s = Svg(1000, 380)
T(s, 500, 28, "Using identity documents (Figure 4-2)", 12, bold=True)
s.box(400, 150, 200, 60, ["virtual machine A"], "core")
s.box(720, 50, 240, 70, ["metadata service"], "info")
s.box(40, 270, 260, 70, ["cloud service", "or other system"], "info")
s.line(600, 160, 720, 95); T(s, 640, 110, "1. who am I?", 9, bold=True)
s.line(760, 120, 600, 200); T(s, 830, 150, "2. a document signed by the", 9); T(s, 830, 167, "provider: you are VM A, with", 9); T(s, 830, 184, "these attributes", 9)
s.line(500, 210, 300, 290); T(s, 470, 270, "3. I'm VM A; here's the proof", 9, bold=True)
s.line(170, 270, 400, 185); T(s, 170, 200, "4. signature matches the", 9); T(s, 170, 217, "provider's; here's what", 9); T(s, 170, 234, "you're entitled to", 9)
T(s, 500, 365, "any process on the VM can ask: block containers or lower-trust processes from the metadata service", 9)
s.save("pcs-04-identity-documents.svg")

# Figure 4-3
s = Svg(1000, 600)
T(s, 500, 24, "Sample application with IAM (Figure 4-3)", 12, bold=True)
s.box(20, 50, 190, 55, ["customer/employee", "IDaaS"], "info")
s.box(420, 45, 190, 55, ["cloud identity", "document service"], "info")
s.box(700, 45, 190, 55, ["cloud secrets service"], "info")
s.box(20, 175, 90, 45, ["user"], "plain")
for x, t in [(190, "web servers"), (430, "application servers"), (690, "database servers + data")]:
    s.frame(x - 10, 150, 230 if x < 690 else 290, 90)
    s.box(x, 165, 210 if x < 690 else 270, 60, [t], "core")
s.line(65, 175, 100, 105); T(s, 115, 140, "1. authenticate", 8, bold=True)
s.line(110, 197, 190, 197); T(s, 150, 187, "1. SSO", 8, bold=True)
s.line(400, 197, 430, 197); T(s, 415, 255, "6. access using secret", 8, bold=True)
s.line(640, 197, 690, 197)
s.line(535, 165, 515, 100); T(s, 470, 125, "6. get identity doc", 8, bold=True)
s.line(580, 165, 760, 100); T(s, 720, 125, "6. obtain secret with it", 8, bold=True)
s.box(20, 330, 150, 50, ["administrator"], "plain")
s.box(20, 470, 150, 55, ["request process"], "warn")
s.box(260, 430, 200, 60, ["cloud provider IAM"], "bad")
s.box(510, 430, 180, 60, ["cloud VM service"], "info")
s.box(740, 430, 220, 60, ["cloud 'execute", "command' service"], "info")
s.box(260, 540, 400, 50, ["optional: organisation's own IDaaS and authorization store"], "plain")
s.line(95, 380, 95, 470); T(s, 55, 420, "2. request", 8, bold=True)
s.line(170, 497, 260, 470); T(s, 215, 505, "2. grant", 8, bold=True)
s.line(170, 370, 300, 430); T(s, 270, 390, "3. password + MFA", 8, bold=True)
s.line(170, 350, 600, 430); T(s, 470, 375, "4. request new VM", 8, bold=True)
s.line(170, 340, 850, 430); T(s, 720, 360, "5. execute a command", 8, bold=True)
s.line(510, 470, 460, 470); T(s, 485, 515, "4. authorized?", 8, bold=True)
s.line(850, 430, 820, 240); T(s, 900, 300, "5. execute", 8, bold=True)
s.line(360, 490, 360, 540, both=True); T(s, 300, 520, "optional: delegate", 8)
T(s, 500, 285, "every line crossing a trust boundary is authenticated and authorized", 10)
s.save("pcs-04-sample-iam.svg")

# MFA methods
s = Svg(1000, 430)
T(s, 500, 28, "Second factors, weakest to strongest (per the book)", 12, bold=True)
M = [("SMS text", "SIM cloning, number porting, interception: stop using", "bad"),
     ("TOTP / HOTP codes", "phishable: a fake site collects password and code", "warn"),
     ("push notification", "forgeries and request fatigue trick a 'yes'", "warn"),
     ("FIDO U2F key", "second factor beside a password; knows the real site", "good"),
     ("FIDO2 / passkey", "PIN or biometric unlocks it: passwordless, phishing-resistant", "good")]
for i, (a, b, r) in enumerate(M):
    s.box(60 + i * 20, 55 + i * 68, 560, 58, [a, b], r)
s.line(900, 370, 900, 70); T(s, 830, 220, "stronger", 10, bold=True)
T(s, 500, 410, "all still need user training: phone pretexting, downgrade prompts ('try a weaker method')", 9)
s.save("pcs-04-mfa.svg")

# SAML
s = Svg(1000, 360)
T(s, 500, 28, "SAML single sign-on, simplified: the browser carries everything", 12, bold=True)
s.box(40, 50, 200, 40, ["browser"], "plain")
s.box(400, 50, 200, 40, ["service provider (SP)"], "core")
s.box(760, 50, 200, 40, ["identity provider (IdP)"], "info")
for x in (140, 500, 860):
    s.line(x, 90, x, 310, arrow=False, dashed=True)
s.line(140, 120, 500, 120); T(s, 320, 110, "1. request page", 9)
s.line(500, 160, 140, 160); T(s, 320, 150, "2. no cookie: go to the IdP", 9)
s.line(140, 200, 860, 200); T(s, 680, 190, "3. log in (password + second factor,", 9); T(s, 680, 215, "or passwordless)", 9)
s.line(860, 245, 140, 245); T(s, 680, 237, "4. signed XML assertion, redirect", 9)
s.line(140, 285, 500, 285); T(s, 320, 277, "5. hand it over; SP checks signature", 9)
T(s, 500, 345, "no direct SP to IdP traffic; SAML carries identity, not authorization (some add group claims)", 9)
s.save("pcs-04-saml.svg")

# PEP PDP PAP
s = Svg(1000, 280)
T(s, 500, 28, "Centralised authorization: who decides, who enforces", 12, bold=True)
s.box(40, 80, 260, 110, ["application", "PEP: policy enforcement", "point"], "core")
s.box(380, 80, 260, 110, ["central authorization", "PDP: policy decision", "point"], "info")
s.box(720, 80, 240, 110, ["admin UI / API", "PAP: policy", "administration point"], "warn")
s.line(300, 115, 380, 115); T(s, 340, 105, "who, what?", 9)
s.line(380, 160, 300, 160); T(s, 340, 180, "allow / deny", 9)
s.line(720, 135, 640, 135); T(s, 680, 125, "policies", 9)
T(s, 500, 240, "one place to see and change everything an identity may do; most clouds work this way", 10)
s.save("pcs-04-pdp.svg")

# secrets approaches
s = Svg(1000, 440)
T(s, 500, 28, "Four approaches to secrets, from minimally to highly secure", 12, bold=True)
A = [("1. deployment system holds them", "Ansible Vault, Chef encrypted data bags; often too many readers; change = redeploy", "warn"),
     ("2. secrets server", "logged, can check source IPs, easy rotation; but its password is another secret", "info"),
     ("3. secrets server + secure introduction", "deployer gets a one-time token; app swaps it, keeps secrets in memory; reuse = alert", "core"),
     ("4. platform as root of trust", "provider-signed identity document; server picks secrets by identity and tags", "good")]
for i, (a, b, r) in enumerate(A):
    s.box(40, 55 + i * 90, 920, 78, [a, b], r)
T(s, 500, 425, "principles: easy rotation, encrypted, no human sees them, guarded store, least power, every access logged", 9)
s.save("pcs-04-secrets.svg")
