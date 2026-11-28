"""Cobertura del criterio de torres flexibles en el catalogo y en grandes.py.

Uso: python3 exp_torres.py MMAX [grandes]
En los espacios grandes solo prueba los ordenes creciente y decreciente.
"""
import json
import sys
import time

import nucleo as K
import torres_flex as T


def ordenes_prueba(rayos, tope=24):
    todos = K.ordenes(rayos)
    if len(todos) <= tope:
        return todos
    inc = tuple(sorted(rayos))
    dec = tuple(sorted(rayos, reverse=True))
    return [inc, dec]


def correr(espacios, etiqueta, tope=24):
    vistos = {}
    res = {"pares": 0, "perfiles": 0, "con_T": 0, "sin_T": [], "verif_mal": [], "nv": 0}
    for nom, m, R in espacios:
        for p in range(m):
            res["pares"] += 1
            rayos, ext = K.perfil(m, R, p)
            ext_todas = tuple(sorted((len(L) for L in R if p not in L), reverse=True))
            key = (rayos, ext_todas)
            if key in vistos:
                continue
            res["perfiles"] += 1
            sol = T.buscar(rayos, list(ext_todas), ordenes_prueba(rayos, tope))
            vistos[key] = sol is not None
            nbig = sum(1 for g in rayos if g >= 3)
            if sol is None:
                res["sin_T"].append({"nom": nom, "p": p, "rayos": rayos, "ext": ext, "grandes": nbig})
                continue
            res["con_T"] += 1
            if m <= 30 and res["nv"] < 3000:
                ok, msg = T.verificar(m, R, p, *sol)
                res["nv"] += 1
                if not ok:
                    res["verif_mal"].append({"nom": nom, "p": p, "msg": msg})
                    print("VERIF MAL", nom, p, msg, flush=True)
    print(etiqueta, {k: (v if isinstance(v, int) else len(v)) for k, v in res.items()}, flush=True)
    return res


def main():
    mmax = int(sys.argv[1])
    out = {}
    for m in range(4, mmax + 1):
        esp = [("cat%d" % m, m, K.rectas_completas(m, big)) for big in K.catalogo(m)]
        out["cat%d" % m] = correr(esp, "cat%d" % m)
    if len(sys.argv) > 2:
        import grandes as G
        out["grandes"] = correr(G.familia(), "grandes", tope=2)
        s = out["grandes"]["sin_T"]
        print("sin T en grandes, por cantidad de rayos >= 3:",
              {k: sum(1 for d in s if d["grandes"] == k) for k in range(0, 12)})
    for k, r in out.items():
        if k.startswith("cat"):
            c = {}
            for d in r["sin_T"]:
                c[d["grandes"]] = c.get(d["grandes"], 0) + 1
            print(k, "sin T por cantidad de rayos >= 3:", c)
    json.dump(out, open("registros/torres_flex.json", "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
