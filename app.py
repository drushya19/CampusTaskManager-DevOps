
import os
import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)

DATABASE = "tasks.db"


def get_db():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row
    return db


def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT DEFAULT '',
                completed INTEGER DEFAULT 0
            )
        """)


# Initialize database when the application loads
init_db()


@app.route("/")
def home():
    return jsonify({
        "project": "Campus Task Manager",
        "message": "Application is running"
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/tasks", methods=["GET"])
def get_tasks():
    with get_db() as db:
        tasks = db.execute("SELECT * FROM tasks").fetchall()
    return jsonify([dict(task) for task in tasks])


@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json() or {}
    title = data.get("title", "").strip()

    if not title:
        return jsonify({"error": "Title is required"}), 400

    with get_db() as db:
        cursor = db.execute(
            "INSERT INTO tasks (title, description) VALUES (?, ?)",
            (title, data.get("description", ""))
        )
        task_id = cursor.lastrowid

    return jsonify({"id": task_id, "title": title}), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
