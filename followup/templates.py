"""Template-uri pentru mesajele de reminder (email și WhatsApp).

Mesajele sunt generate din aceste template-uri prin înlocuirea placeholder-elor
cu datele lead-ului. Nu se trimite nimic — rezultatul este doar text afișat în
consolă/log.
"""

# Datele „agentului" / firmei fictive care apar în mesaje.
SENDER = {
    "agent_name": "Ana Ghiveci",
    "company": "Demo Company SRL",
    "phone": "021 000 0000",
    "email": "vanzari@demo-company.example.com",
}


EMAIL_TEMPLATE = """\
Către: {name} <{email}>
Subiect: Revenim cu drag — mai sunteți interesat(ă)?

Bună ziua, {name},

Am revenit deoarece nu am mai primit un răspuns de la ultima noastră discuție
din {last_contact_human} (acum {days} zile). Ne-ar face plăcere să continuăm și
să vă ajutăm cu oferta potrivită.

Dacă mai sunteți interesat(ă), răspundeți la acest email sau sunați-ne la
{sender_phone}. Dacă momentul nu este potrivit, spuneți-ne și revenim mai
târziu.

Cu stimă,
{agent_name}
{company}
Tel: {sender_phone} | Email: {sender_email}
"""


WHATSAPP_TEMPLATE = """\
Către: {name} ({phone})

Bună ziua, {name}! 👋 Sunt {agent_name} de la {company}. Am discutat acum
{days} zile ({last_contact_human}) și voiam să verific dacă mai sunteți
interesat(ă) de oferta noastră. Vă putem ajuta cu detalii oricând.
Un răspuns scurt (DA / NU / mai târziu) ne ajută mult. Mulțumim! 🙏
"""


def render_email(lead, days, last_contact_human):
    """Construiește textul email-ului de reminder pentru un lead."""
    return EMAIL_TEMPLATE.format(
        name=lead["name"],
        email=lead["email"],
        days=days,
        last_contact_human=last_contact_human,
        sender_phone=SENDER["phone"],
        sender_email=SENDER["email"],
        agent_name=SENDER["agent_name"],
        company=SENDER["company"],
    )


def render_whatsapp(lead, days, last_contact_human):
    """Construiește textul mesajului WhatsApp de reminder pentru un lead."""
    return WHATSAPP_TEMPLATE.format(
        name=lead["name"],
        phone=lead["phone"],
        days=days,
        last_contact_human=last_contact_human,
        agent_name=SENDER["agent_name"],
        company=SENDER["company"],
    )
