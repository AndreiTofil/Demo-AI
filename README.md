> **Acest repo conține mai multe demo-uri.** Pe lângă generatorul de oferte
> de mai jos, vezi [`salon/`](salon/) — un **sistem de programări** pentru un
> salon fictiv (formular de rezervare, confirmare automată, remindere la 24h și
> calendar vizual cu validare anti-suprapunere).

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
