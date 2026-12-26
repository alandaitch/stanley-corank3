"""Residuo total de R, R′, R-es, R-ew y R-sat en el modelo por punto, n impar (TEOREMA_R_SAT.md, §7).

Uso: python3 residuo_total.py N MMIN MMAX
Recorre todo vector con C >= 1, V3 >= 1 y holgura >= 0, en todo m entre MMIN y MMAX.
Prueba las hipótesis en orden: R, modelo por punto, R′, R-es, R-ew, R-sat.
Clasifica el resto: saturado (delta en {0, 1, 2}), exceso (C >= p mu + 2) u otro.
En los saturados sin R-sat corre el solver exacto de DS′.
"""
import sys
import collections
import reduccion_r as R  # importa ds_alineada, que fija las rutas
import r_prima as RP
import reduccion_es as E
import saturados as S
import ds_dp as D


def main(n, m0, m1):
    p = n // 2
    for m in range(m0, m1 + 1):
        mu = m // 2
        est = collections.Counter()
        for C in range(1, n * m // 4 + 1):
            for H in range(0, (n * m - 4 * C) // 2 + 1):
                for V in range(0, (n * m - 4 * C - 2 * H) // 2 + 1):
                    for V3 in range(1, (n * m - 4 * C - 2 * H - 2 * V) // 3 + 1):
                        v = (n, m, H, C, V, V3)
                        est['vectores'] += 1
                        if any(R.hipotesis(*v, F) for F in R.admitidas(m, V, V3)):
                            est['R'] += 1
                            continue
                        if not R.factible(*v):
                            est['fuera del modelo'] += 1
                            continue
                        if RP.candidatas(*v):
                            est['R′'] += 1
                            continue
                        if E.admitidas(*v, 'es') or E.admitidas(*v, 'ew'):
                            est['R-es o R-ew'] += 1
                            continue
                        if S.hipotesis(*v):
                            est['R-sat'] += 1
                            continue
                        delta = p * mu + 1 - C
                        Dh = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
                        if m % 2 == 1 and delta in (0, 1, 2):
                            res = D.resolver(*v, smin=max(0, mu - 2))
                            clase = 'saturado sin R-sat, ' + ('DS′ por el solver' if res else 'sin DS′')
                        elif m % 2 == 1 and delta < 0:
                            clase = 'exceso'
                        else:
                            clase = 'OTRO'
                        est[clase] += 1
                        print('   ', clase, v, 'holgura', Dh, 'delta', delta, flush=True)
        print('n', n, 'm', m, dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
