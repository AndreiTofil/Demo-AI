"""Bază de cunoștințe hardcodată pentru chatbot — firmă fictivă de test.

Conține datele de bază ale firmei (program, locație) și o listă de întrebări
frecvente (FAQ) cu răspunsuri predefinite. Fiecare intrare are un set de
cuvinte-cheie folosite de logica de potrivire din `matcher.py`.
"""

# Informații generale despre firmă (fictive, doar pentru demo).
COMPANY = {
    "name": "Demo Company SRL",
    "tagline": "Servicii IT & consultanță (firmă fictivă de test)",
}

# Lista de FAQ. Fiecare intrare:
#   id        — identificator scurt
#   category  — categoria afișată (program / prețuri / locație / servicii)
#   question  — întrebarea „canonică" (afișată ca sugestie rapidă)
#   answer    — răspunsul predefinit (poate conține linii multiple)
#   keywords  — cuvinte/expresii care declanșează potrivirea
FAQS = [
    {
        "id": "program",
        "category": "Program",
        "question": "Care este programul de lucru?",
        "answer": (
            "Programul nostru de lucru este:\n"
            "• Luni–Vineri: 09:00–18:00\n"
            "• Sâmbătă: 10:00–14:00\n"
            "• Duminică: închis\n\n"
            "În afara programului ne poți lăsa un mesaj și revenim în "
            "următoarea zi lucrătoare."
        ),
        "keywords": [
            "program", "orar", "ore", "deschis", "inchis", "închis",
            "cand sunteti", "când sunteți", "weekend", "sambata", "sâmbătă",
            "duminica", "duminică", "lucrati", "lucrați", "disponibil",
        ],
    },
    {
        "id": "preturi",
        "category": "Prețuri",
        "question": "Cât costă serviciile voastre?",
        "answer": (
            "Prețurile noastre orientative (RON, fără TVA):\n"
            "• Consultanță IT — 250 RON/oră\n"
            "• Dezvoltare software — 320 RON/oră\n"
            "• Mentenanță lunară — de la 450 RON/lună\n"
            "• Găzduire web — de la 89 RON/lună\n\n"
            "Pentru o ofertă exactă adaptată nevoilor tale, îți putem "
            "pregăti o estimare personalizată."
        ),
        "keywords": [
            "pret", "preț", "preturi", "prețuri", "cost", "costa", "costă",
            "cat costa", "cât costă", "tarif", "tarife", "oferta", "ofertă",
            "buget", "cotatie", "cotație", "abonament", "plata", "plată",
            "cat ma costa", "cât mă costă", "bani",
        ],
    },
    {
        "id": "locatie",
        "category": "Locație",
        "question": "Unde sunteți localizați?",
        "answer": (
            "Ne găsești la:\n"
            "Str. Exemplu nr. 10, Sector 1, București\n\n"
            "Suntem la 5 minute de metrou și avem parcare pentru clienți. "
            "Lucrăm și remote pentru clienții din toată țara."
        ),
        "keywords": [
            "locatie", "locație", "unde", "adresa", "adresă", "sediu",
            "gasesc", "găsesc", "gasim", "găsim", "oras", "oraș", "bucuresti",
            "bucurești", "harta", "hartă", "parcare", "metrou", "cum ajung",
            "ajung la voi", "sunteti", "sunteți",
        ],
    },
    {
        "id": "servicii",
        "category": "Servicii",
        "question": "Ce servicii oferiți?",
        "answer": (
            "Oferim o gamă completă de servicii IT:\n"
            "• Consultanță IT și audit de securitate\n"
            "• Dezvoltare software la comandă\n"
            "• Găzduire web și backup cloud\n"
            "• Mentenanță și suport tehnic premium\n"
            "• Design grafic și instruire personal\n\n"
            "Spune-ne mai multe despre proiectul tău și te ghidăm către "
            "soluția potrivită."
        ),
        "keywords": [
            "servicii", "serviciu", "ce faceti", "ce faceți", "ce oferiti",
            "ce oferiți", "cu ce", "ocupati", "ocupați", "dezvoltare",
            "software", "consultanta", "consultanță", "gazduire", "găzduire",
            "hosting", "mentenanta", "mentenanță", "suport", "securitate",
            "audit", "design", "backup", "cloud", "instruire", "oferi",
        ],
    },
    {
        "id": "contact",
        "category": "Contact",
        "question": "Cum vă pot contacta?",
        "answer": (
            "Ne poți contacta astfel:\n"
            "• Telefon: 021 000 0000\n"
            "• Email: contact@demo-company.test\n"
            "• Sau chiar aici, prin acest chat.\n\n"
            "Dacă preferi să te sunăm noi, lasă-ne numele și emailul."
        ),
        "keywords": [
            "contact", "contactez", "telefon", "suna", "sună", "email",
            "mail", "numar", "număr", "vorbesc", "reprezentant", "vorbi cu",
        ],
    },
]

# Mesaj de întâmpinare afișat la deschiderea widget-ului.
GREETING = (
    "Bună! 👋 Sunt asistentul virtual Demo Company. "
    "Te pot ajuta cu informații despre program, prețuri, locație și servicii. "
    "Cu ce te pot ajuta?"
)

# Mesaj afișat când nicio întrebare din FAQ nu se potrivește — trecem la
# colectarea de lead pentru follow-up manual.
FALLBACK_INTRO = (
    "Hmm, la această întrebare preferăm să-ți răspundă un coleg din echipă. 🙂\n"
    "Lasă-ne datele tale și te contactăm noi cât mai curând."
)
