"""Lema E: estiramiento con a >= W y búsqueda de fallas con a = W-1.

Uso: python3 t4_lemaE.py MMAX
Para cada perfil del catálogo (m <= MMAX puntos, p fijo):
  a = W:   busca pila fina de N(a) con Wk >= a+1, la estira tres veces y verifica cada ideal.
  a = W-1: enumera pilas finas con Wk >= a+1 y mide si la regla del lema E falla.
"""
import json
import os
import pickle
import sys
import time
import rev_base as B

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", "..", ".."))


def enumerar(n, obj, Wk, tope=20000):
    """Genera pilas finas de masa total n (pisos n-1..Wk), primer piso libre."""
    tam = max(obj)
    rest = [obj.get(w, 0) for w in range(tam + 1)]
    salida = []

    def piso(mass, permit, s, previas):
        def rec(pos, partes):
            if len(salida) >= tope:
                return
            w = mass - pos
            if partes and w <= tam and rest[w] > 0:
                rest[w] -= 1
                partes.append(w)
                nuevo = previas + [list(partes)]
                if mass == Wk:
                    if all(v == 0 for v in rest):
                        salida.append(nuevo)
                else:
                    cs = set(B.cortes(partes))
                    pm = {l for l in range(1, mass - 1) if l in cs or l + 1 in cs}
                    piso(mass - 1, pm, s + 1, nuevo)
                partes.pop()
                rest[w] += 1
            for l in range(pos + 1, mass):
                if permit is not None and l not in permit:
                    continue
                w = l - pos
                if w > tam:
                    break
                if rest[w] == 0:
                    continue
                rest[w] -= 1
                partes.append(w)
                rec(l, partes)
                partes.pop()
                rest[w] += 1
        rec(0, [])

    piso(n - 1, None, 1, [])
    return salida


def ventanas_ok(comps):
    for s in range(1, len(comps)):
        cs = set(B.cortes(comps[s - 1]))
        for l in B.cortes(comps[s]):
            if not (l in cs or l + 1 in cs):
                return False
    return all(len(c) >= 2 for c in comps)


def estirar(comps, a):
    """Regla del lema E: suma 1 a la única parte de tamaño >= a de cada piso."""
    nuevo = []
    for c in comps:
        idx = [i for i, w in enumerate(c) if w >= a]
        if len(idx) != 1:
            return None, "piso con %d partes >= a" % len(idx)
        c2 = list(c)
        c2[idx[0]] += 1
        nuevo.append(c2)
    if not ventanas_ok(nuevo):
        return None, "ventana rota"
    return nuevo, "ok"


def h_de(m, R, p, a):
    w = [1] * m
    w[p] = a
    return B.h_N(m, R, w)


def main():
    mmax = int(sys.argv[1])
    d = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
    res = {"a_igual_W": {"perfiles": 0, "con_pila": 0, "sin_pila_Wk_grande": 0, "estirados_ok": 0, "malos": []},
           "a_W_menos_1": {"perfiles": 0, "pilas": 0, "regla_falla": 0, "ejemplos": [], "sin_pila_a_mas_1": []}}
    vistos = set()
    t0 = time.time()
    for m in range(4, mmax + 1):
        for big in d[m]:
            if any(len(L) == m for L in big):
                continue
            R = B.completar(m, big)
            for p in range(m):
                W, RQ = B.rectas_Q(m, R, p)
                if len(RQ) <= 1:
                    continue
                rayos, ext = B.datos(m, R, p)
                pf = (tuple(sorted(len(r) for r in rayos)), tuple(sorted(len(L) for L in ext)))
                if pf in vistos:
                    continue
                vistos.add(pf)
                # a = W
                a = W
                n = W + a
                r = res["a_igual_W"]
                r["perfiles"] += 1
                hallada = None
                for Wk in range(a + 1, n):
                    pesos = [1] * m
                    pesos[p] = a
                    obj = B.objetivo_general(pesos, R, Wk)
                    if obj is None:
                        continue
                    try:
                        pila = B.buscar_pila(n, None, obj, Wk, 300_000)
                    except RuntimeError:
                        pila = None
                    if pila is not None:
                        hallada = (Wk, pila)
                        break
                if hallada is None:
                    r["sin_pila_Wk_grande"] += 1
                else:
                    r["con_pila"] += 1
                    Wk, pila = hallada
                    ok, mot = B.verificar(B.ideal_pila(pila), h_de(m, R, p, a))
                    if not ok:
                        r["malos"].append([m, pf, "original", mot])
                    cur, aa = pila, a
                    for _ in range(3):
                        cur, mot = estirar(cur, aa)
                        aa += 1
                        if cur is None:
                            r["malos"].append([m, pf, "estirar", mot])
                            break
                        ok, mot = B.verificar(B.ideal_pila(cur), h_de(m, R, p, aa))
                        if not ok:
                            r["malos"].append([m, pf, "a=%d" % aa, mot])
                            break
                        r["estirados_ok"] += 1
                # a = W - 1
                a = W - 1
                n = W + a
                r = res["a_W_menos_1"]
                r["perfiles"] += 1
                fallo_aqui = False
                for Wk in range(a + 1, n):
                    pesos = [1] * m
                    pesos[p] = a
                    obj = B.objetivo_general(pesos, R, Wk)
                    if obj is None:
                        continue
                    for pila in enumerar(n, obj, Wk, tope=3000):
                        r["pilas"] += 1
                        nuevo, mot = estirar(pila, a)
                        if nuevo is not None:
                            ok, _ = B.verificar(B.ideal_pila(nuevo), h_de(m, R, p, a + 1))
                            if not ok:
                                mot = "estirada no verifica"
                                nuevo = None
                        if nuevo is None:
                            r["regla_falla"] += 1
                            fallo_aqui = True
                            if len(r["ejemplos"]) < 12:
                                ok0, _ = B.verificar(B.ideal_pila(pila), h_de(m, R, p, a))
                                r["ejemplos"].append({"m": m, "W": W, "a": a, "rectas": [sorted(L) for L in R if len(L) >= 3],
                                                      "p": p, "Wk": Wk, "pila": pila, "motivo": mot,
                                                      "pila_original_verifica": ok0})
                if fallo_aqui:
                    # ¿N(a+1) tiene alguna pila fina?
                    a1 = a + 1
                    n1 = W + a1
                    alguna = False
                    for Wk in range(2, n1):
                        pesos = [1] * m
                        pesos[p] = a1
                        obj = B.objetivo_general(pesos, R, Wk)
                        if obj is None:
                            continue
                        try:
                            if B.buscar_pila(n1, None, obj, Wk, 300_000) is not None:
                                alguna = True
                                break
                        except RuntimeError:
                            pass
                    if not alguna:
                        r["sin_pila_a_mas_1"].append([m, pf])
    res["segundos"] = round(time.time() - t0, 1)
    json.dump(res, open(os.path.join(AQUI, "t4_lemaE_%d.json" % mmax), "w"), indent=1)
    for k, v in res.items():
        if isinstance(v, dict):
            print(k, {kk: (vv if not isinstance(vv, list) else len(vv)) for kk, vv in v.items()})
    print("segundos", res["segundos"])


if __name__ == "__main__":
    main()
