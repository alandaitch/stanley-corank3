"""Experimento 6. Pegado transversal y presupuesto (B) en espacios grandes.

Uso: python3 exp_pegado_grandes.py familia semilla cantidad
Para cada (N, p): prueba el dominio de la ultima parte de D'(Q) sobre los dientes de un orden de rayos.
Cruza con el presupuesto (B) del tablero (L rayo mayor).
"""
import sys
from collections import Counter
from random import Random

import rayos as R
import grandes as G
import pegado as P
from cobertura import hipotesis


def dominio(rectas, m, p):
    """True si alguna cadena de D'(Q), puesta al final, domina los dientes de algun orden."""
    W = m - 1
    rq = P.q_de(rectas, m, p)
    if any(len(L) == W for L in rq):
        return "colineal"
    rayos = sorted((len(L) - 1 for L in rectas if p in L), reverse=True)
    K = max(len(L) for L in rq)
    k = W - K
    sec = sorted((len(L) for L in rq), reverse=True)
    sec.remove(K)
    chs, dem = P.cadenas_simple(K, k, sec)
    assert chs is not None, "D' fallo en Q"
    ordenes = [pi for pi in P.ordenes_candidatos(rayos) if pi[-1] <= K]
    dientes = [[P.diente(pi, s) for s in range(1, k + 1)] for pi in ordenes]
    cand = chs if chs else [[]]
    for ch in cand:
        tam = [(1 + sum(1 for lab in ch if lab >= s)) if (ch and ch[0] >= s) else 1 for s in range(1, k + 1)]
        for ds in dientes:
            if all(d is not None and t >= d for t, d in zip(tam, ds)):
                return "ok"
    return "sin dominio"


def correr(nombre, m, rectas, cuenta, vistos, ejemplos):
    for p in range(m):
        rayos = [L for L in rectas if p in L]
        Lmax = max(rayos, key=len)
        pf = R.perfil(rectas, p, Lmax)
        clave = (pf, tuple(sorted(len(L) for L in rectas)))
        if clave in vistos:
            continue
        vistos.add(clave)
        gL, otros, ext = pf
        B = True if max(ext) < 3 else hipotesis(gL, otros, ext)[0]
        est = dominio(rectas, m, p)
        cuenta[(est, "B" if B else "no B")] += 1
        if est == "sin dominio" and not B:
            if len(ejemplos) < 10:
                ejemplos.append((nombre, m, (gL,) + otros, dict(Counter(ext))))


if __name__ == "__main__":
    familia, semilla, cantidad = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = Random(semilla)
    cuenta = Counter()
    vistos = set()
    ejemplos = []
    if familia == "planos":
        for q in (2, 3, 4, 5, 7, 8, 9):
            if q > cantidad:
                break
            m, rectas = G.plano_proyectivo(q)
            correr("PG(2,%d)" % q, m, rectas, cuenta, vistos, ejemplos)
            for inf in (0, 1, 2, 3, q):
                m2, r2 = G.plano_afin(q, inf)
                if G.no_colineal(m2, r2):
                    correr("AG(2,%d)+%d" % (q, inf), m2, r2, cuenta, vistos, ejemplos)
            m2, r2 = G.restringir(rectas, range(1, m))
            correr("PG(2,%d)-1" % q, m2, r2, cuenta, vistos, ejemplos)
    elif familia == "subplanos":
        for it in range(cantidad):
            q = rng.choice((3, 4, 5, 7, 8, 9))
            m, rectas = G.plano_proyectivo(q)
            t = rng.randint(5, min(m, 60))
            m2, r2 = G.restringir(rectas, rng.sample(range(m), t))
            if G.no_colineal(m2, r2):
                correr("sub PG(2,%d) %d" % (q, t), m2, r2, cuenta, vistos, ejemplos)
    elif familia == "azar":
        for it in range(cantidad):
            n = rng.randint(6, 45)
            m2, r2 = G.azar_lineal(rng, n)
            if G.no_colineal(m2, r2):
                correr("azar %d" % n, m2, r2, cuenta, vistos, ejemplos)
    elif familia == "larga":
        for it in range(cantidad):
            Hh = rng.randint(4, 18)
            c = rng.randint(1, 12)
            m2, r2 = G.recta_larga_y_pocos(rng, Hh, c)
            if G.no_colineal(m2, r2):
                correr("larga %d+%d" % (Hh, c), m2, r2, cuenta, vistos, ejemplos)
    elif familia == "redes":
        for it in range(cantidad):
            q = rng.choice((4, 5, 7, 8, 9))
            c = rng.randint(2, q + 1)
            t = rng.choice((None, rng.randint(max(6, q), q * q)))
            m2, r2 = G.red(rng, q, c, t)
            if G.no_colineal(m2, r2):
                correr("red q=%d c=%d" % (q, c), m2, r2, cuenta, vistos, ejemplos)
    print("familia %s semilla %d | pares distintos %d | (pegado, presupuesto): %s" % (
        familia, semilla, len(vistos), dict(sorted(cuenta.items()))))
    for ej in ejemplos:
        print("   ni pegado ni (B): %s m=%d rayos=%s ext=%s" % ej)
