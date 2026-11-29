"""Experimento 8. Pegado mixto (por perfil) y presupuesto (B) en espacios grandes y en perfiles TD.

Estados del pegado: ok (L0 recta maxima de Q), ext (solo con L0 exterior no maxima), no.

Uso: python3 exp_mixto_grandes.py familia semilla cantidad
Familias: planos, subplanos, azar, larga, redes, td.
"""
import sys
from collections import Counter
from random import Random

import rayos as R
import grandes as G
import mixto as M
from cobertura import hipotesis


def correr(nombre, m, rectas, cuenta, vistos, ejemplos):
    for p in range(m):
        rayos = tuple(sorted((len(L) - 1 for L in rectas if p in L), reverse=True))
        exts = tuple(sorted((len(L) for L in rectas if p not in L), reverse=True))
        clave = (rayos, exts)
        if clave in vistos:
            continue
        vistos.add(clave)
        B = True if max(exts) < 3 else hipotesis(rayos[0], rayos[1:], exts)[0]
        est = M.probar_perfil(rayos, exts)
        if est == "no":
            est = "ext" if M.probar_perfil(rayos, exts, False) == "ok" else "no"
        T = R.tablero_rayos(rayos[0], rayos[1:], exts) is not None
        cuenta[(est, "B" if B else "no B")] += 1
        if not T:
            cuenta["tablero falla"] += 1
        if est == "no" and not B and len(ejemplos) < 12:
            ejemplos.append((nombre, m, dict(Counter(rayos)), dict(Counter(exts))))


if __name__ == "__main__":
    familia, semilla, cantidad = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = Random(semilla)
    cuenta = Counter()
    vistos = set()
    ejemplos = []
    if familia == "td":
        for g in range(2, cantidad + 1):
            for t in range(3, g + 2):
                rayos = tuple([g] * t)
                exts = tuple([t] * (g * g))
                B = hipotesis(rayos[0], rayos[1:], exts)[0]
                est = M.probar_perfil(rayos, exts)
                if est == "no":
                    est = "ext" if M.probar_perfil(rayos, exts, False) == "ok" else "no"
                cuenta[(est, "B" if B else "no B")] += 1
                if est == "no" and not B and len(ejemplos) < 12:
                    ejemplos.append(("TD", t * g + 1, (t, g), None))
    elif familia == "huecos":
        import hueco
        for g in (5, 7, 11, 13, 17, 19, 23):
            for c in range(2, g - 1):
                m, rectas = hueco.construir(g, c)
                correr("hueco g=%d c=%d" % (g, c), m, rectas, cuenta, vistos, ejemplos)
            for c in range(2, (g - 2) // 2 + 1):
                m, rectas = hueco.construir_doble(g, c)
                correr("doble g=%d c=%d" % (g, c), m, rectas, cuenta, vistos, ejemplos)
    elif familia == "subhuecos":
        import hueco
        for it in range(cantidad):
            g = rng.choice((7, 11, 13))
            c = rng.randint(2, g - 2)
            m, rectas = hueco.construir(g, c)
            t = rng.randint(max(8, m // 2), m)
            m2, r2 = G.restringir(rectas, sorted(rng.sample(range(m), t)))
            if G.no_colineal(m2, r2):
                correr("sub hueco g=%d c=%d" % (g, c), m2, r2, cuenta, vistos, ejemplos)
    elif familia == "planos":
        for q in (2, 3, 4, 5, 7, 8, 9):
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
    print("familia %s semilla %d | perfiles %d | (pegado mixto, presupuesto): %s" % (
        familia, semilla, len(vistos), dict(sorted((str(k), v) for k, v in cuenta.items()))))
    for ej in ejemplos:
        print("   ni pegado ni (B): %s m=%s rayos=%s ext=%s" % ej)
