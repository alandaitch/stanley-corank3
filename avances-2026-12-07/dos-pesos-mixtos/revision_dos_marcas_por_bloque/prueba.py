"""Control de DOS_MARCAS_POR_BLOQUE. Ejecutar sin -O, Python 3.10+."""

from collections import Counter
from itertools import combinations, product
from math import gcd, lcm
from random import Random


def hist(marcas, w, h):
    q = Counter()
    for x, y in product(range(w), range(h)):
        d = min(i+j-x-y for i, j in marcas if i >= x and j >= y)
        q[d] += 1
    return q


def bloques():
    n = 0
    for a in range(2, 26):
        base = hist([(a-1, a-1)], a, a)
        for r in range(1, a):
            s = a-r
            q = hist([(a-1, a-1), (a+r-1, a+s-1)], a+r, a+s)
            extra = Counter(a+x+y for x, y in product(range(r), range(s)))
            assert q == base + base + extra and max(q) == 2*a-2
            d = hist([(a-1, a-1), (a+r-1, a-1)], a+r, a)
            assert max(d) <= 2*a-2
            assert all((i+1)*d[0]-d[i] == max(0, i+1-r) for i in range(a))
            n += 1
    print("Pares de bloques", n)


def umbral(a):
    tipos = [(a, a)]+[(a+r, 2*a-r) for r in range(1, a)]
    ws = []
    for p in range(2, 2*a):
        if any(p % i == 0 for i in range(2, p)):
            continue
        filas = [(x, y) for x, y in tipos if x % p]
        assert filas and gcd(*(y for x, y in filas)) == 1
        ws.append(lcm(*(x for x, y in filas)))
    assert gcd(*ws) == 1
    # Un camino simple a cada residuo módulo el mínimo usa menos de ese mínimo.
    return max(4*a*a, min(ws)*max(ws))


def interior(x, y, n, p):
    assert min(x, y) >= n
    if min(x, y) < 6*p:
        return x*y
    perdidas = []
    for l in (x, y):
        # Elegir una fase de cuadrícula para cada eje.
        inicio = (x+y+l) % p
        izq = p + (-inicio) % p
        der = p + (inicio+l) % p
        assert n <= izq < 2*p and n <= der < 2*p
        usar = l-izq-der
        assert usar % p == 0 and usar > 0
        perdidas.append(usar)
    u, v = perdidas
    perdida = x*y-u*v
    assert 0 <= perdida <= 4*p*(x+y)
    return perdida


def pareja(a, b, inserciones, n, t, p, u):
    h0 = b+sum(inserciones)
    disponible = y = h0
    ancho = n
    area = 0
    for i, g in enumerate(inserciones, 1):
        disponible -= g
        cubrir = max(0, (disponible-y+n+t-1)//t)*t
        nuevo = disponible-cubrir
        assert nuevo >= b-i*(n+t) >= n and nuevo <= y-n
        assert cubrir == 0 or nuevo+t > y-n
        area += cubrir*g + ancho*(y-nuevo)
        ancho += g
        y = nuevo
    assert area <= (n+len(inserciones)*u)*len(inserciones)*(u+n+t)
    total = a*b+(a+b)*sum(inserciones)+sum(x*y for x, y in combinations(inserciones, 2))
    assert total == area+(a-n)*h0+ancho*y
    return area+interior(a-n, h0, n, p)+interior(ancho, y, n, p)


def extremos(masas, p):
    limites = [0]
    for x in masas:
        limites.append(limites[-1]+x)
    total = limites[-1]
    cortes = [0]
    for k in limites[1:-1]:
        y = (k//p)*p
        cortes.extend([y-p, y+2*p])
    cortes.extend([(total//p-1)*p, total])
    partes = []
    toques = Counter()
    for i, j in zip(cortes, cortes[1:]):
        assert j-i >= p and i % p == 0
        vista = {}
        for g, (l, r) in enumerate(zip(limites, limites[1:])):
            h = min(r, j)-max(l, i)
            if h > 0:
                assert h >= p
                vista[g] = h
                toques[g] += 1
        assert len(vista) <= 2 and sum(vista.values()) == j-i
        partes.append(vista)
    assert max(toques.values()) <= 3
    final = len(partes)-1
    gasto = cola = libre = 0
    grados = Counter()
    for i, x in enumerate(partes):
        for j in range(i, len(partes)):
            y = partes[j]
            if x.keys().isdisjoint(y):
                if j == final:
                    cola += sum(x.values())*sum(y.values())
                else:
                    libre += sum(x.values())*sum(y.values())
            else:
                grados[i] += 1
                if i != j:
                    grados[j] += 1
                for g, l in x.items():
                    for g2, r in y.items():
                        if g < g2:
                            assert min(l, r) <= 3*p
                            gasto += l*r
    assert max(grados.values()) <= 6
    assert libre % (p*p) == 0
    assert cola <= 2*p*total and gasto <= 36*p*total
    assert gasto+cola+libre == sum(x*y for x, y in combinations(masas, 2))
    return gasto+cola


def grupo(a, n, r, modo):
    p, t = n+1, lcm(*range(a, 2*a))
    u = 10*(p+n+t)
    grandes = [r.randrange(u, 6*u) for _ in range(r.randrange(4, 13))]
    if modo == 1:
        grandes = [u]*4
    apartados = [r.randrange(1, 3)*a+1 for _ in range(r.randrange(1, 9))]
    # Todos los demás rayos pequeños son múltiplos de a.
    chicos = [r.randrange(u//(4*a), u//a)*a for _ in range(1 if modo == 2 else 23)]
    original = grandes+chicos+apartados
    grupos = []
    interno = diferencia = 0
    suma = 0
    for x in chicos:
        suma += x
        if suma >= u:
            grupos.append(suma)
            suma = 0
    if grupos:
        grupos[-1] += suma
        assert min(grupos) >= u and max(grupos) < 3*u
        interno = (sum(x*x for x in grupos)-sum(x*x for x in chicos))//2
    else:
        apartados.extend(chicos)
    prescrito = max(grandes)
    excluir = bool(grupos and max(grupos) > prescrito)
    if excluir:
        grandes.remove(prescrito)
    lista = sorted(grandes+grupos)
    finales = []
    if len(lista) % 2:
        finales.append(lista.pop(0))
    for x, y in zip(lista[::2], lista[1::2]):
        capacidad = (y-n)//(n+t)
        assert 2*capacidad*(n+t) >= y
        recibir = apartados[:capacidad]
        apartados = apartados[capacidad:]
        if recibir:
            diferencia += pareja(x, y, recibir, n, t, p, u)
            finales.append(x+y+sum(recibir))
        else:
            finales.extend([x, y])
    assert not apartados
    if excluir:
        finales.append(prescrito)
    assert sum(finales) == sum(original)
    entre = extremos(finales, p)
    assert interno <= 3*u*sum(original)
    return bool(excluir), interno+diferencia+entre


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    bloques()
    r = Random(301)
    casos = excluidos = 0
    for a in range(3, 81):
        n = umbral(a)
        if a <= 14:
            p, t = n+1, lcm(*range(a, 2*a))
            u = 10*(n+p+t)
            for extra in (0, 1, 2):
                y = u + extra*(n+t)
                cap = (y-n)//(n+t)
                for g in (a, a+1, u-1):
                    assert pareja(u, y, [g]*cap, n, t, p, u) > 0
            for modo in range(3):
                for _ in range(20):
                    ex, gasto = grupo(a, n, r, modo)
                    assert gasto > 0
                    excluidos += ex
                    casos += 1
    print("Criterio de divisibilidad desde tres hasta 80.")
    print("Parejas a capacidad máxima", 108)
    print("Agrupaciones y cuadrículas", casos, "exclusiones temporales", excluidos)
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
