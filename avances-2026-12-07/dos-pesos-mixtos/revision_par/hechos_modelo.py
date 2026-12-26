"""Punto 2: control de H1 a H5 en soluciones por punto concretas.

Uso: python3 hechos_modelo.py LOG [LOG ...]
Lee las líneas VEC de los registros de modelo_a.py: son los vectores a1 y a2 del modelo.
Para cada uno pide a z3 una solución por punto con las restricciones de barrido.factible.
Con esa solución controla H1 a H5 de TEOREMA_PAR, §1, y los hechos de la prueba z3.
"""
import ast
import re
import sys
import z3


def solucion(n, m, H, C, V, V3):
    s = z3.Solver()
    hq, cq, vq, tq = ([z3.Int('%s%d' % (x, k)) for k in range(n)] for x in 'hcvt')
    for k in range(n):
        s.add(hq[k] >= 0, cq[k] >= 0, vq[k] >= 0, tq[k] >= 0)
        s.add(hq[k] + 2 * cq[k] + 2 * vq[k] + 3 * tq[k] <= m)
        s.add(cq[k] <= C, hq[k] <= H, hq[k] + cq[k] <= n - 1)
    s.add(z3.Sum(hq) == 2 * H, z3.Sum(cq) == 2 * C, z3.Sum(vq) == V, z3.Sum(tq) == V3)
    hr, cr, vr, tr = ([z3.Int('%sr%d' % (x, k)) for k in range(m)] for x in 'hcvt')
    for k in range(m):
        s.add(hr[k] >= 0, cr[k] >= 0, vr[k] >= 0, tr[k] >= 0)
        s.add(2 * hr[k] + 2 * cr[k] + vr[k] + tr[k] <= n)
        s.add(vr[k] + cr[k] + 2 * tr[k] <= m - 1)
    s.add(z3.Sum(hr) == H, z3.Sum(cr) == 2 * C, z3.Sum(vr) == 2 * V, z3.Sum(tr) == 3 * V3)
    if s.check() != z3.sat:
        return None
    mo = s.model()
    ev = lambda xs: [mo.eval(x).as_long() for x in xs]
    return ev(hq), ev(cq), ev(vq), ev(tq), ev(hr), ev(cr)


def main():
    vistos = fallas = 0
    for f in sys.argv[1:]:
        for linea in open(f, encoding='utf-8'):
            mo = re.match(r'^VEC (a[12]) (\(.*?\))', linea)
            if not mo:
                continue
            k, vec = mo.group(1), ast.literal_eval(mo.group(2))
            n, m, H, C, V, V3 = vec
            p, M = (n - 1) // 2, m // 3
            r = m - 3 * M
            D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
            sol = solucion(*vec)
            vistos += 1
            if sol is None:
                print('SIN SOLUCIÓN', vec, flush=True)
                fallas += 1
                continue
            hq, cq, vq, tq, hr, cr = sol
            sig = [m - hq[i] - 2 * cq[i] - 2 * vq[i] - 3 * tq[i] for i in range(n)]
            T = sum(1 for t in tq if t == M)
            ok = [sum(sig) == D,
                  max(tq) <= M and V3 <= n * M,                                    # H1
                  all(hr[j] + cr[j] <= p for j in range(m)) and 2 * C + H <= p * m,  # H2
                  (D - V3) % 2 == 0,                                               # H3
                  sum(1 for c in cq if c >= 1) >= 2,                               # H4
                  V3 <= n * (M - 1) + T]                                           # H5, primera parte
            if r == 1:
                ok += [all(hq[i] + sig[i] == 1 and cq[i] == vq[i] == 0 for i in range(n) if tq[i] == M),
                       T <= 2 * H + D, T <= n - 2]
            if not all(ok):
                fallas += 1
                print('FALLA', k, vec, ok, flush=True)
    print('vectores', vistos, 'fallas', fallas)


if __name__ == '__main__':
    main()
