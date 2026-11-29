"""Verificacion propia de los 17 arboles de AG(2,3) del registro del autor.
Del registro uso solo el orden de rangos, las formas de corte y el primer centro de cada hoja.
Los generadores de cada hoja salen de una implementacion propia del Lema U3.
En cada hoja busco, con criterio propio, una pila cuyos testigos sean >= 0 en todos los generadores.
Ademas: muestreo de pesos dentro de cada hoja contra la busqueda numerica.
Uso: python3 rev3_arboles.py ruta_registro
"""
import json
import random
import sys
from math import gcd

from rev3_lib import ag23, buscar, compat_numerica, orden_borrado, pisos, prefijos


def val(h, g):
    return sum(c * g[x] for x, c in h.items())


def corte(gens, h):
    P = [g for g in gens if val(h, g) > 0]
    M = [g for g in gens if val(h, g) < 0]
    Z = [g for g in gens if val(h, g) == 0]
    nuevos = []
    for gi in P:
        for gj in M:
            hi, hj = val(h, gi), val(h, gj)
            nuevos.append(tuple(hi * gj[k] - hj * gi[k] for k in range(len(gi))))
    def norm(L):
        out = set()
        for g in L:
            d = 0
            for v in g:
                d = gcd(d, abs(v))
            if d:
                out.add(tuple(v // d for v in g))
        return sorted(out)
    return norm(P + Z + nuevos), norm(M + Z + nuevos)


def compat_gens(P, gens):
    def fac(s, o):
        pref = prefijos(P[s][1], o)
        q = P[s + 1][0]

        def ok(S):
            for T in pref:
                if all(sum(g[x] for x in T) - sum(g[x] for x in S) >= 0 and
                       sum(g[x] for x in S) + g[q] - sum(g[x] for x in T) >= 0 for g in gens):
                    return True
            return False
        return ok
    return fac


def hojas(arbol, gens, out):
    if arbol[0] == "hoja":
        out.append((arbol[1], gens))
        return
    h = {x: c for x, c in arbol[1]}
    g1, g2 = corte(gens, h)
    hojas(arbol[2], g1, out)
    hojas(arbol[3], g2, out)


def main():
    d = json.load(open(sys.argv[1]))
    g = ag23()
    rnd = random.Random(1)
    tot_h = 0
    mal = 0
    muestras = 0
    malm = 0
    for A in d["arboles"]:
        rango = A["rango"]
        pr = sorted(range(9), key=lambda x: rango[x])
        gens = [tuple(1 if rango[x] < r else 0 for x in range(9)) for r in range(1, 10)]
        L = []
        hojas(A["arbol"], gens, L)
        for p1, gs in L:
            tot_h += 1
            P = pisos(g, orden_borrado(g, p1, rango))
            st = buscar(P, compat_gens(P, gs))
            if st is None:
                mal += 1
                print("HOJA SIN PILA", rango, p1, flush=True)
                continue
            # muestras: combinaciones enteras positivas de los generadores de la hoja, mas 1_(todo)
            for _ in range(30):
                a = [0] * 9
                for gg in gs:
                    c = rnd.choice([0, 0, 1, 2, 5, 17])
                    for x in range(9):
                        a[x] += c * gg[x]
                if max(a) == 0:
                    continue  # las ventanas son lineales: sirven tambien pesos con ceros
                # el vector debe estar en G_rho
                assert all(a[pr[i]] >= a[pr[i + 1]] for i in range(8))
                muestras += 1
                fac = compat_numerica(P, a)
                if not all(all(fac(s, st[s])(S) for S in prefijos(P[s + 1][1], st[s + 1])) for s in range(len(P) - 1)):
                    malm += 1
    print("arboles", len(d["arboles"]), "hojas", tot_h, "hojas sin pila propia", mal,
          "muestras", muestras, "muestras no anidadas", malm)


if __name__ == "__main__":
    main()
