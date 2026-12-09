"""Residuo tras los Teoremas R y R′: ¿qué modo de DS′ lo resuelve? (TEOREMA_R_PRIMA.md, §7)

Uso: python3 modos_ds.py r_prima_residuo_n5.log r_prima_residuo_n7.log ...
     python3 modos_ds.py 9,11,0,18,0,8 7,9,0,12,1,3     (vectores sueltos)
Lee las líneas "queda" de esos registros, o toma los vectores (n,m,H,C,V,V3) dados. Para cada vector corre DS′ con z3 tres veces:
modo plano (es = ew = 0), es = 1 y ew = 1. Verifica celda por celda cada solución.
Copia resolver2 de ds_prima.py y le agrega la restricción del modo.
"""
import sys
import re
import inspect
import collections
from ds_alineada import verificar  # fija las rutas
import ds_prima
from ds_prima import construir2
src = inspect.getsource(ds_prima.resolver2)
src = src.replace('def resolver2(n, m, H, C, V, V3, tope=30, forzar=None):',
                  'def resolver_modo(n, m, H, C, V, V3, tope=30, forzar=None, modo=None):')
src = src.replace('    r = s.check()',
                  '    if modo == "plano":\n        s.add(es == 0, ew == 0)\n'
                  '    elif modo == "es":\n        s.add(es == 1)\n'
                  '    elif modo == "ew":\n        s.add(ew == 1)\n'
                  '    r = s.check()')
ns = dict(vars(ds_prima)); exec(src, ns); resolver_modo = ns['resolver_modo']

vecs = []
for f in sys.argv[1:]:
    if not f.endswith('.log'):
        n, m, H, C, V, V3 = map(int, f.split(','))
        vecs.append(('suelto', n, m, H, C, V, V3, n * m - 4 * C - 2 * H - 2 * V - 3 * V3))
        continue
    for l in open(f):
        mm = re.search(r'^   queda (.*) \((\d+), (\d+), (\d+), (\d+), (\d+), (\d+)\) D (\d+)', l)
        if mm:
            vecs.append((mm.group(1),) + tuple(map(int, mm.groups()[1:])))
cnt = collections.Counter()
for cl, n, m, H, C, V, V3, D in vecs:
    ok = []
    for modo in ('plano', 'es', 'ew'):
        s = resolver_modo(n, m, H, C, V, V3, 120, None, modo)
        if isinstance(s, dict):
            verificar(construir2(s), n, m, H, C, V, V3, s)
            ok.append(modo)
        elif s == 'tope':
            ok.append(modo + '?')
    cnt[(cl, tuple(ok))] += 1
    print(cl, (n, m, H, C, V, V3), 'D', D, ok, flush=True)
for k in sorted(cnt): print(k, cnt[k])
