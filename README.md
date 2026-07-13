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

# Chatbot FAQ — widget flotant (aplicație de test)

A doua aplicație din acest repository: un **chatbot simplu pentru website**,
sub formă de **widget de chat flotant**, care răspunde la întrebări frecvente
**predefinite** (program, prețuri, locație, servicii) dintr-o **listă de FAQ
hardcodată**. Dacă întrebarea **nu se potrivește** cu niciun FAQ, chatbot-ul
colectează automat **numele + emailul** vizitatorului ca **lead calificat**
pentru follow-up manual.

## Funcționalități

- **Widget flotant** modern (buton în colț + fereastră de chat animată)
- **FAQ hardcodat** (`faq_data.py`): program, prețuri, locație, servicii, contact
- **Potrivire pe cuvinte-cheie** tolerantă la lipsa diacriticelor (`matcher.py`)
- **Sugestii rapide** (chip-uri) pentru întrebările frecvente
- **Colectare automată de lead** (nume + email) când nu există răspuns în FAQ
- Lead-urile se salvează local în `leads.json` (fără bază de date)
- Indicator „scrie…", stare „Online", stil modern de chat

## Structură

```
chatbot.py            # aplicația Flask (rute: /, /api/chat, /api/lead)
faq_data.py           # datele firmei + lista de FAQ hardcodată
matcher.py            # logica de potrivire întrebare → FAQ (cuvinte-cheie)
leads.py              # salvarea lead-urilor în leads.json + validare email
templates/chatbot.html# pagina demo + widget-ul de chat flotant
```

## Rulare

```bash
pip install -r requirements.txt
python chatbot.py
```

Apoi deschide <http://localhost:5001> și apasă butonul de chat din
colțul din dreapta-jos.

1. Pune o întrebare (sau apasă pe o sugestie): program, prețuri, locație, servicii.
2. Pentru o întrebare fără răspuns în FAQ, chatbot-ul îți cere numele și emailul.
3. Datele se salvează în `leads.json` pentru follow-up manual.

> Cele două aplicații rulează pe porturi diferite (oferte: `5000`,
> chatbot: `5001`), deci pot fi pornite în paralel.
