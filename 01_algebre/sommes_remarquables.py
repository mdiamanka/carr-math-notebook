"""Vérification numérique de formules de sommes classiques (G.S. Carr)."""

def somme_entiers(n: int) -> int:
    return n * (n + 1) // 2

def somme_carres(n: int) -> int:
    return n * (n + 1) * (2 * n + 1) // 6

if __name__ == "__main__":
    n = 10
    print(f"Pour n = {n} :")
    print(f"  Somme des entiers (formule) : {somme_entiers(n)} | (boucle) : {sum(range(1, n + 1))}")
    print(f"  Somme des carrés  (formule) : {somme_carres(n)} | (boucle) : {sum(i**2 for i in range(1, n + 1))}")
