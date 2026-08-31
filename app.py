"""Scoring antifraude en tiempo real sobre transacciones"""
from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(ok=True, servicio="antifraude-scoring")


if __name__ == "__main__":
    app.run(port=8080)
