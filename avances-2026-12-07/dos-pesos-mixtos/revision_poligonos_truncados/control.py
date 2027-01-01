"""Revisión independiente. Se cubren triángulos elementales, no se fija un orden de montaje."""

from itertools import product
from collections import Counter
from math import comb
from typing import NamedTuple


def capa(t):
    return [(a, b, t-a-b) for a in range(t+1) for b in range(t-a+1)]


def domina(a, b):
    return all(a[i] > b[i] for i in range(3))


def cerrado(x, a, b):
    return all(a[i] <= x[i] <= b[i] for i in range(3))


def mascara(valores):
    return sum(1 << i for i in valores)


class Celda(NamedTuple):
    a: tuple
    b: tuple
    M: int
    d: tuple
    area: int
    vertices: int
    interiores_altos: int
    caja: int
    lados: tuple


def celdas(n, puntos, exponentes):
    # Tercios enteros de las coordenadas de cada centroide.
    centros = [(3*x+u, 3*y+u, 3*z+u) for u in (1, 2) for x, y, z in capa(n-u)]
    centros.sort()
    assert len(centros) == n*n
    for M in range(1, n+1):
        for a in capa(n-M):
            for d in product(range(M), repeat=3):
                if sum(d)-min(d) > M:
                    continue
                b = tuple(a[i]+M-d[i] for i in range(3))
                area = mascara(j for j,x in enumerate(centros)
                    if all(3*a[i] < x[i] < 3*b[i] for i in range(3)))
                assert area.bit_count() == M*M-sum(z*z for z in d)>0
                extremos = [x for x in puntos if cerrado(x, a, b)]
                vertices = mascara(j for j,x in enumerate(puntos)
                    if x in extremos and sum(x[i] in (a[i],b[i]) for i in range(3)) >= 2)
                prohibidos = mascara(j for j,x in enumerate(puntos)
                    if x in extremos and any(x[i] == b[i] for i in range(3)))
                caja = mascara(j for j,u in enumerate(exponentes)
                    if domina(b,u) and all(a[i] <= u[i] for i in range(3)))
                lados = tuple(frozenset(x for x in extremos if x[i] == b[i]) for i in range(3))
                yield Celda(a,b,M,d,area,vertices,prohibidos & ~vertices,caja,lados)


def compatibles(x, y):
    return not (x.area & y.area or x.vertices & y.interiores_altos or y.vertices & x.interiores_altos)


def triangular(t):
    return comb(t, 2) if t >= 2 else 0


def probar(n, limite=None):
    puntos = capa(n)
    interiores = mascara(i for i,x in enumerate(puntos) if min(x)>0)
    exponentes = [u for t in range(n-2) for u in capa(t)]
    grados = [mascara(j for j,x in enumerate(exponentes) if sum(x) == t) for t in range(n-2)]
    sombreros = [mascara(i for i,x in enumerate(puntos) if domina(x,u)) for u in exponentes]
    piezas = list(celdas(n,puntos,exponentes))
    libres = [mascara(j for j,y in enumerate(piezas) if compatibles(x,y)) for x in piezas]
    por_atomo = [mascara(j for j,x in enumerate(piezas) if (x.area >> i) & 1)
                 for i in range(n*n)]
    datos = Counter()
    tipos = set()

    def validar(particion):
        datos['cubrimientos'] += 1
        sitios = faltan = 0
        coef = Counter()
        dividida = False
        for p in particion:
            for i, lado in enumerate(p.lados):
                assert len(lado) == p.d[i]+1
                if len(lado)>1:
                    posibles = [q for q in particion if q.a[i] == p.b[i]
                        and all(cerrado(x,q.a,q.b) for x in lado)]
                    assert len(posibles)==1
                    q = posibles[0]
                    dividido = q.M-sum(q.d)+q.d[i] > p.d[i]
                    dividida |= dividido
            sitios |= p.vertices & interiores
            assert not (p.caja & faltan)
            faltan |= p.caja
            coef[p.M] += 1
            for x in p.d:
                if x:
                    coef[x] -= 1
        tipos.add(sitios)
        datos['con subdivisión propia'] += int(dividida)
        datos['con sitio interior'] += int(bool(sitios))
        datos['con hexágono'] += int(any(p.vertices.bit_count() == 6 for p in particion))
        assert sum(coef.values()) == 1-sitios.bit_count()
        assert sum(m*c for m,c in coef.items()) == n
        assert sum(m*m*c for m,c in coef.items()) == n*n
        directo = mascara(j for j,s in enumerate(sombreros) if not s & sitios)
        assert directo == faltan
        for t,g in enumerate(grados):
            A = sum(c*triangular(t-(n-m)+2) for m,c in coef.items())
            assert (directo & g).bit_count() == A
        datos['exponentes'] += len(exponentes)

    def completar(reste, aptas, lista):
        if limite and datos['cubrimientos'] >= limite:
            return
        if not reste:
            validar(lista)
            return
        i = (reste & -reste).bit_length()-1
        candidatas = aptas & por_atomo[i]
        while candidatas:
            j = (candidatas & -candidatas).bit_length()-1
            candidatas ^= 1 << j
            p = piezas[j]
            completar(reste ^ p.area, aptas & libres[j], lista+[p])

    completar((1 << (n*n))-1,(1 << len(piezas))-1,[])
    print(n, len(piezas), len(tipos), sorted(datos.items()))


def agrupado(n):
    from functools import lru_cache
    puntos = capa(n)
    interiores = mascara(i for i,x in enumerate(puntos) if min(x)>0)
    exponentes = [u for t in range(n-2) for u in capa(t)]
    sombreros = [mascara(i for i,x in enumerate(puntos) if domina(x,u)) for u in exponentes]
    piezas = list(celdas(n,puntos,exponentes))
    libres = [mascara(j for j,y in enumerate(piezas) if compatibles(x,y)) for x in piezas]
    por_atomo = [mascara(j for j,x in enumerate(piezas) if (x.area >> i) & 1)
                 for i in range(n*n)]
    firmas = [tuple((m==p.M)-p.d.count(m) for m in range(1,n+1)) for p in piezas]

    @lru_cache(25000)
    def cubrir(restan, aptas):
        if not restan:
            return Counter({(0,0,(0,)*n):1})
        i = (restan & -restan).bit_length()-1
        candidatas = aptas & por_atomo[i]
        resultado = Counter()
        while candidatas:
            j = (candidatas & -candidatas).bit_length()-1
            candidatas ^= 1 << j
            p = piezas[j]
            for (sitios, cajas, perfil), mult in cubrir(restan ^ p.area, aptas & libres[j]).items():
                assert not (cajas & p.caja)
                ff = tuple(z+y for z,y in zip(perfil, firmas[j]))
                resultado[(sitios | (p.vertices & interiores), cajas | p.caja, ff)] += mult
        return resultado

    clases = cubrir((1 << (n*n))-1,(1 << len(piezas))-1)
    for sitios, cajas, perfil in clases:
        assert cajas == mascara(j for j,s in enumerate(sombreros) if not s & sitios)
        assert sum(perfil) == 1-sitios.bit_count()
        assert sum(i*c for i,c in enumerate(perfil, 1)) == n
        assert sum(i*i*c for i,c in enumerate(perfil, 1)) == n*n
        for t in range(n-2):
            A = sum(c*triangular(t-(n-i)+2) for i,c in enumerate(perfil, 1))
            assert A == sum((cajas >> j) & 1 for j,u in enumerate(exponentes) if sum(u)==t)
    print(n, 'por firmas', len(piezas), 'piezas', len(clases), 'firmas',
          len(set(x for x,y,z in clases)), 'sitios distintos', sum(clases.values()), 'cubrimientos')
    print("Estados parciales", cubrir.cache_info().currsize)
    alfabeto = [i for i,x in enumerate(puntos) if min(x)>0]
    perfiles, obtenidos = set(), set()
    validos = set(x for x,y,z in clases)
    for b in product((0,1), repeat=len(alfabeto)):
        I = [i for i,x in zip(alfabeto,b) if x]
        S = mascara(I)
        h = tuple(sum(bool(S & sup) for u,sup in zip(exponentes, sombreros) if sum(u)==t)
                  for t in range(n-2))
        perfiles.add(h)
        if S in validos:
            obtenidos.add(h)
    print('Series', len(perfiles), 'obtenidas', len(obtenidos), 'faltan', sorted(perfiles-obtenidos))
    if n==5:
        alfabeto = [i for i,x in enumerate(puntos) if min(x)>0]
        conjuntos = set(x for x,y,z in clases)
        for b in product((0,1), repeat=len(alfabeto)):
            I = [i for i,x in zip(alfabeto,b) if x]
            if mascara(I) not in conjuntos:
                print("Sitios no obtenidos", [puntos[i] for i in I])
    cubrir.cache_clear()


if __name__ == '__main__':
    for n in range(3,5):
        probar(n)
    for n in range(3,7):
        agrupado(n)
