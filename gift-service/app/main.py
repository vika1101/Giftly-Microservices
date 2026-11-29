
import os
import psycopg2
from flask import Flask, request, jsonify

app = Flask(__name__)


def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "giftly"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres"),
        port=os.getenv("DB_PORT", "5432")
    )


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "Gift Service is running"}), 200


@app.route("/gifts", methods=["GET"])
def get_gifts():
    category = request.args.get("category")

    conn = get_db_connection()
    cur = conn.cursor()

    if category:
        cur.execute(
            """
            SELECT id, name, category, price, description
            FROM gifts
            WHERE category = %s
            """,
            (category,)
        )
    else:
        cur.execute(
            "SELECT id, name, category, price, description FROM gifts"
        )

    rows = cur.fetchall()

    cur.close()
    conn.close()

    gifts = [
        {
            "id": row[0],
            "name": row[1],
            "category": row[2],
            "price": float(row[3]) if row[3] is not None else None,
            "description": row[4]
        }
        for row in rows
    ]

    return jsonify(gifts)


@app.route("/gifts", methods=["POST"])
def create_gift():
    data = request.get_json(silent=True) or {}

    name = data.get("name")
    category = data.get("category", "")
    price = data.get("price", 0)
    description = data.get("description", "")

    if not name:
        return jsonify({"error": "Gift name is required"}), 400

    try:
        price = float(price)
        if price < 0:
            return jsonify({"error": "Price cannot be negative"}), 400
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid price"}), 400

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO gifts (name, category, price, description)
        VALUES (%s, %s, %s, %s)
        RETURNING id
        """,
        (name, category, price, description)
    )

    gift_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({
        "message": "Gift created successfully",
        "id": gift_id
    }), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
