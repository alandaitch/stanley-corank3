"""I1: pila fina de Q = N - p con pared pi_p y ventana 1.

Uso: python3 i1.py MMAX [verificar_cada]
Recorre el catalogo de 4 a MMAX puntos. Agrupa por perfil.
Para cada perfil busca un orden de los rayos y una pila fina de Q.
Verifica el ideal de N(a) para a en {1, 2, 3, 7} en un ejemplo por perfil.
"""
import json
import sys
import time

import nucleo as K


def i1(rayos, ext, limite=None):
    W = sum(rayos)
    if all(g == 1 for g in rayos) and W in ext:
        return ("haz", None, ())  # Q colineal: un solo piso
    sizes = K.lineas_Q(rayos, ext)
    obj = K.objetivo_fino_unitario(sizes)
    cota = K.cota_fina_unitaria(sizes, W)
    for orden in K.ordenes(rayos):
        r = K.buscar_fina(W - 1, K.cortes(orden), obj, cota, limite=limite)
        if r is not None:
            return ("ok", orden, r)
    return None


def verificar_i1(m, rectas, p, sol, pesos_a=(1, 2, 3, 7)):
    tipo, orden, resto = sol
    rayos, ext = K.perfil(m, rectas, p)
    if tipo == "haz":
        orden = rayos
    for a in pesos_a:
        pesos = [1] * m
        pesos[p] = a
        h = K.hvec(m, rectas, pesos)
        taus = [a] + [1] * len(resto)
        comps = [tuple(orden)] + [tuple(c) for c in resto]
        if not K.ventanas_ok(taus, comps):
            return False, "ventanas"
        ok, msg = K.verificar(taus, comps, h)
        if not ok:
            return False, "a=%d %s" % (a, msg)
    return True, "ok"


def main():
    mmax = int(sys.argv[1])
    out = {"perfiles": 0, "pares": 0, "fallas": [], "verif_fallas": [], "por_m": {}}
    vistos = {}
    for m in range(4, mmax + 1):
        t0 = time.time()
        geos = K.catalogo(m)
        nf = 0
        npf = 0
        for big in geos:
            rectas = K.rectas_completas(m, big)
            for p in range(m):
                out["pares"] += 1
                pf = K.perfil(m, rectas, p)
                if pf in vistos:
                    if vistos[pf] is None:
                        nf += 1
                    continue
                npf += 1
                sol = i1(*pf)
                vistos[pf] = sol
                if sol is None:
                    nf += 1
                    out["fallas"].append({"m": m, "big": big, "p": p,
                                          "rayos": pf[0], "ext": pf[1]})
                else:
                    ok, msg = verificar_i1(m, rectas, p, sol)
                    if not ok:
                        out["verif_fallas"].append({"m": m, "big": big, "p": p, "msg": msg})
        out["por_m"][m] = {"geometrias": len(geos), "perfiles_nuevos": npf,
                           "pares_sin_I1": nf, "seg": round(time.time() - t0, 1)}
        print(m, out["por_m"][m], flush=True)
    out["perfiles"] = len(vistos)
    print("fallas de I1:", len(out["fallas"]), "fallas del verificador:", len(out["verif_fallas"]))
    for f in out["fallas"][:40]:
        print(f)
    json.dump(out, open("registros/i1_m%d.json" % mmax, "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
