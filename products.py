"""Listă de prețuri hardcodată de test — firmă fictivă.

Prețurile unitare sunt în RON, fără TVA.
"""

# Cota standard de TVA folosită în aplicație (procent).
DEFAULT_VAT_RATE = 19.0

# 10 produse/servicii de test cu preț unitar (RON, fără TVA).
PRODUCTS = [
    {"id": 1, "name": "Consultanță IT (oră)", "unit": "oră", "price": 250.00},
    {"id": 2, "name": "Dezvoltare software (oră)", "unit": "oră", "price": 320.00},
    {"id": 3, "name": "Găzduire web (lună)", "unit": "lună", "price": 89.00},
    {"id": 4, "name": "Licență software (buc)", "unit": "buc", "price": 1200.00},
    {"id": 5, "name": "Mentenanță lunară", "unit": "lună", "price": 450.00},
    {"id": 6, "name": "Design grafic (proiect)", "unit": "proiect", "price": 800.00},
    {"id": 7, "name": "Audit securitate", "unit": "buc", "price": 2500.00},
    {"id": 8, "name": "Instruire personal (zi)", "unit": "zi", "price": 1500.00},
    {"id": 9, "name": "Backup cloud (lună)", "unit": "lună", "price": 120.00},
    {"id": 10, "name": "Suport tehnic premium (lună)", "unit": "lună", "price": 350.00},
]


def get_product(product_id):
    """Returnează produsul cu id-ul dat sau None."""
    for product in PRODUCTS:
        if product["id"] == product_id:
            return product
    return None
