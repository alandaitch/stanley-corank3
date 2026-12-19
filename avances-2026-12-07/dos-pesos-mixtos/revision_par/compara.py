"""Punto 4: compara la codificación z3 propia con el programa propio en Python.

Uso:
  python3 compara.py hip     # toda (F, Z*) de vectores chicos: cumple_z3 contra cumple_es y cumple_ew
  python3 compara.py cand NMAX MMAX   # todo vector a1 o a2 del conjunto relajado: candidato por candidato

El programa en Python usa O por programación dinámica y el acceso armando la columna.
La fórmula z3 usa la regla cerrada de O y las fórmulas cerradas del acceso.
"""
import sys
import z3
from lib_par import (cumple_es, cumple_ew, todas_F, todas_Z, holgura, vectores_relajados,
                     caso, candidatos)
from z3_par import Param, cumple_z3, candidatos_z3


def valores(n, m, H, C, V, V3):
    p = (n - 1) // 2
    M = m // 3
    return {'p': p, 'M': M, 'H': H, 'C': C, 'V': V, 'V3': V3, 'T': 0,
            'D': holgura(n, m, H, C, V, V3), 'P': p * M}


def evalua(f):
    g = z3.simplify(f)
    if z3.is_true(g):
        return True
    if z3.is_false(g):
        return False
    raise ValueError('no se simplificó: %s' % g)


def hip():
    casos = difs = 0
    for n in (5, 7):
        for m in (4, 8, 10):
            r = m % 3
            for C in range(1, 7):
                for H in range(0, 7):
                    for V in range(0, 3):
                        for V3 in range(1, 10):
                            D = holgura(n, m, H, C, V, V3)
                            if not 0 <= D <= 2:
                                continue
                            q = Param('a1' if r == 2 else 'a2', valores(n, m, H, C, V, V3), r=r)
                            vec = (n, m, H, C, V, V3)
                            for modo, Fs, f in (('es', todas_F(m - 2), cumple_es), ('ew', todas_F(m), cumple_ew)):
                                Fs = list(Fs)
                                for F in Fs:
                                    for Z in todas_Z(m, modo):
                                        a = f(*vec, F, Z)
                                        b = evalua(cumple_z3(q, modo, F, Z))
                                        casos += 1
                                        if a != b:
                                            difs += 1
                                            print('DIFERENCIA', vec, modo, F, Z, a, b, flush=True)
    print('hip: pares (vector, F, Z*)', casos, 'diferencias', difs, flush=True)


def cand(nmax, mmax):
    vecs = difs = cands = 0
    for n in range(5, nmax + 1, 2):
        for m in range(4, mmax + 1, 2):
            for vec in vectores_relajados(n, m):
                k = caso(*vec)
                if not k:
                    continue
                vecs += 1
                q = Param(k, valores(*vec))
                lz = candidatos_z3(q)
                lp = candidatos(*vec)
                if len(lz) != len(lp):
                    print('LARGO DISTINTO', vec, len(lz), len(lp))
                    difs += 1
                    continue
                for fz, (modo, F, Z, y) in zip(lz, lp):
                    f = cumple_es if modo == 'es' else cumple_ew
                    a = y >= 0 and f(*vec, F, Z)
                    b = evalua(fz)
                    cands += 1
                    if a != b:
                        difs += 1
                        print('DIFERENCIA', vec, modo, F, Z, y, a, b, flush=True)
    print('cand: vectores a1 o a2', vecs, 'candidatos', cands, 'diferencias', difs, flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'hip':
        hip()
    else:
        cand(int(sys.argv[2]), int(sys.argv[3]))
