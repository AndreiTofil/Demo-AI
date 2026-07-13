# Generator Oferte PDF — Demo Company SRL (aplicație de test)

Aplicație web simplă în **Python / Flask** care generează oferte de preț în
format PDF pentru o firmă fictivă de test. Utilizatorul completează un
formular, vede un preview live cu totalurile, și descarcă PDF-ul **manual**
apăsând butonul „Generează PDF". Nimic nu se trimite automat prin email.

## Funcționalități

- Formular cu **nume client** și **listă de produse/servicii** (preț unitar + cantitate)
- **Listă de prețuri hardcodată** de test cu **10 produse** (`products.py`)
- **Calcul automat** subtotal + **TVA** (cotă configurabilă, implicit 19%)
- **Preview live** al ofertei (actualizat pe măsură ce completezi)
- Generare **PDF descărcabil** cu **logo placeholder** (desenat vectorial)
- **Antet și subsol editabile** direct din formular
- Output: PDF descărcabil — **NU** trimis automat; utilizatorul apasă „Generează" manual

## Structură

```
app.py              # aplicația Flask (rute: /, /preview, /generate)
quote.py            # calculul ofertei + generarea PDF (reportlab)
products.py         # lista de prețuri de test (10 produse) + cota TVA
templates/index.html# formular + preview live
requirements.txt    # dependențe
```

## Rulare

```bash
pip install -r requirements.txt
python app.py
```

Apoi deschide <http://localhost:5000> în browser.

1. Completează numele clientului.
2. Introdu cantități pentru produsele dorite (lasă gol pe cele neincluse).
3. Ajustează cota de TVA, antetul și subsolul dacă e nevoie.
4. Verifică preview-ul din dreapta.
5. Apasă **„Generează PDF"** pentru a descărca oferta.

## Notă

Datele firmei, produsele și prețurile sunt **fictive**, doar pentru testare.
PDF-urile generate sunt documente de test, fără valoare fiscală.

---

# Landing Page Servicii — Nova Solutions (aplicație de test)

În același repo există și un **landing page** modern și responsive pentru o
firmă fictivă de servicii (**Nova Solutions**), separat de generatorul de
oferte. Formularul de contact **salvează automat** fiecare submisie într-un
**CRM simplu (SQLite)**, apoi afișează o **pagină de confirmare**. Un
**mini-dashboard admin** listează toate submisiile.

## Funcționalități

- **Landing page** cu secțiuni: **hero**, **servicii**, **testimoniale**, **formular de contact**
- Design **modern & responsive** (fără dependențe frontend — CSS pur)
- Formularul de contact **salvează automat** în CRM (**SQLite**, `crm.db`)
- **Pagină de confirmare** cu rezumatul submisiei
- **Mini-dashboard admin** (`/admin`) cu tabel, KPI-uri și căutare live,
  protejat prin **autentificare HTTP Basic**

## Structură

```
site.py                 # aplicația Flask (rute: /, /contact, /confirmare, /admin)
crm.py                  # CRM simplu pe SQLite (init, salvare, listare submisii)
templates/base.html     # layout comun (navbar, footer, design system)
templates/landing.html  # landing page (hero, servicii, testimoniale, contact)
templates/confirmare.html # pagina de confirmare
templates/admin.html    # mini-dashboard admin
```

## Rulare

```bash
pip install -r requirements.txt
python site.py
```

Apoi deschide <http://localhost:5001> în browser. (Rulează pe portul **5001**,
deci poate porni în paralel cu generatorul de oferte de pe portul 5000.)

- Landing page: <http://localhost:5001/>
- Dashboard admin: <http://localhost:5001/admin>

## Autentificare admin

Dashboard-ul este protejat cu **HTTP Basic Auth**. Credențialele implicite
(doar pentru demo) sunt `admin` / `admin` și pot fi schimbate prin variabile
de mediu:

```bash
ADMIN_USER=numele_tau ADMIN_PASS=parola_ta python site.py
```

## Notă

Firma, serviciile, testimonialele și datele de contact sunt **fictive**, doar
pentru demonstrație. CRM-ul (`crm.db`) este un fișier SQLite local, ignorat de
git.
