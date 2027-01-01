"""Control independiente del transporte. Python 3.10 o posterior."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product


def exponentes(total, c):
    if c == 1:
        yield (total,)
        return
    for x in range(total+1):
        for cola in exponentes(total-x, c-1):
            yield (x,)+cola


@lru_cache(None)
def caja(exp):
    """Calcule la serie por convolución, sin cadenas simétricas."""
    salida = [1]
    for a in exp:
        temp = [0]*(len(salida)+a)
        for i, v in enumerate(salida):
            for j in range(a+1):
                temp[i+j] += v
        salida = temp
    return tuple(salida)


def sumar(s, p, despl=0, signo=1):
    for i, a in enumerate(p):
        s[i+despl] += signo*a


def union(cajas):
    r = sum(cajas[0])
    serie = [0]*(r+1)
    for n in range(1, len(cajas)+1):
        for grupo in combinations(cajas, n):
            exp = tuple(map(min, zip(*grupo)))
            sumar(serie, caja(exp), signo=(-1)**(n-1))
    return serie


def divisores(exp):
    return product(*(range(v+1) for v in exp))


def corte(cajas, d):
    """Calcule distancias por proyección y enumere los cruces de cilindros."""
    edades = defaultdict(dict)
    for punto in cajas:
        i = punto.index(max(punto))
        assert punto.count(punto[i]) == 1
        cara = punto[:i]+punto[i+1:]
        assert sum(cara) <= d
        for x in divisores(cara):
            edad = sum(cara)-sum(x)
            edades[i][x] = min(edades[i].get(x, d+1), edad)
    perdida = [0]*(d+1)
    for tabla in edades.values():
        for edad in tabla.values():
            perdida[d-edad] += 1
    minimo = 1
    for a, b in combinations(cajas, 2):
        i = a.index(max(a))
        j = b.index(max(b))
        if i == j:
            continue
        cruce = tuple(min(x, y) for x, y in zip(a, b))
        assert sum(cruce) < d
        for v in divisores(cruce):
            for eje in (i, j):
                x = v[:eje]+v[eje+1:]
                minimo = max(minimo, sum(v)+1+edades[eje][x]-d)
    return minimo, perdida


def transporte(cajas, d, f, serie, cuentas):
    minimo, perdida = corte(cajas, d)
    cuentas['con meseta'] += 1
    if minimo > 1:
        cuentas['umbral mayor que uno'] += 1
    for nuevo in range(1, f+2):
        trasladadas = []
        for exp in cajas:
            v = list(exp)
            v[v.index(max(v))] += nuevo-f
            trasladadas.append(tuple(v))
        real = union(trasladadas)
        esperado = serie+[0]*(nuevo+1)
        for i in range(min(nuevo, f), max(nuevo, f)):
            sumar(esperado, perdida, i, 1 if nuevo > f else -1)
        diferencia = [a-b for a, b in zip(real+[0]*(len(esperado)-len(real)), esperado)]
        assert min(diferencia) >= 0
        assert (not any(diferencia)) == (nuevo >= minimo)
        cuentas['transportes'] += 1


def probar_cajas(c, salto):
    cuentas = Counter()
    for d in range(4):
        f = d+salto
        r = f+d-1
        puntos = list(exponentes(r, c))
        for exp in puntos:
            p = caja(exp)
            if salto == 2 and max(exp) <= d:
                assert p[d]-p[d-1] >= 2
            k = min(r//2, r-max(exp))
            assert all((p[i] > p[i-1]) == (i <= k) for i in range(1, r//2+1))
        for n in range(1, 4 if d <= 1 else 3):
            for cajas in combinations(puntos, n):
                cuentas['uniones'] += 1
                serie = union(cajas)
                if serie[d] == serie[d+1]:
                    if salto == 2:
                        caida = serie[d+1]-(serie[d+2] if d+2 < len(serie) else 0)
                        assert caida >= 0
                        if caida >= 2:
                            cuentas['meseta con caída mayor que uno'] += 1
                            continue
                    transporte(cajas, d, f, serie, cuentas)
    print('Corrango', c, 'f-D', salto, dict(cuentas))


def uniforme(pesos):
    """Dual de U(k,k+1) ponderada. Sume por los soportes generadores."""
    exp = tuple(a-1 for a in pesos)
    h = [0]*(sum(exp)+2)
    for i, a in enumerate(pesos):
        sumar(h, caja(exp[:i]+exp[i+1:]), a)
    sumar(h, caja(exp))
    sumar(h, caja(exp), 1, -1)
    return h


def probar_uniformes(c):
    total = 0
    for pesos in product(range(1, 5), repeat=c):
        r = uniforme(pesos)
        exp = tuple(a-1 for a in pesos)
        q = caja(exp)
        diferencia = r.copy()
        sumar(diferencia, q, signo=-1)
        sumar(diferencia, q, 1)
        hiperplanos = [0]*len(r)
        for i, a in enumerate(pesos):
            sumar(hiperplanos, caja(exp[:i]+exp[i+1:]), a)
        assert hiperplanos == diferencia
        total += 1
    print('Identidades por hiperplanos en corrango', c, total)


def ejemplo():
    total = 0
    for a in range(3, 16):
        f = a+3
        d = a
        cajas = ((f, 0, a-1), (a-1, f, 0), (f-1, 0, a))
        assert union(cajas) == uniforme((f, a, 1, 1))
        assert corte(cajas, d)[0] == a-1
        for nuevo in range(1, f+3):
            cambio = ((nuevo, 0, a-1), (a-1, nuevo, 0), (nuevo-1, 0, a))
            ok = union(cambio) == uniforme((nuevo, a, 1, 1))
            assert ok == (nuevo >= a-1)
            total += 1
    print('Transportes del ejemplo uniforme', total)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Active las aserciones.')
    for c in range(2, 6):
        probar_cajas(c, 3)
        probar_cajas(c, 2)
        probar_uniformes(c)
    ejemplo()
