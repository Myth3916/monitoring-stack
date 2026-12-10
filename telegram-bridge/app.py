import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")
API = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"


def send_telegram(text):
    requests.post(API, json={"chat_id": CHAT_ID, "text": text}, timeout=10)


def render(data):
    status = data.get("status", "unknown")
    icon = "🔴" if status == "firing" else "🟢"
    lines = [f"{icon} Alertmanager: {status}"]
    for a in data.get("alerts", []):
        ann = a.get("annotations", {})
        lbl = a.get("labels", {})
        lines.append(f"• {ann.get('summary', lbl.get('alertname', 'alert'))}")
    return "\n".join(lines)


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(force=True)
    send_telegram(render(data))
    return jsonify(ok=True), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)