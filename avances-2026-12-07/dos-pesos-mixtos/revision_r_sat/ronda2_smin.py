"""Segunda ronda, control extra: delta >= 3 frente al solver exacto propio.

Uso: python3 ronda2_smin.py NS MMIN MMAX
n en NS (separados por comas), m impar entre MMIN y MMAX, 3 <= delta <= p, holgura >= 0 y V3 >= 1.
Para cada vector:
- hipótesis R-sat con delta libre y orden exacto con los mismos bloques (nucleo.tuplas_exactas);
- solver exacto con smin = max(0, mu - 2), la cota de la §6 de la nota;
- si esa corrida no halla solución, solver exacto con smin = max(0, mu - delta), que es exacto.
Cuenta: vectores con DS′, con R-sat, con DS′ sin R-sat (y cuántos tienen H = 0), R-sat sin DS′ (contradicción) y
pérdidas de smin = mu - 2 (DS′ con solución que esa cota no ve).
Controla cada solución del solver con nucleo.control_completo.
"""
import sys
import time
from collections import Counter, defaultdict
import nucleo as N
import ds_exacto as D


def vectores(n, m):
    p, mu = n // 2, m // 2
    for delta in range(3, p + 1):
        C = p * mu + 1 - delta
        base = n * m - 4 * C
        for H in range(0, base // 2 + 1):
            for V in range(0, (base - 2 * H) // 2 + 1):
                for V3 in range(1, (base - 2 * H - 2 * V) // 3 + 1):
                    yield H, C, V, V3, delta, base - 2 * H - 2 * V - 3 * V3


def controlar(sol, H, C, V, V3):
    P = N.armar_ds(sol)
    err, _ = N.control_completo(P, sol, H, C, V, V3)
    return err


CLAVES = ('vectores', 'DS′', 'R-sat', 'DS′ sin R-sat', 'DS′ sin R-sat, H = 0', 'DS′ sin R-sat, con orden exacto',
          'R-sat sin DS′', 'pérdidas de smin = mu - 2', 'FALLA')


def main(rangos):
    t0 = time.time()
    tot = defaultdict(Counter)
    for n, m in rangos:
        mu = m // 2
        est = defaultdict(Counter)
        for H, C, V, V3, delta, hol in vectores(n, m):
            v = (n, m, H, C, V, V3)
            e = est[delta]
            e['vectores'] += 1
            rs = bool(N.tuplas_rsat(*v, dmax=None))
            a = D.resolver(*v, smin=max(0, mu - 2))
            b = a if a is not None else D.resolver_delta(*v)
            if rs:
                e['R-sat'] += 1
            if b is not None:
                e['DS′'] += 1
                err = controlar(b, H, C, V, V3)
                if err:
                    e['FALLA'] += 1
                    print('FALLA', v, err[:3], flush=True)
            if rs and b is None:
                e['R-sat sin DS′'] += 1
                print('CONTRADICCIÓN R-sat sin DS′', v, flush=True)
            if a is None and b is not None:
                e['pérdidas de smin = mu - 2'] += 1
                print('   pérdida', v, 'delta', delta, 'holgura', hol, 'R-sat', rs, 's', b['s'], 'h', b['h'],
                      'g', b['g'], 'es', b['es'], 'ew', b['ew'], 'gl', b['gl'], flush=True)
            if b is not None and not rs:
                e['DS′ sin R-sat'] += 1
                if H == 0:
                    e['DS′ sin R-sat, H = 0'] += 1
                    print('   DS′ sin R-sat con H = 0', v, 'delta', delta, 'holgura', hol, 's', b['s'], 'h', b['h'],
                          'g', b['g'], 'c', b['c'], 'v', b['v'], flush=True)
                if N.tuplas_exactas(*v, dmax=None):
                    e['DS′ sin R-sat, con orden exacto'] += 1
                    print('   orden exacto sin R-sat', v, 'delta', delta, flush=True)
        for d in sorted(est):
            print('n', n, 'm', m, 'delta', d, ' '.join('%s=%d' % (k, est[d][k]) for k in CLAVES), flush=True)
            tot[d].update(est[d])
    for d in sorted(tot):
        print('TOTAL delta', d, ' '.join('%s=%d' % (k, tot[d][k]) for k in CLAVES), flush=True)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    ns = [int(x) for x in sys.argv[1].split(',')]
    rg = [(n, m) for n in ns for m in range(int(sys.argv[2]), int(sys.argv[3]) + 1) if m % 2 == 1]
    main(rg)
