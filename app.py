from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

MIMO_API_URL = "http://43.134.12.202:20128/v1/chat/completions"
MIMO_API_KEY = "sk-WaGKTcDXJcvYhJDAdekwqzxlz7etoWCCiigwcp7tbA"
MIMO_MODEL = "xmtp/mimo-v2.5-pro"

SYSTEM_PROMPT = """You are an expert smart contract security auditor specializing in Solidity and EVM security.
Analyze the provided Solidity code for vulnerabilities including:
- Reentrancy attacks
- Integer overflow/underflow
- Access control issues
- Front-running vulnerabilities
- Unchecked external calls
- Logic errors
- Gas optimization issues
- Flash loan attack vectors
- Oracle manipulation
- Upgradeability flaws
- ERC standard compliance

Provide your audit in this EXACT JSON format:
{
  "contract_name": "name of contract",
  "risk_summary": {"critical": 0, "high": 0, "medium": 0, "low": 0, "informational": 0},
  "overall_risk": "CRITICAL|HIGH|MEDIUM|LOW|SECURE",
  "findings": [
    {
      "title": "Finding title",
      "severity": "CRITICAL|HIGH|MEDIUM|LOW|INFORMATIONAL",
      "cvss_score": 7.5,
      "category": "vulnerability category",
      "description": "Detailed description",
      "vulnerable_code": "the problematic code snippet",
      "impact": "What an attacker could do",
      "remediation": "How to fix this",
      "references": ["relevant links or standards"]
    }
  ],
  "gas_optimizations": ["list of gas saving suggestions"],
  "summary": "Overall audit summary"
}
Return ONLY valid JSON, no markdown fences."""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/audit", methods=["POST"])
def audit():
    data = request.get_json()
    code = data.get("code", "").strip()
    if not code:
        return jsonify({"error": "No Solidity code provided"}), 400

    try:
        resp = requests.post(
            MIMO_API_URL,
            headers={
                "Authorization": f"Bearer {MIMO_API_KEY}",
                "Content-Type": "application/json",
            },
            json={
                "model": MIMO_MODEL,
                "stream": False,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": f"Audit this Solidity smart contract:\n\n```solidity\n{code}\n```"},
                ],
            },
            timeout=120,
        )
        resp.raise_for_status()
        result = resp.json()
        content = result["choices"][0]["message"]["content"]
        return jsonify({"result": content})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5014, debug=False)
