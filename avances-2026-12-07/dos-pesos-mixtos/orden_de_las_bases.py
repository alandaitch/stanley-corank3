"""ORDBX1. Búsqueda en los órdenes de las bases, con índices desde cero."""
from functools import cache
from itertools import permutations, combinations, product
from math import factorial


@cache
def patrones(r, omitidos):
    # Posiciones relativas de los puntos que pueden faltar en una base.
    k = len(omitidos)
    colores = list(permutations(range(r)))
    indice = {w: i for i, w in enumerate(colores)}
    opciones = [[] for _ in range(k)]
    for codigo in product(range(k), repeat=k - 2):
        aristas = [[] for _ in range(k)]
        vivos = set(range(k))
        for i, x in enumerate(codigo):
            y = min(vivos.difference(codigo[i:]))
            aristas[x].append(y)
            aristas[y].append(x)
            vivos.remove(y)
        x, y = sorted(vivos)
        aristas[x].append(y)
        aristas[y].append(x)
        orden = [(0, -1)]
        for x, padre in orden:
            orden.extend((y, x) for y in aristas[x] if y != padre)
        for perm in colores:
            etiquetas = [None]*k
            a = list(perm)
            a.insert(omitidos[0], -1)
            etiquetas[0] = a
            for x, padre in orden[1:]:
                v = etiquetas[padre].copy()
                i, j = omitidos[x], omitidos[padre]
                v[i], v[j] = v[j], v[i]
                etiquetas[x] = v
            for i, v in enumerate(etiquetas):
                opciones[i].append(indice[tuple(x for x in v if x >= 0)])
    filas = []
    for a in opciones:
        masks = [0]*len(colores)
        for i, c in enumerate(a):
            masks[c] |= 1 << i
        filas.append(tuple(masks))
    return tuple(filas)


def preparar(n, r, bases):
    idx = {b: i for i, b in enumerate(bases)}
    relaciones = []
    por_base = [[] for b in bases]
    for s in combinations(range(n), r+1):
        v = {j: idx[s[:j]+s[j+1:]] for j in range(r+1) if s[:j]+s[j+1:] in idx}
        if not v:
            continue
        assert len(v) >= 2
        for i in v.values():
            por_base[i].append(len(relaciones))
        relaciones.append((tuple(v.values()), patrones(r, tuple(v))))
    return relaciones, por_base


def bits(x):
    while x:
        y = x & -x
        yield y.bit_length()-1
        x -= y


def resolver(n, r, bases, limite=None):
    bases = sorted(bases)
    relaciones, por_base = preparar(n, r, bases)
    colores = list(permutations(range(r)))
    cantidad = len(colores)
    visitadas = 0

    def explorar(dominios, pendientes):
        nonlocal visitadas
        while pendientes:
            j = pendientes.pop()
            ids, filas = relaciones[j]
            posibles = -1
            for b, fila in zip(ids, filas):
                posibles &= sum(fila[a] for a in bits(dominios[b]))
                if not posibles:
                    return
            for b, fila in zip(ids, filas):
                d = sum(1 << a for a in bits(dominios[b]) if fila[a] & posibles)
                if d != dominios[b]:
                    dominios[b] = d
                    pendientes.update(por_base[b])
                    pendientes.discard(j)
        tam, b = min(((d.bit_count(), i) for i, d in enumerate(dominios)
                      if d.bit_count() > 1), default=(1, None))
        if tam == 1:
            visitadas += 1
            yield {t: colores[d.bit_length()-1] for t, d in zip(bases, dominios)}
            return
        for a in bits(dominios[b]):
            if limite is not None and visitadas >= limite:
                return
            nuevos = dominios.copy()
            nuevos[b] = 1 << a
            yield from explorar(nuevos, set(por_base[b]))

    yield from explorar([1]+[(1 << cantidad)-1]*(len(bases)-1), set(range(len(relaciones))))


def familias(n, r, orden):
    # Cada coloración de soporte total debe extender el orden de alguna base fija
    # de su producto. Se permiten todas las bases, pues una sola no basta.
    libres = set(range(n))
    f = set()
    for b, colores in orden.items():
        resto = sorted(libres.difference(b))
        grupos = [[] for _ in range(r)]
        w = [None]*n
        for u, i in zip(b, colores):
            grupos[i].append(u)
            w[u] = i

        def ampliar(k):
            if k == len(resto):
                f.add(tuple(w))
                return
            p = resto[k]
            for i in range(r):
                w[p] = i
                aux = grupos.copy()
                aux[i] = [p]
                for t in product(*aux):
                    s = tuple(sorted(t))
                    if orden.get(s) != tuple(w[x] for x in s):
                        break
                else:
                    grupos[i].append(p)
                    ampliar(k+1)
                    grupos[i].pop()
            w[p] = None

        ampliar(0)
    return f


def verificar(n, r, orden, f):
    conjunto = set()
    for p in f:
        for b in combinations(range(n), r):
            q = tuple(p[i] for i in b)
            if len(set(q)) == r:
                assert orden[b] == q
                conjunto.add(b)
    assert conjunto == set(orden)
    for p, q in combinations(f, 2):
        e = {(a, b) for a, b in zip(p, q) if a != b}
        while e:
            t = {a for a, b in e} - {b for a, b in e}
            assert t
            e = {(a, b) for a, b in e if a not in t}
    total = sum((-1)**(k-r) for k in range(r, n+1)
                for s in combinations(range(n), k) if any(set(b) <= set(s) for b in orden))
    assert len(f) == total


def prueba(titulo, n, r, bases, limite=None):
    assert all(any(tuple(sorted(set(b).difference([e]) | {f})) in bases
                   for f in set(c)-set(b)) for b in bases for c in bases for e in set(b)-set(c))
    cnt = 0
    for o in resolver(n, r, bases, limite):
        f = familias(n, r, o)
        verificar(n, r, o, f)
        cnt += 1
    print(titulo, 'rango', r, 'bases', len(bases),
          'órdenes normalizados' if limite is None else 'muestra normalizada hasta '+str(limite),
          cnt, 'colores por renombrar', factorial(r), flush=True)


def main():
    for n in range(1, 6):
        for r in range(1, n+1):
            prueba('Uniforme '+str(n), n, r, set(combinations(range(n), r)))
    prueba('Dos paralelas', 6, 3, {b for b in combinations(range(6), 3)
                                  if not {0, 1} <= set(b)})
    lineas = sorted({tuple(sorted((i-1, j-1, (i ^ j)-1)))
                      for i, j in combinations(range(1, 8), 2)})
    for k in [5, 6, 7]:
        b = set(combinations(range(7), 3))-set(lineas[:k])
        prueba('Siete con '+str(k)+' ternas', 7, 3, b, 3 if k == 5 else None)
        libres = {s for s in combinations(range(8), 4) if any(set(t) <= set(s) for t in b)}
        prueba('Coextensión libre de '+str(k), 8, 4, libres, 1)


if __name__ == '__main__':
    main()
