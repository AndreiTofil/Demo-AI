"""Script demo pentru follow-up automat al lead-urilor — firmă fictivă de test.

Fluxul (simulat):
1. Pornește de la o listă de lead-uri (status + dată ultim contact) din
   `leads.py`.
2. Simulează verificarea zilnică pentru o dată dată („azi"), fără să aștepte
   trecerea timpului real.
3. Pentru lead-urile fără răspuns de peste X zile, generează automat un mesaj
   de reminder (email și/sau WhatsApp) gata de trimis.
4. Afișează mesajele în consolă și le scrie într-un fișier de log.

IMPORTANT: Nimic nu se trimite efectiv. Output-ul este strict text în
consolă/log — un draft „gata de trimis", nu un mesaj trimis.

Exemple de rulare:
    python followup.py                       # azi = data curentă, prag 7 zile
    python followup.py --today 2026-07-13 --days 7
    python followup.py --channel whatsapp --days 10
    python followup.py --today 2026-07-13 --days 3 --channel both
"""

import argparse
import logging
from datetime import date, datetime

from leads import LEADS, STATUS_FARA_RASPUNS
from templates import render_email, render_whatsapp

# Nume luni în română pentru afișarea prietenoasă a datelor.
_MONTHS_RO = [
    "ianuarie", "februarie", "martie", "aprilie", "mai", "iunie",
    "iulie", "august", "septembrie", "octombrie", "noiembrie", "decembrie",
]

logger = logging.getLogger("followup")


def _parse_date(value):
    """Convertește un string YYYY-MM-DD într-un obiect date."""
    return datetime.strptime(value, "%Y-%m-%d").date()


def _human_date(d):
    """Formatează o dată ca «20 iunie 2026»."""
    return f"{d.day} {_MONTHS_RO[d.month - 1]} {d.year}"


def find_due_leads(leads, today, threshold_days):
    """Returnează lead-urile «fără răspuns» mai vechi decât pragul de zile.

    Fiecare element este un tuplu (lead, days_since_contact), sortat
    descrescător după numărul de zile (cele mai «reci» primele).
    """
    due = []
    for lead in leads:
        if lead["status"] != STATUS_FARA_RASPUNS:
            continue
        if not lead.get("last_contact"):
            # Fără dată de contact nu putem calcula vechimea — îl sărim.
            continue
        last = _parse_date(lead["last_contact"])
        days = (today - last).days
        if days >= threshold_days:
            due.append((lead, days))
    due.sort(key=lambda item: item[1], reverse=True)
    return due


def build_reminders(due_leads, channel):
    """Generează mesajele de reminder pentru lead-urile eligibile.

    Returnează o listă de dict-uri cu lead, zile și mesajele generate pe canalul
    (sau canalele) cerut(e).
    """
    reminders = []
    for lead, days in due_leads:
        last_human = _human_date(_parse_date(lead["last_contact"]))
        messages = {}
        if channel in ("email", "both"):
            messages["email"] = render_email(lead, days, last_human)
        if channel in ("whatsapp", "both"):
            messages["whatsapp"] = render_whatsapp(lead, days, last_human)
        reminders.append({"lead": lead, "days": days, "messages": messages})
    return reminders


def run_daily_check(today, threshold_days, channel):
    """Rulează o verificare zilnică simulată și loghează rezultatele."""
    logger.info("=" * 70)
    logger.info("VERIFICARE FOLLOW-UP AUTOMAT (simulat) — %s", _human_date(today))
    logger.info("Prag «fără răspuns»: %d zile  |  Canal: %s", threshold_days, channel)
    logger.info("Total lead-uri în bază: %d", len(LEADS))
    logger.info("=" * 70)

    due = find_due_leads(LEADS, today, threshold_days)

    if not due:
        logger.info("Niciun lead nu depășește pragul de %d zile. Nimic de trimis.",
                    threshold_days)
        return []

    logger.info("Lead-uri fără răspuns de peste %d zile: %d", threshold_days, len(due))
    reminders = build_reminders(due, channel)

    for i, reminder in enumerate(reminders, start=1):
        lead = reminder["lead"]
        logger.info("-" * 70)
        logger.info("[%d/%d] Lead #%d — %s  (fără răspuns de %d zile)",
                    i, len(reminders), lead["id"], lead["name"], reminder["days"])
        for ch, message in reminder["messages"].items():
            logger.info(">>> REMINDER %s (draft, gata de trimis — NU se trimite):",
                        ch.upper())
            for line in message.rstrip("\n").splitlines():
                logger.info("    %s", line)

    logger.info("-" * 70)
    total_msgs = sum(len(r["messages"]) for r in reminders)
    logger.info("REZUMAT: %d lead-uri eligibile, %d mesaje generate (0 trimise — demo).",
                len(reminders), total_msgs)
    logger.info("=" * 70)
    return reminders


def _build_arg_parser():
    parser = argparse.ArgumentParser(
        description="Demo follow-up automat pentru lead-uri (nu trimite nimic).",
    )
    parser.add_argument(
        "--today", type=_parse_date, default=date.today(),
        help="Data «azi» simulată (YYYY-MM-DD). Implicit: data curentă.",
    )
    parser.add_argument(
        "--days", type=int, default=7, dest="threshold_days",
        help="Pragul X de zile fără răspuns pentru a trimite reminder. Implicit: 7.",
    )
    parser.add_argument(
        "--channel", choices=("email", "whatsapp", "both"), default="email",
        help="Canalul mesajului de reminder. Implicit: email.",
    )
    parser.add_argument(
        "--log-file", default="followup.log",
        help="Fișierul de log în care se scrie output-ul. Implicit: followup.log.",
    )
    return parser


def main(argv=None):
    args = _build_arg_parser().parse_args(argv)

    if args.threshold_days < 0:
        args.threshold_days = 7

    # Log atât în consolă cât și în fișier.
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(args.log_file, mode="w", encoding="utf-8"),
        ],
    )

    run_daily_check(args.today, args.threshold_days, args.channel)


if __name__ == "__main__":
    main()
