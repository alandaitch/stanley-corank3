"""Alcance de R-sat: compara tres conjuntos en todo vector saturado con holgura >= 0 y V3 >= 1.

Uso: python3 tarea5_alcance.py NS MMIN MMAX Z3
- R-sat: la hipótesis (S1) a (S6) de la nota.
- orden exacto: los mismos nueve bloques con (S1) a (S4) y cualquier orden válido (nucleo.tuplas_exactas).
- DS′: solver exacto propio (ds_exacto.py, smin = mu - 2).
Si Z3 = 1, cruza además DS′ con ds_prima.resolver2 (tope 300 s) en cada vector.
Debe valer R-sat ⊆ orden exacto ⊆ DS′. Informa las diferencias con ejemplos.
También controla R-sat0 con el solver exacto en los vectores con delta = 0.
"""
import sys
import time
from collections import Counter, defaultdict
import nucleo as N
import ds_exacto as D
from tarea2_construccion import saturados


def main(ns, m0, m1, usar_z3):
    t0 = time.time()
    if usar_z3:
        from ds_prima import resolver2
    tot = Counter()
    ejemplos = defaultdict(list)
    for n in ns:
        for m in range(m0, m1 + 1):
            if m % 2 == 0:
                continue
            est = Counter()
            for H, C, V, V3, delta, Dh in saturados(n, m):
                v = (n, m, H, C, V, V3)
                est['vectores'] += 1
                rs = bool(N.tuplas_rsat(*v))
                ex = N.tuplas_exactas(*v)
                dp = D.resolver_saturado(*v)
                if dp is not None:
                    P = N.armar_ds(dp)
                    err, _ = N.control_completo(P, dp, H, C, V, V3)
                    if err:
                        est['FALLA verificación DP'] += 1
                        print('FALLA verificación DP', v, err[:3], flush=True)
                for tupla, sec in ex:
                    P, sol = N.armar_secuencia(*v, tupla, sec)
                    err, _ = N.control_completo(P, sol, H, C, V, V3)
                    if err:
                        est['FALLA orden exacto'] += 1
                        print('FALLA orden exacto', v, tupla, sec, err[:3], flush=True)
                exb, dpb = bool(ex), dp is not None
                est['R-sat'] += rs
                est['orden exacto'] += exb
                est['DS′'] += dpb
                if rs and not exb:
                    est['CONTRADICCIÓN R-sat sin orden exacto'] += 1
                if exb and not dpb:
                    est['CONTRADICCIÓN orden exacto sin DS′'] += 1
                if exb and not rs:
                    est['orden exacto sin R-sat delta=%d' % delta] += 1
                    ejemplos['orden exacto sin R-sat'].append((v, delta, ex[0]))
                if dpb and not exb:
                    est['DS′ sin orden exacto delta=%d' % delta] += 1
                    ejemplos['DS′ sin orden exacto'].append((v, delta, dp['s'], dp['h'], dp['t'], dp['g'],
                                                             dp['c'], dp['v'], dp['z'], dp['es'], dp['ew'], dp['gl']))
                if delta == 0 and N.criterio_rsat0(n, m, H, V, V3) != dpb:
                    est['R-sat0 DISCREPANCIA'] += 1
                    print('R-sat0 DISCREPANCIA', v, flush=True)
                if usar_z3:
                    r = resolver2(*v, tope=300)
                    z3r = 'tope' if r == 'tope' else (r is not None)
                    if z3r == 'tope':
                        est['z3 tope'] += 1
                    elif z3r != dpb:
                        est['DS′ (DP) DISTINTO DE z3'] += 1
                        print('DP distinto de z3', v, 'z3', z3r, 'DP', dpb, flush=True)
                    else:
                        est['z3 coincide con DP'] += 1
            print('n', n, 'm', m, dict(sorted(est.items())), flush=True)
            tot.update(est)
    print('TOTAL', dict(sorted(tot.items())), flush=True)
    for clave, lista in ejemplos.items():
        print('EJEMPLOS', clave, len(lista), flush=True)
        for e in lista[:40]:
            print('  ', *e, flush=True)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main([int(x) for x in sys.argv[1].split(',')], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
