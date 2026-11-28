"""Experimento principal: pesos casi iguales sobre los blancos.

Uso: python3 exp_casi.py <blanco> <repeticiones> <semilla> [limite]
blanco: cat7, cat8, cat9, cat10, ag23, pg23, ag24, s2425, pg24.
En los catalogos, repeticiones cuenta instancias por geometria y por patron.
En los demas, repeticiones cuenta instancias por patron.
Cada instancia corre los modos L y A.
Estado por modo: 'si' (hallado), 'no' (probado por busqueda completa), 'limite' (sin decidir).
"""
import json
import os
import random
import sys
import time

from buscador import buscar, buscar_reinicios, verificar_pila
from geometrias import AQUI, ag23, ag24, catalogo_largas, pg23, pg24, s2425
from pesos import PATRONES, con_base, desvios, generico


def geometrias(blanco):
    if blanco.startswith("cat"):
        return catalogo_largas(int(blanco[3:]))
    return [{"ag23": ag23, "pg23": pg23, "ag24": ag24, "s2425": s2425, "pg24": pg24}[blanco]()]


SEG_COMPLETA = 2.0   # segundos por recta (modo L) o por busqueda (modo A)
SEG_AZAR = 0.5
REINICIOS = 20


def decidir(m, R, a, modo, limite, rng):
    """Busqueda completa con limites. Si se agota, reinicios al azar con limites cortos.

    Un 'no' solo sale de una busqueda completa que no agoto ningun limite.
    Con m >= 16 la busqueda completa es inviable. Primero corren reinicios cortos al azar.
    """
    if m >= 16:
        for _ in range(REINICIOS):
            e, p = buscar(m, R, a, modo, limite, random.Random(rng.random()), segundos=0.2)
            if e == "si":
                return e, p, False
    e, p = buscar(m, R, a, modo, limite, segundos=SEG_COMPLETA)
    if e != "limite":
        return e, p, True
    for _ in range(REINICIOS):
        e, p = buscar(m, R, a, modo, limite, random.Random(rng.random()), segundos=SEG_AZAR)
        if e == "si":
            return e, p, False
    return "limite", None, False


def main():
    blanco = sys.argv[1]
    reps = int(sys.argv[2])
    sem = int(sys.argv[3])
    limite = int(sys.argv[4]) if len(sys.argv) > 4 else 10**6
    rng = random.Random(sem)
    geos = geometrias(blanco)
    res = {"blanco": blanco, "geometrias": len(geos), "semilla": sem, "limite": limite,
           "resumen": {}, "casos": [], "genericos": {"si": 0, "no": 0, "sin chequear": 0}}
    t0 = time.time()
    for gi, (m, R) in enumerate(geos):
        for pat in PATRONES:
            for _ in range(reps):
                eps = desvios(m, R, rng, pat)
                a = con_base(eps)
                # (U) vale por construccion en los patrones super. En los demas se chequea en una muestra.
                if pat in ("super", "recta_super"):
                    gen = True
                elif rng.random() < 0.05:
                    gen = generico(eps)
                else:
                    gen = "sin chequear"
                res["genericos"][{True: "si", False: "no"}.get(gen, "sin chequear")] += 1
                for modo in ("L", "A"):
                    e, p, comp = decidir(m, R, a, modo, limite, rng)
                    clave = "%s/%s" % (modo, pat)
                    r = res["resumen"].setdefault(clave, {"instancias": 0, "si": 0, "no": 0,
                                                          "limite": 0})
                    r["instancias"] += 1
                    r[e] += 1
                    if p is not None:
                        v = verificar_pila(m, R, a, p, modo)
                        if v != "ok":
                            res["casos"].append({"error": v, "m": m, "R": R, "a": a,
                                                 "modo": modo})
                    if e != "si":
                        if gen == "sin chequear":
                            gen = generico(eps)
                        res["casos"].append({"estado": e, "m": m, "R": R, "eps": eps, "a": a,
                                             "modo": modo, "patron": pat, "geo": gi,
                                             "generico": gen})
                        print("CASO", e, modo, pat, m, R, eps, flush=True)
        if gi % 50 == 0:
            print(blanco, gi, len(geos), round(time.time() - t0), flush=True)
    res["segundos"] = round(time.time() - t0)
    os.makedirs(os.path.join(AQUI, "registros"), exist_ok=True)
    json.dump(res, open(os.path.join(AQUI, "registros", "casi_%s_%d.json" % (blanco, sem)), "w"),
              indent=1)
    print(json.dumps(res["resumen"]))
    print(json.dumps(res["genericos"]), res["segundos"])


if __name__ == "__main__":
    main()
