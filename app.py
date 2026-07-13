"""Aplicație web Flask pentru generarea de oferte PDF — firmă fictivă de test.

Fluxul: utilizatorul completează formularul (nume client + produse cu
cantitate), vede un preview cu totalurile calculate (subtotal + TVA), și
apasă manual „Generează PDF" pentru a descărca oferta. Nimic nu se trimite
automat prin email — output-ul este strict un PDF descărcabil.
"""

from datetime import date

from flask import Flask, render_template, request, send_file, jsonify

from products import PRODUCTS, DEFAULT_VAT_RATE
from quote import build_quote, generate_pdf

app = Flask(__name__)

# Antet și subsol implicite, editabile din formular.
DEFAULT_HEADER = (
    "Demo Company SRL (firmă fictivă de test)\n"
    "Str. Exemplu nr. 10, București\n"
    "CUI: RO12345678  |  Tel: 021 000 0000"
)
DEFAULT_FOOTER = (
    "Ofertă generată automat — document de test, fără valoare fiscală.\n"
    "Vă mulțumim! Ofertă valabilă 30 de zile de la data emiterii."
)


def _parse_items(form):
    """Extrage liniile (product_id + cantitate) din datele formularului."""
    items = []
    for product in PRODUCTS:
        raw = form.get(f"qty_{product['id']}", "").strip()
        if not raw:
            continue
        try:
            quantity = float(raw)
        except ValueError:
            continue
        if quantity > 0:
            items.append({"product_id": product["id"], "quantity": quantity})
    return items


def _parse_vat(form):
    """Extrage cota de TVA din formular, cu valoare implicită sigură."""
    try:
        vat = float(form.get("vat_rate", DEFAULT_VAT_RATE))
    except (ValueError, TypeError):
        vat = DEFAULT_VAT_RATE
    return vat if vat >= 0 else DEFAULT_VAT_RATE


@app.route("/")
def index():
    """Pagina principală cu formularul de creare a ofertei."""
    return render_template(
        "index.html",
        products=PRODUCTS,
        default_vat=DEFAULT_VAT_RATE,
        default_header=DEFAULT_HEADER,
        default_footer=DEFAULT_FOOTER,
        today=date.today().strftime("%d.%m.%Y"),
    )


@app.route("/preview", methods=["POST"])
def preview():
    """Returnează un preview JSON cu liniile și totalurile calculate."""
    items = _parse_items(request.form)
    vat_rate = _parse_vat(request.form)
    quote = build_quote(request.form.get("client_name", ""), items, vat_rate)
    return jsonify(quote)


@app.route("/generate", methods=["POST"])
def generate():
    """Generează și returnează PDF-ul ofertei ca fișier descărcabil."""
    items = _parse_items(request.form)
    vat_rate = _parse_vat(request.form)
    client_name = request.form.get("client_name", "")
    header_text = request.form.get("header_text", DEFAULT_HEADER).strip() or DEFAULT_HEADER
    footer_text = request.form.get("footer_text", DEFAULT_FOOTER).strip() or DEFAULT_FOOTER

    quote = build_quote(client_name, items, vat_rate)
    pdf_buffer = generate_pdf(quote, header_text, footer_text)

    safe_client = "".join(
        c for c in quote["client_name"] if c.isalnum() or c in " -_"
    ).strip().replace(" ", "_") or "client"
    filename = f"oferta_{safe_client}_{date.today().isoformat()}.pdf"

    return send_file(
        pdf_buffer,
        mimetype="application/pdf",
        as_attachment=True,
        download_name=filename,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
