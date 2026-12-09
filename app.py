import os
import time
import socket
from flask import Flask, render_template_string, jsonify

app = Flask(__name__)

START = time.time()
ENV = os.getenv("ENV", "development")
BUILD = os.getenv("BUILD_NUMBER", "local")

PAGE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>DevOps Lab | CI/CD Portfolio</title>
<style>
:root {
  --bg:#080d1b; --panel:#10182a; --text:#f1f5ff;
  --muted:#96a5c0; --blue:#69a7ff; --violet:#a78bfa;
  --green:#4ade80; --border:rgba(148,163,184,.17);
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{
 margin:0;color:var(--text);line-height:1.6;
 font-family:Inter,system-ui,-apple-system,sans-serif;
 background:radial-gradient(ellipse at 75% 0%,#19264c,transparent 38%),var(--bg)
}
a{color:inherit;text-decoration:none}
.wrap{width:min(1120px,90%);margin:auto}
nav{display:flex;align-items:center;justify-content:space-between;padding:23px 0;border-bottom:1px solid var(--border)}
.logo{font-size:19px;font-weight:800}
.logo span{color:var(--blue)}
.navlinks{display:flex;gap:24px;color:var(--muted);font-size:13px}
.navlinks a:hover{color:white}
.pill{border:1px solid var(--border);border-radius:30px;padding:7px 12px;font-size:12px;color:var(--muted)}
.dot{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--green);margin-right:7px}
.hero{padding:78px 0 62px;display:grid;grid-template-columns:1.2fr .8fr;align-items:center;gap:50px}
.eyebrow{text-transform:uppercase;letter-spacing:2px;font-size:11px;font-weight:800;color:var(--blue)}
h1{font-size:clamp(40px,5.8vw,68px);line-height:1.07;letter-spacing:-3px;margin:18px 0}
.gradient{background:linear-gradient(100deg,#75b6ff,#bd9bff);color:transparent;background-clip:text}
.lead{color:var(--muted);font-size:16px;max-width:590px}
.actions{display:flex;gap:12px;flex-wrap:wrap;margin-top:28px}
.btn{padding:12px 18px;border-radius:10px;font-size:13px;font-weight:750;display:inline-block}
.primary{background:linear-gradient(110deg,#4f8df7,#8b70f5);color:white}
.secondary{border:1px solid var(--border);background:#ffffff06}
.btn:hover{transform:translateY(-2px)}
.terminal{background:#0b1221;border:1px solid #26334d;border-radius:16px;overflow:hidden;box-shadow:0 25px 80px #0005}
.termbar{padding:14px 17px;border-bottom:1px solid var(--border);display:flex;align-items:center;justify-content:space-between;font-size:11px;color:var(--muted)}
.traffic{display:flex;gap:5px}
.traffic i{width:8px;height:8px;border-radius:50%;background:#475569}
.traffic i:first-child{background:#fb7185}
.traffic i:nth-child(2){background:#fbbf24}
.traffic i:nth-child(3){background:#4ade80}
.terminal-body{padding:23px;font:12px/2 monospace}
.cmd{color:var(--green)}
.out{color:#a9b8d0}
.success{color:var(--green)}
section{padding:45px 0}
.section-head{margin-bottom:25px}
h2{font-size:29px;letter-spacing:-.8px;margin:5px 0}
.sub{color:var(--muted);font-size:14px;margin:0}
.metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.metric,.card,.pipeline,.step{border:1px solid var(--border);background:#10182abf;border-radius:14px;padding:21px}
.metric-label{color:var(--muted);font-size:12px}
.metric-value{font-size:23px;font-weight:800;margin:7px 0 3px;overflow-wrap:anywhere}
.metric-note{font-size:11px;color:var(--green)}
.pipe-flow{display:grid;grid-template-columns:repeat(5,1fr);gap:12px;align-items:stretch;margin-top:25px}
.node{position:relative;padding:18px 9px;text-align:center;border:1px solid #34415d;background:#111c32;border-radius:12px}
.node-icon{font-size:25px;margin-bottom:8px}
.node b{display:block;font-size:12px}
.node small{color:var(--muted);font-size:10px}
.node:not(:last-child):after{content:"→";position:absolute;right:-14px;top:38%;color:var(--blue);font-size:17px;z-index:1}
.node:last-child{border-color:#276746;background:#10271f}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:15px}
.card-icon{width:42px;height:42px;border-radius:12px;background:#4f8df71c;display:grid;place-items:center;font-size:21px;margin-bottom:16px}
.card h3,.step h3{margin:0 0 7px;font-size:16px}
.card p,.step p{margin:0;font-size:13px;color:var(--muted)}
.tag{display:inline-block;margin-top:17px;padding:5px 9px;border:1px solid var(--border);border-radius:6px;color:#b8c8e2;font-size:10px}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.step-num{font-size:12px;color:var(--blue);font-weight:800;margin-bottom:13px}
.cta{margin:30px 0 50px;padding:35px;border:1px solid #5366a755;border-radius:18px;background:linear-gradient(110deg,#17294b,#211c43);display:flex;align-items:center;justify-content:space-between;gap:20px}
.cta h2{margin-bottom:7px}
footer{padding:24px 0 35px;border-top:1px solid var(--border);display:flex;justify-content:space-between;gap:15px;flex-wrap:wrap;color:var(--muted);font-size:11px}
footer strong{color:var(--text)}
@media(max-width:760px){
 .hero{grid-template-columns:1fr;padding-top:50px;gap:30px}
 .metrics{grid-template-columns:repeat(2,1fr)}
 .cards{grid-template-columns:1fr}
 .steps{grid-template-columns:repeat(2,1fr)}
 .pipe-flow{grid-template-columns:1fr}
 .node:not(:last-child):after{content:"↓";right:50%;top:auto;bottom:-22px}
 .navlinks{gap:12px}
 .navlinks a:nth-child(2){display:none}
 h1{letter-spacing:-2px}
 .cta{align-items:flex-start;flex-direction:column}
}
</style>
</head>
<body>
<div class="wrap">
<nav>
 <a class="logo" href="/">K<span>.</span> DevOps Lab</a>
 <div class="navlinks">
  <a href="#pipeline">Pipeline</a>
  <a href="#architecture">Architecture</a>
  <a href="#learning">Learning</a>
 </div>
 <div class="pill"><span class="dot"></span>Portfolio Project</div>
</nav>

<header class="hero">
 <div>
  <div class="eyebrow">AWS × Jenkins × CI/CD</div>
  <h1>From code<br>to <span class="gradient">production.</span></h1>
  <p class="lead">A hands-on DevOps project demonstrating how application code moves from GitHub through Jenkins automation to a running application on AWS EC2.</p>
  <div class="actions">
   <a class="btn primary" href="#pipeline">Explore the pipeline ↘</a>
   <a class="btn secondary" href="/health" target="_blank">View health endpoint ↗</a>
  </div>
 </div>
 <div class="terminal">
  <div class="termbar">
   <div class="traffic"><i></i><i></i><i></i></div>
   <span>deployment-status.sh</span><span>LIVE VIEW</span>
  </div>
  <div class="terminal-body">
   <div class="cmd">$ git push origin main</div>
   <div class="out">→ Source code updated</div>
   <div class="cmd">$ jenkins pipeline</div>
   <div class="out">→ Build and deployment workflow</div>
   <div class="cmd">$ curl /health</div>
   <div class="success">✓ Health endpoint available</div>
   <div class="out">→ Environment: {{ env }}</div>
   <div class="out">→ Build: #{{ build }}</div>
   <div class="success">✓ Application is responding</div>
  </div>
 </div>
</header>

<section>
 <div class="section-head">
  <div class="eyebrow">Runtime overview</div>
  <h2>Application at a glance</h2>
  <p class="sub">Live values from the running Flask application.</p>
 </div>
 <div class="metrics">
  <div class="metric"><div class="metric-label">Environment</div><div class="metric-value">{{ env }}</div><div class="metric-note">● Runtime configuration</div></div>
  <div class="metric"><div class="metric-label">Build number</div><div class="metric-value">#{{ build }}</div><div class="metric-note">● Build metadata</div></div>
  <div class="metric"><div class="metric-label">Server hostname</div><div class="metric-value" style="font-size:17px">{{ host }}</div><div class="metric-note">● Host identity</div></div>
  <div class="metric"><div class="metric-label">Process uptime</div><div class="metric-value">{{ uptime }}s</div><div class="metric-note">● Since app started</div></div>
 </div>
</section>

<section id="pipeline">
 <div class="section-head">
  <div class="eyebrow">Continuous integration / continuous delivery</div>
  <h2>How the pipeline works</h2>
  <p class="sub">The journey from a code change to a running application.</p>
 </div>
 <div class="pipeline">
  <div class="pill"><span class="dot"></span>Pipeline workflow overview</div>
  <div class="pipe-flow">
   <div class="node"><div class="node-icon">⌘</div><b>GitHub</b><small>Version control</small></div>
   <div class="node"><div class="node-icon">⚙️</div><b>Jenkins</b><small>Automation</small></div>
   <div class="node"><div class="node-icon">✓</div><b>Build & Test</b><small>Validate changes</small></div>
   <div class="node"><div class="node-icon">☁️</div><b>AWS EC2</b><small>Compute server</small></div>
   <div class="node"><div class="node-icon">↗</div><b>Live App</b><small>HTTP service</small></div>
  </div>
  <p class="sub" style="margin-top:23px">This illustrates the intended workflow. Actual automation depends on the stages configured in your Jenkinsfile.</p>
 </div>
</section>

<section id="architecture">
 <div class="section-head">
  <div class="eyebrow">Technology stack</div>
  <h2>Tools behind the project</h2>
  <p class="sub">Practical DevOps building blocks and what they do.</p>
 </div>
 <div class="cards">
  <div class="card"><div class="card-icon">🐙</div><h3>Git & GitHub</h3><p>Track source code changes, maintain project history, and store code in a central repository.</p><span class="tag">VERSION CONTROL</span></div>
  <div class="card"><div class="card-icon">🔧</div><h3>Jenkins</h3><p>Automate repeatable workflow stages such as source checkout, validation, and deployment.</p><span class="tag">AUTOMATION</span></div>
  <div class="card"><div class="card-icon">☁️</div><h3>AWS EC2</h3><p>Run the application on a virtual server and practise networking, access control, and service management.</p><span class="tag">CLOUD COMPUTE</span></div>
  <div class="card"><div class="card-icon">🐍</div><h3>Python & Flask</h3><p>Serve the website and provide a lightweight HTTP endpoint for application health checks.</p><span class="tag">APPLICATION</span></div>
  <div class="card"><div class="card-icon">🩺</div><h3>Health checks</h3><p>Return machine-readable status information to help verify that the application endpoint responds.</p><span class="tag">BASIC MONITORING</span></div>
  <div class="card"><div class="card-icon">🔐</div><h3>Security practices</h3><p>Restrict SSH access, scope network rules carefully, and protect credentials used by deployment workflows.</p><span class="tag">SECURITY</span></div>
 </div>
</section>

<section id="learning">
 <div class="section-head">
  <div class="eyebrow">Project journey</div>
  <h2>Build it. Test it. Improve it.</h2>
  <p class="sub">Skills this project helps you practise.</p>
 </div>
 <div class="steps">
  <div class="step"><div class="step-num">01 / SOURCE</div><h3>Manage code</h3><p>Use Git commits, GitHub repositories, and version history.</p></div>
  <div class="step"><div class="step-num">02 / AUTOMATE</div><h3>Create a pipeline</h3><p>Define repeatable workflow stages in a Jenkinsfile.</p></div>
  <div class="step"><div class="step-num">03 / DEPLOY</div><h3>Run on AWS</h3><p>Deploy Flask to EC2 and verify application reachability.</p></div>
  <div class="step"><div class="step-num">04 / VERIFY</div><h3>Troubleshoot</h3><p>Inspect logs, investigate failures, and check application health.</p></div>
 </div>
</section>

<div class="cta">
 <div><div class="eyebrow">The goal</div><h2>Make every deployment repeatable.</h2><p class="sub">A practical learning project built around DevOps workflows.</p></div>
 <a class="btn primary" href="/health" target="_blank">Check application health ↗</a>
</div>

<footer>
 <div><strong>DevOps Lab</strong> · AWS EC2 + Jenkins CI/CD</div>
 <div>Built by Krunal Prajapati · Hands-on learning project</div>
</footer>
</div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        PAGE,
        env=ENV,
        build=BUILD,
        host=socket.gethostname(),
        uptime=int(time.time() - START)
    )

@app.route("/health")
def health():
    return jsonify(status="ok", env=ENV, build=BUILD)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
