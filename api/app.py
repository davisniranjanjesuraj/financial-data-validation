from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

@app.route("/transactions")
def get_transactions():
    conn = sqlite3.connect("../database/finance.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM transactions")
    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]

    data = [dict(zip(columns, row)) for row in rows]
    conn.close()

    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)
