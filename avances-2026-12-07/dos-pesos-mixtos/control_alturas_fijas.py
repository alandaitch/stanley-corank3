"""Controlá los conos con recuentos directos de monomios y de hijos."""

from collections import defaultdict
from itertools import combinations_with_replacement
from math import comb, isqrt


def primo(c, k):
    for p in range(2 * k * c + 1, 4 * k * c + 1):
        if all(p % d for d in range(2, isqrt(p) + 1)):
            return p
    raise ValueError("Falta el primo")


def verificar(c, r, k, modo, sola=None):
    indices = range(c)
    p = primo(c, k)
    niveles = [list(combinations_with_replacement(indices, d)) for d in range(r + 1)]
    alturas = [sola] if sola is not None else list(range(k + 1))
    fuera = {}
    padres = {}
    rho = [0] * (k + 1)
    for j in alturas:
        candidatos = niveles[r - j]
        s = c // (k + 1)
        bloques = [range(a * s, (a + 1) * s) for a in range(k + 1)]
        if modo == "bloques":
            candidatos = [u for u in candidatos if all(i in bloques[j] for i in u)]
        if modo == "ventaja":
            elegibles = []
            for u in candidatos:
                perfil = [sum(i in bloque for i in u) for bloque in bloques]
                if all(perfil[j] >= perfil[a] + k + 2 for a in range(k + 1) if a != j):
                    elegibles.append(u)
            candidatos = elegibles
        assert candidatos
        clases = defaultdict(list)
        if j:
            for u in candidatos:
                color = tuple(sum(i**h for i in u) % p for h in range(1, j + 1))
                clases[color].append(u)
            elegidos = max(clases.values(), key=len)
        else:
            for u in candidatos:
                clases[sum(u) % c].append(u)
            excluido = min(indices, key=lambda t: len(clases[t]))
            elegidos = [u for u in candidatos if sum(u) % c != excluido]
        assert elegidos
        rho[j] = len(elegidos)
        for vertice in elegidos:
            for d in range(j + 1):
                for extra in niveles[d]:
                    w = tuple(sorted(vertice + extra))
                    assert w not in fuera
                    fuera[w] = j
                    for h in range(len(w)):
                        u = w[:h] + w[h + 1:]
                        assert padres.setdefault(u, j) == j

    for d, nivel in enumerate(niveles):
        # Expandí por complementos dependientes y sumá sus aportes al polinomio h.
        esperados = comb(c + d - 1, d)
        for j in alturas:
            for a in range(j + 1):
                b = d - (r - j + a)
                if 0 <= b <= j - a:
                    esperados -= rho[j] * comb(c + j, a) * (-1)**b * comb(j - a, b)
        conservados = [u for u in nivel if u not in fuera]
        assert len(conservados) == esperados
        if d < r:
            for u in conservados:
                assert any(tuple(sorted(u + (i,))) not in fuera for i in indices)
    print(f"{modo} c={c} r={r} k={k} ápices={rho} monomios={sum(map(len, niveles))}")


def main():
    verificar(15, 5, 2, "bloques")
    verificar(12, 7, 3, "bloques")
    verificar(6, 15, 2, "ventaja")
    verificar(8, 9, 3, "ventaja")
    for k in range(1, 5):
        for c in (3, 5, 7):
            verificar(c, 10, k, "una altura", sola=k)
    print("Sin discrepancias. No se supone realizabilidad de los perfiles ensayados.")


if __name__ == "__main__":
    main()
