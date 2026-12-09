"""Segunda ronda, tarea 2: construcción de la §4 con delta libre, 0 <= delta <= p.

Uso: python3 ronda2_construccion.py [NS MMIN MMAX]
Sin argumentos: n en {5, 7, 9} con m impar de 5 a 15, y n en {11, 13} con m impar de 5 a 11.
Con argumentos: n en NS (separados por comas) y m impar entre MMIN y MMAX.
Recorre todo vector con C = p mu + 1 - delta, 0 <= delta <= p, holgura >= 0 y V3 >= 1.
Para cada vector con la hipótesis R-sat arma TODA tupla (G, kT, k6, k5, k4, k2, k0) que cumple (S1) a (S6).
Controla cada cuadrícula con nucleo.control_completo: restricciones de DS′, cuadrícula de DS′ de
esas variables, verificador propio (SEGMENTOS §1 y §3, regla de enfrentamiento) y ds_alineada.verificar.
Cuenta por delta.
"""
import sys
import time
from collections import Counter, defaultdict
import nucleo as N


def vectores(n, m):
    """(H, C, V, V3, delta, holgura) con 0 <= delta <= p, V3 >= 1 y holgura >= 0."""
    p, mu = n // 2, m // 2
    for delta in range(0, p + 1):
        C = p * mu + 1 - delta
        base = n * m - 4 * C
        for H in range(0, base // 2 + 1):
            for V in range(0, (base - 2 * H) // 2 + 1):
                for V3 in range(1, (base - 2 * H - 2 * V) // 3 + 1):
                    yield H, C, V, V3, delta, base - 2 * H - 2 * V - 3 * V3


RANGOS = [(n, m) for n in (5, 7, 9) for m in range(5, 16, 2)] + [(n, m) for n in (11, 13) for m in range(5, 12, 2)]
CLAVES = ('vectores', 'con R-sat', 'tuplas', 'caso A', 'caso B', 'usan la unidad', 'FALLA')


def main(rangos):
    t0 = time.time()
    por_delta = defaultdict(Counter)
    tipos = defaultdict(Counter)          # bloques con déficit usados, por delta
    max_def = Counter()                   # tuplas por número de tipos de bloque con déficit
    for n, m in rangos:
        est = defaultdict(Counter)
        for H, C, V, V3, delta, D in vectores(n, m):
            est[delta]['vectores'] += 1
            tu = N.tuplas_rsat(n, m, H, C, V, V3, dmax=None)
            if not tu:
                continue
            est[delta]['con R-sat'] += 1
            for tupla in tu:
                try:
                    P, sol, sec, caso = N.armar(n, m, H, C, V, V3, tupla)
                    err, usa_unidad = N.control_completo(P, sol, H, C, V, V3)
                except N.Falla as e:
                    err, caso, usa_unidad, sec = ['armado: %s' % e], '?', False, []
                est[delta]['tuplas'] += 1
                est[delta]['caso ' + caso] += 1
                if usa_unidad:
                    est[delta]['usan la unidad'] += 1
                if err:
                    est[delta]['FALLA'] += 1
                    print('FALLA', (n, m, H, C, V, V3), 'delta', delta, tupla, err[:3], flush=True)
                for nombre, k in zip(('DT', 'D6', 'D5', 'D4', 'D2', 'D0'), tupla[1:]):
                    if k:
                        tipos[delta][nombre] += 1
                max_def[(delta, sum(1 for k in tupla[1:] if k))] += 1
        linea = '; '.join('d%d: %d/%d/%d/%d' % (d, est[d]['vectores'], est[d]['con R-sat'], est[d]['tuplas'],
                                                 est[d]['FALLA']) for d in sorted(est))
        print('n', n, 'm', m, '(vectores/R-sat/tuplas/fallas)', linea, flush=True)
        for d in est:
            por_delta[d].update(est[d])
    print('POR DELTA', flush=True)
    tot = Counter()
    for d in sorted(por_delta):
        print('delta', d, ' '.join('%s=%d' % (k, por_delta[d][k]) for k in CLAVES), flush=True)
        tot.update(por_delta[d])
    print('TOTAL', ' '.join('%s=%d' % (k, tot[k]) for k in CLAVES), flush=True)
    print('BLOQUES CON DEFICIT (tuplas que usan cada tipo)', flush=True)
    for d in sorted(tipos):
        print('delta', d, dict(sorted(tipos[d].items())), flush=True)
    print('TIPOS DISTINTOS DE BLOQUE CON DEFICIT POR TUPLA', dict(sorted(max_def.items())), flush=True)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    if len(sys.argv) > 1:
        ns = [int(x) for x in sys.argv[1].split(',')]
        rg = [(n, m) for n in ns for m in range(int(sys.argv[2]), int(sys.argv[3]) + 1) if m % 2 == 1]
        main(rg)
    else:
        main(RANGOS)
