"""Control de los solapes y del transporte. Python 3.10 o posterior."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product


def vectores(c, r):
    if c == 1:
        yield (r,)
        return
    for u in range(r+1):
        for fin in vectores(c-1, r-u):
            yield (u,)+fin


@lru_cache(None)
def caja(p):
    return frozenset(product(*(range(x+1) for x in p)))


def serie(puntos):
    return Counter(map(sum, puntos))


def medir(maximales, ejes, a, d):
    """El valor None trunca cada cilindro en D sobre su propio eje."""
    uniones = [set() for _ in maximales[0]]
    for p, i in zip(maximales, ejes):
        v = list(p)
        v[i] = d if a is None else v[i]+a
        uniones[i].update(caja(tuple(v)))
    total = serie(set.union(*uniones))
    solape = sum((serie(grupo) for grupo in uniones), Counter())-total
    return total, solape


def control(maximales, ejes, f, d, datos):
    c = len(maximales[0])
    h, inicial = medir(maximales, ejes, 0, d)
    cilindros, k = medir(maximales, ejes, None, d)
    delta = d+1-f
    # Para alcanzar D+1, los grados hasta D fuerzan estos coeficientes.
    r = [cilindros[j]-cilindros[j-1] for j in range(d+1)]
    assert all(k[j] > k[j+1] or k[j] == k[j+1] == 0 for j in range(d, 2*d+1))
    largo = all(p[i] == max(p) for p, i in zip(maximales, ejes))
    componente = all(i == j or sum(map(min, p, q)) < d
                     for (p, i), (q, j) in combinations(zip(maximales, ejes), 2))
    exactos = []
    for a in range(1, delta+3):
        real, actual = medir(maximales, ejes, a, d)
        assert inicial <= actual <= k
        if a >= delta:
            assert actual == k
        diferencia = []
        for j in range(f+d+a):
            meta = h[j-a]+sum(r[max(0, j-a+1):j+1])
            diferencia.append(real[j]-meta)
            if not delta:
                assert diferencia[-1] == k[max(d, j-a)]-k[max(d, j)]
        exactos.append(not any(diferencia))
    universal = not k[d] and inicial == k
    assert exactos[-1] == exactos[-2] == universal
    if universal:
        assert all(exactos)
    if not delta:
        assert componente == universal
        datos['borde'] += 1
    if delta and c == 3 and largo:
        assert exactos[delta-1] == universal
        datos['máximos antes del borde'] += 1
    if delta and exactos[delta-1] and not universal:
        datos['solo en el borde de la cola'] += 1
    datos['orientaciones'] += 1


def ensayo(c):
    datos = Counter()
    for d in range(4):
        for f in range(1, d+2):
            puntos = list(vectores(c, f+d-1))
            for n in range(1, 4 if c == 3 and d <= 2 else 3):
                for maximales in combinations(puntos, n):
                    listas = [[i for i, x in enumerate(p) if x >= f-1] for p in maximales]
                    for ejes in product(*listas):
                        control(maximales, ejes, f, d, datos)
    print('Variables', c, dict(datos))


def ejemplos():
    for a in range(16):
        real, _ = medir(((2, 1, 1), (0, 1, 3), (0, 0, 4)), (0, 2, 2), a, 2)
        meta = Counter()
        for v in range(3+a):
            meta.update([v, v+1, v+1, v+2, v+2])
        meta.update([3+a, 4+a])
        assert real == meta+Counter(range(3, 3+a))
    print('Ejemplo del borde, aumentos de cero a quince')
    for a in (1, 2):
        real, _ = medir(((1, 0, 0), (0, 1, 0), (0, 0, 1)), (1, 2, 0), a, 1)
        assert [real[j] for j in range(a+2)] == ([1, 3, 3] if a == 1 else [1, 3, 6, 3])
    print('Ejemplo cíclico, aumentos uno y dos')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Active las aserciones.')
    for c in (2, 3, 4):
        ensayo(c)
    ejemplos()
