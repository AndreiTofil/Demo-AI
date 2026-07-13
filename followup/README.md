# Follow-up automat lead-uri — demo (aplicație de test)

Script demo în **Python** (doar bibliotecă standard, fără dependențe) care
**simulează un follow-up automat** pentru o listă de lead-uri.

Pornind de la o listă de lead-uri (cu **status** — „nou" / „contactat" /
„fără răspuns" — și **dată ultim contact**), scriptul rulează o **verificare
zilnică simulată** și, pentru lead-urile fără răspuns de peste **X zile**,
generează automat un **mesaj de reminder** (email și/sau template WhatsApp)
**gata de trimis**.

> **Nu se trimite nimic.** Output-ul este strict text afișat în consolă și
> scris într-un fișier de log — un draft „gata de trimis", nu un mesaj trimis.

## Structură

```
followup/
  followup.py    # scriptul principal (verificare + generare reminder + log)
  leads.py       # lista de lead-uri de test (12) cu status + dată ultim contact
  templates.py   # template-urile mesajelor de reminder (email / WhatsApp)
  README.md
```

## Rulare

Fără dependențe externe — e nevoie doar de Python 3.

```bash
cd followup
python followup.py --today 2026-07-13 --days 7 --channel both
```

## Opțiuni

| Opțiune       | Implicit          | Descriere                                                        |
|---------------|-------------------|-----------------------------------------------------------------|
| `--today`     | data curentă      | Data „azi" simulată (`YYYY-MM-DD`), pentru rulare reproductibilă.|
| `--days`      | `7`               | Pragul X de zile fără răspuns peste care se generează reminder.  |
| `--channel`   | `email`           | Canalul mesajului: `email`, `whatsapp` sau `both`.               |
| `--log-file`  | `followup.log`    | Fișierul în care se scrie output-ul (pe lângă consolă).          |

## Cum funcționează

1. Citește lead-urile din `leads.py`.
2. Simulează verificarea zilnică pentru data dată (`--today`).
3. Selectează lead-urile cu status **„fără răspuns"** al căror ultim contact
   este mai vechi de **X zile** (le sortează de la cel mai „rece").
4. Pentru fiecare, generează mesajul de reminder din template-urile din
   `templates.py`, completând numele, data ultimului contact și numărul de zile.
5. Afișează mesajele în consolă **și** în `followup.log`, plus un rezumat final.

## Exemple

```bash
# Doar WhatsApp, prag de 10 zile
python followup.py --today 2026-07-13 --days 10 --channel whatsapp

# Prag agresiv de 3 zile, ambele canale
python followup.py --today 2026-07-13 --days 3 --channel both

# Prag mare — niciun lead eligibil (mesaj „Nimic de trimis")
python followup.py --today 2026-07-13 --days 90
```

## Notă

Toate datele (nume, email, telefon, firme) sunt **fictive**, doar pentru
testare. Scriptul **nu** trimite email-uri sau mesaje WhatsApp — este un demo
care doar afișează draft-urile.
