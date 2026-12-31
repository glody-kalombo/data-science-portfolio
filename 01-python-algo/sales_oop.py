"""Traitement des données commeriales avec validation"""

class Sale:
    """Représente une vente de produit."""

    def __init__(self, product, category, price, quantity):
        """Initialise une vente après validation des données."""

        if not isinstance(product, str) or not product.strip():
            raise ValueError("Le nom du produit doit être une chaîne non vide")

        if price < 0:
            raise ValueError("Le prix ne peux pas être négatif")

        if not isinstance(quantity, int) or isinstance(quantity, bool):
            raise ValueError("La quantité doit être un entier")

        if quantity < 0:
            raise ValueError("La quantité ne peut pas être négative")

        self.product = product
        self.category = category
        self.price = price
        self.quantity = quantity

    def revenue(self):
        """Retourne le chiffre d'affaires de la vente"""
        return self.price * self.quantity

    def __repr__(self):
        """Retourne une représentation textuelle de l'objet"""
        return (
            f"Sale({self.product!r}, {self.category!r}, "
            f"{self.price!r}, {self.quantity!r})"
        )


class SalesReport:
    """Gère un ensemble des ventes et produit des statistiques"""

    def __init__(self):
        """Initialise un rapport avec une liste des ventes vide"""
        self.sales = []

    def add(self, sale):
        """Ajoute une vente au rapport"""
        self.sales.append(sale)

    def total_revenue(self):
        """Retourne le chiffre d'affaires total"""
        return sum(sale.revenue() for sale in self.sales)

    def revenue_by_category(self):
        """Calcule le chiffre d'affaires de chaque catégorie"""
        revenues = {}

        for sale in self.sales:
            category = sale.category

            if category not in revenues:
                revenues[category] = 0

            revenues[category] += sale.revenue()

        return revenues

    def best_sale(self):
        """Retourne la vente ayant généré le plus gros chiffre d'affaires"""
        if not self.sales:
            raise ValueError("Le rapport est vide")

        return max(self.sales, key=lambda sale: sale.revenue())


def load_sales(rows):
    """Retourne un sales report et une liste de rejet dans un tuple"""
    report = SalesReport()
    rejected = []

    for line_number, row in enumerate(rows, start=1):
        try:
            sale = Sale(*row)
            report.add(sale)

        except(ValueError, TypeError) as error:
            rejected.append((line_number, str(error)))

    return report, rejected

RAW_ROWS = [
    ("clavier", "informatique", 25.0, 3),
    ("souris", "informatique", 12.5, 10),
    ("", "mobilier", 95.0, 4),
    ("chaise", "mobilier", 95.0, 4),
    ("écran", "informatique", -180.0, 2),
    ("cahier", "papeterie", 2.5, 40),
    ("stylo", "papeterie", 1.2, 2.5),
]


def run_checks():
    """Vérifier les classes Sale, SalesReport et load_sales"""

    # 1. Tests de la classe Sale
    sale1 = Sale("clavier", "informatique", 25.0, 3)

    # Vérification des attributs
    assert sale1.product == "clavier"
    assert sale1.category == "informatique"
    assert sale1.price == 25.0
    assert sale1.quantity == 3

    # Vérification de revenue()
    assert sale1.revenue() == 75.0

    # Vérification de __repr__()
    assert repr(sale1) == (
        "Sale('clavier', 'informatique', 25.0, 3)"
    )

    # 2. Tests des erreurs de Sale
    # Produit vide 

    try:
        Sale("", 'informatique', 25.0, 3)
        assert False, "Une ValueError aurait dû être levée"
    except ValueError:
        pass

    # Produit composé d'espaces uniquement
    try:
        Sale("   ", 'informatique', 25.0, 3)
        assert False, "Une ValueError aurait dû être levée"
    except ValueError:
        pass

    # Prix négatif
    try:
        Sale('clavier', 'informatique', -1, 3)
        assert False, "Une ValueError aurait dû être levée"
    except ValueError:
        pass

    # Quantité négative
    try:
        Sale('clavier', 'informatique', 25.0, -3)
        assert False, "Une ValueError aurait dû être levée"
    except ValueError:
        pass

    # Quantité decimale
    try:
        Sale('clavier', 'informatique', 25.0, 2.5)
        assert False, "Une ValueError aurait dû être levée"
    except ValueError:
        pass

    # Quantité booléenne
    try:
        Sale('clavier', 'informatique', 25.0, True)
        assert False, "Une ValueError aurait dû être levée"
    except ValueError:
        pass

    # 3. Tests de SalesReport

    report = SalesReport()

    # Vérification du rapport vide
    assert report.sales == []
    assert report.total_revenue() == 0
    assert report.revenue_by_category() == {}

    # Ajout de plusieurs ventes
    sale2 = Sale("souris", "informatique", 12.5, 10)
    sale3 = Sale("écran", "informatique", 180.0, 2)
    sale4 = Sale("chaise", "mobilier", 95.0, 4)
    sale5 = Sale("cahier", "papeterie", 2.5, 40)

    report.add(sale1)
    report.add(sale2)
    report.add(sale3)
    report.add(sale4)
    report.add(sale5)

    # Vérification de add()
    assert len(report.sales) == 5
    assert sale1 in report.sales

    # Vérification de totalrevenue()
    assert report.total_revenue() == 1040.0

    # Vérification de revenue_by_category()
    expected_categories = {
        "informatique": 560.0,
        "mobilier": 380.0,
        "papeterie": 100.0
    }

    assert report.revenue_by_category() == expected_categories

    # Vérification de best_sale()
    assert report.best_sale() == sale4

    # Vérification de best_sale() sur un rapport vide
    empty_report = SalesReport()

    try:
        empty_report.best_sale()
        assert False, "Une ValueError aurait dû être levée."
    except ValueError:
        pass

    # 4. Tests de load_sales()

    loaded_report, rejected = load_sales(RAW_ROWS)

    # Vérifier les ventes acceptées
    assert len(loaded_report.sales) == 4

    # Vérifier les ventes rejetées
    assert len(rejected) == 3

    # Vérifier les numéros des lignes rejetées
    assert [line for line, message in rejected] == [3, 5, 7]

    # Vérifier les raisons des rejets
    assert "non vide" in rejected[0][1]
    assert "négatif" in rejected[1][1]
    assert "entier" in rejected[2][1]

    # Vérifier le chiffre d'affaires des ventes chargées
    assert loaded_report.total_revenue() == 680.0

    print("Tous les tests sont réussis !")


def main():
    """Exécute les tests et affiche le rapport commercial."""

    # 1. Exécuter les vérifications
    run_checks()

    # 2. Charger les données
    report, rejected = load_sales(RAW_ROWS)

    # 3. Afficher le rapport
    print("\n========== RAPPORT COMMERCIAL ==========")

    print(f"\nNombre de ventes acceptées : {len(report.sales)}")
    print(f"Chiffre d'affaires total : {report.total_revenue():.2f} €")

    # 4. Chiffre d'affaires par catégorie
    print("\n--- CHIFFRE D'AFFAIRES PAR CATÉGORIE ---")

    for category, revenue in report.revenue_by_category().items():
        print(f"{category:<15} : {revenue:>8.2f} €")

    # 5. Meilleure vente
    print("\n--- MEILLEURE VENTE ---")

    best = report.best_sale()

    print(f"Produit          : {best.product}")
    print(f"Catégorie        : {best.category}")
    print(f"Prix unitaire    : {best.price:.2f} €")
    print(f"Quantité         : {best.quantity}")
    print(f"Chiffre d'affaires : {best.revenue():.2f} €")

    # 6. Afficher les lignes rejetées
    print("\n--- LIGNES REJETÉES ---")

    if rejected:
        for line_number, message in rejected:
            print(f"Ligne {line_number} : {message}")
    else:
        print("Aucune ligne rejetée.")

    print(f"\nNombre de lignes rejetées : {len(rejected)}")

    print("\n========================================")


if __name__ == "__main__":
    main()