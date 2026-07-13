# Planificator Conținut Social Media

Aplicație demo pentru planificarea conținutului pe rețelele sociale. Totul rulează
în browser, fără server sau build — datele se salvează local (`localStorage`).

## Cum o pornești

Deschide `index.html` direct în browser (dublu-click), sau servește folderul:

```bash
cd social-planner
python3 -m http.server 8000
# apoi deschide http://localhost:8000
```

## Funcționalități

### 📅 Calendar lunar
- Navigare între luni și buton „Astăzi”.
- Click pe o zi pentru a adăuga o postare.
- Fiecare postare are: **titlu**, **tip conținut** (carusel / video / poză),
  **dată publicare** și **status**.
- Postările apar direct în celula zilei, colorate după tipul de conținut.

### 🗂️ Board Kanban
Patru coloane care reflectă fluxul de lucru:

**Idee → În lucru → Programat → Publicat**

Tragi (drag & drop) cardurile dintr-o coloană în alta pentru a schimba statusul.

### ✨ Generator de idei
- Scrii nișa (ex: *salon de înfrumusețare*) și primești **10 idei de postări**,
  fiecare cu un tip de conținut sugerat și o scurtă justificare.
- Butonul „+ Adaugă” trimite ideea direct în board, pe coloana *Idee*.
- Sugestii rapide de nișe disponibile ca „chips”.

## Structura datelor unei postări

```json
{
  "id": "abc123",
  "title": "5 greșeli de îngrijire a tenului",
  "type": "carousel",      // carousel | video | photo
  "date": "2026-07-15",
  "status": "idea"          // idea | progress | scheduled | published
}
```

## Tehnologii
HTML + CSS + JavaScript vanilla, fără dependențe externe.
