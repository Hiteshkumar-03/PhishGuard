import os
import sqlite3
from datetime import datetime, timezone
from flask import Flask, render_template, request, redirect, url_for, flash
from analyzer import analyze_url

app = Flask(__name__)
app.secret_key = "phishguard_individual_project_key"

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "scans.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS scans (
            scan_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            submitted_url TEXT NOT NULL,
            risk_score INTEGER NOT NULL,
            verdict TEXT NOT NULL,
            indicators TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


@app.route("/")
def index():
    conn = get_db()
    total = conn.execute("SELECT COUNT(*) FROM scans").fetchone()[0]
    safe = conn.execute("SELECT COUNT(*) FROM scans WHERE verdict = 'Safe'").fetchone()[0]
    suspicious = conn.execute("SELECT COUNT(*) FROM scans WHERE verdict = 'Suspicious'").fetchone()[0]
    phishing = conn.execute("SELECT COUNT(*) FROM scans WHERE verdict = 'Phishing'").fetchone()[0]
    recent = conn.execute("SELECT * FROM scans ORDER BY scan_id DESC LIMIT 5").fetchall()
    conn.close()

    return render_template(
        "index.html",
        total=total,
        safe=safe,
        suspicious=suspicious,
        phishing=phishing,
        recent=recent,
    )


@app.route("/scan", methods=["POST"])
def scan():
    raw_url = request.form.get("url", "").strip()
    if not raw_url:
        flash("Please enter a valid URL to analyze.", "error")
        return redirect(url_for("index"))

    result = analyze_url(raw_url)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    conn = get_db()
    cur = conn.execute(
        """
        INSERT INTO scans (timestamp, submitted_url, risk_score, verdict, indicators)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            timestamp,
            result["submitted_url"],
            result["risk_score"],
            result["verdict"],
            result["indicator_summary"],
        ),
    )
    scan_id = cur.lastrowid
    conn.commit()
    conn.close()

    return render_template("result.html", result=result, scan_id=scan_id, timestamp=timestamp)


@app.route("/history")
def history():
    conn = get_db()
    scans = conn.execute("SELECT * FROM scans ORDER BY scan_id DESC").fetchall()
    total = len(scans)
    safe = sum(1 for s in scans if s["verdict"] == "Safe")
    suspicious = sum(1 for s in scans if s["verdict"] == "Suspicious")
    phishing = sum(1 for s in scans if s["verdict"] == "Phishing")
    conn.close()

    return render_template(
        "history.html",
        scans=scans,
        total=total,
        safe=safe,
        suspicious=suspicious,
        phishing=phishing,
    )


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
