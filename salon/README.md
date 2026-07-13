# Salon Serena — sistem demo de programări

Aplicație web **Python / Flask** pentru un salon fictiv de test. Permite
rezervarea online a unei programări și o afișează într-un calendar vizual
săptămânal, cu validare ca orele să nu se suprapună.

## Funcționalități

- **Formular de rezervare**: nume, serviciu, dată, oră — salvează programarea.
- **Mesaj de confirmare** generat automat la rezervare.
- **Reminder simulat cu 24h înainte** — cu un „moment simulat" reglabil poți
  vedea exact când s-ar declanșa reminderele.
- **Calendar vizual săptămânal** cu toate programările (navigare între săptămâni).
- **Validare anti-suprapunere**: salonul are o singură cabină/specialist, deci
  două programări nu pot ocupa același interval orar (durata fiecărui serviciu
  este luată în calcul). Validarea se face atomic pe server.

## Structură

```
app.py                 # aplicația Flask (rute /, /api/book, /api/bookings, /api/cancel, /api/reminders)
services.py            # lista de servicii (durată + preț) + utilitare ore/suprapuneri
storage.py             # persistență în bookings.json + verificare atomică a suprapunerii
templates/index.html   # formular + calendar vizual + listă + panou remindere
```

Programările se salvează în `bookings.json` (ignorat de git — date de test).

## Rulare

```bash
pip install -r ../requirements.txt   # doar Flask este necesar aici
cd salon
python app.py
```

Apoi deschide <http://localhost:5001> în browser.

1. Completează numele, alege serviciul, data și ora → **Confirmă programarea**.
2. Vezi mesajul de confirmare generat automat.
3. Programarea apare în calendarul săptămânal și în listă.
4. Încearcă să rezervi un interval care se suprapune → primești eroare de validare.
5. În panoul **Remindere**, reglează „momentul simulat" și apasă **Verifică**
   ca să vezi ce remindere s-ar trimite (fereastra de 24h înainte de programare).

## Notă

Salonul, serviciile și prețurile sunt **fictive**, exclusiv pentru demonstrație.
Confirmările și reminderele sunt **simulate** (afișate în interfață) — nu se
trimit SMS-uri sau e-mailuri reale.
