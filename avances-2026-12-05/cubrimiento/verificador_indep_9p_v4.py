"""verificador_indep_9p_v4: control negativo breve del barrido de 9 puntos.

Autor: Claude Opus 5.5 (IA). Ningún humano revisó este código.

Uso: python3 verificador_indep_9p_v4.py [N] [SEMILLA]
(a) En N líneas al azar quita cada construcción por separado y la mitad.
    Cada contraejemplo de z3 se reevalúa en aritmética exacta.
(b) En N construcciones al azar deforma la fórmula (delta triple en pilas;
    sin base o sin C2/C3 en D) y busca puntos que la biblioteca rechace.
"""
import os
import random
import sys
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import verificador_indep_geo as G  # noqa: E402
import verificador_indep_9p as V  # noqa: E402
import verificador_indep_v2 as V2  # noqa: E402
from verificador_indep_v4a import frac  # noqa: E402


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 3)
    elegir = set(rng.sample(range(90931), 4 * n))
    lineas = []
    conD = []
    for g, r in V.leer():
        if g in elegir:
            lineas.append(r)
        if any(c["familia"] == "D" for c in r["construcciones"]) and \
                len(conD) < 200:
            conD.append(r)
    rng.shuffle(lineas)
    cnt = Counter()
    for r in [x for x in lineas if len(x["construcciones"]) >= 2][:n]:
        geo = V.geo_9p(r["largas"], r["pos"], r["nfree"])
        regs = [G.construir(geo, c)[0] for c in r["construcciones"]]
        m = len(regs)
        quitas = [{i} for i in range(m)] + \
            [set(rng.sample(range(m), (m + 1) // 2))]
        es = 0
        for q in quitas:
            x = V.verificar(r, quitar=q)
            if x["z3"] == "sat":
                a = {p: frac(v) for p, v in x["contra"].items()}
                bien = (all(a[p] >= a[s] for p, s in G.camara(r["orden"]))
                        and not any(G.eval_f(regs[i], a)
                                    for i in range(m) if i not in q)
                        and any(G.eval_f(regs[i], a) for i in q))
                cnt["contra_ok" if bien else "contra_MAL"] += 1
            if len(q) == 1:
                es += x["z3"] == "sat"
            else:
                cnt["mitad_" + x["z3"]] += 1
        cnt["lineas"] += 1
        cnt["con_esencial"] += es > 0
    print("RESUMEN_9P_V4a %s" % dict(sorted(cnt.items())))
    cc = Counter()
    casos = []
    for r in lineas[:n]:
        casos.append((r, rng.randrange(len(r["construcciones"]))))
    for r in conD[:n]:
        casos.append((r, [i for i, c in enumerate(r["construcciones"])
                          if c["familia"] == "D"][0]))
    for r, i in casos:
        geo = V.geo_9p(r["largas"], r["pos"], r["nfree"])
        cons = r["construcciones"][i]
        f0, datos = G.construir(geo, cons)
        if cons["familia"] == "D":
            op = ["base"] + (["C2"] if cons["X"] else []) + \
                (["C3"] if cons["Z"] else [])
            s = rng.choice(op)
            fr, _ = G.construir(geo, cons, sin={s})
            et = "D_sin_" + s
        else:
            fr, _ = G.construir(geo, cons, mult=3)
            et = "pila_delta_x3"
        pts = V2.muestrear(geo, G.AND([fr, ("not", f0)]), r["orden"],
                           V2.CAP3 if cons["familia"] == "D" else V2.CAP1,
                           8, random.Random(i))
        det = sum(not V2.chequear(geo, datos, a)[1] for a in pts)
        cc[et + "_casos"] += 1
        cc[et + "_ptos_fuera"] += len(pts)
        cc[et + "_detectados"] += det
        if pts:
            cc[et + "_casos_con_puntos"] += 1
            cc[et + "_casos_detectados"] += det > 0
    print("RESUMEN_9P_V4b %s" % dict(sorted(cc.items())))


if __name__ == "__main__":
    main()
