"""Control finito del margen de los dobles. Python 3.10 o posterior."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import comb


def particiones(resto, inicial):
    yield ()
    for a in range(1, min(inicial, resto) + 1):
        for fin in particiones(resto - a, a):
            yield (a,) + fin


def cota_basica(m, b, k, z):
    """Devuelva partes iniciales, mínimo exterior y cota para J."""
    u = m + 3 - 2*b
    if u < 0 or b + u < 6 or u + b < k + 4:
        return
    if k == b:
        return (2*b-3,), 4, int(b <= 3)
    if k == 2:
        if u <= 3 and b in (4, 5):
            return
        e0 = comb(b, 2)
        return (1,)*e0, 4, b-e0
    if k == 3 and b == 4:
        if u <= 3:
            return
        return (3, 1, 1, 1), 4, -1
    if k == 3 and b == 5:
        return (3,)*z + (1,)*(10-3*z), 4, z-5
    if k + 1 == b:
        return (2*k-3,) + (1,)*k, 4, 2-k
    return (2*k-3,), k*(b-k), None


def control_numerico():
    casos = perfiles = 0
    minimo = 10**6
    for m in range(4, 23):
        tipos = []
        for b in range(2, (m+3)//2+1):
            for k in range(2, b+1):
                for z in ((1, 2) if (k, b) == (3, 5) else (1,)):
                    datos = cota_basica(m, b, k, z)
                    if datos:
                        tipos.append((b, k, *datos))
        for partes in particiones(m, m-4):
            if sum(partes[:2]) > m-1:
                continue
            perfiles += 1
            x = max(partes, default=0)
            e = m-x
            h = comb(m+1, 2)-sum(comb(i+1, 2) for i in partes)
            assert 2*h >= e*m and h >= e*x+e-1
            assert h+3-2*(m+e) > -6
            if m >= 8:
                assert h-2*(m+e) > -6
            if m >= 10:
                assert h-3-2*(m+e) > -6
            for b, k, base, e0, j in tipos:
                if e < e0 or len(base) > len(partes):
                    continue
                if any(a > c for a, c in zip(base, partes)):
                    continue
                if (b, k) == (3, 2):
                    if m == 6:
                        j = 2
                    if m == 7:
                        if x > 2:
                            continue
                        if partes.count(2) == 3:
                            j = 1
                if j is None:
                    j = b-1-sum((i+1)//2 for i in partes)
                margen = h+3*j-2*(m+e)
                assert margen > -6, (m, b, k, partes, j, margen)
                casos += 1
                minimo = min(minimo, margen)
    print('Perfiles de m entre 4 y 22 con partición', perfiles)
    print('Casos con partes iniciales', casos)
    print('Mínimo de la cota de L sin ajustar por paridad', minimo)


def sistemas(s):
    """Elija un representante por órbita de sistemas de ternas."""
    ternas = [sum(1 << i for i in t) for t in combinations(range(s), 3)]
    if s == 6:
        yield ()
        return
    cambios = []
    for p in permutations(range(s)):
        cambios.append({t: sum(1 << p[i] for i in range(s) if t & (1 << i))
                        for t in ternas})
    vistos = {()}
    lista = [()]
    for actual in lista:
        yield actual
        for t in ternas:
            if any((t & a).bit_count() >= 2 for a in actual):
                continue
            nuevo = tuple(sorted(actual + (t,)))
            if nuevo not in vistos:
                lista.append(nuevo)
                for cambio in cambios:
                    vistos.add(tuple(sorted(cambio[a] for a in nuevo)))


@lru_cache(None)
def aporte(puntos, dobles):
    """Tres coeficientes finales de un soporte generador."""
    h = puntos-3
    return tuple(sum((-1)**(h-j)*comb(h, j)*comb(dobles, k-j)
                     for j in range(min(k, h)+1)) for k in range(3))


def control_geometrico(s):
    recuento = Counter()
    for ternas in sistemas(s):
        recuento['sistemas'] += 1
        pares = [sum(1 << i for i in p) for p in combinations(range(s), 2)]
        rectas = list(ternas) + [p for p in pares if not any(p & t == p for t in ternas)]
        soportes = [a for a in range(1 << s) if a.bit_count() >= 3 and a not in ternas]
        for dobles in range(1 << s):
            recuento['pesos'] += 1
            b = dobles.bit_count()
            n = s+b
            m = n-3
            v = [aporte(a.bit_count(), (a & dobles).bit_count()) for a in soportes]
            final, h, anterior = (sum(c) for c in zip(*v))
            if final >= h or h < anterior:
                continue
            recuento['una caída'] += 1
            j = 2*final-h
            cantidades = [(a & dobles).bit_count() for a in rectas]
            k = max(cantidades)
            p = cantidades.count(0)
            pesos = [a.bit_count()+d for a, d in zip(rectas, cantidades)]
            e = n-max(pesos)
            partes = [w-3 for w in pesos if w >= 4]
            assert sum(partes) <= m
            assert h == comb(m+1, 2)-sum(comb(i+1, 2) for i in partes)
            assert j == p+b-1-sum(max(0, d-1) for d in cantidades)
            if b <= 3 or k < b:
                assert p >= 1
            if h+3*j-2*(m+e) <= -6:
                assert b == 4 and k < b and s-b <= 3
                assert all(d <= 2 or a.bit_count() == d for a, d in zip(rectas, cantidades))
                recuento['requieren núcleo'] += 1
    print('s', s, dict(recuento))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Active las aserciones.')
    control_numerico()
    for tamano in (6, 7):
        control_geometrico(tamano)
