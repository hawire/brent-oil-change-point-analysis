from __future__ import annotations

import json
from pathlib import Path

from flask import Flask, jsonify, render_template_string

from src.bayesian_model import run_bayesian_analysis

app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<html>
  <head>
    <meta charset='utf-8'>
    <title>Brent Oil Bayesian Dashboard</title>
    <style>
      body { font-family: Arial, sans-serif; margin: 2rem; line-height: 1.5; }
      .card { border: 1px solid #ddd; border-radius: 8px; padding: 1rem; margin-bottom: 1rem; }
      code { background: #f3f3f3; padding: 0.2rem 0.4rem; }
    </style>
  </head>
  <body>
    <h1>Brent Oil Bayesian Change-Point Dashboard</h1>
    <div class="card">
      <h2>Model Overview</h2>
      <p>This dashboard exposes a simple Bayesian change-point model for a synthetic Brent-style price series.</p>
    </div>
    <div class="card">
      <h2>Posterior change point</h2>
      <p id="cp">Loading...</p>
    </div>
    <div class="card">
      <h2>Posterior summary</h2>
      <pre id="summary">Loading...</pre>
    </div>
    <script>
      fetch('/api/model').then(r => r.json()).then(data => {
        document.getElementById('cp').textContent = 'Estimated change point: ' + data.change_point;
        document.getElementById('summary').textContent = JSON.stringify(data.summary, null, 2);
      });
    </script>
  </body>
</html>
"""


@app.route("/")
def index():
    return render_template_string(HTML_TEMPLATE)


@app.route("/api/model")
def model_api():
    analysis = run_bayesian_analysis()
    result = analysis["result"]
    return jsonify(
        {
            "change_point": str(result["change_point"]),
            "posterior_tau": result["posterior_tau"],
            "summary": result["summary"],
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
