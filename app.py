from flask import Flask, render_template, request, jsonify
from detector import analyse_text

app = Flask(__name__)

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/scan")
def scan():
    data = request.get_json(silent=True) or {}
    value = str(data.get("value", "")).strip()
    scan_type = data.get("type")

    if not value:
        return jsonify({"error": "Please enter a URL or email text."}), 400
    if len(value) > 5000:
        return jsonify({"error": "Input is too long (maximum 5,000 characters)."}), 400
    if scan_type not in {"url", "email"}:
        return jsonify({"error": "Choose URL Scanner or Email Scanner."}), 400

    return jsonify(analyse_text(value, scan_type))

if __name__ == "__main__":
    # Local development only. Do not expose Flask's debug server publicly.
    app.run(host="127.0.0.1", port=5000, debug=True)
