"""Cobertura del teorema M (separacion): grupo A por un teorema previo, grupo B por ranuras escalonadas.

Uso: python3 exp_mixto_general.py catalogo MMAX | grandes [LIMITE]
Para cada par (N, p) prueba los cortes A = los s rayos menores, B = el resto.
Condicion (a): A es un solo rayo, o todos sus rayos son unitarios (D'), o Q_A es colineal,
               o vale (*) del teorema 10.1' para (N_A, p).
Condicion (b): criterio HT en el tablero E(|A|, rayos de B) con la demanda restante.
No arma ideales: cuenta la cobertura por teoremas.
"""
import sys
import time

import base as B
import mixto as M
sys.path.insert(0, B.UPP2)
import cobertura as COB  # noqa: E402
import grandes as G  # noqa: E402


def condicion_a(rayos_A, tam_A):
    """tam_A: tamanos de las exteriores restringidas a A (>= 2)."""
    s = len(rayos_A)
    if s <= 1 or all(g == 1 for g in rayos_A):
        return "trivial" if s <= 1 else "D'"
    W = sum(rayos_A)
    if any(l == W for l in tam_A):
        return "haz"
    ext3 = tuple(sorted((l for l in tam_A if l >= 3), reverse=True))
    if COB.cond_101p_general(tuple(sorted(rayos_A, reverse=True)), ext3):
        return "10.1'"
    return None


def clasificar(m, R, p, total=True):
    rayos_rectas = sorted((L for L in R if p in L), key=len)
    ext = [L for L in R if p not in L]
    t = len(rayos_rectas)
    todo = tuple(len(L) - 1 for L in rayos_rectas)
    ext3 = tuple(sorted((len(L) for L in ext if len(L) >= 3), reverse=True))
    if COB.es_haz(todo, ext3):
        return "haz"
    if total and COB.cond_101p_general(tuple(sorted(todo, reverse=True)), ext3):
        return "10.1'"
    for s in range(t - 1, 0, -1):
        A = rayos_rectas[:s]
        Bs = rayos_rectas[s:]
        ptsA = set(x for L in A for x in L if x != p)
        lam = [len(ptsA.intersection(L)) for L in ext]
        ca = condicion_a([len(L) - 1 for L in A], [la for la in lam if la >= 2])
        if ca is None:
            continue
        b2 = {}
        for L, la in zip(ext, lam):
            for w in range(max(la, 1), len(L)):
                b2[w] = b2.get(w, 0) + 1
        ordenB = tuple([len(ptsA)] + [len(L) - 1 for L in Bs])
        if M.ht_bases(ordenB, M.S_de_b(b2), tiempo=5) is not None:
            return "M:" + ca
    return None


def main():
    modo = sys.argv[1]
    if modo == "catalogo":
        mmax = int(sys.argv[2])
        esp = [("cat%d" % m, m, B.K.rectas_completas(m, big)) for m in range(5, mmax + 1) for big in B.K.catalogo(m)]
    else:
        lim = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
        esp = [e for e in G.familia() if e[1] <= lim]
    vistos = set()
    cuenta = {}
    sin = []
    t0 = time.time()
    for nom, m, R in esp:
        for p in range(m):
            pf = B.perfil_completo(m, R, p)
            if pf in vistos or len(pf[0]) < 2:
                continue
            vistos.add(pf)
            c = clasificar(m, R, p)
            cuenta[c] = cuenta.get(c, 0) + 1
            if c is None and len(sin) < 40:
                sin.append((nom, p, pf[0], sorted(set(pf[1]), reverse=True)))
    print("perfiles", len(vistos), "seg", round(time.time() - t0, 1))
    for kk, v in sorted(cuenta.items(), key=lambda kv: str(kv[0])):
        print("  %-12s %d" % (kk, v))
    for r in sin:
        print("  sin cubrir:", r)


if __name__ == "__main__":
    main()
