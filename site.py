"""Landing page pentru o firmă fictivă de servicii — Nova Solutions (demo).

Aplicație web Flask cu un landing page modern și responsive (hero, servicii,
testimoniale, formular de contact). Formularul salvează automat fiecare
submisie într-un CRM simplu (SQLite, vezi ``crm.py``), apoi afișează o pagină
de confirmare. Ruta ``/admin`` expune un mini-dashboard cu toate submisiile,
protejat cu autentificare HTTP Basic.

Firma, serviciile și testimonialele sunt fictive — doar pentru demonstrație.
"""

import os
from functools import wraps

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    abort,
    Response,
)

import crm

app = Flask(__name__)

# Numele firmei fictive folosit peste tot în interfață.
COMPANY = "Nova Solutions"

# Credențialele pentru mini-dashboard-ul de admin. Configurabile prin variabile
# de mediu; valorile implicite sunt doar pentru demo — schimbă-le în producție.
ADMIN_USER = os.environ.get("ADMIN_USER", "admin")
ADMIN_PASS = os.environ.get("ADMIN_PASS", "admin")

# Serviciile prezentate în landing page (secțiunea „Servicii").
SERVICES = [
    {
        "icon": "💡",
        "title": "Consultanță IT",
        "desc": "Strategie tehnologică și arhitectură care aliniază investițiile IT la obiectivele tale de business.",
    },
    {
        "icon": "⚙️",
        "title": "Dezvoltare software",
        "desc": "Aplicații web și mobile la comandă, construite cu tehnologii moderne și scalabile.",
    },
    {
        "icon": "🎨",
        "title": "Design & Branding",
        "desc": "Identitate vizuală și experiențe UI/UX care fac brandul tău memorabil.",
    },
    {
        "icon": "📈",
        "title": "Marketing digital",
        "desc": "Campanii bazate pe date, SEO și conținut care aduc clienți reali, nu doar click-uri.",
    },
    {
        "icon": "🛠️",
        "title": "Mentenanță & Suport",
        "desc": "Monitorizare proactivă și suport tehnic rapid, ca totul să funcționeze non-stop.",
    },
    {
        "icon": "☁️",
        "title": "Soluții Cloud",
        "desc": "Migrare și optimizare cloud pentru performanță, securitate și costuri sub control.",
    },
]

# Testimoniale fictive afișate în landing page.
TESTIMONIALS = [
    {
        "quote": "Echipa Nova Solutions ne-a livrat platforma în timp record. Profesionalism de la primul până la ultimul email.",
        "author": "Andreea Ionescu",
        "role": "CEO, BrightRetail",
    },
    {
        "quote": "Am dublat traficul organic în șase luni. Comunicare excelentă și rezultate măsurabile.",
        "author": "Mihai Popescu",
        "role": "Fondator, GreenBox",
    },
    {
        "quote": "Suport tehnic impecabil. De fiecare dată când am avut o problemă, au rezolvat-o în minute.",
        "author": "Elena Dumitru",
        "role": "COO, LogiTrans",
    },
]

# Statistici (fictive) afișate în hero pentru credibilitate.
STATS = [
    {"value": "150+", "label": "Proiecte livrate"},
    {"value": "98%", "label": "Clienți mulțumiți"},
    {"value": "12", "label": "Ani de experiență"},
    {"value": "24/7", "label": "Suport tehnic"},
]


@app.before_request
def _ensure_db():
    """Se asigură că baza de date CRM există înainte de orice cerere."""
    crm.init_db()


def _requires_admin(view):
    """Decorator de autentificare HTTP Basic pentru rutele de admin."""

    @wraps(view)
    def wrapped(*args, **kwargs):
        auth = request.authorization
        if not auth or auth.username != ADMIN_USER or auth.password != ADMIN_PASS:
            return Response(
                "Autentificare necesară pentru dashboard-ul de admin.",
                401,
                {"WWW-Authenticate": 'Basic realm="Admin Dashboard"'},
            )
        return view(*args, **kwargs)

    return wrapped


@app.route("/")
def index():
    """Landing page-ul principal cu toate secțiunile."""
    return render_template(
        "landing.html",
        company=COMPANY,
        services=SERVICES,
        testimonials=TESTIMONIALS,
        stats=STATS,
        service_options=crm.SERVICES,
    )


@app.route("/contact", methods=["POST"])
def contact():
    """Primește formularul de contact, validează și salvează în CRM.

    La succes redirecționează către pagina de confirmare. La date invalide
    reafișează landing page-ul cu un mesaj de eroare, păstrând ce s-a completat.
    """
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    service = request.form.get("service", "").strip()
    message = request.form.get("message", "").strip()

    # Validare minimă: nume și email obligatorii, email care conține „@".
    errors = []
    if not name:
        errors.append("Numele este obligatoriu.")
    if not email or "@" not in email:
        errors.append("O adresă de email validă este obligatorie.")

    if errors:
        return (
            render_template(
                "landing.html",
                company=COMPANY,
                services=SERVICES,
                testimonials=TESTIMONIALS,
                stats=STATS,
                service_options=crm.SERVICES,
                errors=errors,
                form=request.form,
            ),
            400,
        )

    submission_id = crm.save_submission(name, email, phone, service, message)
    return redirect(url_for("confirmare", id=submission_id))


@app.route("/confirmare")
def confirmare():
    """Pagina de confirmare afișată după o submisie salvată cu succes."""
    submission_id = request.args.get("id", type=int)
    submission = None
    if submission_id:
        submission = next(
            (s for s in crm.list_submissions() if s["id"] == submission_id),
            None,
        )
    if submission is None:
        # Fără o submisie validă nu are sens pagina de confirmare.
        return redirect(url_for("index"))
    return render_template(
        "confirmare.html", company=COMPANY, submission=submission
    )


@app.route("/admin")
@_requires_admin
def admin():
    """Mini-dashboard de admin: toate submisiile din CRM."""
    submissions = crm.list_submissions()
    return render_template(
        "admin.html",
        company=COMPANY,
        submissions=submissions,
        total=len(submissions),
    )


if __name__ == "__main__":
    crm.init_db()
    # Port 5001 ca să poată rula alături de generatorul de oferte (app.py, 5000).
    app.run(host="0.0.0.0", port=5001, debug=True)
