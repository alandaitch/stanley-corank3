"""Cruce de la biblioteca propia con los programas del autor.

1. Conjuntos de F y de (F, Z*) que cumplen cada hipótesis, propios contra
   reduccion_r (admitidas + hipotesis), r_prima.candidatas y reduccion_es.admitidas.
   Muestra al azar del conjunto relajado con n <= 9 y m <= 13.
2. Lista de candidatos propia contra impar.candidatos, en todo el conjunto relajado
   con n <= 9 y m <= 13.
3. Primer candidato propio contra impar.eleccion, en todo el conjunto relajado con
   n <= 7 y m <= 11.

Uso: python3 cruce_autor.py tam_muestra
"""
import sys
import os
import random

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'segmentos'))
import reduccion_r as R      # noqa: E402
import r_prima as RP         # noqa: E402
import reduccion_es as E     # noqa: E402
import impar as I            # noqa: E402
from lib_impar import (relajados, candidatos, primer_candidato, hip_R, hip_Rp, hip_Res, hip_Rew,
                       todas_F, todos_Z)   # noqa: E402

NOMBRE = {'R': 'R', "R'": 'Rp', 'R-es': 'es', 'R-ew': 'ew'}


def main():
    k = int(sys.argv[1])
    rng = random.Random(912)
    todos = [v for n in (5, 7, 9) for m in range(5, 14, 2) for v in relajados(n, m)]
    # 1
    muestra = rng.sample(todos, k)
    dif = {'R': 0, "R'": 0, 'R-es': 0, 'R-ew': 0}
    tam = {'R': 0, "R'": 0, 'R-es': 0, 'R-ew': 0}
    for vec in muestra:
        n, m, H, C, V, V3 = vec
        mio = {F for F in todas_F(m, m) if hip_R(vec, F)}
        aut = {F for F in R.admitidas(m, V, V3) if R.hipotesis(*vec, F)}
        tam['R'] += len(mio); dif['R'] += mio != aut
        mio = {F for F in todas_F(m, m) if hip_Rp(vec, F)}
        aut = set(RP.candidatas(*vec))
        tam["R'"] += len(mio); dif["R'"] += mio != aut
        Zs = list(todos_Z(m))
        mio = {(F, Z) for F in todas_F(m, m - 2) for Z in Zs if hip_Res(vec, F, Z)}
        aut = set(E.admitidas(*vec, 'es'))
        tam['R-es'] += len(mio); dif['R-es'] += mio != aut
        mio = {(F, Z) for F in todas_F(m, m) for Z in Zs if hip_Rew(vec, F, Z)}
        aut = set(E.admitidas(*vec, 'ew'))
        tam['R-ew'] += len(mio); dif['R-ew'] += mio != aut
    print('1. muestra de', k, 'vectores; elecciones que sirven (propias):', tam, '; vectores con conjuntos distintos:', dif, flush=True)
    # 2
    d2 = 0
    for vec in todos:
        mio = [(NOMBRE[t], F, Z) for f, t, F, Z in candidatos(vec)]
        aut = [(mo, tuple(F), None if Z is None else tuple(Z)) for mo, F, Z in I.candidatos(*vec)]
        if mio != aut:
            d2 += 1
            if d2 <= 5:
                print('  candidatos distintos', vec, mio, aut)
    print('2. listas de candidatos en', len(todos), 'vectores; distintas:', d2, flush=True)
    # 3
    d3 = t3 = 0
    for n in (5, 7):
        for m in range(5, 12, 2):
            for vec in relajados(n, m):
                t3 += 1
                pc = primer_candidato(vec)
                el = I.eleccion(*vec)
                a = None if pc is None else (NOMBRE[pc[1]], pc[2], pc[3])
                b = None if el is None else (el[0], tuple(el[1]), None if el[2] is None else tuple(el[2]))
                if a != b:
                    d3 += 1
                    if d3 <= 5:
                        print('  primer candidato distinto', vec, a, b)
    print('3. primer candidato en', t3, 'vectores; distintos:', d3, flush=True)


if __name__ == '__main__':
    main()
