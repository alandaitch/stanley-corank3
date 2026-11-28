"""Control 7: certificados guardados de J=7 (resguardos_subdivision_7.dat.gz).

Para cada registro 'w J k K R_1..R_J / cadena / ...':
  - comprueba con código propio orden, sumas y capacidades de las cadenas;
  - implementa de nuevo el lema del rectángulo: calcula las disminuciones permitidas,
    elige al azar destinos R' dentro del rectángulo [R-s, R], baja etiquetas y
    vuelve a comprobar las cadenas; además construye y verifica el ideal en una muestra.
"""
import gzip, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nucleo import chequear_cadenas, ideal_desde_cadenas, verificar_ideal

AQUI = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(AQUI, '..', '..', '..', 'continuacion-ponderada', 'raiz', 'resguardos_subdivision_7.dat.gz')


def h_desde_R(n, K, R):
    """h hasta grado n-3 desde n, K y las demandas (histograma n_m = R_{m-2}-2R_{m-1}+R_m)."""
    from math import comb
    J = len(R)
    RR = list(R) + [0, 0]
    masas = [K]
    for i in range(J):
        nm = RR[i] - 2 * RR[i + 1] + RR[i + 2]
        if nm < 0:
            return None
        masas += [i + 3] * nm
    d = n - 3
    f = [comb(n, n - i) - sum(comb(m, n - i) for m in masas) for i in range(d + 1)]
    h = [0] * (d + 1)
    for i, fi in enumerate(f):
        for j in range(d - i + 1):
            h[i + j] += fi * comb(d - i, j) * (-1) ** j
    return h


def main():
    rng = random.Random(77)
    tot = rect = ideales = 0
    for ln in gzip.open(F, 'rt'):
        if not ln.startswith('w '):
            continue
        partes = ln.split('/')
        cab = list(map(int, partes[0].split()[1:]))
        J, k, K = cab[:3]
        R = cab[3:3 + J]
        cad = [list(map(int, p.split())) for p in partes[1:] if p.split()]
        r = chequear_cadenas(K, k, R, cad)
        assert r == 'ok', (cab, r)
        tot += 1
        # disminuciones permitidas por posición
        for _ in range(3):
            nuevas = []
            for c in cad:
                d = []
                for i, v in enumerate(c):
                    lo = 0 if i == len(c) - 1 else min(k, c[i + 1] + 1)
                    d.append(rng.randint(0, v - lo))
                nuevas.append([v - x for v, x in zip(c, d)])
            nuevas = [[v for v in c if v > 0] for c in nuevas]
            nuevas = [c for c in nuevas if c]
            # sólo se permiten ceros finales: verificar que no quedaron ceros internos
            R2 = [0] * J
            for c in nuevas:
                for i, v in enumerate(c):
                    R2[i] += v
            if R2[-1] == 0:
                continue
            r2 = chequear_cadenas(K, k, R2, nuevas)
            assert r2 == 'ok', (cab, r2)
            rect += 1
            if rng.random() < 0.1 and K + k <= 75:
                h = h_desde_R(K + k, K, R2)
                if h is not None:
                    I = ideal_desde_cadenas(K + k, k, nuevas)
                    v = verificar_ideal(I, h)
                    assert v == 'ok', (cab, v)
                    ideales += 1
    print('registros J=7 verificados', tot, 'destinos en rectángulos', rect, 'ideales', ideales)


if __name__ == '__main__':
    main()
