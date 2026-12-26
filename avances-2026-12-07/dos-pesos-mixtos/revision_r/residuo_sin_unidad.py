# DS′ sin unidades de G_Q^0 (es = ew = 0) sobre el residuo de la hipótesis R.
# Uso: python3 residuo_sin_unidad.py SEGUNDOS a.jsonl [b.jsonl ...]
# Modelo independiente de lib_seg. Cada solución se construye y se verifica con el
# verificador propio, sin unidades.
import sys
import json
from collections import Counter
import lib_r as L


def main():
    seg = int(sys.argv[1])
    tot = Counter()
    for a in sys.argv[2:]:
        for linea in open(a):
            x = json.loads(linea)
            vec, clase = tuple(x['v']), x['clase']
            n, m, H, C, V, V3 = vec

            def extra(var):
                return [var['es'] == 0, var['ew'] == 0]
            r = L.lib_seg.resuelve_ds(n, m, H, C, V, V3, timeout_ms=seg * 1000, extra=extra)
            if isinstance(r, tuple):
                sol, val = r
                d, f2, usa = L.lib_seg.comprueba_sol(sol, val, vector=(H, C, V, V3))
                L.exige(not f2 and not usa, 'lib_seg', f2[:3])
                f1 = L.verifica(d, n, m, H, C, V, V3, sol['c'][n - 1] + sol['gam'][n - 1])
                L.exige(not f1, 'verificador propio', f1[:3])
                est = 'sat'
                F = (sol['c'][n - 1], sol['v'][n - 1], sol['z'][n - 1])
            else:
                est, F = r, None
            p = (n - 1) // 2
            arriba = (m % 2 == 1 and C == p * ((m - 1) // 2) + 1)
            tot[(clase, 'C=p*mu+1' if arriba else 'C<=p*mu', est)] += 1
            print(vec, clase, 'Delta', L.holgura(*vec), 'DS′ sin unidad:', est, 'F' if F else '', F or '',
                  flush=True)
    print('RESUMEN')
    for k, v in sorted(tot.items()):
        print('   ', k, v)


if __name__ == '__main__':
    main()
