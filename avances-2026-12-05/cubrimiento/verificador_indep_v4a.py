"""verificador_indep_v4a: control negativo ampliado de V1.

Autor: Claude Opus 5.5 (IA). Ningún humano revisó este código.

Uso: python3 verificador_indep_v4a.py [N] [SEMILLA]
Para N certificados al azar:
  (1) quita cada construcción por separado: cuenta las esenciales;
  (2) deja solo la mitad al azar: z3 debería dar sat;
  (3) cada contraejemplo de z3 se reevalúa con el evaluador propio en
      aritmética exacta: debe quedar en la cámara, fuera de las regiones
      que quedan y dentro de alguna de las quitadas.
"""
import os
import random
import sys
from collections import Counter
from fractions import Fraction

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import verificador_indep as V1  # noqa: E402
import verificador_indep_geo as G  # noqa: E402
import verificador_indep_v4 as V4  # noqa: E402


def frac(s):
    if "/" in s:
        a, b = s.split("/")
        return Fraction(int(a), int(b))
    return Fraction(s.rstrip("?"))


def control(t, c, quitar_set, cnt):
    geo = G.geo_desde_cert(t, c["pos"], c["nfree"])
    regs = [G.construir(geo, x)[0] for x in c["construcciones"]]

    def alt(j, x):
        return x
    # reutiliza verificar_cert quitando varias: arma copia
    c2 = dict(c)
    c2["construcciones"] = [x for j, x in enumerate(c["construcciones"])
                            if j not in quitar_set]
    r = V1.verificar_cert(t, c2)
    if r["z3"] == "sat":
        a = {p: frac(v) for p, v in r["contra"].items()}
        okcam = all(a[x] >= a[y] for x, y in G.camara(c["orden"])) and \
            all(v > 0 for v in a.values())
        fuera = not any(G.eval_f(regs[j], a) for j in range(len(regs))
                        if j not in quitar_set)
        dentro = any(G.eval_f(regs[j], a) for j in quitar_set)
        cnt["contra_ok" if okcam and fuera and dentro else "contra_MAL"] += 1
    return r["z3"]


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 11)
    cnt = Counter()
    for t, d, f, c in V4.cargar(rng, n):
        m = len(c["construcciones"])
        esenciales = sum(control(t, c, {i}, cnt) == "sat" for i in range(m))
        mitad = set(rng.sample(range(m), m // 2 + (m % 2)))
        rm = control(t, c, mitad, cnt)
        cnt["certs"] += 1
        cnt["con_alguna_esencial"] += esenciales > 0
        cnt["esenciales_total"] += esenciales
        cnt["construcciones_total"] += m
        cnt["mitad_" + rm] += 1
        print(d, f, "m", m, "esenciales", esenciales, "quitar_mitad", rm)
    print("RESUMEN_V4a2 %s" % dict(sorted(cnt.items())))


if __name__ == "__main__":
    main()
