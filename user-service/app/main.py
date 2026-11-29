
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
    return jsonify({"status": "User Service is running"}), 200


@app.route("/users", methods=["GET"])
def get_users():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, name, age, interests FROM users")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    users = [
        {
            "id": row[0],
            "name": row[1],
            "age": row[2],
            "interests": row[3]
        }
        for row in rows
    ]

    return jsonify(users)


@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json(silent=True) or {}

    name = data.get("name")
    age = data.get("age")
    interests = data.get("interests", "")

    if not name:
        return jsonify({"error": "Name is required"}), 400

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO users (name, age, interests)
        VALUES (%s, %s, %s)
        RETURNING id
        """,
        (name, age, interests)
    )

    user_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return jsonify({
        "message": "User created successfully",
        "id": user_id
    }), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
