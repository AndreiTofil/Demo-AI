"""Logica de potrivire a întrebărilor cu FAQ-urile predefinite.

Nu folosim AI/NLP — doar o potrivire simplă pe cuvinte-cheie, cu normalizare
(litere mici + eliminarea diacriticelor) ca să fie tolerantă la scrierea
fără diacritice. Dacă niciun FAQ nu depășește un prag minim de scor,
întoarcem None, iar aplicația trece la colectarea de lead.
"""

import unicodedata

from faq_data import FAQS

# Scor minim necesar pentru a considera o întrebare „potrivită".
_MIN_SCORE = 1


def normalize(text):
    """Litere mici, fără diacritice, spații normalizate."""
    text = text.lower().strip()
    # Descompune diacriticele și elimină semnele combinate (ă->a, ș->s...).
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    return " ".join(text.split())


def _score(message, keywords):
    """Numără câte cuvinte-cheie normalizate apar în mesaj."""
    score = 0
    for keyword in keywords:
        if normalize(keyword) in message:
            score += 1
    return score


def match_faq(user_message):
    """Întoarce FAQ-ul cel mai bine potrivit sau None.

    Alegem intrarea cu cel mai mare scor (număr de cuvinte-cheie găsite),
    cu condiția să atingă pragul minim.
    """
    if not user_message or not user_message.strip():
        return None

    message = normalize(user_message)

    best = None
    best_score = 0
    for faq in FAQS:
        score = _score(message, faq["keywords"])
        if score > best_score:
            best_score = score
            best = faq

    if best_score >= _MIN_SCORE:
        return best
    return None
