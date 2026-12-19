"""Tarea 2: construcción de la §4 en todo vector saturado con holgura >= 0, V3 >= 1 y la hipótesis R-sat.

Uso: python3 tarea2_construccion.py [NS MMIN MMAX V3MIN]
Sin argumentos: n en {5, 7, 9} con m impar de 5 a 13, y n = 11 con m impar de 5 a 9; V3 >= 1.
Con argumentos: n en NS, m impar entre MMIN y MMAX, V3 >= V3MIN (control extra).
Para cada vector recorre TODA tupla (G, kT, k6, k5, k4, k2, k0) que cumple (S1) a (S6).
Arma la secuencia de bloques (casos A y B), la cuadrícula y las variables de DS′.
Controla: restricciones de DS′, coincidencia con la cuadrícula de DS′ de esas variables,
verificador propio (SEGMENTOS §1 y §3, regla de enfrentamiento) y ds_alineada.verificar.
"""
import time
from collections import Counter
import nucleo as N


def saturados(n, m, v3min=1):
    """Vectores (H, C, V, V3) con C = p mu + 1 - delta, delta en {0, 1, 2}, V3 >= v3min y holgura >= 0."""
    p, mu = n // 2, m // 2
    for delta in (0, 1, 2):
        C = p * mu + 1 - delta
        base = n * m - 4 * C
        for H in range(0, base // 2 + 1):
            for V in range(0, (base - 2 * H) // 2 + 1):
                for V3 in range(v3min, (base - 2 * H - 2 * V) // 3 + 1):
                    D = base - 2 * H - 2 * V - 3 * V3
                    assert D >= 0
                    yield H, C, V, V3, delta, D


RANGOS = [(n, m) for n in (5, 7, 9) for m in (5, 7, 9, 11, 13)] + [(11, m) for m in (5, 7, 9)]


def main(rangos=RANGOS, v3min=1):
    t0 = time.time()
    tot = Counter()
    for n, m in rangos:
        est = Counter()
        for H, C, V, V3, delta, D in saturados(n, m, v3min):
            est['vectores'] += 1
            tu = N.tuplas_rsat(n, m, H, C, V, V3)
            if not tu:
                continue
            est['con R-sat'] += 1
            est['con R-sat delta=%d' % delta] += 1
            for tupla in tu:
                try:
                    P, sol, sec, caso = N.armar(n, m, H, C, V, V3, tupla)
                    err, usa_unidad = N.control_completo(P, sol, H, C, V, V3)
                except N.Falla as e:
                    err, caso, usa_unidad = ['armado: %s' % e], '?', False
                est['tuplas'] += 1
                est['caso ' + caso] += 1
                if usa_unidad:
                    est['usan la unidad'] += 1
                if err:
                    est['FALLA'] += 1
                    print('FALLA', (n, m, H, C, V, V3), tupla, err[:3], flush=True)
        print('n', n, 'm', m, dict(sorted(est.items())), flush=True)
        tot.update(est)
    print('TOTAL', dict(sorted(tot.items())), flush=True)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1:
        ns = [int(x) for x in sys.argv[1].split(',')]
        rg = [(n, m) for n in ns for m in range(int(sys.argv[2]), int(sys.argv[3]) + 1) if m % 2 == 1]
        main(rg, int(sys.argv[4]))
    else:
        main()
