# Captare Lead-uri — demo funcțional (Python / Flask)

Un demo complet de **captare lead-uri**: un formular web simplu care, la
trimitere, **salvează automat** datele într-o bază de date **SQLite** și
într-un fișier **Excel** local, **trimite o notificare** (simulată ca email,
afișată în consolă + log) către „responsabil vânzări", și oferă un **dashboard**
care listează toate lead-urile, **sortabile după dată**.

## Funcționalități

- **Formular** cu câmpurile: nume `*`, email `*`, telefon, mesaj (validare minimă).
- **Salvare automată dublă** la trimitere:
  - `leads.db` — bază de date **SQLite** (sursa principală de adevăr);
  - `leads.xlsx` — fișier **Excel** local (append la fiecare lead nou).
- **Notificare simulată** către `responsabil.vanzari@demo-company.ro`:
  „email" formatat afișat în **consolă** și scris în `notifications.log`.
- **Dashboard** (`/dashboard`) care listează toate lead-urile, **sortabile după
  dată** (crescător/descrescător prin click pe antetul coloanei).
- **Export Excel** descărcabil din dashboard (reconstruit din SQLite).

## Structură

```
lead_capture/
├── app.py               # aplicația Flask (rute: /, /submit, /thanks, /dashboard, /export/excel)
├── database.py          # persistență SQLite (init, insert, listare sortabilă)
├── excel_export.py      # export/append în leads.xlsx (openpyxl)
├── notifications.py     # notificare email simulată (consolă + log)
├── templates/
│   ├── base.html        # layout + stiluri
│   ├── index.html       # formularul de lead
│   ├── thanks.html      # confirmare după trimitere
│   └── dashboard.html   # lista lead-urilor, sortabilă după dată
├── requirements.txt
└── README.md
```

Fișierele generate la rulare — `leads.db`, `leads.xlsx`, `notifications.log` —
nu sunt urmărite în git.

## Rulare

```bash
cd lead_capture
pip install -r requirements.txt
python app.py
```

Apoi deschide <http://localhost:5001> în browser.

1. Completează formularul și apasă **Trimite**.
2. În **terminal** vei vedea notificarea „email" simulată către responsabilul de vânzări.
3. Deschide **Dashboard** pentru a vedea toate lead-urile; apasă pe „Data captării" pentru a schimba sortarea.
4. Apasă **Descarcă Excel** pentru fișierul `leads.xlsx`.

## Notă

Datele firmei și ale destinatarului notificărilor sunt **fictive**, doar pentru
testare. Notificarea prin email este **simulată** (nu se trimit emailuri reale).
