from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS team(
        id INTEGER PRIMARY KEY,
        name TEXT,
        available INTEGER
    )
    """)

    cur.execute("SELECT COUNT(*) FROM team")

    if cur.fetchone()[0] == 0:
        members = [
            ("Siri",1),
            ("John",0),
            ("Alice",1),
            ("David",0)
        ]

        cur.executemany(
            "INSERT INTO team(name,available) VALUES (?,?)",
            members
        )

    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/members")
def members():

    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute("SELECT * FROM team")
    data = cur.fetchall()

    conn.close()

    return jsonify(data)

@app.route("/toggle/<int:id>", methods=["POST"])
def toggle(id):

    conn = sqlite3.connect("team.db")
    cur = conn.cursor()

    cur.execute("""
        UPDATE team
        SET available =
        CASE
            WHEN available = 1 THEN 0
            ELSE 1
        END
        WHERE id=?
    """,(id,))

    conn.commit()
    conn.close()

    return jsonify({"message":"Updated"})

if __name__ == "__main__":
    app.run(debug=True)