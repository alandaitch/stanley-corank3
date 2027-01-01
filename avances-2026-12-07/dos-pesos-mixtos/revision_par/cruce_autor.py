"""Cruce con el programa del autor, escrito después del verificador propio.

Compara, en vectores del conjunto relajado con m par:
- la hipótesis R propia (toda F) con reduccion_r.admitidas y reduccion_r.hipotesis;
- los pares (F, Z*) propios de R-es y R-ew con reduccion_es.admitidas;
- O propio (programación dinámica) con reduccion_r.omin.
Uso: python3 cruce_autor.py NMAX MMAX DMAX
DMAX acota la holgura de los vectores, para que el cruce de R-es y R-ew no tarde.
"""
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'segmentos'))

from lib_par import (vectores_relajados, holgura, todas_F, todas_Z, cumple_R, cumple_es,
                     cumple_ew, O, INF)
import reduccion_r as R
import reduccion_es as E


def main():
    nmax, mmax, dmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    vec_R = dif_R = vec_es = dif_es = 0
    dif_O = cas_O = 0
    for n in range(5, nmax + 1, 2):
        for m in range(4, mmax + 1, 2):
            for K in (n - 1, n - 3):
                for tau in range(0, K * (m // 3) + 3):
                    a = O(K, m, tau)
                    b = R.omin(K, m, tau)
                    cas_O += 1
                    if (a >= INF) != (b >= INF) or (a < INF and a != b):
                        dif_O += 1
                        print('O distinto', K, m, tau, a, b, flush=True)
            for vec in vectores_relajados(n, m):
                mio = {F for F in todas_F(m) if cumple_R(*vec, F)}
                suyo = {F for F in R.admitidas(m, vec[4], vec[5]) if R.hipotesis(*vec, F)}
                vec_R += 1
                if mio != suyo:
                    dif_R += 1
                    print('R distinta', vec, sorted(mio ^ suyo), flush=True)
                if holgura(*vec) > dmax:
                    continue
                vec_es += 1
                for modo, alto, f in (('es', m - 2, cumple_es), ('ew', m, cumple_ew)):
                    mio = {(F, Z) for F in todas_F(alto) for Z in todas_Z(m, modo) if f(*vec, F, Z)}
                    suyo = set(E.admitidas(*vec, modo))
                    if mio != suyo:
                        dif_es += 1
                        print('R-%s distinta' % modo, vec, sorted(mio ^ suyo)[:5], flush=True)
    print('O: casos', cas_O, 'diferencias', dif_O)
    print('R: vectores', vec_R, 'diferencias', dif_R)
    print('R-es y R-ew: vectores con holgura <=', dmax, ':', vec_es, 'diferencias', dif_es)


if __name__ == '__main__':
    main()
