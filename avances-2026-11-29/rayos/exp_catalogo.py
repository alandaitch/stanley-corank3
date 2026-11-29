"""Experimento 1. Tablero de rayos en el catalogo, para toda recta final L por p.

Uso: python3 exp_catalogo.py mmin mmax [modo]
Para cada perfil (gL, otros, ext) corre el algoritmo de cadenas con torre no creciente.
Si termina, arma los pisos y verifica el ideal contra h para varios pesos a.
"""
import sys
from collections import Counter
from math import comb

import rayos as R


def hvec_perfil(gL, otros, ext, a):
    """h del dual de N(a). Solo depende del perfil."""
    n = a + gL + sum(otros)
    lineas = [[a] + [1] * g for g in (gL,) + tuple(otros)] + [[1] * l for l in ext]
    pesos = [a] + [1] * (gL + sum(otros))
    nogen = [0] * (n + 1)
    nogen[0] = 1
    for w in pesos:
        for t in range(1, w + 1):
            nogen[t] += comb(w, t)
    for ws in lineas:
        tot = sum(ws)
        for t in range(1, tot + 1):
            nogen[t] += comb(tot, t) - sum(comb(w, t) for w in ws)
    gen = [comb(n, t) - nogen[t] for t in range(n + 1)]
    H = [0] * (n + 1)
    for t in range(3, n + 1):
        if gen[t]:
            for j in range(t - 2):
                H[n - t + j] += gen[t] * comb(t - 3, j) * (-1) ** j
    while H and H[-1] == 0:
        H.pop()
    return H


def probar_perfil(pf, modo, pesos_a, verificar=True):
    gL, otros, ext = pf
    est = {}
    res = R.tablero_rayos(gL, otros, ext, modo, est)
    if res is None:
        return False, est, 0
    chs, js, H = res
    nver = 0
    if verificar:
        W = gL + sum(otros)
        for a in pesos_a(W):
            pisos = R.pisos_de_cadenas(chs, js, gL, a)
            assert R.ventanas_ok(pisos), ("ventanas", pf, a)
            h = hvec_perfil(gL, otros, ext, a)
            ok, motivo = R.verificar_ideal(R.ideal_de_pisos(pisos), h)
            assert ok, (motivo, pf, a)
            nver += 1
    return True, est, nver


if __name__ == "__main__":
    mmin, mmax = int(sys.argv[1]), int(sys.argv[2])
    modo = sys.argv[3] if len(sys.argv) > 3 else "comprimido"
    for m in range(mmin, mmax + 1):
        espacios = R.catalogo(m)
        perfiles = {}
        pares = 0
        for rectas in espacios:
            for p in range(m):
                rayos = [L for L in rectas if p in L]
                if len(rayos) < 2:
                    continue
                gmax = max(len(L) for L in rayos)
                for L in rayos:
                    pares += 1
                    pf = R.perfil(rectas, p, L)
                    clase = "maxima" if len(L) == gmax else "menor"
                    perfiles.setdefault(pf, set()).add(clase)
        fallas = Counter()
        bien = Counter()
        nver = 0
        ejemplos = []
        for pf, clases in sorted(perfiles.items()):
            ok, est, nv = probar_perfil(pf, modo, lambda W: (1, 2, 3, W + 2))
            nver += nv
            for c in clases:
                if ok:
                    bien[c] += 1
                else:
                    fallas[c] += 1
                    if len(ejemplos) < 12:
                        ejemplos.append((c, pf, est))
        print("m = %d | ternas (N,p,L): %d | perfiles: %d | modo %s" % (m, pares, len(perfiles), modo))
        print("  L rayo maximo: bien %d, falla %d | L rayo menor: bien %d, falla %d | ideales verificados: %d"
              % (bien["maxima"], fallas["maxima"], bien["menor"], fallas["menor"], nver), flush=True)
        for c, pf, est in ejemplos:
            print("  falla (%s): gL=%d otros=%s ext=%s motivo=%s" % (c, pf[0], pf[1], dict(Counter(pf[2])), est.get("falla")))
