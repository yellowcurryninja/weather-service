from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("users.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            email TEXT PRIMARY KEY,
            city TEXT
        )
    """)
    conn.close()

@app.route("/subscribe", methods=["POST"])
def subscribe():
    data = request.json
    email = data.get("email")
    city = data.get("city")

    if not email or not city:
        return jsonify({"error": "Missing fields"}), 400

    conn = sqlite3.connect("users.db")
    try:
        conn.execute("INSERT INTO users (email, city) VALUES (?, ?)", (email, city))
        conn.commit()
    except:
        return jsonify({"error": "Email already exists"}), 400
    finally:
        conn.close()

    return jsonify({"message": "Subscribed successfully!"})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)