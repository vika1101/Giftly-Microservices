
import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

GIFT_SERVICE_URL = os.getenv(
    "GIFT_SERVICE_URL",
    "http://localhost:5002"
)


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "Recommendation Service is running"
    }), 200


@app.route("/recommendations", methods=["GET"])
def get_recommendations():
    category = request.args.get("category")
    max_price = request.args.get("max_price")

    try:
        response = requests.get(
            f"{GIFT_SERVICE_URL}/gifts",
            timeout=5
        )
        response.raise_for_status()
        gifts = response.json()

    except requests.RequestException:
        return jsonify({
            "error": "Gift Service is unavailable"
        }), 503

    if category:
        gifts = [
            gift for gift in gifts
            if gift["category"] and
            gift["category"].lower() == category.lower()
        ]

    if max_price:
        try:
            max_price = float(max_price)
            if max_price < 0:
                return jsonify({
                    "error": "Maximum price cannot be negative"
                }), 400

            gifts = [
                gift for gift in gifts
                if gift["price"] is not None
                and gift["price"] <= max_price
            ]

        except ValueError:
            return jsonify({
                "error": "Invalid maximum price"
            }), 400

    return jsonify({
        "count": len(gifts),
        "recommendations": gifts
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003)
