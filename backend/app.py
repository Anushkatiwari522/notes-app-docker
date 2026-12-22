import os
import time
import logging

import pymysql
from flask import Flask, jsonify, request

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
log = app.logger


def get_conn():
    # All connection settings come from environment variables
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        database=os.environ["DB_NAME"],
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=5,
        autocommit=True,
    )


def init_db():
    # Retry so the app survives a slow database start
    for attempt in range(1, 31):
        try:
            conn = get_conn()
            with conn.cursor() as cur:
                cur.execute(
                    "CREATE TABLE IF NOT EXISTS notes ("
                    "id INT AUTO_INCREMENT PRIMARY KEY,"
                    "text VARCHAR(255) NOT NULL,"
                    "created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)"
                )
            conn.close()
            log.info("Database ready")
            return
        except Exception as exc:
            log.warning("DB not ready (attempt %s/30): %s", attempt, exc)
            time.sleep(2)
    raise RuntimeError("Could not connect to the database")


init_db()


@app.get("/health")
def health():
    try:
        conn = get_conn()
        with conn.cursor() as cur:
            cur.execute("SELECT 1")
        conn.close()
        return jsonify(status="ok"), 200
    except Exception as exc:
        log.error("Health check failed: %s", exc)
        return jsonify(status="db_unavailable"), 503


@app.get("/notes")
def list_notes():
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("SELECT id, text, created_at FROM notes ORDER BY id DESC")
        rows = cur.fetchall()
    conn.close()
    for r in rows:
        r["created_at"] = str(r["created_at"])
    return jsonify(rows)


@app.post("/notes")
def add_note():
    data = request.get_json(silent=True) or {}
    text = (data.get("text") or "").strip()
    if not text or len(text) > 255:
        return jsonify(error="text is required (max 255 chars)"), 400
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("INSERT INTO notes (text) VALUES (%s)", (text,))
        new_id = cur.lastrowid
    conn.close()
    log.info("Note %s created", new_id)
    return jsonify(id=new_id, text=text), 201


@app.delete("/notes/<int:note_id>")
def delete_note(note_id):
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("DELETE FROM notes WHERE id = %s", (note_id,))
    conn.close()
    log.info("Note %s deleted", note_id)
    return "", 204
