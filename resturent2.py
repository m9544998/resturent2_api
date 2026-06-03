from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)
DB_NAME = "restaurant.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS menu (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        item TEXT,
        price INTEGER
    )
    """)

    conn.commit()
    conn.close()

@app.route('/')
def home():
    return jsonify({"message": "Restaurant API Running"})

@app.route('/menu', methods=['POST'])
def add_item():
    data = request.get_json()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO menu (item, price) VALUES (?, ?)",
        (data["item"], data["price"])
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Menu item added"})

@app.route('/menu', methods=['GET'])
def get_menu():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM menu")
    rows = cursor.fetchall()

    conn.close()

    menu = []
    for row in rows:
        menu.append({
            "id": row[0],
            "item": row[1],
            "price": row[2]
        })

    return jsonify(menu)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)