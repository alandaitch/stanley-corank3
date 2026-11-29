"""Forma explicita de la condicion (*) del teorema 10.1' (lema 10.5 de RESULTADO.md).

(*) equivale a: para cada i >= 3 con g_i >= 3 y c_{i-2} < min(k', c_r),
    g_i - 2 <= J  y  R_{g_i - 2} >= c_{i-2} + 1,
con g_1 >= g_2 >= ... los rayos, c_j = g_2 + ... + g_{j+1}.
Compara con la condicion directa en el catalogo y en grandes.py.
"""
from itertools import accumulate

import grandes as G
import nucleo as K
from cobertura import cond_101p_general, datos_dprima, es_haz


def estrella_explicita(rayos, ext):
    W, Kq, k, J, R = datos_dprima(rayos, ext)
    gs = sorted(rayos, reverse=True)
    cuts = [0] + list(accumulate(gs[1:]))
    if len(cuts) < 2:
        return False
    tope = min(k, cuts[-1])
    for i in range(2, len(gs)):  # rayo g_{i+1} en notacion 1-based, corte previo cuts[i-1]
        c = cuts[i - 1]
        g = gs[i]
        if c >= tope or g <= 2:
            continue
        if g - 2 > J or R[g - 2] < c + 1:
            return False
    return True


def main():
    n = dif = 0
    esp = [("cat", m, K.rectas_completas(m, big)) for m in range(4, 11) for big in K.catalogo(m)]
    esp += G.familia()
    vistos = set()
    for nom, m, R in esp:
        for p in range(m):
            pf = K.perfil(m, R, p)
            if pf in vistos or es_haz(*pf):
                continue
            vistos.add(pf)
            n += 1
            if cond_101p_general(*pf) != estrella_explicita(*pf):
                dif += 1
                if dif <= 5:
                    print("DIFERENCIA", nom, p, pf[0])
    print("perfiles", n, "diferencias", dif)


if __name__ == "__main__":
    main()
