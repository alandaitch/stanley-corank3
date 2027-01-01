"""Compara la codificación z3 propia con la biblioteca entera propia.

Para cada vector fija p, M, H, C, V, V3, D, mu y P = pM en la codificación.
Lee de z3 las coordenadas de cada candidato y el valor de su hipótesis.
Los compara con lib_impar.candidatos y lib_impar.HIP (O por programación
dinámica, acceso por casos).

Uso: python3 compara.py nmax mmax
  recorre n impar de 5 a nmax y m impar de 5 a mmax, con C >= 1, V3 >= 1,
  Delta >= 0, V3 <= nM, C <= p mu + 1, H <= pm, V <= n mu. Incluye la franja.
"""
import sys
import z3
from z3 import Int, Bool, Solver, sat
from lib_impar import candidatos, HIP, holgura
from z3_impar import Codificacion


def preparar(r):
    cod = Codificacion(r)
    s = Solver()
    cands = cod.candidatos()
    b, coords = {}, {}
    for fila, tipo, F, Z in cands:
        b[fila] = Bool('b%d' % fila)
        s.add(b[fila] == cod.sirve((fila, tipo, F, Z)))
        cs = list(F) + (list(Z) if Z is not None else [])
        coords[fila] = []
        for k, e in enumerate(cs):
            x = Int('x%d_%d' % (fila, k))
            s.add(x == e)
            coords[fila].append(x)
    return cod, s, cands, b, coords


def main():
    nmax, mmax = int(sys.argv[1]), int(sys.argv[2])
    prep = {r: preparar(r) for r in (0, 1, 2)}
    vectores = elecciones = dif_cand = dif_hip = 0
    por_tipo = {}
    verdaderas = {}
    for n in range(5, nmax + 1, 2):
        p = (n - 1) // 2
        for m in range(5, mmax + 1, 2):
            M, r, mu = m // 3, m % 3, (m - 1) // 2
            cod, s, cands, b, coords = prep[r]
            for C in range(1, p * mu + 2):
                for V3 in range(1, n * M + 1):
                    for V in range(0, n * mu + 1):
                        for H in range(0, p * m + 1):
                            D = holgura(n, m, H, C, V, V3)
                            if D < 0:
                                break
                            vec = (n, m, H, C, V, V3)
                            s.push()
                            s.add(cod.p == p, cod.M == M, cod.H == H, cod.C == C, cod.V == V,
                                  cod.V3 == V3, cod.D == D, cod.mu == mu, cod.P == p * M)
                            assert s.check() == sat
                            mod = s.model()
                            s.pop()
                            vectores += 1
                            pyc = candidatos(vec)
                            assert [x[0] for x in pyc] == [x[0] for x in cands]
                            for (fila, tipo, F, Z) in pyc:
                                zc = [mod.eval(x).as_long() for x in coords[fila]]
                                pc = list(F) + (list(Z) if Z is not None else [])
                                if zc != pc:
                                    dif_cand += 1
                                    if dif_cand <= 10:
                                        print('DIF candidato', vec, fila, zc, pc)
                                hz = z3.is_true(mod.eval(b[fila]))
                                hp = HIP[tipo](vec, F, Z)
                                elecciones += 1
                                por_tipo[tipo] = por_tipo.get(tipo, 0) + 1
                                verdaderas[tipo] = verdaderas.get(tipo, 0) + int(hp)
                                if hz != hp:
                                    dif_hip += 1
                                    if dif_hip <= 10:
                                        print('DIF hipótesis', vec, fila, tipo, F, Z, 'z3', hz, 'py', hp)
        print('hasta n =', n, 'vectores', vectores, flush=True)
    print('vectores', vectores, 'candidatos evaluados', elecciones, por_tipo)
    print('candidatos que sirven, por tipo:', verdaderas)
    print('diferencias de coordenadas', dif_cand, 'diferencias de hipótesis', dif_hip)


if __name__ == '__main__':
    main()
