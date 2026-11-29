"""Cobertura por teoremas (sin busqueda de pilas) de los pares (N, p).

Criterios por perfil:
  T    : teorema T (programa entero chico de ranuras).
  TX   : teorema T extendido (seccion 10 de RESULTADO.md), si se pide.
  C101 : teorema 10.1' de pesos-uno-y-dos (condicion (*) con orden decreciente).
  R3   : a lo sumo dos rayos con mas de tres puntos (TERCER_RAYO_TRES, previo).
  R5   : tercer rayo con a lo sumo cinco puntos (TERCER_RAYO_CINCO, previo).
  HAZ  : Q colineal.
Uso: python3 cobertura.py catalogo MMAX | grandes
"""
import collections
import json
import sys
from itertools import accumulate

import nucleo as K
import torres_flex as T


def datos_dprima(rayos, ext):
    sizes = K.lineas_Q(rayos, ext)  # rectas de Q con >= 3 puntos
    W = sum(rayos)
    # rectas de dos puntos de Q: tamano 2, aportan m = 1 a R_i solo para i < 1
    if not sizes:
        return W, 2, W - 2, 0, [0]
    Kq = max(sizes)
    sec = sorted(sizes, reverse=True)[1:]
    k = W - Kq
    J = max([s - 2 for s in sec], default=0)
    R = [sum(max(s - 1 - i, 0) for s in sec) for i in range(J + 1)]
    return W, Kq, k, J, R


def cond_101p_general(rayos, ext):
    W, Kq, k, J, R = datos_dprima(rayos, ext)

    def phi(s):
        return 1 + sum(1 for i in range(1, J + 1) if min(R[i], k) >= s)
    gs = sorted(rayos, reverse=True)
    cuts = list(accumulate(gs[1:]))
    if not cuts:
        return False
    for Z in range(0, min(k, cuts[-1])):
        nxt = min(c for c in cuts if c >= Z + 1)
        if nxt > Z + 1 + phi(Z + 1):
            return False
    return True


def es_haz(rayos, ext):
    return all(g == 1 for g in rayos) and sum(rayos) in ext


def clasificar(rayos, ext_todas, ordenes_T, tx=None, todo=False):
    """Calcula 10.1' primero; T y TX' solo si hace falta (o si todo=True)."""
    ext = tuple(l for l in ext_todas if l >= 3)
    out = {}
    out["HAZ"] = es_haz(rayos, ext)
    out["R3"] = sum(1 for g in rayos if g >= 4) <= 2
    gs = sorted(rayos, reverse=True)
    out["R5"] = len(gs) < 3 or gs[2] <= 5
    out["C101"] = (not out["HAZ"]) and cond_101p_general(rayos, ext)
    necesita = todo or not (out["C101"] or out["HAZ"])
    out["T"] = necesita and T.buscar(rayos, list(ext_todas), ordenes_T) is not None
    out["TX"] = False
    if tx is not None and necesita and not out["T"]:
        out["TX"] = tx(rayos, list(ext_todas))
    out["TX"] = out["TX"] or out["T"]
    return out


def resumen(clases, etiqueta):
    n = len(clases)
    duro = [c for c in clases.values() if sum(1 for g in c["rayos"] if g >= 3) >= 3]
    def frac(lista, claves):
        return sum(1 for c in lista if any(c[k] for k in claves))
    lin = {"perfiles": n, "regimen_duro": len(duro)}
    for nombre, claves in [("T", ["T"]), ("C101", ["C101"]), ("T o C101", ["T", "C101"]),
                           ("T o C101 o TX", ["T", "C101", "TX"]),
                           ("nuevos + previos", ["T", "C101", "TX", "R3", "R5", "HAZ"])]:
        lin[nombre] = (frac(clases.values(), claves), frac(duro, claves))
    print(etiqueta, json.dumps(lin), flush=True)
    return lin


def ordenes_T(rayos, tope):
    todos = K.ordenes(rayos)
    if len(todos) <= tope:
        return todos
    return [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))]


def main():
    modo = sys.argv[1]
    tx = None
    try:
        import torres_ext
        tx = torres_ext.cubre
    except ImportError:
        pass
    clases = {}
    if modo == "catalogo":
        mmax = int(sys.argv[2])
        espacios = [("cat%d" % m, m, K.rectas_completas(m, big)) for m in range(4, mmax + 1)
                    for big in K.catalogo(m)]
        tope = 24
    else:
        import grandes as G
        espacios = G.familia()
        tope = 2
    for nom, m, R in espacios:
        for p in range(m):
            rayos, _ = K.perfil(m, R, p)
            et = tuple(sorted((len(L) for L in R if p not in L), reverse=True))
            if (rayos, et) in clases:
                continue
            c = clasificar(rayos, et, ordenes_T(rayos, tope), tx)
            c["rayos"], c["ext"], c["nom"], c["p"] = rayos, tuple(l for l in et if l >= 3), nom, p
            clases[(rayos, et)] = c
    lin = resumen(clases, modo)
    fuera = [c for c in clases.values()
             if not any(c[k] for k in ("T", "C101", "TX", "R3", "R5", "HAZ") if k in c)]
    fuera_nuevos = [c for c in clases.values() if not any(c.get(k) for k in ("T", "C101", "TX"))]
    print("fuera de todo:", len(fuera))
    for c in fuera[:30]:
        print("  ", c["nom"], c["p"], c["rayos"], c["ext"][:12])
    json.dump({"resumen": lin, "fuera": fuera, "fuera_nuevos": fuera_nuevos},
              open("registros/cobertura_%s.json" % modo, "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
