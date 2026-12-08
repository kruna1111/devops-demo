import os, socket, time
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)
START = time.time()

ENV = os.getenv("APP_ENV", "DEV")
BUILD = os.getenv("BUILD_NUMBER", "local")
COLORS = {"DEV": "#3b82f6", "TEST": "#f59e0b", "PROD": "#10b981"}

PAGE = """
<!doctype html><html><head><title>DevOps Demo</title>
<style>
 body{margin:0;font-family:Segoe UI,Arial;background:#0f172a;color:#e2e8f0;
      display:flex;justify-content:center;align-items:center;height:100vh}
 .card{background:#1e293b;padding:40px 56px;border-radius:16px;
       box-shadow:0 10px 40px rgba(0,0,0,.5);text-align:center;min-width:380px}
 .badge{display:inline-block;padding:6px 18px;border-radius:20px;color:#fff;
        font-weight:700;letter-spacing:2px;background:{{color}}}
 h1{margin:18px 0 6px} .sub{color:#94a3b8;margin-bottom:24px}
 table{width:100%;border-collapse:collapse;text-align:left}
 td{padding:8px 4px;border-top:1px solid #334155} td:first-child{color:#94a3b8}
 .ok{color:#10b981;font-weight:600}
</style></head><body><div class="card">
 <span class="badge">{{env}}</span>
 <h1>CI/CD Pipeline Demo</h1>
 <div class="sub">GitHub &rarr; Jenkins &rarr; SonarQube &rarr; Docker &rarr; AWS EC2</div>
 <table>
  <tr><td>Build</td><td>#{{build}}</td></tr>
  <tr><td>Server</td><td>{{host}}</td></tr>
  <tr><td>Uptime</td><td>{{uptime}} s</td></tr>
  <tr><td>Health</td><td class="ok">&#9679; Healthy</td></tr>
 </table></div></body></html>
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
