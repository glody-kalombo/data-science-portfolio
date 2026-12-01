"""Vérificateur de parenthèses et simulation de files d'attente."""

from collections import deque
import time
import statistics


def is_balanced(text):
    """Vérifie si les parenthèses, crochets et accolades sont fermés."""
    stack = []
    pairs = {
        ")": "(",
        "]": "[",
        "}": "{"
    }

    opening = "([{"

    for char in text:

        # Cas 1 : symbole ouvrant
        if char in opening:
            stack.append(char)

        # Cas 2 : symbole fermant
        elif char in pairs:

            # Vérifie si la pile est vide
            if not stack:
                return False

            # Vérifie si le dernier ouvrant correspond
            if stack[-1] != pairs[char]:
                return False

            # Retirer le symbole ouvrant de la pile
            stack.pop()

    # Tous les symboles doivent avoir été fermés
    return len(stack) == 0


def serve_all_list(n):
    """Sert n clients dans l'ordre d'arrivée avec une liste."""

    # Créer la file de clients
    queue = list(range(n))
    served = []

    # Servir les clients dans l'ordre d'arrivée
    while queue:
        client = queue.pop(0)
        served.append(client)

    return served


def serve_all_deque(n):
    """Sert n clients dans l'ordre d'arrivée avec un deque."""

    # Créer la file des clients
    queue = deque(range(n))
    served = []

    # Servir les clients dans l'ordre d'arrivée
    while queue:
        client = queue.popleft()
        served.append(client)

    return served


def run_checks():
    """Exécute les tests unitaires avec des assertions."""

    # Vérifier is_balanced()
    assert is_balanced("()") is True
    assert is_balanced("([])") is True
    assert is_balanced("a(b[c]d)e") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("{[(])}") is False
    assert is_balanced("([)]") is False
    assert is_balanced("(()") is False
    assert is_balanced(")") is False
    assert is_balanced("())") is False
    assert is_balanced(")(") is False
    assert is_balanced("") is True
    assert is_balanced("(]") is False

    # Vérification des deux files avec n = 10
    result_list = serve_all_list(10)
    result_deque = serve_all_deque(10)

    assert result_list == result_deque
    assert result_list == list(range(10))

    print("Tous les tests sont réussis !")


def measure(func, *args):
    """Mesure le temps d'exécution d'une fonction"""
    start = time.perf_counter()
    func(*args)
    return time.perf_counter() - start


def benchmark(func, n):
    """Mesure les exécutions par taille et retourne la mediane des temps"""
    repetitions = 5

    samples = [
        measure(func, n)
        for _ in range(repetitions)
    ]

    return statistics.median(samples)


def main():
    """Orchestre les tests, démonstrations et mesures de temps."""
    # 1. Vérifier que toutes les fonctions fonctionnent correctement
    print("=== VERIFICATION DES FONCTIONS ===")
    run_checks()

    # 3. Vérifier que les deux méthodes donnent le même resultat
    print("\n=== COMPARAISON DES RESULTATS ===")
    print("Les deux méthodes donnent le même résultats.")

    # 4. Comparer les performances
    print("\n=== BENCHMARK DES PERFORMANCES ===")

    sizes = [25_000, 50_000, 100_000]

    print(f"{'Taille (n)':<15}{'List (s)':<15}{'Deque (s)':<15}")

    for n in sizes:
        time_list = benchmark(serve_all_list, n)
        time_deque = benchmark(serve_all_deque, n)

        print(f"{n:<15}{time_list:<15.6f}{time_deque:<15.6f}")


if __name__ == "__main__":
    main()
    Cas
