"""Notificare simulată către „responsabil vânzări" la fiecare lead nou.

Într-un sistem real aici s-ar trimite un email (SMTP) sau un mesaj Slack.
Pentru demo, notificarea este *simulată*: se afișează în consolă un email
formatat și se scrie în fișierul de log `notifications.log`.
"""

from datetime import datetime
from pathlib import Path

# Destinatarul fictiv al notificărilor.
SALES_REP_EMAIL = "responsabil.vanzari@demo-company.ro"
SALES_REP_NAME = "Responsabil Vânzări"

LOG_PATH = Path(__file__).with_name("notifications.log")


def notify_new_lead(lead):
    """Simulează trimiterea unui email de notificare pentru un lead nou.

    Afișează în consolă și scrie într-un log un „email" formatat. Returnează
    textul mesajului pentru a putea fi afișat și în interfața web.
    """
    sent_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    body = (
        f"Către: {SALES_REP_NAME} <{SALES_REP_EMAIL}>\n"
        f"Subiect: [Lead nou] {lead['name']} — captat pe {lead['created_at']}\n"
        "----------------------------------------------------------\n"
        f"  Nume:     {lead['name']}\n"
        f"  Email:    {lead['email']}\n"
        f"  Telefon:  {lead['phone'] or '—'}\n"
        f"  Mesaj:    {lead['message'] or '—'}\n"
        "----------------------------------------------------------\n"
        f"Lead înregistrat cu ID #{lead['id']}. Vă rugăm să dați follow-up.\n"
    )

    banner = "=" * 60
    print(f"\n{banner}\n📧  NOTIFICARE EMAIL (simulată) — trimisă la {sent_at}\n{banner}")
    print(body)
    print(banner + "\n")

    with LOG_PATH.open("a", encoding="utf-8") as fh:
        fh.write(f"[{sent_at}] EMAIL SIMULAT\n{body}\n")

    return body
