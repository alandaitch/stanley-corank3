"""Búsqueda adversaria de violaciones de la vida de D'' (a=4, a=5, a general con k>=11a).

Perfiles virtuales: tamaños de rayos y longitudes exteriores, con necesidades
firmadas exactas. Se imponen sólo hechos de incidencia que las pruebas usan:
  - cada exterior toca cada rayo a lo sumo una vez (|L| <= #rayos);
  - cotas de unión: para las v exteriores más largas fuera de la principal,
    sum(|L|-1) - C(v,2) <= puntos fuera de la principal (sin p);
  - J<k y las hipótesis de régimen de cada prueba.
Sólo se registran fallas por vida (las de presupuesto no se reclaman aquí).
Uso: python3 adversario_vida.py SEMILLA ENSAYOS a REGIMEN(R4|R5|RG)
"""
import sys, random
from math import comb
from collections import Counter
from nucleo import dprime, Falla

def needs(rays, ext, a):
    W = sum(rays); n = W+a
    items = [(g+a, 'r') for g in rays]+[(l, 'e') for l in ext]
    items.sort(key=lambda t: -t[0])
    K, kind0 = items[0]; k = n-K; sec = [w for w, _ in items[1:]]; J = sec[0]-2
    d = len(rays)
    beta = [sum(1 for x in sec if x >= j+2)-(d-1)*(a >= j+2) for j in range(1, J+1)]
    R = [sum(beta[i:]) for i in range(J)]
    return K, k, J, R, beta, kind0

def union_ok(rays, ext, a, kind0):
    W = sum(rays)
    es = sorted(ext, reverse=True)
    if kind0 == 'r':
        out = W-max(rays); lines = es
    else:
        out = W-es[0]; lines = es[1:]
    acc = 0
    for v, l in enumerate(lines, 1):
        acc += l-1
        if acc-comb(v, 2) > out and l >= 3:
            return False
    return True

def sample(rng, a, reg):
    s = rng.randint(3, 14)
    rays = sorted([rng.randint(1, rng.choice([3, 6, 12, 30])) for _ in range(s)], reverse=True)
    m = rng.randint(3, 40)
    ext = [rng.randint(2, min(s, rng.choice([4, 6, 9, 14]))) for _ in range(m)]
    return rays, ext

def regime_ok(rays, ext, a, reg, K, k, J):
    if J >= k:
        return False
    c = lambda t: sum(1 for x in ext if x >= t)
    g3 = sorted(rays, reverse=True)[2] if len(rays) > 2 else 0
    if reg == 'R4':
        return a == 4 and g3 >= 3 and c(4) >= 3
    if reg == 'R5':
        return a == 5 and g3 >= 3 and c(3) >= 4 and c(4) >= 3 and c(5) >= 2
    if reg == 'RG':
        return k >= 11*a
    return False

def main():
    seed, n, a, reg = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rng = random.Random(seed); st = Counter(); malos = []
    for _ in range(n):
        rays, ext = sample(rng, a, reg)
        K, k, J, R, beta, kind0 = needs(rays, ext, a)
        if min(beta) < 0 or not regime_ok(rays, ext, a, reg, K, k, J) or not union_ok(rays, ext, a, kind0):
            st['descartado'] += 1; continue
        st['perfiles'] += 1
        try:
            dprime(K, k, R, poda=True); st['D2 ok'] += 1
        except Falla as ex:
            why = str(ex).split(' en ronda')[0]
            st['falla '+why] += 1
            if why.startswith('vida') and len(malos) < 10:
                malos.append((rays, sorted(ext, reverse=True), K, k, J, R))
    print(a, reg, dict(st))
    for m in malos:
        print(m)

if __name__ == '__main__':
    main()
