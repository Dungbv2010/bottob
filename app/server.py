from flask import Flask, request
import requests
from .config import TOKEN, FLASK_PORT
from .db import get_db

app = Flask(__name__)

def send_notify(msg):
    with get_db() as conn:
        users = conn.execute(
            "SELECT chat_id FROM users WHERE is_on=1"
        ).fetchall()

    for (chat_id,) in users:
        requests.post(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            json={
                "chat_id": chat_id,
                "text": msg,
                "parse_mode": "Markdown"
            }
        )

def build_message(p):
    return (
        f"📦 Name: *{p.get('name')}*\n"
        f"💰 Giá: *{p.get('price')}*\n"
        f"🎁 Chênh: *{p.get('buy')}*\n"
        f"👉 {p.get('link')}"
    )

@app.route("/push", methods=["POST"])
def push():
    data = request.get_json(force=True, silent=True) or {}
    products = data.get("products", [])

    if not products:
        return {"error": "no products"}, 200

    for product in products:
        send_notify(build_message(product))

    return {"ok": True, "sent": len(products)}
