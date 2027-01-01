"""Residuo del Teorema R sin recorrer todo el modelo (TEOREMA_R.md, §5).

Uso: python3 residuo_rapido.py n m
Mira el modelo por punto solo en los vectores sin hipótesis R.
Clasifica el residuo como reduccion_r.py: saturado primero, después holgura <= 1, después otros.
No cuenta los vectores del modelo con hipótesis R: para eso está reduccion_r.py.
"""
import sys
import collections
import reduccion_r as R  # importa ds_alineada, que fija las rutas
import r_prima as RP
from barrido import factible


def main(n, m):
    p, mu = n // 2, m // 2
    est = collections.Counter()
    for H, C, V, V3, D in RP.vectores(n, m):
        est['candidatos'] += 1
        if any(R.hipotesis(n, m, H, C, V, V3, F) for F in R.admitidas(m, V, V3)):
            est['con hipótesis R (sin mirar el modelo)'] += 1
            continue
        if not factible(n, m, H, C, V, V3):
            continue
        sat = m % 2 == 1 and C >= p * mu - 1
        clase = 'saturado' if sat else ('holgura <= 1' if D <= 1 else 'OTRO')
        est['residuo ' + clase] += 1
        print('   residuo', clase, (n, m, H, C, V, V3), 'D', D, flush=True)
    print('n', n, 'm', m, dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]))
