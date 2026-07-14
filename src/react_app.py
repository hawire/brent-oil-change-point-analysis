from __future__ import annotations

import json
from pathlib import Path

from flask import Flask, jsonify, render_template_string

from src.bayesian_model import run_bayesian_analysis
from src.eda import generate_eda_outputs

app = Flask(__name__)

INDEX_HTML = """
<!doctype html>
<html lang='en'>
  <head>
    <meta charset='utf-8'>
    <meta name='viewport' content='width=device-width, initial-scale=1'>
    <title>Brent Oil Change Point Dashboard</title>
    <style>
      body { font-family: Arial, sans-serif; margin: 2rem; background: #f7f7fb; color: #222; }
      .panel { background: white; border-radius: 12px; padding: 1rem 1.25rem; margin-bottom: 1rem; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }
      button { padding: 0.6rem 1rem; border: none; border-radius: 8px; background: #1f4ed8; color: white; cursor: pointer; }
      .metric { display: inline-block; margin-right: 1rem; }
    </style>
  </head>
  <body>
    <div class='panel'><h1>Brent Oil Change Point Dashboard</h1><p>Interactive view of real Brent prices, EDA, and Bayesian change-point estimates.</p></div>
    <div class='panel'><button id='refresh'>Refresh analysis</button></div>
    <div class='panel'><h2>EDA summary</h2><pre id='eda'></pre></div>
    <div class='panel'><h2>Bayesian posterior</h2><pre id='posterior'></pre></div>
    <script>
      async function loadData() {
        const [edaResp, bayesResp] = await Promise.all([fetch('/api/eda'), fetch('/api/model')]);
        const eda = await edaResp.json();
        const bayes = await bayesResp.json();
        document.getElementById('eda').textContent = JSON.stringify(eda.summary, null, 2);
        document.getElementById('posterior').textContent = JSON.stringify(bayes, null, 2);
      }
      document.getElementById('refresh').addEventListener('click', loadData);
      loadData();
    </script>
  </body>
</html>
"""

app = Flask(__name__)


@app.route("/")
def index():
    return render_template_string(INDEX_HTML)


@app.route("/api/eda")
def api_eda():
    eda = generate_eda_outputs()
    return jsonify({"summary": eda["summary"]})


@app.route("/api/model")
def api_model():
    analysis = run_bayesian_analysis()
    result = analysis["result"]
    return jsonify({
        "change_point": str(result["change_point"]),
        "posterior_tau": result["posterior_tau"],
        "summary": result["summary"],
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
