"""Aplicație web Flask pentru chatbot-ul FAQ — widget flotant.

Chatbot simplu pentru un website: răspunde la întrebări frecvente predefinite
(program, prețuri, locație, servicii) dintr-o listă hardcodată. Dacă întrebarea
nu se potrivește cu niciun FAQ, colectează automat numele și emailul
vizitatorului ca lead calificat pentru follow-up manual.

Rute:
  /            — pagină demo cu widget-ul de chat flotant
  /api/chat    — POST, întoarce răspunsul FAQ sau semnalează colectarea de lead
  /api/lead    — POST, salvează lead-ul (nume + email)
"""

from flask import Flask, render_template, request, jsonify

from faq_data import COMPANY, FAQS, GREETING, FALLBACK_INTRO
from matcher import match_faq
from leads import save_lead

app = Flask(__name__)


@app.route("/")
def index():
    """Pagina demo care încarcă widget-ul de chat."""
    # Trimitem sugestiile rapide (întrebările canonice) către interfață.
    suggestions = [
        {"id": faq["id"], "category": faq["category"], "question": faq["question"]}
        for faq in FAQS
    ]
    return render_template(
        "chatbot.html",
        company=COMPANY,
        greeting=GREETING,
        suggestions=suggestions,
    )


@app.route("/api/chat", methods=["POST"])
def api_chat():
    """Primește un mesaj și întoarce răspunsul potrivit.

    Răspuns JSON:
      matched=True  → answer + category (întrebare din FAQ)
      matched=False → collect_lead=True + intro (trecem la colectarea de lead)
    """
    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()

    faq = match_faq(message)
    if faq is not None:
        return jsonify({
            "matched": True,
            "category": faq["category"],
            "answer": faq["answer"],
        })

    return jsonify({
        "matched": False,
        "collect_lead": True,
        "answer": FALLBACK_INTRO,
    })


@app.route("/api/lead", methods=["POST"])
def api_lead():
    """Salvează un lead (nume + email) colectat din chat."""
    data = request.get_json(silent=True) or {}
    try:
        lead = save_lead(
            name=data.get("name", ""),
            email=data.get("email", ""),
            question=data.get("question", ""),
        )
    except ValueError as exc:
        return jsonify({"ok": False, "error": str(exc)}), 400

    return jsonify({
        "ok": True,
        "message": (
            f"Mulțumim, {lead['name']}! 🎉 Am notat datele tale și te "
            "contactăm în cel mai scurt timp pe adresa "
            f"{lead['email']}."
        ),
    })


if __name__ == "__main__":
    # Port 5001 ca să nu intre în conflict cu generatorul de oferte (app.py).
    app.run(host="0.0.0.0", port=5001, debug=True)
