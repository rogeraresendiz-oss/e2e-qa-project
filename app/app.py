import os
import re
import mysql.connector
from flask import Flask, render_template, request, redirect, url_for, session, flash

APP_VERSION = "1.0.0"
EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-change-me")


def get_conn():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER", "qa_user"),
        password=os.getenv("DB_PASSWORD", "qa_pass"),
        database=os.getenv("DB_NAME", "qa_app"),
    )


def run_query(sql, params=(), fetch=None, commit=False):
    conn = get_conn()
    try:
        cur = conn.cursor(dictionary=True)
        cur.execute(sql, params)
        result = None
        if fetch == "one":
            result = cur.fetchone()
        if commit:
            conn.commit()
        return result
    finally:
        conn.close()


@app.context_processor
def inject_version():
    return {"version": APP_VERSION}


@app.route("/")
def index():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        if not username or not password:
            error = "Username and password are required"
        else:
            # BUG-002 (v1.0.0): MySQL's default collation is case-insensitive,
            # so "admin123" is accepted for the password "Admin123".
            user = run_query(
                "SELECT id, username FROM users WHERE username=%s AND password=%s",
                (username, password),
                fetch="one",
            )
            if user:
                session["user"] = user["username"]
                return redirect(url_for("dashboard"))
            error = "Invalid username or password"
    return render_template("login.html", error=error)


@app.route("/register", methods=["GET", "POST"])
def register():
    error = None
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        if not username or not email or not password:
            error = "All fields are required"
        elif not EMAIL_REGEX.match(email):
            error = "Invalid email format"
        elif len(password) < 6:
            error = "Password must be at least 6 characters"
        else:
            exists = run_query("SELECT id FROM users WHERE username=%s", (username,), fetch="one")
            if exists:
                error = "Username already exists"
            else:
                run_query(
                    "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
                    (username, email, password),
                    commit=True,
                )
                flash("Registration successful. Please log in.", "success")
                return redirect(url_for("login"))
    return render_template("register.html", error=error)


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))
    return render_template("dashboard.html", username=session["user"])


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
