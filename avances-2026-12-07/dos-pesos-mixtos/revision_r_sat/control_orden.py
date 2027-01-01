"""¿Cuesta cobertura el orden de la §4? Compara R-sat con el orden exacto de los mismos bloques.

Uso: python3 control_orden.py NS MMIN MMAX
Para cada vector saturado con holgura >= 0 y V3 >= 1:
- tuplas de R-sat, es decir (S1) a (S6);
- tuplas con (S1) a (S4) y algún orden válido de los nueve bloques (búsqueda exhaustiva).
Cuenta las tuplas que solo admite el orden exacto y la condición que las excluye: (S5) primera
parte, (S5) segunda parte (kT >= 1 pide phi = 1) o (S6). Cuenta los vectores que solo cubre el orden exacto.
"""
import sys
from collections import Counter
import nucleo as N
from tarea2_construccion import saturados


def main(ns, m0, m1):
    est = Counter()
    ej = []
    for n in ns:
        for m in range(m0, m1 + 1):
            if m % 2 == 0:
                continue
            p, mu = n // 2, m // 2
            for H, C, V, V3, delta, Dh in saturados(n, m):
                v = (n, m, H, C, V, V3)
                rs = set(N.tuplas_rsat(*v))
                ex = {t for t, s in N.tuplas_exactas(*v)}
                est['vectores'] += 1
                if rs - ex:
                    est['CONTRADICCIÓN: tupla R-sat sin orden'] += 1
                if ex - rs:
                    est['vectores con tuplas extra'] += 1
                    if not rs:
                        est['VECTORES que solo cubre el orden exacto'] += 1
                        ej.append(v)
                for t in sorted(ex - rs):
                    G, kT, k6, k5, k4, k2, k0 = t
                    cF = V3 - G - 2 * kT - 2 * k6 - k5
                    vF = V + 1 + G - k5 - 2 * k4 - k2
                    phi = 1 if cF + vF >= 1 else 0
                    por = []
                    if G > H + k6 + k5 + k4 + k2 + phi:
                        por.append('(S5) primera parte')
                    if kT >= 1 and phi == 0:
                        por.append('(S5) segunda parte')
                    if k6 > p - delta - (1 if G >= 1 else 0):
                        por.append('(S6)')
                    est['tuplas extra por ' + ' y '.join(por)] += 1
                    if len(ej) < 5 and por:
                        sec = [s for tt, s in N.tuplas_exactas(*v) if tt == t][0]
                        print('ejemplo', v, t, ' y '.join(por), sec, flush=True)
                        ej.append(None)
    for k, x in sorted(est.items()):
        print(k, x, flush=True)
    print('vectores que solo cubre el orden exacto:', [e for e in ej if e is not None])


if __name__ == '__main__':
    main([int(x) for x in sys.argv[1].split(',')], int(sys.argv[2]), int(sys.argv[3]))
