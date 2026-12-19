"""Tarea 2: todo vector con holgura >= 0. Construye y verifica cada (F, Z*) admitida.

Uso: python3 todos.py n MMIN MMAX
Recorre C >= 1, V3 >= 0, H >= 0, V >= 0 con holgura >= 0. Cuenta aparte V3 >= 1 y V3 = 0.
Cada (F, Z*) se arma dos veces:
  A: reparto de treses 0, doses a v primero, segmento de Z* canónico;
  B: reparto de treses 1, doses a k primero, segmento de Z* al azar (Lema de orden),
     y segmentos al azar en los pares del resto con t = 0 y sin colgante.
Cada cuadrícula pasa el verificador propio y ds_alineada.verificar.
"""
import sys
import time
from collections import Counter
import lib_es as L


def reordenar_resto(resto, rng):
    """Lema de orden en el resto: baraja los segmentos de los pares con t = 0 y sin colgante."""
    nuevo = []
    for P in resto:
        P2 = dict(P)
        if P['t'] == 0 and P['g'] == 0:
            pal = list(P['pal'])
            rng.shuffle(pal)
            P2['pal'] = pal
        nuevo.append(P2)
    return nuevo


def construir_B(n, m, H, C, V, V3, F, Zs, modo, cache, rng):
    Np = n - 3
    Hs, Cs, Vs, ts = L.numeros_resto(n, m, H, C, V, V3, F, Zs, modo)
    rama, resto = cache.obtener(Np, m, Hs, Cs, Vs, ts, 1, 'k primero')
    if rama == 'FALLA':
        raise L.Falla('resto B', resto)
    resto = reordenar_resto(resto, rng)
    s, h, nu = Zs
    pal = L.palabra_azar(s, h, modo, rng)
    P = L.armar(n, m, resto, Zs, F, modo, pal)
    cp = L.verificar_propio(P, n, m, H, C, V, V3, unidad=True)
    L.exigir(cp == F[0], "c' B")
    L.verificar_autor(P, n, m, H, C, V, V3, cp, int(modo == 'es'), int(modo == 'ew'))
    return rama


def main(n, m0, m1):
    t0 = time.time()
    total = Counter()
    for m in range(m0, m1 + 1):
        cache = L.Resto()
        est = Counter()
        ejemplos = []
        for (H, C, V, V3) in L.vectores(n, m):
            g = 'V3>=1' if V3 >= 1 else 'V3=0'
            est[g + ' vectores'] += 1
            tiene = {}
            for modo in ('es', 'ew'):
                cs = L.candidatos(n, m, H, C, V, V3, modo)
                tiene[modo] = bool(cs)
                if cs:
                    est[g + ' vectores R-' + modo] += 1
                rng = L.semilla(n, m, H, C, V, V3, modo)
                for F, Zs in cs:
                    try:
                        rama = L.construir(n, m, H, C, V, V3, F, Zs, modo, cache)
                        est[g + ' A ' + modo + ' ' + rama] += 1
                    except (L.Falla, AssertionError) as e:
                        est[g + ' FALLA A ' + modo] += 1
                        if len(ejemplos) < 20:
                            ejemplos.append(('A', modo, (n, m, H, C, V, V3), F, Zs, repr(e)[:160]))
                    try:
                        rama = construir_B(n, m, H, C, V, V3, F, Zs, modo, cache, rng)
                        est[g + ' B ' + modo] += 1
                    except (L.Falla, AssertionError) as e:
                        est[g + ' FALLA B ' + modo] += 1
                        if len(ejemplos) < 20:
                            ejemplos.append(('B', modo, (n, m, H, C, V, V3), F, Zs, repr(e)[:160]))
            if tiene['es'] or tiene['ew']:
                est[g + ' vectores R-es o R-ew'] += 1
            if tiene['es'] and tiene['ew']:
                est[g + ' vectores R-es y R-ew'] += 1
        print('n', n, 'm', m, dict(sorted(est.items())), 'seg', round(time.time() - t0), flush=True)
        for e in ejemplos:
            print('   FALLA', *e, flush=True)
        total.update(est)
    print('TOTAL n', n, 'm', m0, 'a', m1, dict(sorted(total.items())), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
