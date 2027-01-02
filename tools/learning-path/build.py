#!/usr/bin/env python3
"""Builds /learning-path/ (HTML pages and a plain-text copy of each) into static/ and docs/.
Edit the .txt files here (one line per session: title | read | do | question | key points | expected result), then run:
    python3 tools/learning-path/build.py
It stops if a linked digest chapter does not exist."""
import hashlib, html, pathlib, re, shutil, sys
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SITE = 'https://kodebot.com'
DIG = ROOT / 'static/book-digest'
OUT = ROOT / 'static/learning-path'

# code: (digest folder, chapter folder prefix, book name)
D = {'OSTEP': ('ostep', 'ostep', 'Operating Systems: Three Easy Pieces'), 'PPA': ('practical-packet-analysis', 'ppa', 'Practical Packet Analysis'),
 'PD': ('podman-for-devops', 'pfd', 'Podman for DevOps'), 'CS': ('container-security', 'cs', 'Container Security'), 'KB': ('the-kubernetes-book', 'tkb', 'The Kubernetes Book'),
 'LSB': ('learning-spring-boot-4', 'lsb', 'Learning Spring Boot 4'), 'DD': ('documentdb-and-spring-data-mongodb', 'ddb', 'DocumentDB and Spring Data'),
 'CJ': ('core-java-vol-1', 'cj', 'Core Java'), 'BEM': ('building-event-driven-microservices', 'bem', 'Building Event-Driven Microservices'),
 'SP': ('aws-security-pillar', 'awsp', 'AWS Security Pillar'), 'SMA': ('security-and-microservice-architecture-on-aws', 'sma', 'Security and Microservice Architecture on AWS'),
 'LDDD': ('learning-domain-driven-design', 'ldd', 'Learning Domain-Driven Design'), 'BM': ('building-microservices', 'bm', 'Building Microservices'),
 'MM': ('monolith-to-microservices', 'm2m', 'Monolith to Microservices'), 'RI': ('release-it', 'rit', 'Release It!'), 'UDS': ('understanding-distributed-systems', 'uds', 'Understanding Distributed Systems'),
 'TM': ('threat-modeling-practical-guide', 'tmpg', 'Threat Modeling'), 'OW': ('owasp-top-10-2025', 'ot10', 'OWASP Top 10:2025'), 'OA': ('owasp-api-security-top-10', 'owasp-api', 'OWASP API Security Top 10'),
 'ASA': ('api-security-in-action', 'asia', 'API Security in Action'), 'SSA': ('spring-security-in-action', 'ssia', 'Spring Security in Action'), 'WAS': ('web-application-security', 'was', 'Web Application Security'),
 'SC': ('serious-cryptography', 'sc', 'Serious Cryptography'), 'PCS': ('practical-cloud-security', 'pcs', 'Practical Cloud Security'), 'SSCS': ('software-supply-chain-security', 'sscs', 'Software Supply Chain Security'),
 'ZT': ('nist-sp-800-207-zero-trust', 'zta', 'NIST Zero Trust Architecture'), 'KG': ('kubernetes-goat', 'kgoat', 'Kubernetes Goat'), 'HK': ('hacking-kubernetes', 'hk', 'Hacking Kubernetes'),
 'DDIA': ('designing-data-intensive-applications', 'ddia', 'Designing Data-Intensive Applications'), 'DH': ('the-devops-handbook', 'tdh', 'The DevOps Handbook'),
 'OE': ('observability-engineering', 'oe', 'Observability Engineering'), 'SG': ('software-engineering-at-google', 'seag', 'Software Engineering at Google'), 'AC': ('accelerate', 'acc', 'Accelerate'),
 'CR': ('google-code-review-guide', 'gcr', 'Google code review guide'), 'FSA': ('fundamentals-of-software-architecture', 'fsa', 'Fundamentals of Software Architecture'),
 'WAD': ('principles-of-web-api-design', 'pwad', 'Principles of Web API Design'), 'ADP': ('api-design-patterns', 'adp', 'API Design Patterns'), 'PTP': ('practical-test-pyramid', 'ptp', 'The Practical Test Pyramid'),
 'HP': ('software-architecture-the-hard-parts', 'sahp', 'Software Architecture: The Hard Parts'), 'PAP': ('software-architecture-patterns', 'sap', 'Software Architecture Patterns'),
 'PPD': ('principles-and-patterns-for-distributed-application-architecture', 'ppd', 'Principles and Patterns for Distributed Application Architecture'),
 'SRE': ('site-reliability-engineering', 'sre', 'Site Reliability Engineering'),
 'FL': ('flaws-cloud', 'flaws', 'flAWS'), 'PG': ('pro-git', 'pg', 'Pro Git')}
OR = 'https://www.oreilly.com/library/view/'
# code: (book name, address pattern, chapter titles)
O = {'HLW': ('How Linux Works, 3rd edition', OR + 'how-linux-works/9781098128913/c{:02d}.xhtml', {1: 'The Big Picture', 2: 'Basic Commands and Directory Hierarchy', 4: 'Disks and Filesystems', 6: 'How User Space Starts', 7: 'System Configuration', 8: 'Processes and Resource Utilization', 9: 'Your Network and Its Configuration', 11: 'Shell Scripts'}),
 'CKA': ('CKA Study Guide, 2nd edition', OR + 'certified-kubernetes-administrator/9798341608399/ch{:02d}.html', {4: 'Cluster Installation and Upgrade', 5: 'Backing Up and Restoring etcd', 7: 'Operators and CRDs', 8: 'Helm and Kustomize', 12: 'Scaling Workloads', 13: 'Resource Requirements, Limits, and Quotas', 14: 'Pod Scheduling', 19: 'Gateway API', 20: 'Network Policies', 21: 'Troubleshooting Applications', 22: 'Troubleshooting Clusters'}),
 'KIA': ('Kubernetes in Action, 2nd edition', OR + 'kubernetes-in-action/9781617297618/Text/chapter-{}.html', {6: 'Pod life cycle and container health'}),
 'KIN': ('Kubernetes in Action, 1st edition (2018: use for ideas, not versions)', OR + 'kubernetes-in-action/9781617293726/Text/{}.html', {11: 'Understanding Kubernetes internals'}),
 'PS6': ('Pro Spring 6', OR + 'pro-spring-6/9781484286401/html/315511_6_En_{}_Chapter.xhtml', {9: 'Spring Transaction Management'}),
 'SBP': ('Spring Boot Persistence Best Practices', OR + 'spring-boot-persistence/9781484256268/html/487471_1_En_{}_Chapter.xhtml', {6: 'Connections and Transactions'}),
 'CG': ('AWS SAA-C03 Cert Guide, 2nd edition (2023: check prices and limits)', OR + 'aws-certified-solutions/9780137941483/ch{:02d}.xhtml', {4: 'Secure Workloads and Applications', 6: 'Resilient Architecture', 7: 'Highly Available and Fault-Tolerant Architecture', 8: 'Storage', 9: 'Compute, scaling and CloudWatch', 10: 'Databases and ElastiCache', 11: 'Networking, load balancing and CloudFront', 12: 'Storage costs, tools and backup', 13: 'Compute costs', 15: 'Network costs'}),
 'IIA': ('Istio in Action (2022: use for ideas, check commands)', OR + 'istio-in-action/9781617295829/OEBPS/Text/Ch-{:02d}.htm', {1: 'Introducing the service mesh', 3: 'The data plane and Envoy', 4: 'Istio gateways', 5: 'Fine-grained traffic routing', 6: 'Resilience', 7: 'Understanding service behaviour', 8: 'Visualising network behaviour', 9: 'Securing microservice communication', 10: 'Troubleshooting the data plane', 'B': 'Sidecar injection options', 'C': 'Istio security and SPIFFE', 'D': 'Troubleshooting Istio components'}),
 'SLI': ('Sidecar-less Istio Explained', OR + 'sidecar-less-istio-explained/9781098178055/ch{:02d}.html', {1: 'Introducing Ambient Mode', 2: 'Ambient Architecture', 3: 'Exploring Ambient Mode'}),
 'LH': ('Learning Helm (2021: check commands for your version)', OR + 'learning-helm/9781492083641/ch{:02d}.html', {3: 'Beyond the Basics', 4: 'Building a Chart', 5: 'Developing Templates', 6: 'Advanced Chart Features'}),
 'ACD': ('Argo CD: Up and Running', OR + 'argo-cd-up/9781098141998/ch{:02d}.html', {1: 'Installing Argo CD', 2: 'Interacting with Argo CD', 14: 'GitOps practices for running Argo CD'}),
 'TF': ('Terraform: Up and Running, 3rd edition', OR + 'terraform-up-and/9781098116736/ch{:02d}.html', {3: 'How to Manage Terraform State', 10: 'How to Use Terraform as a Team'}),
 'PR': ('Prometheus: Up and Running, 2nd edition', OR + 'prometheus-up/9781098131135/ch{:02d}.html', {1: 'What Is Prometheus?', 6: 'Dashboarding with Grafana'}),
 'GL': ('Automating DevOps with GitLab CI/CD Pipelines (2023: check syntax)', OR + 'automating-devops-with/9781803233000/B18073_{:02d}.xhtml', {4: 'Pipeline Structure', 5: 'GitLab Runners', 7: 'Securing Your Code', 8: 'Packaging and Deploying'})}

KIND = '''Add these inside the VM before the first session:

```
sudo snap install kubectl --classic
[ $(uname -m) = x86_64 ] && curl -Lo kind https://kind.sigs.k8s.io/dl/v0.33.0/kind-linux-amd64
[ $(uname -m) = aarch64 ] && curl -Lo kind https://kind.sigs.k8s.io/dl/v0.33.0/kind-linux-arm64
chmod +x kind && sudo mv kind /usr/local/bin/
printf 'kind: Cluster\\napiVersion: kind.x-k8s.io/v1alpha4\\nnodes:\\n- role: control-plane\\n- role: worker\\n- role: worker\\n' > three.yaml
kind create cluster --config three.yaml
```

Each node is a container named `kind-control-plane`, `kind-worker` or `kind-worker2`. To break a control plane part, move its file out of `/etc/kubernetes/manifests` in the control plane container, and move it back to repair it. For a fresh start, run `kind delete cluster` and create it again. The limits and scaling session needs the metrics server; ask the tutor to help install it.'''
FLOCI = '''Floci is a free imitation of AWS that runs locally with made-up keys. Run it only inside the VM, because it needs Docker's control socket:

```
docker run -d --name floci -p 4566:4566 -v /var/run/docker.sock:/var/run/docker.sock floci/floci:latest
export AWS_ENDPOINT_URL=http://localhost:4566
export AWS_DEFAULT_REGION=us-east-1 AWS_ACCESS_KEY_ID=test AWS_SECRET_ACCESS_KEY=test
```

Its DocumentDB is really a MongoDB container, so encrypted connections, read copies and access checks differ from AWS. Details: [Floci and DocumentDB](https://floci.io/floci/services/docdb/).'''
PROD = '''Use the kind cluster from topic 2. Install one tool at a time, and delete and recreate the cluster between big ones, because all of them together need more memory than the VM has.

```
sudo snap install helm --classic
kubectl create namespace argocd          # Argo CD
kubectl apply -n argocd --server-side --force-conflicts -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
curl -L https://istio.io/downloadIstio | sh -     # Istio, with its sample app
cd istio-*/ && export PATH=$PWD/bin:$PATH
```

Then follow the official guides, as versions change: [Istio with sidecars](https://istio.io/latest/docs/setup/getting-started/), [Istio ambient mode](https://istio.io/latest/docs/ambient/getting-started/), [Argo CD](https://argo-cd.readthedocs.io/en/stable/getting_started/) and [Terraform](https://developer.hashicorp.com/terraform/install). Istio supports only certain Kubernetes versions, so check that the version kind created is on its list.'''
# file, address, title, main plan (True) or later (False), goal, how it fits, setup
T = [
 ('1-docker-and-podman', 'docker-podman', 'Docker and Podman', True, 'Explain what a container really is, and build images that are small, safe and quick to rebuild.',
  'The first five sessions cover the Linux and networking that containers depend on: processes, limits, routes, connections and DNS.', 'Docker and Podman are installed by the setup above. Most commands are the same in both, so try each task in both. The routes session cuts off the VM\'s internet on purpose; restart the VM to repair it.'),
 ('2-kubernetes', 'kubernetes', 'Kubernetes', True, 'Name every main part of a cluster, say what fails without it, and repair a broken one.',
  'It builds on containers, DNS, routes and ports from topic 1. The map is the Kubernetes administrator (CKA) exam syllabus: architecture 25%, workloads 15%, networking 20%, storage 10%, troubleshooting 30%. Sitting the exam is not the goal.', KIND),
 ('3-kubernetes-in-production', 'kubernetes-in-production', 'Kubernetes in production: Helm, Istio and DevOps practice', True, 'Package, release, observe and secure services on Kubernetes the way good platform teams do, and know why each practice exists.',
  'It covers Helm, Kustomize, GitOps, secrets, Terraform, monitoring, service targets, policy, incidents and the Istio service mesh. It builds directly on topic 2.', PROD),
 ('4-git-gitlab-and-modern-practice', 'git-gitlab', 'Git, GitLab and modern development practice', True, 'Recover lost work, give every project a workspace that just works, and build a pipeline that is safe, repeatable and easy to roll back.',
  'It has three parts: Git itself, then the tools and habits of good teams (mise, hooks, small changes, reviews, updates, fast feedback), then GitLab pipelines. It connects the images from topic 1 and the releases from topic 3 into one path from commit to cluster.',
  '''Git is in the VM already. Install mise there too, following its [official guide](https://mise.jdx.dev/getting-started):

```
curl -fsSL https://mise.run | sh
~/.local/bin/mise --version
```

mise can also install the other tools in this topic. Use a personal GitLab project with a small sample app and no work code. The named tools are examples of a practice: learn the reason first, then the tool. At work, use only tools that are approved there.'''),
 ('5-distributed-systems', 'distributed-systems', 'Distributed systems', True, 'Predict what happens when a network, a clock or a machine fails, and design for it.',
  'It explains the reasons behind much of topics 2 and 3, and prepares for the Spring Boot, AWS and DocumentDB topics.', 'Use very small sample services that the tutor writes in C# or Java. Run them in containers, or in the cluster, where Istio can add delays and errors. Some sessions work best on paper.'),
 ('6-java-and-spring-boot', 'java-spring-boot', 'Java and Spring Boot', True, 'Write, review and debug Spring Boot services with a real understanding of Java, transactions, threads and data.',
  'It starts with the parts of Java that surprise a C# developer. Build one small order service and keep it for the topics that follow. The version is Spring Boot 4. Reject advice or code meant for Boot 2 or 3.',
  'Inside the VM: `sudo apt install -y openjdk-21-jdk maven`, then create a project at [start.spring.io](https://start.spring.io) with Spring Boot 4.'),
 ('7-aws', 'aws', 'AWS', True, 'Judge an AWS design on security, failure, speed and cost.',
  'The map is the AWS Solutions Architect Associate (SAA-C03) exam guide: secure 30%, resilient 26%, high-performing 24%, cost 20%. Sitting the exam is not the goal. It uses the networking from topic 1 and the service from topic 6.',
  FLOCI + '\n\nUse Floci where it can do the task. For the rest, work on paper, or use a personal AWS account with a budget alert. Never use a work account.'),
 ('8-documentdb', 'documentdb', 'DocumentDB', True, 'Design, query, connect to and run a document database, and know where DocumentDB differs from MongoDB.',
  'It uses replication and consistency from topic 5, the service from topic 6 and AWS from topic 7.', FLOCI + '\n\nBecause Floci runs real MongoDB, always check a feature against AWS\'s own support list before relying on it.'),
 ('9-software-and-distributed-architecture', 'software-architecture', 'Software and distributed architecture', True, 'Choose an architecture for a real need, say what it costs, and defend it in front of people who disagree.',
  'It uses the failure lessons from the distributed systems topic and prepares for DDD and migration. Almost all of it is reading, drawing and arguing, so the tutor should question every choice.', 'Paper or any drawing tool. For cases, use an invented business such as a library, clinic or online shop, never work systems.'),
 ('10-ddd-microservices-and-data-migration', 'ddd-microservices', 'DDD, microservices and data migration', True, 'Defend where a service boundary goes, say when not to split, and move data from an old system to a new one without losing any.',
  'The first part finds the boundaries, the second moves an old system and its data across them. Its last session is the final checkpoint for the whole main plan.', 'The first part is mostly paper. For the migration sessions, use the order service, a database in a container and old data that the tutor invents. Never use real records or details of work systems.'),
 ('11-security', 'security', 'Security', False, 'Attack your own service, explain each weakness and block it.',
  'It uses the service, cluster and cloud knowledge from the main topics.', 'Attack only your own service inside the VM, or a practice site made for it, such as flAWS. Never test a system without permission. Kubernetes Goat is vulnerable on purpose, so run it only inside the VM.'),
 ('12-more-linux-and-networking', 'linux-networking', 'More Linux and networking', False, 'Find out why a Linux machine or a network connection is failing, from evidence rather than guesses.',
  'It completes the short Linux part at the start of topic 1 with files, users, memory, disks, services, scripts, packets and TLS. It also feeds an interest in low-level work.', 'The virtual machine described above is all you need.'),
]
MAIN = sum(1 for t in T if t[3])
TITLES = {}

def videos():
    """videos.txt: topic address | session name it goes before | * if first choice | title | YouTube id or list=id | why"""
    out = []
    for l in (HERE / 'videos.txt').read_text().splitlines():
        if not l.strip(): continue
        slug, ses, star, title, vid, why = [c.strip() for c in l.split('|')]
        out.append(dict(slug=slug, ses=ses, star=bool(star), title=title, vid=vid, why=why,
                        url='https://www.youtube.com/' + (f'playlist?{vid}' if vid.startswith('list=') else f'watch?v={vid}')))
    return out

def inline(s):
    s = html.escape(s, quote=False)
    keep = []
    s = re.sub(r'`([^`]+)`', lambda m: keep.append(f'<code>{m[1]}</code>') or f'\0{len(keep)-1}\0', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    return re.sub('\0(\\d+)\0', lambda m: keep[int(m[1])], s)

def md(t):
    """Paragraphs, headings, lists and fenced code: all these pages need."""
    out = []
    for i, part in enumerate(re.split(r'```\n?', t)):
        if i % 2:
            out.append(f'<pre><code>{html.escape(part.rstrip(), quote=False)}</code></pre>'); continue
        for b in re.split(r'\n\s*\n', part.strip()):
            if not b: continue
            L = b.split('\n')
            if b.startswith('## '):
                h = b[3:]; out.append(f'<h2 id="{re.sub("[^a-z0-9]+", "-", h.lower()).strip("-")}">{inline(h)}</h2>')
            elif all(x.startswith('- ') for x in L): out.append('<ul>' + ''.join(f'<li>{inline(x[2:])}</li>' for x in L) + '</ul>')
            elif all(re.match(r'\d+\. ', x) for x in L): out.append('<ol>' + ''.join(f'<li>{inline(x.split(". ", 1)[1])}</li>' for x in L) + '</ol>')
            else: out.append(f'<p>{inline(" ".join(L))}</p>')
    return '\n'.join(out)

def chapter(code, ch):
    if code in O:
        name, pat, titles = O[code]
        if ch.isalpha(): return f"[{name}, appendix {ch}: {titles[ch]}]({pat.replace('Ch-{:02d}', 'App-' + ch)})"
        return f"[{name}, chapter {ch}: {titles[int(ch)]}]({pat.format(int(ch))})"
    slug, pre, name = D[code]
    pat = f'{pre}-*' if code == 'OA' else f'{pre}-appendix-{ch.lower()}-*' if ch.isalpha() else f'{pre}-{int(ch):02d}-*'
    hit = [p for p in sorted((DIG / slug).glob(pat)) if (p / 'index.html').exists()]
    if len(hit) != 1: sys.exit(f'digest chapter not found: {code}:{ch} ({slug}/{pat}) {hit}')
    if hit[0] not in TITLES:
        TITLES[hit[0]] = html.unescape(re.sub('<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', (hit[0] / 'index.html').read_text(), re.S)[1])).strip()
    t = TITLES[hit[0]]
    label = t if code == 'OA' else f"{name}, {'appendix ' + ch if ch.isalpha() else 'chapter ' + ch}: {re.split(r': ', t)[-1]}"
    return f'[{label}]({SITE}/book-digest/{slug}/{hit[0].name}/)'

def reads(s):
    out = []
    for r in filter(None, (x.strip() for x in s.split(';'))):
        if r.startswith('='): out.append(r[1:]); continue
        code, chs = r.split(':')
        out += [chapter(code, c.strip()) for c in chs.split(',')]
    return out

def prompt(url, n=None, name=''):
    where = f'I am on session {n}, "{name}".' if n else 'Ask me which session I am on.'
    return (f'Open {url} and use it as my study guide. Be my tutor and follow its section "Guide for the AI tutor". {where} '
            'Start with recall, then take me through the session one step at a time. '
            f'If you cannot open the page, try {url}plan.txt, and if that fails too, tell me instead of guessing what it says.')

LEARNER = '''## About the learner

- An experienced software developer and technical lead, with about 20 years of work behind him and a strong .NET background. Comparisons with C# and .NET help.
- He knows the basics of this stack but not the depth. His goal is to **know each technology well enough to judge a design or a piece of code, find the cause of a failure and explain it clearly**.
- He learns by understanding why, by breaking things and by finding the cause himself. He wants the foundations covered as well, not only the failures.
- He has about one hour a day, finds long videos and whole books too slow, and needs regular recall for facts to stay.
- He wants plain English: short sentences, one idea at a time, and every new term explained the first time it appears. Do not talk down to him.'''
def guide(first, last, prev):
    return f'''## Guide for the AI tutor

The learner shares this page so that you can teach him from it. Each session below gives the reading, the task, the question to answer, the key points and the expected result.

**Before starting**

1. Ask which session he is on (this topic covers sessions {first} to {last}) and whether he has a log from last time. You can't see his progress from this page.
2. Ask how much time he has. The plan assumes one hour.

**Run each session in this order**

1. **Recall, 10 minutes.** Ask three to five questions from earlier sessions, one at a time{prev}. Repeat each question after about a day, a week and a month. Anything he got wrong comes back next time.
2. **Read, 20 minutes.** Point him to the linked chapter and name the part that matters. He may prefer that you teach the key points instead; then explain them one idea at a time and check each one with a question.
3. **Do and break, 20 minutes.** Give exact commands. Before the failure, ask what he expects to see. Let him find the cause; give a hint only when he asks or is stuck for five minutes, and the answer only after his own attempt.
4. **Explain, 10 minutes.** He speaks his answer aloud for two minutes, without notes, as if to a room, then pastes or dictates it to you. Say what was right, wrong and missing, and one thing that would make it clearer to a listener. Then he writes the symptom, the cause and the fix. A good explanation can become a short video for his tech channel, so correct any factual mistake before he records it.

**Rules**

- Ask one question at a time and wait. Don't show the expected result before he has guessed.
- Be honest. Don't praise a weak answer, and don't move on if the main idea is missing.
- Your own knowledge can be old or wrong. For versions, defaults, limits and prices, check the official documentation, and say when you have not checked. If this page and the official documentation disagree, tell him and trust the documentation.
- Keep practice inside the throwaway virtual machine. Never ask for real passwords, keys, work code or details of work systems. Security tasks are only for his own service or a site made for practice.
- Digest links open for anyone. O'Reilly links need his login, so you may not be able to read them; don't pretend that you have.
- For a mixed incident, play the system: give only the first symptom, invent one hidden cause, and answer only what he asks to check. Don't name the topic. At the end, review the order of his checks, not only the answer.
- At a checkpoint, ask 10 mixed questions, one at a time, and give the score at the end. Fewer than 8 right means repeating the weak parts before moving on.

**At the end, give him this log to paste next time**

```
Topic and session:
Understood well:
Wrong or shaky:
Ask again tomorrow:
Ask again in a week:
Ask again in a month:
Next session:
```'''
SETUP_SHORT = f'''## Practice setup

Everything runs inside one Ubuntu virtual machine (VM) on a Mac, made with Multipass. If something breaks, he restores it in a minute. The full steps are on the [setup page]({SITE}/learning-path/setup/).

```
multipass shell lab                              # enter the VM
multipass stop lab                               # then, to go back to the clean copy:
multipass restore lab.clean --destructive        # throws away everything since the snapshot
multipass start lab
```

It has Docker, Podman, a C compiler and the tools `strace`, `tcpdump`, `lsof` and `dig`.'''
SETUP = '''Run everything inside one Ubuntu virtual machine (VM), a separate computer running in a window on the Mac. If something breaks, restore it in a minute. Do this once, before session 1.

## Create the VM

[Multipass](https://canonical.com/multipass/docs/latest/how-to-guides/install-multipass/) creates the VM. It needs macOS 14 or later. Keep its default `qemu` driver, because [snapshots don't work on the Apple driver](https://canonical.com/multipass/docs/latest/reference/command-line-interface/restore/index.html.md). These sizes suit a Mac with 16 GB of memory or more; use `--memory 4G` on a smaller one.

```
brew install --cask multipass
multipass get local.driver      # should say qemu
multipass launch lts --name lab --cpus 4 --memory 8G --disk 40G
multipass shell lab
```

## Install the tools inside the VM

```
sudo apt update
sudo apt install -y docker.io podman build-essential strace tcpdump lsof dnsutils
sudo usermod -aG docker $USER   # leave the VM and enter again afterwards
```

Later topics add their own tools; each topic page says which.

## Check it works

```
docker run --rm hello-world
podman run --rm docker.io/library/hello-world
```

## Save a clean copy

Run this on the Mac. Take a new snapshot, with a new name, at the start of each topic.

```
multipass stop lab
multipass snapshot lab --name clean
multipass start lab
```

## Go back after breaking something

This throws away everything since the snapshot.

```
multipass stop lab
multipass restore lab.clean --destructive
multipass start lab
```

## Keep it safe

- Don't mount Mac folders into the VM, so a mistake can't reach your files.
- Don't put real passwords, AWS keys, SSH keys or work code in it.
- Run Docker only in the VM. [Access to Docker's control socket equals full control of the machine](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html).
- Keep deliberately vulnerable apps in the VM, and never open them to the network.
- The VM can still reach the internet and home network, so attack only what runs inside it.

## Guide for the AI tutor

Take the learner through the steps above one at a time and ask what he sees after each. If a command fails, ask for the exact error before suggesting a fix, and check the official Multipass documentation, as options change between versions. Finish by having him break something harmless, restore the snapshot and confirm that it is back.'''
ROUTINE = '''## Every session

1. **Recall, 10 min:** answer old questions from memory. Repeat each one after a day, a week and a month.
2. **Read, 20 min:** open the linked chapter, either a digest or an O'Reilly book. In a long chapter, read only the part on the session's subject.
3. **Do and break, 20 min:** do the task, then cause the failure. Find the reason yourself.
4. **Explain, 10 min:** speak the answer aloud for two minutes without notes, as if to a room, then write down the symptom, cause and fix. Record the good ones as short videos, using only invented examples.

## Rules

- **More time:** do the next session. Always start with recall, even for a second session on the same day.
- **Missed day:** carry on from the next session. Don't try to catch up.
- **Checkpoint:** answer 10 mixed questions from memory. With fewer than 8 right, repeat the weak parts before moving on.
- **Safety:** use the throwaway virtual machine. Never practise on work systems.'''

HEAD = '''<!doctype html>
<html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<link rel="alternate" type="text/plain" title="Plain text for AI tools" href="plan.txt">
<title>{title}</title>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/learning-path/style.css?v=VER">
<script>try{{var t=localStorage.getItem('theme');if(t=='dark'||t=='light')document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
</head><body>
<div class="top"><a class="btn" href="/learning-path/">&#9776; Plan</a><span class="ttl">{title}</span><span class="sp"></span>{nav}<button class="btn" id="th" type="button">Dark</button></div>
<main>
'''
FOOT = '''
</main><script src="/learning-path/page.js?v=VER"></script></body></html>
'''
# a new address whenever the style or script changes, so browsers don't keep an old copy
VER = hashlib.sha1((HERE / 'style.css').read_bytes() + (HERE / 'page.js').read_bytes()).hexdigest()[:8]
HEAD, FOOT = HEAD.replace('VER', VER), FOOT.replace('VER', VER)
def share(p, what):
    return f'''<div class="share"><strong>{what}</strong><p class="pt">{html.escape(p)}</p><button class="btn cp" type="button" data-p="{html.escape(p)}">Copy prompt</button> <a class="txt" href="plan.txt">Plain text for AI tools</a></div>\n'''

def write(slug, title, body, text, nav=''):
    d = OUT / slug if slug else OUT
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(HEAD.format(title=html.escape(title), nav=nav) + body + FOOT)
    (d / 'plan.txt').write_text(text.strip() + '\n')

def main():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for f in ('style.css', 'page.js'): shutil.copy(HERE / f, OUT / f)
    n, idx, total = 1, [], []
    V = videos()
    for k, (file, slug, title, core, goal, fits, env) in enumerate(T, 1):
        rows = [[c.strip() for c in l.split('|')] for l in (HERE / f'{file}.txt').read_text().splitlines() if l.strip()]
        assert all(len(r) == 6 for r in rows), file
        first, last, url = n, n + len(rows) - 1, f'{SITE}/learning-path/{slug}/'
        weeks = f'weeks {(first - 1) // 5 + 1} to {(last - 1) // 5 + 1}'
        prev = '' if k == 1 else ', including some from earlier topics'
        lead = f'Topic {k} of {len(T)}, ' + ('part of the main plan' if core else 'a later topic, after the main plan') + f': sessions {first} to {last}, {weeks} at five one-hour sessions a week.'
        why = f'## Goal of this topic\n\n**{goal}** {fits}'
        setup = SETUP_SHORT + '\n\n**For this topic**\n\n' + env
        top = '\n\n'.join([LEARNER, why, guide(first, last, prev), setup])
        B = [f'<h1>{k}. {title}</h1><p>{lead}</p>', share(prompt(url), 'Learn this with any AI: copy this prompt'), '<h2 id="contents">Sessions at a glance</h2><ol class="toc" start="%d">' % first,
             ''.join(f'<li><a href="#s{n+i}">{inline(r[0])}</a></li>' for i, r in enumerate(rows)), '</ol>', md(top), '<h2 id="sessions">Sessions</h2>']
        X = [f'# {k}. {title}', lead, f'Web page: {url}', top, '## Sessions']
        names = {r[0]: first + i for i, r in enumerate(rows)}
        for v in V:
            if v['slug'] == slug: v['n'] = names[v['ses']]; v['topic'] = f'{k}. {title}'
        for r in rows:
            name, rd, do, q, key, exp = r
            R = reads(rd) or ['Nothing new. Work from memory.']
            R += [f"Video, for a day away from the desk: [{v['title']}]({v['url']})" for v in V if v.get('n') == n]
            B.append(f'''<section class="ses" id="s{n}"><h3><label><input type="checkbox" data-s="{n}"> {n}. {inline(name)}</label></h3>
<p><strong>Read:</strong></p><ul>{"".join(f"<li>{inline(x)}</li>" for x in R)}</ul>
<p><strong>Do, then break:</strong> {inline(do)}</p>
<p><strong>Explain without notes:</strong> {inline(q)}</p>
<p><strong>Key points to cover:</strong> {inline(key)}</p>
<details><summary>Expected result and answer (try first)</summary><p>{inline(exp)}</p></details>
<button class="btn cp" type="button" data-p="{html.escape(prompt(url, n, name))}">Copy AI prompt for this session</button></section>''')
            X.append(f'### Session {n}: {name}\n\nRead:\n' + '\n'.join('- ' + x for x in R) + f'\n\nDo, then break: {do}\n\nExplain without notes: {q}\n\nKey points to cover: {key}\n\nExpected result and answer (do not reveal before he has tried): {exp}')
            n += 1
        def lk(j, a, t): return f'<a class="btn" href="/learning-path/{T[j][1]}/" aria-label="{a} topic">{t}</a>' if 0 <= j < len(T) else ''
        write(slug, f'{k}. {title}', '\n'.join(B), '\n\n'.join(X), lk(k - 2, 'Previous', '&lsaquo;') + lk(k, 'Next', '&rsaquo;'))
        idx.append((k, slug, title, weeks, first, last, goal, core)); total.append(len(rows))
    main_n = max(x[5] for x in idx if x[7]); main_w = -(-main_n // 5); later_n = n - 1 - main_n
    su = f'{SITE}/learning-path/setup/'
    p = f'Open {su} and help me set up this practice environment one step at a time. Follow its section "Guide for the AI tutor". If you cannot open the page, try {su}plan.txt, and if that fails too, tell me instead of guessing.'
    write('setup', '0. Safe practice setup', f'<h1>0. Safe practice setup on a Mac</h1>{share(p, "Set this up with any AI: copy this prompt")}{md(SETUP)}', '# 0. Safe practice setup on a Mac\n\n' + SETUP)
    assert all('n' in v for v in V), 'video with an unknown topic'
    assert [v['n'] for v in V] == sorted(v['n'] for v in V), 'videos out of order'
    intro = ('For days away from the desk. They are in the same order as the plan, so watch the next one without a tick. A video can take the place of the reading for its session; do the practical part later. '
             'A star marks the one to watch if there is time for only one in a topic.\n\nAfterwards, explain the main idea aloud for two minutes, without notes. On a day with no wish to learn, rest and carry on another day.')
    care = 'These were chosen by title, description and speaker, not watched in full. Where a video and the official documentation disagree, trust the documentation.'
    vb, vx, last_t = [], [], None
    for i, v in enumerate(V, 1):
        if v['topic'] != last_t:
            if last_t: vb.append('</ul>')
            last_t = v['topic']; vb.append(f"<h2>{html.escape(last_t)}</h2><ul class=\"vids\">"); vx.append(f'## {last_t}')
        star = '&#9733; ' if v['star'] else ''
        vb.append(f"<li><label><input type=\"checkbox\" data-s=\"v-{v['vid']}\" aria-label=\"Watched video {i}\"> {i}.</label> {star}<a href=\"{v['url']}\">{html.escape(v['title'])}</a><small>{html.escape(v['why'])} <a href=\"/learning-path/{v['slug']}/#s{v['n']}\">Session {v['n']}: {html.escape(v['ses'])}</a></small></li>")
        vx.append(f"{i}. {'(first choice) ' if v['star'] else ''}{v['title']}: {v['url']}\n   {v['why']} Goes with session {v['n']}, {v['ses']}.")
    vb.append('</ul>')
    write('videos', 'Videos', f'<h1>Videos for days away from the desk</h1>{md(intro)}' + '\n'.join(vb) + f'<p class="muted">{care}</p>', '# Videos for days away from the desk\n\n' + intro + '\n\n' + '\n\n'.join(vx) + '\n\n' + care)
    iu = f'{SITE}/learning-path/'
    lead = f'The goal is to know each technology well enough to **judge a design or a piece of code, find the cause of a failure and explain it clearly**. The main plan has {main_n} one-hour sessions, about {main_w} weeks at five a week, one topic at a time. Two later topics add {later_n} more.'
    ip = f'Open {iu} and use it as my study plan. Ask which topic and session I am on, then open that topic\'s page and follow its section "Guide for the AI tutor". If you cannot open the pages, tell me instead of guessing what they say.'
    def items(c): return ''.join(
        f'<li><a href="/learning-path/{s}/">{k}. {t}</a><small>Sessions {a} to {b}, {w} <span class="pg" data-a="{a}" data-b="{b}"></span></small><small>{html.escape(g)}</small></li>' for k, s, t, w, a, b, g, m in idx if m == c)
    def text(x): return f'- {x[0]}. {x[2]}, sessions {x[4]} to {x[5]}, {x[3]}: {iu}{x[1]}/ (plain text: {iu}{x[1]}/plan.txt)'
    lis = '<li><a href="/learning-path/setup/">0. Safe practice setup on a Mac</a><small>One session, before the rest</small></li>' + items(True)
    write('', 'Learning path', f'<h1>Learning path</h1>{md(lead)}{share(ip, "Learn with any AI: copy this prompt")}<h2 id="topics">Main plan, in order</h2><ul class="books">{lis}</ul><h2 id="later">Later, in any order</h2><ul class="books">{items(False)}</ul><h2 id="videos">Away from the desk</h2><ul class="books"><li><a href="/learning-path/videos/">Videos, in plan order</a><small>{len(V)} videos to watch when sitting at a desk is not possible</small></li></ul>{md(ROUTINE)}{md(LEARNER)}<p class="muted">Ticks are kept only in this browser. Every page also has a plain-text copy at <code>plan.txt</code>.</p>',
          '# Learning path\n\n' + lead + '\n\n## Main plan, in order\n\n' + f'- 0. Safe practice setup on a Mac: {su}\n' + '\n'.join(text(x) for x in idx if x[7]) + '\n\n## Later, in any order\n\n' + '\n'.join(text(x) for x in idx if not x[7]) + f'\n\n## Away from the desk\n\n- Videos, in plan order: {iu}videos/ (plain text: {iu}videos/plan.txt)\n\n' + ROUTINE + '\n\n' + LEARNER)
    dst = ROOT / 'docs/learning-path'
    if dst.exists(): shutil.rmtree(dst)
    shutil.copytree(OUT, dst)
    print('built', sum(total), 'sessions;', len(TITLES), 'digest chapters linked')
main()
