"""Afficher les rapport de ventes compare la mémoire occupée par un liste et par un générateur"""

import sys

SALES = [
    ("clavier", "informatique", 25.0, 3),
    ("souris", "informatique", 12.5, 10),
    ("écran", "informatique", 180.0, 2),
    ("chaise", "mobilier", 95.0, 4),
    ("bureau", "mobilier", 240.0, 1),
    ("lampe", "mobilier", 30.0, 0),
    ("cahier", "papeterie", 2.5, 40),
    ("stylo", "papeterie", 1.2, 0),
]

def revenues(sales):
    """Retourne une liste des chiffres d'affaires de chaque vente"""
    return [prix * quantite for produit, categorie, prix, quantite in sales]


def sold_products(sales):
    """Retourne les noms des produits dont la quantité est > 0"""
    return [produit for produit, categorie, prix, quantite in sales if quantite > 0]


def revenue_by_product(sales):
    """Retourne un dictionnaire de produit - chiffre d'affaire"""
    return {produit: prix * quantite for produit, categorie, prix, quantite in sales}


def categories(sales):
    """Retourne un ensemble des catégories sans doublons"""
    return {categorie for produit, categorie, prix, quantite in sales}


def big_sales(sales, threshold):
    """Retourne les ventes dont (prix*quantite) > threshold"""
    for vente in sales:
        produit, categorie, prix, quantite = vente
        if prix * quantite > threshold:
            yield vente


def total(*amounts):
    """Retourne une somme de tous les montants"""
    result = 0

    for amount in amounts:
        result += amount

    return result


def format_amount(amount, **options):
    """Montant formaté suivi du symbole de la devise"""
    currency = options.get("currency", "€")
    return f"{amount:.2f} {currency}"


def run_checks():
    """Exécute les tests unitaires des fonctions avec les asserts"""

    # 1. revenues()
    assert revenues(SALES) == [75.0, 125.0, 360.0,380.0, 240.0, 0.0, 100.0, 0.0]
    assert revenues([]) == []

    # 2. sold_products()
    assert sold_products(SALES) == ["clavier", "souris", "écran", "chaise", "bureau","cahier"]
    assert sold_products([]) == []

    # 3. revenue_by_product()
    assert revenue_by_product(SALES) == {
        "clavier": 75.0,
        "souris": 125.0,
        "écran": 360.0,
        "chaise": 380.0,
        "bureau": 240.0,
        "lampe": 0.0,
        "cahier": 100.0,
        "stylo": 0.0
    }
    assert revenue_by_product([]) == {}

    # 4. categories()
    assert categories(SALES) == {"informatique", "mobilier", "papeterie"}
    assert categories([]) == set()

    # 5. big_sales()
    generator = big_sales(SALES, 200)

    assert iter(generator) is generator

    expected = [
        ("écran", "informatique", 180.0, 2),
        ("chaise", "mobilier", 95.0, 4),
        ("bureau", "mobilier", 240.0, 1)
    ]

    assert list(generator) == expected
    assert list(generator) == []

    assert list(big_sales([], 100)) == []

    # 6. total()
    assert total(1, 2, 3) == 6
    assert total(10, 20, 30, 40) == 100
    assert total() == 0

    # 7. format_amount()
    assert format_amount(12.5) == "12.50 €"
    assert format_amount(12.5, currency= "$") == "12.50 $"

    print("Tous les tests sont réusis !")


def main():
    """Exécute les tests et compare la mémoire occupée par une liste"""

    # 1. Vérification des fonctions
    run_checks()

    # 2. Rapport des ventes
    print("\n" + "=" * 45)
    print("           RAPPORT DES VENTES")
    print("=" * 45)

    # Chiffre d'affaires total
    total_revenue = total(*revenues(SALES))

    print(f"\nChiffre d'affaires total : {format_amount(total_revenue)}")

    # Chiffre d'affaires par produit
    print("\n--- CA PAR PRODUIT ---")

    for produit, ca in revenue_by_product(SALES).items():
        print(f"{produit:<15} : {format_amount(ca)}")

    # Categories
    print("\n--- CATEGORIES ---")

    for categorie in sorted(categories(SALES)):
        print(f"- {categorie}")

    # Grosses ventes
    print("\n--- VENTES SUPERIEURS A 100 € ---")

    for produit, categorie, prix, quantite in big_sales(SALES, 100):
        ca = prix * quantite
        print(f"{produit:<15} : {format_amount(ca)}")

    # 3. Comparaison de la memoire 
    print("\n" + "=" * 65)
    print("             COMPARAISON DE LA MEMOIRE")
    print("=" * 65)

    print(
        f"{'N':>12} | "
        f"{'Liste (octets)':>17} | "
        f"{'Générateur (octets)':>21} | "
    )

    print("-" * 65)
    for n in (1_000, 100_000, 1_000_000):
        values_list = [x * x for x in range(n)]
        values_generator = (x * x for x in range(n))

        list_size = sys.getsizeof(values_list)
        generator_size = sys.getsizeof(values_generator)

        print(
            f"{n:>12,} | "
            f"{list_size:>17,} | "
            f"{generator_size:>21,} | "
        )


if __name__ == "__main__":
    main()
