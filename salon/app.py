"""Demo Flask — sistem de programări pentru un salon fictiv („Salon Serena").

Funcționalități:
  * Formular de rezervare (nume, serviciu, dată, oră) care salvează programarea.
  * Mesaj de confirmare generat automat la crearea programării.
  * Reminder simulat cu 24h înainte (se poate testa cu un „acum" simulat).
  * Calendar vizual săptămânal cu toate programările existente.
  * Validare ca orele să nu se suprapună (o singură cabină / specialist).

Rulare:  cd salon && pip install -r ../requirements.txt && python app.py
Apoi deschide http://localhost:5001
"""

from datetime import datetime, timedelta

from flask import Flask, render_template, request, jsonify

import storage
from services import (
    SERVICES,
    WORK_START,
    WORK_END,
    get_service,
    to_minutes,
    format_date_ro,
)

app = Flask(__name__)

SALON_NAME = "Salon Serena"
SALON_PHONE = "07xx xxx xxx"


def booking_start_dt(booking):
    """datetime-ul de început al unei programări."""
    return datetime.strptime(f"{booking['date']} {booking['time']}", "%Y-%m-%d %H:%M")


def make_confirmation(booking):
    """Mesajul de confirmare generat automat la rezervare."""
    return (
        f"Salut, {booking['name']}! Programarea ta la {SALON_NAME} pentru "
        f"«{booking['service_name']}» este confirmată pentru "
        f"{format_date_ro(booking['date'])}, ora {booking['time']}. "
        f"Durată estimată: {booking['duration']} min. Te așteptăm! "
        f"Pentru modificări sau anulare, sună la {SALON_PHONE}."
    )


def make_reminder(booking):
    """Mesajul de reminder trimis cu 24h înainte."""
    return (
        f"⏰ Reminder {SALON_NAME}: mâine, {format_date_ro(booking['date'])} "
        f"la ora {booking['time']}, ai programare pentru "
        f"«{booking['service_name']}». Ne vedem curând!"
    )


def _validate(name, service_id, date, time):
    """Validează datele formularului. Returnează un mesaj de eroare sau None."""
    if not name.strip():
        return "Numele este obligatoriu."
    if get_service(service_id) is None:
        return "Serviciul selectat nu este valid."
    try:
        datetime.strptime(date, "%Y-%m-%d")
        datetime.strptime(time, "%H:%M")
    except ValueError:
        return "Data sau ora au un format invalid."

    service = get_service(service_id)
    start = to_minutes(time)
    end = start + service["duration"]
    if start < to_minutes(WORK_START) or end > to_minutes(WORK_END):
        return (
            f"Programarea trebuie să încapă în programul salonului "
            f"({WORK_START}–{WORK_END}). «{service['name']}» durează "
            f"{service['duration']} min."
        )
    return None


@app.route("/")
def index():
    return render_template(
        "index.html",
        services=SERVICES,
        salon_name=SALON_NAME,
        work_start=WORK_START,
        work_end=WORK_END,
        today=datetime.now().strftime("%Y-%m-%d"),
    )


@app.route("/api/bookings")
def api_bookings():
    """Toate programările (pentru randarea calendarului)."""
    return jsonify(storage.all_bookings())


@app.route("/api/book", methods=["POST"])
def api_book():
    """Creează o programare și returnează mesajul de confirmare."""
    name = request.form.get("name", "").strip()
    service_id = request.form.get("service_id", "")
    date = request.form.get("date", "")
    time = request.form.get("time", "")

    error = _validate(name, service_id, date, time)
    if error:
        return jsonify({"ok": False, "error": error}), 400

    booking, conflict = storage.add_booking(name, service_id, date, time)
    if conflict:
        conflict_end = to_minutes(conflict["time"]) + conflict["duration"]
        return jsonify({
            "ok": False,
            "error": (
                f"Interval ocupat: «{conflict['service_name']}» pentru "
                f"{conflict['name']} este deja programat între "
                f"{conflict['time']} și "
                f"{conflict_end // 60:02d}:{conflict_end % 60:02d} "
                f"pe {format_date_ro(conflict['date'])}. Alege altă oră."
            ),
        }), 409

    return jsonify({
        "ok": True,
        "booking": booking,
        "confirmation": make_confirmation(booking),
    })


@app.route("/api/cancel/<booking_id>", methods=["POST"])
def api_cancel(booking_id):
    """Anulează (șterge) o programare."""
    ok = storage.delete_booking(booking_id)
    return jsonify({"ok": ok})


@app.route("/api/reminders")
def api_reminders():
    """Simulează reminderele care ar fi trimise cu 24h înainte.

    Parametrul opțional `now` (ISO 'YYYY-MM-DDTHH:MM') permite testarea:
    reminderul unei programări se trimite când `now` intră în fereastra
    [start - 24h, start). Fără `now`, se folosește ora curentă a serverului.
    """
    now_param = request.args.get("now")
    if now_param:
        try:
            now = datetime.strptime(now_param, "%Y-%m-%dT%H:%M")
        except ValueError:
            now = datetime.now()
    else:
        now = datetime.now()

    due, scheduled = [], []
    for booking in storage.all_bookings():
        start = booking_start_dt(booking)
        remind_at = start - timedelta(hours=24)
        if start <= now:
            continue  # programare deja trecută
        entry = {
            "booking": booking,
            "remind_at": remind_at.strftime("%Y-%m-%d %H:%M"),
            "message": make_reminder(booking),
        }
        if now >= remind_at:
            due.append(entry)
        else:
            scheduled.append(entry)

    return jsonify({
        "now": now.strftime("%Y-%m-%d %H:%M"),
        "due": due,
        "scheduled": scheduled,
    })


if __name__ == "__main__":
    # Port 5001 ca să nu intre în conflict cu demo-ul de oferte (port 5000).
    app.run(host="0.0.0.0", port=5001, debug=True)
