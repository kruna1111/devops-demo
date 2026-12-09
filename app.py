import os, socket, time
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)
START = time.time()

ENV = os.getenv("APP_ENV", "DEV")
BUILD = os.getenv("BUILD_NUMBER", "local")
COLORS = {"DEV": "#3b82f6", "TEST": "#f59e0b", "PROD": "#10b981"}

PAGE = """
<!doctype html>
<html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CI/CD Pipeline Demo</title>
<style>
 *{box-sizing:border-box}
 body{margin:0;font-family:Segoe UI,Arial,sans-serif;color:#e2e8f0;min-height:100vh;
  background:linear-gradient(135deg,#0b1020,#111c3a,#0b1020);background-size:300% 300%;
  animation:bg 14s ease infinite}
 @keyframes bg{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
 @keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
 @keyframes pulse{0%{box-shadow:0 0 0 0 var(--accent)}70%{box-shadow:0 0 0 10px transparent}100%{box-shadow:0 0 0 0 transparent}}
 .wrap{max-width:1000px;margin:0 auto;padding:40px 20px}
 .hero{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:30px}
 .badge{display:inline-flex;align-items:center;gap:8px;padding:8px 18px;border-radius:30px;
  background:var(--accent);color:#fff;font-weight:700;letter-spacing:2px;font-size:14px}
 .dot{width:10px;height:10px;border-radius:50%;background:#fff;animation:pulse 1.8s infinite}
 h1{font-size:44px;margin:18px 0 8px;line-height:1.1}
 h1 span{color:var(--accent)}
 .sub{color:#94a3b8;font-size:18px;max-width:480px}
 .art{animation:float 4s ease-in-out infinite}
 .flow{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:10px;margin:50px 0 30px}
 .step{text-align:center;width:110px}
 .icon{width:68px;height:68px;margin:0 auto 8px;border-radius:20px;display:flex;align-items:center;
  justify-content:center;font-size:30px;background:#1e293b;border:2px solid var(--accent);
  box-shadow:0 6px 24px rgba(0,0,0,.45)}
 .step small{color:#94a3b8}
 .arrow{color:var(--accent);font-size:26px}
 .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:16px}
 .card{background:rgba(30,41,59,.85);border:1px solid #334155;border-radius:16px;padding:22px}
 .card .k{color:#94a3b8;font-size:13px;text-transform:uppercase;letter-spacing:1px}
 .card .v{font-size:26px;font-weight:700;margin-top:6px}
 .ok{color:#10b981}
 .chips{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:34px 0 10px}
 .chip{padding:8px 16px;border-radius:20px;background:#1e293b;border:1px solid #334155;font-size:14px}
 footer{text-align:center;color:#64748b;margin-top:34px;font-size:14px}
</style></head>
<body style="--accent:{{color}}"><div class="wrap">
 <div class="hero">
  <div>
   <span class="badge"><span class="dot"></span>{{env}} ENVIRONMENT</span>
   <h1>CI/CD Pipeline <span>Demo</span></h1>
   <div class="sub">Every git push is tested, scanned, containerised and deployed automatically to AWS.</div>
  </div>
  <svg class="art" width="280" height="200" viewBox="0 0 280 200">
   <path d="M60 140a34 34 0 0 1 4-66 46 46 0 0 1 88-10 40 40 0 0 1 24 76z" fill="#1e293b" stroke="{{color}}" stroke-width="3"/>
   <rect x="92" y="96" width="70" height="14" rx="4" fill="{{color}}" opacity=".9"/>
   <rect x="92" y="116" width="70" height="14" rx="4" fill="{{color}}" opacity=".6"/>
   <circle cx="104" cy="103" r="3" fill="#fff"/><circle cx="104" cy="123" r="3" fill="#fff"/>
   <path d="M215 170l12-34 12 34-12-8z" fill="{{color}}"/>
   <circle cx="227" cy="146" r="4" fill="#0b1020"/>
  </svg>
 </div>
 <div class="flow">
  <div class="step"><div class="icon">&#128025;</div><b>GitHub</b><br><small>push code</small></div><div class="arrow">&#10140;</div>
  <div class="step"><div class="icon">&#128295;</div><b>Jenkins</b><br><small>pipeline</small></div><div class="arrow">&#10140;</div>
  <div class="step"><div class="icon">&#128269;</div><b>SonarQube</b><br><small>code scan</small></div><div class="arrow">&#10140;</div>
  <div class="step"><div class="icon">&#128051;</div><b>Docker</b><br><small>build image</small></div><div class="arrow">&#10140;</div>
  <div class="step"><div class="icon">&#9729;&#65039;</div><b>AWS EC2</b><br><small>deploy</small></div>
 </div>
 <div class="grid">
  <div class="card"><div class="k">Build</div><div class="v">#{{build}}</div></div>
  <div class="card"><div class="k">Server</div><div class="v" style="font-size:20px">{{host}}</div></div>
  <div class="card"><div class="k">Uptime</div><div class="v">{{uptime}} s</div></div>
  <div class="card"><div class="k">Health</div><div class="v ok">&#9679; Healthy</div></div>
 </div>
 <div class="chips">
  <span class="chip">Flask</span><span class="chip">Docker</span><span class="chip">Jenkins</span>
  <span class="chip">SonarQube</span><span class="chip">GitHub Webhooks</span><span class="chip">AWS EC2</span>
 </div>
 <footer>Built by Krunal Prajapati &bull; Deployed automatically by Jenkins on AWS</footer>
</div></body></html>
"""

@app.route("/")
def home():
    return render_template_string(
        PAGE, env=ENV, build=BUILD, host=socket.gethostname(),
        uptime=int(time.time() - START), color=COLORS.get(ENV, "#64748b"))

@app.route("/health")
def health():
    return jsonify(status="ok", env=ENV, build=BUILD)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
