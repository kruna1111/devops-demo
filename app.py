import os, socket, time
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)
START = time.time()
ENV = os.getenv("APP_ENV", "DEV")
BUILD = os.getenv("BUILD_NUMBER", "local")
ENVCOL = {"DEV": "#3b82f6", "TEST": "#f59e0b", "PROD": "#10b981"}

PAGE = """
<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PixelCraft Studio | Web Design and Dual-Toned Branding</title>
<style>
 :root{--a:#4f46e5;--b:#ff6b4a;--ink:#0f172a;--soft:#f8fafc;--env:{{envcol}}}
 *{box-sizing:border-box;margin:0}
 body{font-family:Segoe UI,Arial,sans-serif;color:var(--ink);background:var(--soft);line-height:1.5}
 nav{display:flex;justify-content:space-between;align-items:center;padding:18px 6%;background:var(--ink);color:#fff}
 .logo{font-weight:800;font-size:22px;letter-spacing:1px}
 .logo i{font-style:normal;color:var(--b)}
 nav span{color:#cbd5e1;font-size:14px;margin-left:22px}
 .env{background:var(--env);color:#fff;padding:5px 14px;border-radius:20px;font-size:12px;font-weight:700;letter-spacing:1.5px}
 .hero{display:grid;grid-template-columns:1fr 1fr;min-height:480px}
 .hl{background:var(--ink);color:#fff;padding:70px 6%}
 .hr{background:linear-gradient(135deg,var(--b),#ff9a6b);display:flex;align-items:center;justify-content:center;padding:30px}
 .tag{display:inline-block;background:rgba(255,255,255,.12);padding:6px 14px;border-radius:20px;font-size:13px;margin-bottom:20px}
 h1{font-size:46px;line-height:1.12;margin-bottom:16px}
 h1 em{font-style:normal;background:linear-gradient(90deg,#818cf8,var(--b));-webkit-background-clip:text;background-clip:text;color:transparent}
 .hl p{color:#cbd5e1;max-width:460px;margin-bottom:28px}
 .btn{display:inline-block;padding:13px 26px;border-radius:10px;font-weight:700;text-decoration:none;margin-right:10px}
 .b1{background:var(--b);color:#fff}.b2{border:2px solid #475569;color:#fff}
 section{padding:64px 6%}
 h2{font-size:32px;margin-bottom:8px}.lead{color:#64748b;margin-bottom:34px}
 .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:22px}
 .card{background:#fff;border-radius:16px;padding:26px;box-shadow:0 6px 24px rgba(15,23,42,.07);border-top:5px solid var(--a)}
 .card:nth-child(even){border-top-color:var(--b)}
 .card h3{margin:12px 0 6px}.card p{color:#64748b;font-size:15px}
 .ic{width:46px;height:46px;border-radius:12px;background:linear-gradient(135deg,var(--a),var(--b))}
 .work{background:#fff}
 .tile{border-radius:16px;overflow:hidden;box-shadow:0 6px 24px rgba(15,23,42,.1)}
 .tile svg{display:block;width:100%;height:auto}
 .tile div{padding:14px 18px}.tile small{color:#64748b}
 .sw{display:flex;gap:6px;margin-top:8px}.sw b{width:22px;height:22px;border-radius:50%}
 .steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:18px;text-align:center}
 .step b{display:flex;width:54px;height:54px;border-radius:50%;margin:0 auto 10px;align-items:center;justify-content:center;color:#fff;font-size:20px;background:var(--a)}
 .step:nth-child(even) b{background:var(--b)}
 .stats{background:var(--ink);color:#fff;display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));text-align:center;gap:20px}
 .stats b{display:block;font-size:38px;color:var(--b)}
 .cta{background:linear-gradient(90deg,var(--a),var(--b));color:#fff;text-align:center}
 .cta .btn{background:#fff;color:var(--ink);margin-top:14px}
 footer{background:var(--ink);color:#94a3b8;text-align:center;padding:26px 6%;font-size:14px}
 footer b{color:#fff}
 @media(max-width:800px){.hero{grid-template-columns:1fr}h1{font-size:34px}nav span{display:none}}
</style></head><body>
<nav><div class="logo">PIXEL<i>CRAFT</i> <span>Services</span><span>Work</span><span>Process</span></div>
<div class="env">{{env}} ENVIRONMENT</div></nav>

<div class="hero">
 <div class="hl">
  <span class="tag">Web Design &amp; Dual-Toned Branding</span>
  <h1>We design brands that <em>stand out in two tones</em></h1>
  <p>Websites and identities built on a bold two-colour system, so your brand is recognised in a second and remembered for years.</p>
  <a class="btn b1" href="#work">See our work</a><a class="btn b2" href="#process">How we work</a>
 </div>
 <div class="hr">
  <svg width="420" height="320" viewBox="0 0 420 320">
   <rect x="10" y="10" width="400" height="290" rx="16" fill="#fff"/>
   <rect x="10" y="10" width="400" height="34" rx="16" fill="#0f172a"/>
   <circle cx="34" cy="27" r="6" fill="#ff6b4a"/><circle cx="54" cy="27" r="6" fill="#fbbf24"/><circle cx="74" cy="27" r="6" fill="#34d399"/>
   <rect x="30" y="64" width="180" height="150" rx="12" fill="#4f46e5"/>
   <rect x="210" y="64" width="180" height="150" rx="12" fill="#ff6b4a"/>
   <circle cx="210" cy="139" r="50" fill="#fff" opacity=".92"/>
   <path d="M210 89a50 50 0 0 1 0 100z" fill="#0f172a"/>
   <rect x="30" y="232" width="150" height="12" rx="6" fill="#0f172a"/>
   <rect x="30" y="256" width="250" height="10" rx="5" fill="#cbd5e1"/>
   <rect x="30" y="274" width="200" height="10" rx="5" fill="#cbd5e1"/>
   <rect x="300" y="240" width="90" height="34" rx="10" fill="#4f46e5"/>
  </svg>
 </div>
</div>

<section id="services"><h2>What we do</h2><p class="lead">Design, build and brand, all in one studio.</p>
 <div class="grid">
  <div class="card"><div class="ic"></div><h3>Web Design</h3><p>Fast, responsive websites with clean layouts that convert visitors into customers.</p></div>
  <div class="card"><div class="ic"></div><h3>Dual-Toned Branding</h3><p>Logos and colour systems built around two signature tones for instant recognition.</p></div>
  <div class="card"><div class="ic"></div><h3>UI / UX Design</h3><p>Interfaces tested with real users, so every click feels obvious.</p></div>
 </div></section>

<section id="work" class="work"><h2>Selected work</h2><p class="lead">Three brands, each defined by two tones.</p>
 <div class="grid">
  <div class="tile"><svg viewBox="0 0 300 180"><rect width="300" height="180" fill="#0f172a"/><circle cx="130" cy="90" r="46" fill="#4f46e5"/><circle cx="170" cy="90" r="46" fill="#ff6b4a" opacity=".9"/></svg>
   <div><b>Orbit Fintech</b><br><small>Brand identity and website</small><div class="sw"><b style="background:#4f46e5"></b><b style="background:#ff6b4a"></b></div></div></div>
  <div class="tile"><svg viewBox="0 0 300 180"><rect width="300" height="180" fill="#fff7ed"/><path d="M150 40l60 50-60 50-60-50z" fill="#ff6b4a"/><path d="M150 40l60 50H90z" fill="#0f766e"/></svg>
   <div><b>Saffron Foods</b><br><small>Packaging and web store</small><div class="sw"><b style="background:#ff6b4a"></b><b style="background:#0f766e"></b></div></div></div>
  <div class="tile"><svg viewBox="0 0 300 180"><rect width="300" height="180" fill="#eef2ff"/><rect x="95" y="45" width="55" height="90" rx="27" fill="#4f46e5"/><rect x="150" y="45" width="55" height="90" rx="27" fill="#f59e0b"/></svg>
   <div><b>Nimbus Health</b><br><small>Mobile app and branding</small><div class="sw"><b style="background:#4f46e5"></b><b style="background:#f59e0b"></b></div></div></div>
 </div></section>

<section id="process"><h2>Our process</h2><p class="lead">Simple, fast and transparent.</p>
 <div class="steps">
  <div class="step"><b>1</b><h3>Discover</h3><p>Goals and audience</p></div>
  <div class="step"><b>2</b><h3>Design</h3><p>Two-tone brand system</p></div>
  <div class="step"><b>3</b><h3>Build</h3><p>Responsive website</p></div>
  <div class="step"><b>4</b><h3>Launch</h3><p>Automated deployment</p></div>
 </div></section>

<section class="stats">
 <div><b>120+</b>Projects delivered</div><div><b>45</b>Happy clients</div>
 <div><b>8</b>Years of craft</div><div><b>99.9%</b>Uptime</div>
</section>

<section class="cta"><h2>Ready for a brand that pops?</h2><p>Let us design your two-tone identity.</p><a class="btn" href="#">Start a project</a></section>

<footer><b>CI/CD Pipeline Demo</b> &bull; {{env}} &bull; Build #{{build}} &bull; Server {{host}} &bull; Uptime {{uptime}}s<br>
Built by Krunal Prajapati &bull; Deployed automatically by Jenkins on AWS</footer>
</body></html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE, env=ENV, build=BUILD, host=socket.gethostname(),
                                  uptime=int(time.time() - START), envcol=ENVCOL.get(ENV, "#64748b"))

@app.route("/health")
def health():
    return jsonify(status="ok", env=ENV, build=BUILD)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
