# Observación 1 de §3: cuadrículas M0 (sin unidades) de la estrella con el borde del Lema 3, peso por peso.
import signal, time
from prop_o import m0_model, check_grid
signal.alarm(300)
n, m, C, V3 = 5, 8, 4, 8
for (w, a) in [(1, 1), (3, 2), (2, 1), (5, 2), (3, 1), (7, 2), (4, 1), (5, 1), (9, 2), (13, 4)]:
    t = time.time()
    st, g = m0_model(n, m, w, a, C, V3, borders=True, purity='todas', cT_max=2, timeout_ms=60000)
    st2, g2 = m0_model(n, m, w, a, C, V3, borders=False, purity='h>0', timeout_ms=60000)
    ok = check_grid(n, m, w, a, g, C, V3) if g else None
    print('w/a=%s' % (w / a), (w, a), 'con borde:', st, 'check', ok, '| sin borde, pureza h>0:', st2, round(time.time() - t, 1), 's', flush=True)
