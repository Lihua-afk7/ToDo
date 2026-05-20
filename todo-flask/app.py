from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
DB = "todos.db"

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                done INTEGER DEFAULT 0
            )
        """)
        db.commit()

@app.route("/")
def index():
    filter = request.args.get("filter", "all")
    db = get_db()
    if filter == "active":
        tasks = db.execute("SELECT * FROM tasks WHERE done = 0").fetchall()
    elif filter == "done":
        tasks = db.execute("SELECT * FROM tasks WHERE done = 1").fetchall()
    else:
        tasks = db.execute("SELECT * FROM tasks").fetchall()

    total = db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
    done_count = db.execute("SELECT COUNT(*) FROM tasks WHERE done = 1").fetchone()[0]
    progress = round((done_count / total) * 100) if total else 0

    return render_template("index.html",
        tasks=tasks,
        filter=filter,
        progress=progress,
        done_count=done_count,
        total=total
    )

@app.route("/add", methods=["POST"])
def add():
    text = request.form.get("text", "").strip()
    if text:
        with get_db() as db:
            db.execute("INSERT INTO tasks (text) VALUES (?)", (text,))
            db.commit()
    return redirect(url_for("index"))

@app.route("/toggle/<int:task_id>")
def toggle(task_id):
    with get_db() as db:
        task = db.execute("SELECT done FROM tasks WHERE id = ?", (task_id,)).fetchone()
        if task:
            db.execute("UPDATE tasks SET done = ? WHERE id = ?", (1 - task["done"], task_id))
            db.commit()
    return redirect(request.referrer or url_for("index"))

@app.route("/delete/<int:task_id>")
def delete(task_id):
    with get_db() as db:
        db.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        db.commit()
    return redirect(request.referrer or url_for("index"))

@app.route("/clear-done")
def clear_done():
    with get_db() as db:
        db.execute("DELETE FROM tasks WHERE done = 1")
        db.commit()
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
