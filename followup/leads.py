"""Listă de lead-uri hardcodată de test — firmă fictivă.

Fiecare lead are:
- id, nume, email, telefon (date fictive)
- status: „nou" | „contactat" | „fără răspuns"
- last_contact: data ultimului contact (YYYY-MM-DD) sau None dacă nu a fost
  contactat încă (tipic pentru status „nou")

Datele sunt strict pentru testare — nicio persoană reală, niciun mesaj nu se
trimite efectiv.
"""

# Statusuri valide pentru un lead.
STATUS_NOU = "nou"
STATUS_CONTACTAT = "contactat"
STATUS_FARA_RASPUNS = "fără răspuns"

VALID_STATUSES = (STATUS_NOU, STATUS_CONTACTAT, STATUS_FARA_RASPUNS)

# 12 lead-uri de test cu status și dată ultim contact (fictive).
LEADS = [
    {"id": 1, "name": "Andrei Popescu", "email": "andrei.popescu@example.com",
     "phone": "+40721000001", "status": STATUS_FARA_RASPUNS, "last_contact": "2026-06-20"},
    {"id": 2, "name": "Maria Ionescu", "email": "maria.ionescu@example.com",
     "phone": "+40721000002", "status": STATUS_CONTACTAT, "last_contact": "2026-07-10"},
    {"id": 3, "name": "SC Alfa Distribution SRL", "email": "office@alfa.example.com",
     "phone": "+40721000003", "status": STATUS_FARA_RASPUNS, "last_contact": "2026-07-01"},
    {"id": 4, "name": "Ioana Georgescu", "email": "ioana.g@example.com",
     "phone": "+40721000004", "status": STATUS_NOU, "last_contact": None},
    {"id": 5, "name": "Vlad Dumitrescu", "email": "vlad.d@example.com",
     "phone": "+40721000005", "status": STATUS_FARA_RASPUNS, "last_contact": "2026-06-28"},
    {"id": 6, "name": "SC Beta Tech SA", "email": "contact@betatech.example.com",
     "phone": "+40721000006", "status": STATUS_FARA_RASPUNS, "last_contact": "2026-07-11"},
    {"id": 7, "name": "Elena Marin", "email": "elena.marin@example.com",
     "phone": "+40721000007", "status": STATUS_CONTACTAT, "last_contact": "2026-07-12"},
    {"id": 8, "name": "George Stan", "email": "george.stan@example.com",
     "phone": "+40721000008", "status": STATUS_FARA_RASPUNS, "last_contact": "2026-05-30"},
    {"id": 9, "name": "SC Gamma Consulting SRL", "email": "hello@gamma.example.com",
     "phone": "+40721000009", "status": STATUS_NOU, "last_contact": None},
    {"id": 10, "name": "Cristina Radu", "email": "cristina.radu@example.com",
     "phone": "+40721000010", "status": STATUS_FARA_RASPUNS, "last_contact": "2026-07-03"},
    {"id": 11, "name": "Mihai Ene", "email": "mihai.ene@example.com",
     "phone": "+40721000011", "status": STATUS_CONTACTAT, "last_contact": "2026-06-15"},
    {"id": 12, "name": "SC Delta Logistics SRL", "email": "office@delta.example.com",
     "phone": "+40721000012", "status": STATUS_FARA_RASPUNS, "last_contact": "2026-06-25"},
]
