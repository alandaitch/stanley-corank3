"""Revisión independiente del descenso cíclico. Python 3.10 o posterior."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product


def vectores(n, s):
    if s == 1:
        yield (n,)
        return
    for a in range(n+1):
        for cola in vectores(n-a, s-1):
            yield (a,)+cola


def mayores(p, b, menos=None):
    return all(p[i] > b[i] for i in range(3) if i != menos)


def mascara(sitios, condicion):
    return sum(1 << i for i, p in enumerate(sitios) if condicion(p))


def lados(sitios, b):
    return tuple(tuple(p for p in sitios if p[i] == b[i] and mayores(p, b, i))
                 for i in range(3))


def es_ciclo(f):
    if not all(f):
        return False
    diferencias = []
    for i in range(3):
        j, k = (i+1) % 3, (i+2) % 3
        diferencias.append(max(p[k] for p in f[i])-max(p[k] for p in f[j]))
    return min(diferencias) > 0 or max(diferencias) < 0


def saltos(sitios):
    for p in sitios:
        for i in range(3):
            corte = max((q[i] for q in sitios if q != p and
                         all(q[j] >= p[j] for j in range(3) if j != i)), default=0)
            b = list(p)
            b[i] = corte
            yield p, i, p[i]-corte, tuple(b)


def combinable(valor, generadores):
    alcanzables = {0}
    for j in range(1, valor+1):
        if any(j-g in alcanzables for g in generadores):
            alcanzables.add(j)
    return valor in alcanzables


def exhaustivo(n):
    todos = [tuple(a+1 for a in p) for p in vectores(n-3, 3)]
    obs = []
    for d in range(n):
        for b in vectores(d, 3):
            terminos = []
            for e in product(*(range(1+int(a > 0)) for a in b)):
                v = tuple(x-y for x, y in zip(b, e))
                terminos.append(((-1)**sum(e), mascara(todos, lambda p: mayores(p, v))))
            obs.append((b, terminos))
    cuenta = Counter()
    for clave in range(1, 1 << len(todos)):
        sitios = [p for i, p in enumerate(todos) if clave >> i & 1]
        globales = Counter()
        signos = {}
        positivos = []
        for b, terminos in obs:
            c = sum(signo for signo, m in terminos if not (m & clave))
            globales[n-sum(b)] += c
            signos[b] = c
            if c > 0:
                assert c == 1
                assert not (terminos[0][1] & clave)
                assert all(m & clave for _, m in terminos[1:])
                positivos.append(b)
        datos = list(saltos(sitios))
        valores = {v for _, _, v, _ in datos}
        cuenta['duraciones'] += len(datos)
        for _, _, _, b in datos:
            assert signos[b] < 0
        ciclos = set()
        for b in positivos:
            l = n-sum(b)
            f = lados(sitios, b)
            if es_ciclo(f):
                ciclos.add(l)
                cuenta['ausentes cíclicos'] += 1
            else:
                cuenta['ausentes sin ciclo'] += 1
                assert combinable(l, {v for v in valores if v < l})
        g = {j for j, x in globales.items() if x < 0}
        malos = {v for v in valores if not combinable(v, g)}
        if malos:
            assert min(malos) in ciclos
            assert all(es_ciclo(lados(sitios, b)) for b in positivos if n-sum(b) == min(malos))
            cuenta['con salto fuera'] += 1
        cuenta['sitios elegidos'] += 1
    print('n', n, dict(cuenta))


@lru_cache(None)
def faltante(p):
    exp = [range(a) for a in p]
    return frozenset(product(*exp))


def ejemplo(nombre, sitios, pesos, largas):
    sitios = sorted(sitios)
    ideal = set().union(*(faltante(p) for p in sitios))
    n = sum(pesos)
    assert all(sum(p) == n for p in sitios)
    serie = Counter(map(sum, ideal))
    h = [serie[j] for j in range(n-2)]
    numerador = [0]*(n+1)
    for j, a in enumerate(h):
        for k, v in enumerate((1, -3, 3, -1)):
            numerador[j+k] += v*a
    lineas = list(largas)
    for p in combinations(range(len(pesos)), 2):
        if not any(set(p) <= set(l) for l in largas):
            lineas.append(p)
    objetivo = [0]*(n+1)
    objetivo[0] = 1
    for l in lineas:
        objetivo[n-sum(pesos[i] for i in l)] -= 1
    for i, a in enumerate(pesos):
        objetivo[n-a] += sum(i in l for l in lineas)-1
    objetivo[n] = -sum(objetivo)
    assert numerador == objetivo
    malos = Counter(v for _, _, v, _ in saltos(sitios) if not combinable(v, pesos))
    coords = [set(x) for x in zip(*sitios)]
    ciclos = [(b, n-sum(b)) for b in product(*coords) if b not in ideal
              and es_ciclo(lados(sitios, b))]
    print(nombre, 'h', h)
    print('Saltos fuera', sorted(malos.items()))
    print('Ciclos', sorted(ciclos))


def numerador_sitios(sitios, escala=1):
    """Aplique inclusión y exclusión antes de agrupar por grado."""
    salida = Counter()
    for k in range(1, len(sitios)+1):
        for grupo in combinations(sitios, k):
            inter = tuple(map(min, zip(*grupo)))
            for v in product(*((0, a) for a in inter)):
                salida[sum(v)//escala] += (-1)**(k-1+sum(x > 0 for x in v))
    return salida


def uniforme(w):
    return [tuple((sum(w[:i]), sum(w[i:j]), sum(w[j:])))
            for i, j in combinations(range(1, len(w)), 2)]


def verificar_descenso():
    total = 0
    for s in range(3, 7):
        for n in range(s, 9):
            for p in vectores(n-s, s):
                w = tuple(v+1 for v in p)
                escala = 8*n*(1 << s)
                altos = tuple(escala*a+(1 << s)-(1 << j) for j, a in enumerate(w))
                sitio = uniforme(altos)
                assert all(v in altos for _, _, v, _ in saltos(sitio))
                assert not any(es_ciclo(lados(sitio, b))
                               for b in product(*(set(vals) for vals in zip(*sitio)))
                               if not any(mayores(q, b) for q in sitio))
                assert [tuple(x//escala for x in q) for q in sitio] == uniforme(w)
                assert numerador_sitios(sitio, escala) == numerador_sitios(uniforme(w))
                total += 1
    print('Descensos uniformes', total)


def residuos():
    total = 0
    for s in range(3, 9):
        b = 1 << s
        r = [b-(1 << j) for j in range(s)]
        for tam in range(2*s-1):
            for v in vectores(tam, s):
                if sum(x*y for x, y in zip(r, v)) == sum(r):
                    assert v == (1,)*s
                total += 1
    print('Vectores de multiplicidades en residuos', total)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Active las aserciones.')
    for n in range(3, 8):
        exhaustivo(n)
    previos = [(1,4,8), (2,2,9), (2,5,6), (3,6,4), (4,1,8), (4,4,5),
               (4,7,2), (5,2,6), (6,3,4), (6,6,1), (7,4,2), (1,1,11),
               (1,11,1), (3,3,7), (9,3,1)]
    ejemplo('Descenso previo', {tuple(a+1 for a in p) for p in previos},
            (4, 2, 2, 2, 2, 2, 2), [])
    ejemplo('Seis puntos', set(permutations((2, 5, 5))) | set(permutations((3, 3, 6)))
            | {(4, 4, 4)}, (2,)*6, [(0,1,2), (0,3,4), (1,3,5)])
    residuos()
    verificar_descenso()
