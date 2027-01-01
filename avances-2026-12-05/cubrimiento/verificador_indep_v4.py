"""verificador_indep_v4: controles negativos del propio verificador.

Autor: Claude Opus 5.5 (IA). Ningún humano revisó este código.

Uso: python3 verificador_indep_v4.py [N] [SEMILLA]
(a) Quita una construcción al azar de N certificados: z3 debería dar sat.
(b) Invierte omega/om2 en N construcciones: región nueva, se controla con V2.
(c) Deforma la fórmula (delta doble en pilas; sin C1/C2/C3/base en D) y
    controla con la biblioteca la construcción original: V2 debe detectar.
"""
import gzip
import json
import os
import random
import sys
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import verificador_indep as V1  # noqa: E402
import verificador_indep_geo as G  # noqa: E402
import verificador_indep_v2 as V2  # noqa: E402

CARPETAS = [("gp5", "certs_completos"), ("c3b", "certs_c3b"),
            ("gp5", "certs_incompletos"), ("c3a", "certs_c3a")]


def cargar(rng, n, minimo=2, filtro=None):
    pool = []
    for t, d in CARPETAS:
        fs = sorted(f for f in os.listdir(os.path.join(AQUI, d))
                    if f.endswith(".json.gz"))
        for f in rng.sample(fs, min(60, len(fs))):
            c = json.load(gzip.open(os.path.join(AQUI, d, f)))
            if len(c["construcciones"]) >= minimo:
                pool.append((t, d, f, c))
    rng.shuffle(pool)
    if filtro:
        pool = [x for x in pool if filtro(x)]
    return pool[:n]


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
    # (a)
    cnt = Counter()
    for t, d, f, c in cargar(rng, n):
        i = rng.randrange(len(c["construcciones"]))
        r = V1.verificar_cert(t, c, quitar=i)
        cnt[r["z3"]] += 1
        print("a", d, f, "quito", i, c["construcciones"][i]["familia"], r["z3"])
    print("RESUMEN_V4a quitar_una: %s" % dict(cnt))

    # (b) omega invertida: región y pila de la construcción alterada
    cb = Counter()
    for t, d, f, c in cargar(rng, n):
        i = rng.randrange(len(c["construcciones"]))
        cons = dict(c["construcciones"][i])
        key = "omega" if cons["familia"] == "OM" else "om2"
        cons[key] = list(reversed(cons[key]))
        geo = G.geo_desde_cert(t, c["pos"], c["nfree"])

        def alt(j, x, i=i, cons=cons):
            return cons if j == i else x
        rz = V1.verificar_cert(t, c, alterar=alt)["z3"]
        try:
            fr, datos = G.construir(geo, cons)
        except G.Invalida as e:
            cb["invalida"] += 1
            print("b", f, i, "invalida", e)
            continue
        pts = V2.muestrear(geo, fr, c["orden"],
                           V2.CAP3 if cons["familia"] == "D" else V2.CAP1,
                           3, random.Random(i))
        oks = [V2.chequear(geo, datos, a)[1] for a in pts]
        cb["V1_" + rz] += 1
        cb["region_vacia" if not pts else "puntos"] += 1
        cb["V2_falla"] += sum(not x for x in oks)
        cb["V2_ok"] += sum(oks)
        print("b", d, f, i, cons["familia"], "V1", rz, "V2", oks)
    print("RESUMEN_V4b omega_invertida: %s" % dict(cb))

    # (c) fórmula deformada, biblioteca sobre la construcción original
    cc = Counter()
    pool = cargar(rng, 400, minimo=1)
    casos = []
    for t, d, f, c in pool:
        for i, cons in enumerate(c["construcciones"]):
            casos.append((t, d, f, c, i, cons))
    rng.shuffle(casos)
    D = [x for x in casos if x[5]["familia"] == "D"][:n]
    P = [x for x in casos if x[5]["familia"] != "D"][:n]
    for t, d, f, c, i, cons in P + D:
        geo = G.geo_desde_cert(t, c["pos"], c["nfree"])
        if cons["familia"] == "D":
            opciones = ["base"] + (["C2"] if cons["X"] else []) + \
                (["C3"] if cons["Z"] else []) + \
                (["C1"] if len(cons["X"]) > 1 or len(cons["Z"]) > 1 else [])
            sin = {rng.choice(opciones)}
            fr, datos = G.construir(geo, cons, sin=sin)
            etiqueta = "D_sin_" + list(sin)[0]
        else:
            fr, datos = G.construir(geo, cons, mult=3)
            etiqueta = "pila_delta_x3"
        f0, _ = G.construir(geo, cons)
        pts = V2.muestrear(geo, G.AND([fr, ("not", f0)]), c["orden"], V2.CAP3 if cons["familia"] == "D"
                           else V2.CAP1, 12, random.Random(i + 1))
        # solo puntos fuera de la región verdadera son informativos
        fuera = [a for a in pts if not G.eval_f(f0, a)]
        det = sum(not V2.chequear(geo, datos, a)[1] for a in fuera)
        cc[etiqueta + "_casos"] += 1
        cc[etiqueta + "_ptos_fuera"] += len(fuera)
        cc[etiqueta + "_detectados"] += det
        if fuera:
            cc[etiqueta + "_casos_con_fuera"] += 1
            if det:
                cc[etiqueta + "_casos_detectados"] += 1
        print("c", f, i, etiqueta, "fuera", len(fuera), "detectados", det)
    print("RESUMEN_V4c formula_deformada: %s" % dict(sorted(cc.items())))


if __name__ == "__main__":
    main()
