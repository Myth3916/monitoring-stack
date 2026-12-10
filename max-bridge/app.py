import os
import requests
from flask import Flask, request, jsonify
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)

MAX_TOKEN = os.environ.get("MAX_BOT_TOKEN", "")
MAX_CHAT_ID = os.environ.get("MAX_CHAT_ID", "")
MAX_API = "https://platform-api2.max.ru/messages"
DRY_RUN = not (MAX_TOKEN and MAX_CHAT_ID)


def send_max(text):
    if DRY_RUN:
        app.logger.warning("DRY-RUN (токен/chat_id не заданы). Текст алерта:\n%s", text)
        return {"dry_run": True}
    resp = requests.post(
        MAX_API,
        params={"chat_id": MAX_CHAT_ID},
        headers={"Authorization": MAX_TOKEN},
        json={"text": text},
        timeout=10,
        verify=False,
    )
    resp.raise_for_status()
    return resp.json()


def render(data):
    status = data.get("status", "unknown")
    icon = "🔴" if status == "firing" else "🟢"
    lines = [f"{icon} Alertmanager: {status}"]
    for a in data.get("alerts", []):
        ann = a.get("annotations", {})
        lbl = a.get("labels", {})
        lines.append(f"• {ann.get('summary', lbl.get('alertname', 'alert'))}")
        if ann.get("description"):
            lines.append(f"  {ann['description']}")
    return "\n".join(lines)


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.get_json(force=True)
    try:
        send_max(render(data))
        return jsonify(ok=True), 200
    except Exception as e:
        app.logger.error("MAX send failed: %s", e)
        return jsonify(ok=False, error=str(e)), 500


@app.route("/health")
def health():
    return jsonify(ok=True, dry_run=DRY_RUN)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)