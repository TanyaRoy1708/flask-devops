from flask import Flask, jsonify
import os
import logging
from datetime import datetime, timezone

app = Flask(__name__)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

APP_NAME = os.getenv("APP_NAME", "DevOps-Flask-App")


@app.route("/")
def home():
    return jsonify(
        message=f"Hello from {APP_NAME}!",
        timestamp=datetime.now(timezone.utc).isoformat()
    )


@app.route("/health")
def health():
    return jsonify(status="OK", service=APP_NAME)


@app.route("/metrics")
def metrics():
    return jsonify(
        service=APP_NAME,
        status="running",
        version="1.0.0"
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("APP_PORT", 5000)))
