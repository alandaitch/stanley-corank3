"""I3: p en el medio. Espesores (1^j, a, 1^r) con j >= 1, por programacion entera.

Uso: python3 exp_i3.py MMAX
Para cada perfil del catalogo y a en {2,3,5,8}: menor j con PVE (cualquier masa final).
Verifica cada ideal hallado contra h de N(a).
"""
import collections
import contextlib
import io
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
import milp  # noqa: E402
import nucleo as K  # noqa: E402


def i3(m, R, p, a, jmax=3, tiempo=60):
    pesos = [1] * m
    pesos[p] = a
    h = K.hvec(m, R, pesos)
    n = sum(pesos)
    mx = max([len(L) - 1 + (a if p in L else 1) for L in R])
    for j in range(1, jmax + 1):
        for Wk in range(2, mx + 1):
            r = n - j - a - Wk
            if r < 0:
                continue
            taus = [1] * j + [a] + [1] * r
            with contextlib.redirect_stdout(io.StringIO()):
                st, pts = milp.buscar_pve(h, taus, tiempo=tiempo)
            if st == "si":
                I = set(pts)
                ok = K.V.es_cerrado(I) and K.V.es_puro(I)[0] and K.V.hilbert(I) == h
                return j, Wk, ok
    return None


def main():
    mmax = int(sys.argv[1])
    res = collections.Counter()
    fallas, malos = [], []
    for m in range(4, mmax + 1):
        vistos = set()
        for big in K.catalogo(m):
            R = K.rectas_completas(m, big)
            for p in range(m):
                pf = K.perfil(m, R, p)
                if pf in vistos:
                    continue
                vistos.add(pf)
                for a in (2, 3, 5, 8):
                    r = i3(m, R, p, a)
                    if r is None:
                        res[("sin", a)] += 1
                        fallas.append({"m": m, "big": big, "p": p, "a": a, "rayos": pf[0]})
                    else:
                        res[("j", r[0])] += 1
                        if not r[2]:
                            malos.append({"m": m, "big": big, "p": p, "a": a})
        print(m, dict(res), "verif mal", len(malos), flush=True)
    json.dump({"conteo": {str(k): v for k, v in res.items()}, "fallas": fallas, "malos": malos},
              open("registros/i3_m%d.json" % mmax, "w"), indent=1, default=str)


if __name__ == "__main__":
    main()
