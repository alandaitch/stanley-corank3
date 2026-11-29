"""Experimento 9. Cadena forzada desde un nivel (Teorema 24).

Uso: python3 exp_forzada.py catalogo mmax | familias | dobles
catalogo: para cada (N, p) con el rayo mayor maximo en Q y cada q admisible:
  si valen (R1), (R2), (R3), D' debe terminar en el resto y el ideal pegado debe dar h.
familias: cobertura por perfil en la familia construida y en subconjuntos de planos.
dobles: familia con dos exteriores aisladas, tamanos grandes.
"""
import sys
from collections import Counter
from random import Random

import rayos as R
import grandes as G
import mixto as M
import forzada as F
import hueco
from cobertura import hipotesis as presupuesto


def perfil_de(rectas, p):
    rayos = tuple(sorted((len(L) - 1 for L in rectas if p in L), reverse=True))
    exts = tuple(sorted((len(L) for L in rectas if p not in L), reverse=True))
    return rayos, exts


def clasificar(rayos, exts):
    """Devuelve (B, pegado, exterior, q de la forzada con hipotesis o None, q donde el programa termina o None)."""
    B = True if max(exts) < 3 else presupuesto(rayos[0], rayos[1:], exts)[0]
    P1 = M.probar_perfil(rayos, exts, True) == "ok"
    P2 = P1 or M.probar_perfil(rayos, exts, False) == "ok"
    qh = qc = None
    if rayos[0] >= max(exts):
        for q in range(1, max(exts) - 2):
            if qh is None and F.hipotesis(rayos, exts, q):
                qh = q
            if qc is None and F.construir(rayos, exts, q) is not None:
                qc = q
    return B, P1, P2, qh, qc


if __name__ == "__main__":
    modo = sys.argv[1]
    if modo == "catalogo":
        mmax = int(sys.argv[2])
        for m in range(4, mmax + 1):
            cuenta = Counter()
            vistos = set()
            for rectas in R.catalogo(m):
                for p in range(m):
                    rayos, exts = perfil_de(rectas, p)
                    if (rayos, exts) in vistos or rayos[0] < max(exts) or max(exts) < 4:
                        continue
                    vistos.add((rayos, exts))
                    for q in range(1, max(exts) - 2):
                        hip = F.hipotesis(rayos, exts, q)
                        res = F.probar(rectas, m, p, q)
                        if hip:
                            assert res is True, ("Teorema 24 falla", rayos, Counter(exts), q, res)
                        cuenta[("hipotesis" if hip else "sin hipotesis", str(res))] += 1
            print("m = %d | perfiles con rayo mayor maximo y H >= 4: %d | (hipotesis, resultado): %s" % (m, len(vistos), dict(sorted(cuenta.items()))), flush=True)
    elif modo in ("familias", "dobles"):
        rng = Random(3)
        cuenta = Counter()
        ejemplos = []
        perfiles = set()
        if modo == "familias":
            for g in (5, 7, 11, 13, 17, 19):
                for c in range(2, g - 1):
                    m, rectas = hueco.construir(g, c)
                    perfiles.add(perfil_de(rectas, 0))
            for it in range(60):
                q0 = rng.choice((4, 5, 7, 8, 9))
                m, rectas = G.plano_proyectivo(q0)
                t = rng.randint(8, min(m, 50))
                m2, r2 = G.restringir(rectas, rng.sample(range(m), t))
                if G.no_colineal(m2, r2):
                    for p in range(m2):
                        perfiles.add(perfil_de(r2, p))
        else:
            for g in (13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53):
                for c2 in (3, 4, 5, 6, 7, 9):
                    for c1 in range(c2, g - 1 - c2):
                        if rng.random() < 0.25 or c1 >= g - 4 - c2:
                            m, rectas = hueco.construir_doble(g, c1, c2=c2)
                            perfiles.add(perfil_de(rectas, 0))
        for rayos, exts in perfiles:
            if max([x for x in rayos if x >= 2] + list(exts)) == sum(rayos):
                continue
            B, P1, P2, qh, qc = clasificar(rayos, exts)
            T = R.tablero_rayos(rayos[0], rayos[1:], exts) is not None
            clave = "pegado" if P1 else "exterior" if P2 else "(B)" if B else "forzada" if qh is not None else "ninguno"
            cuenta[clave] += 1
            if not T:
                cuenta["algoritmo T falla"] += 1
            if clave == "ninguno":
                cuenta["ninguno, pero la forzada termina" if qc is not None else "ninguno, y la forzada no termina"] += 1
                if True:
                    ejemplos.append((sum(rayos) + 1, dict(Counter(rayos)), dict(sorted(Counter(exts).items(), reverse=True))))
        print("%s | perfiles %d | primer criterio que vale: %s" % (modo, len(perfiles), dict(sorted(cuenta.items()))))
        for ej in sorted(ejemplos, key=lambda x: x[0])[:8]:
            print("   ninguno: %d puntos, rayos %s, exteriores %s" % ej)
