import os
import re
import sqlite3
from datetime import datetime, timezone
from difflib import SequenceMatcher
from flask import Flask, current_app, flash, g, redirect, render_template, request, url_for


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# Initialize and reuse a SQLite connection for each request.
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db(db_path):
    # Create the database schema once when the app starts.
    conn = sqlite3.connect(db_path)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT NOT NULL UNIQUE,
            description TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def create_app(db_path=None):
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "codealpha-data-redundancy"
    app.config["DATABASE"] = db_path or os.path.join(BASE_DIR, "records.db")
    app.teardown_appcontext(close_db)

    init_db(app.config["DATABASE"])

    @app.route("/", methods=["GET", "POST"])
    def index():
        if request.method == "POST":
            form = {
                "name": request.form.get("name", "").strip(),
                "email": request.form.get("email", "").strip(),
                "phone": request.form.get("phone", "").strip(),
                "description": request.form.get("description", "").strip(),
            }

            errors = validate_form(form)
            if errors:
                flash("Please correct the highlighted issues.", "error")
                return render_template("index.html", records=fetch_records(), form=form, errors=errors)

            normalized = normalize_record(form)
            status = classify_submission(normalized, fetch_records())
            if status == "Duplicate":
                flash("Duplicate: This submission matches an existing email or phone number. It was rejected.", "error")
                return render_template("index.html", records=fetch_records(), form=form, errors={})
            if status == "Possible Match":
                flash("Possible match: A possible duplicate was detected. Review the record before accepting it.", "warning")
                return render_template("index.html", records=fetch_records(), form=form, errors={})

            try:
                save_record(normalized)
            except sqlite3.IntegrityError:
                flash("The email or phone number already exists in the database.", "error")
                return render_template("index.html", records=fetch_records(), form=form, errors={})

            flash("Record accepted and saved successfully.", "success")
            return redirect(url_for("index"))

        return render_template("index.html", records=fetch_records(), form={}, errors={})

    @app.route("/delete/<int:record_id>", methods=["POST"])
    def delete_record(record_id):
        conn = get_db()
        conn.execute("DELETE FROM records WHERE id = ?", (record_id,))
        conn.commit()
        flash("Record deleted successfully.", "success")
        return redirect(url_for("index"))

    return app


app = create_app()


def validate_form(form):
    # Validate and sanitize input before a submission is accepted.
    errors = {}
    if not re.fullmatch(r"[A-Za-z][A-Za-z .'-]{1,49}", form["name"]):
        errors["name"] = "Enter a valid name using letters and spaces."

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", form["email"]):
        errors["email"] = "Enter a valid email address."

    phone_digits = re.sub(r"\D", "", form["phone"])
    if len(phone_digits) < 7 or len(phone_digits) > 15:
        errors["phone"] = "Enter a phone number with 7 to 15 digits."

    if len(form["description"].strip()) < 10 or len(form["description"].strip()) > 300:
        errors["description"] = "Description should be between 10 and 300 characters."

    return errors


def normalize_record(form):
    # Normalize text values so the database stores consistent data.
    phone_digits = re.sub(r"\D", "", form["phone"])
    return {
        "name": re.sub(r"\s+", " ", form["name"]).strip().title(),
        "email": form["email"].strip().lower(),
        "phone": phone_digits,
        "description": re.sub(r"\s+", " ", form["description"]).strip(),
        "created_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def fetch_records():
    conn = get_db()
    rows = conn.execute(
        "SELECT id, name, email, phone, description, created_at FROM records ORDER BY created_at DESC"
    ).fetchall()
    return [dict(row) for row in rows]


def save_record(record):
    conn = get_db()
    conn.execute(
        "INSERT INTO records (name, email, phone, description, created_at) VALUES (?, ?, ?, ?, ?)",
        (
            record["name"],
            record["email"],
            record["phone"],
            record["description"],
            record["created_at"],
        ),
    )
    conn.commit()


def classify_submission(record, existing_records):
    # Compare new submissions against existing records to detect duplicates and near-duplicates.
    for existing in existing_records:
        if existing["email"].lower() == record["email"] or existing["phone"] == record["phone"]:
            return "Duplicate"

    for existing in existing_records:
        name_ratio = SequenceMatcher(None, existing["name"].lower(), record["name"].lower()).ratio()
        description_ratio = SequenceMatcher(None, existing["description"].lower(), record["description"].lower()).ratio()
        if max(name_ratio, description_ratio) >= 0.75:
            return "Possible Match"

    return "Unique"


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
