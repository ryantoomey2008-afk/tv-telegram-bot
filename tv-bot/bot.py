from flask import Flask, request
import requests

app = Flask(__name__)

TOKEN = "PUT_YOUR_BOT_TOKEN_HERE"
CHAT_ID = "5410772166"

def send_telegram(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": text})

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    print("Received:", data)

    message = data.get("message", "TradingView Alert Triggered")
    send_telegram(message)

    return "ok"

app.run(port=5000)
