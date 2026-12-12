"""Cruce del armado propio con ds_prima.construir2, donde la cuadrícula es una solución de DS′.

Uso: python3 cruce_construir2.py n MMIN MMAX
- R-ew: el segmento S^s H^h con t = 0 es una forma de DS′. Toda cuadrícula de R-ew es de DS′.
- R-es con h* = 0: segmento S^s, t = 0. Con h* = 1: forma [H] S^s con t = 1 y un cero más en la zona de R.
- R-es con h* >= 2 no es de DS′: la cadena pide h = t (SEGMENTOS, §2). Esos casos se cuentan aparte.
Compara celda por celda y corre ds_alineada.verificar sobre la cuadrícula de construir2.
"""
import sys
from collections import Counter
import lib_es as L
from ds_prima import construir2
from ds_alineada import verificar


def sol_ds(n, m, resto, F, Zs, modo):
    s, h, nu = Zs
    x = m - 2 * s - h - nu
    sol = dict(n=n, m=m, s=[], h=[], t=[], g=[], ct=[], ga=[], v=[], z=[], es=int(modo == 'es'),
               ew=int(modo == 'ew'), gl=0)
    for P in resto:
        L.exigir(P['pal'] == L.palabra_ds(P['s'], P['h'], P['t']), 'resto fuera de DS′')
        sol['s'].append(P['s']); sol['h'].append(P['h']); sol['t'].append(P['t']); sol['g'].append(P['g'])
        for col in (P['L'], P['R']):
            sol['ct'].append(col[0]); sol['v'].append(col[1]); sol['z'].append(col[2]); sol['ga'].append(col[3])
    t = 1 if (modo == 'es' and h == 1) else 0
    sol['s'].append(s); sol['h'].append(h); sol['t'].append(t); sol['g'].append(0)
    sol['ct'] += [x // 3, x // 3]; sol['v'] += [nu // 2, nu // 2]; sol['z'] += [0, t]; sol['ga'] += [0, 0]
    c, v, z = F
    sol['ct'].append(c); sol['v'].append(v); sol['z'].append(z); sol['ga'].append(0)
    sol['c'] = [a + b for a, b in zip(sol['ct'], sol['ga'])]
    return sol


def main(n, m0, m1):
    est = Counter()
    for m in range(m0, m1 + 1):
        cache = L.Resto()
        for (H, C, V, V3) in L.vectores(n, m):
            for modo in ('es', 'ew'):
                for F, Zs in L.candidatos(n, m, H, C, V, V3, modo):
                    if modo == 'es' and Zs[1] >= 2:
                        est['es con h* >= 2: no es de DS′'] += 1
                        continue
                    Hs, Cs, Vs, ts = L.numeros_resto(n, m, H, C, V, V3, F, Zs, modo)
                    rama, resto = cache.obtener(n - 3, m, Hs, Cs, Vs, ts)
                    P = L.armar(n, m, resto, Zs, F, modo)
                    sol = sol_ds(n, m, resto, F, Zs, modo)
                    P2 = construir2(sol)
                    if P2 != P:
                        est['DISTINTA ' + modo] += 1
                        if est['DISTINTA ' + modo] <= 3:
                            print('DISTINTA', modo, (n, m, H, C, V, V3), F, Zs, flush=True)
                        continue
                    verificar(P2, n, m, H, C, V, V3, sol)
                    est['igual y verificada ' + modo + (' h*=%d' % Zs[1] if modo == 'es' else '')] += 1
        print('n', n, 'm', m, dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
