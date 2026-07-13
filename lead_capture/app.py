"""Aplicație web de captare lead-uri — demo funcțional.

Flux:
  1. Vizitatorul completează un formular simplu (nume, email, telefon, mesaj).
  2. La trimitere, datele se salvează automat în:
       - o bază de date SQLite (`leads.db`) — sursa principală,
       - un fișier Excel local (`leads.xlsx`) — pentru echipa de vânzări.
  3. Se trimite o notificare (simulată ca email, afișată în consolă + log)
     către „responsabil vânzări".
  4. Un dashboard listează toate lead-urile capturate, sortabile după dată.

Rulează: `python app.py` și deschide http://localhost:5001
"""

import re

from flask import (
    Flask,
    flash,
    redirect,
    render_template,
    request,
    send_file,
    url_for,
)

import database
import excel_export
from notifications import SALES_REP_EMAIL, SALES_REP_NAME, notify_new_lead

app = Flask(__name__)
app.secret_key = "demo-lead-capture-secret"  # doar pentru mesaje flash (demo)

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@app.before_request
def _ensure_db():
    """Asigură existența tabelei înainte de prima cerere."""
    database.init_db()


def _validate(name, email):
    """Validare minimă: nume obligatoriu + email cu format plauzibil."""
    errors = []
    if not name:
        errors.append("Numele este obligatoriu.")
    if not email:
        errors.append("Emailul este obligatoriu.")
    elif not EMAIL_RE.match(email):
        errors.append("Emailul nu are un format valid.")
    return errors


@app.route("/")
def index():
    """Pagina cu formularul de captare lead."""
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    """Procesează formularul: validează, salvează, notifică."""
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    message = request.form.get("message", "").strip()

    errors = _validate(name, email)
    if errors:
        for err in errors:
            flash(err, "error")
        # Re-afișăm formularul păstrând ce a completat utilizatorul.
        return render_template(
            "index.html",
            name=name,
            email=email,
            phone=phone,
            message=message,
        )

    # 1. Salvare în SQLite (sursa principală).
    lead = database.add_lead(name, email, phone, message)

    # 2. Export automat în Excel local.
    excel_export.append_lead(lead)

    # 3. Notificare simulată către responsabil vânzări.
    notify_new_lead(lead)

    flash(
        f"Mulțumim, {name}! Lead-ul tău (#{lead['id']}) a fost înregistrat "
        f"și o notificare a fost trimisă către {SALES_REP_NAME}.",
        "success",
    )
    return redirect(url_for("thanks", lead_id=lead["id"]))


@app.route("/thanks/<int:lead_id>")
def thanks(lead_id):
    """Pagină de confirmare după trimitere."""
    return render_template(
        "thanks.html",
        lead_id=lead_id,
        sales_rep_name=SALES_REP_NAME,
        sales_rep_email=SALES_REP_EMAIL,
    )


@app.route("/dashboard")
def dashboard():
    """Dashboard cu toate lead-urile, sortabile după dată."""
    sort = request.args.get("sort", "desc")
    if sort not in ("asc", "desc"):
        sort = "desc"
    leads = database.get_leads(sort=sort)
    return render_template(
        "dashboard.html",
        leads=leads,
        sort=sort,
        total=len(leads),
    )


@app.route("/export/excel")
def export_excel():
    """Descarcă fișierul Excel cu toate lead-urile (reconstruit din SQLite)."""
    leads = database.get_leads(sort="asc")
    path = excel_export.rebuild_from_leads(leads)
    return send_file(
        path,
        as_attachment=True,
        download_name="leads.xlsx",
        mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )


if __name__ == "__main__":
    database.init_db()
    app.run(host="0.0.0.0", port=5001, debug=True)
