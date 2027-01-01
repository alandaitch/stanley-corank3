"""Controles para EUCBX1–3. Python 3, sin dependencias externas."""
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial, prod


def bits(v):
    while v:
        t = v & -v
        yield t
        v ^= t


def tablas(dims):
    vertices = list(product(*(range(d) for d in dims)))
    partes = []
    for listas in product(*(range(1, 1 << d) for d in dims)):
        m = sum(1 << i for i,p in enumerate(vertices)
                if all(l & (1 << x) for l,x in zip(listas,p)))
        s = (-1)**sum(l.bit_count()-1 for l in listas)
        partes.append((m,s))
    listas = [m for m,s in partes]
    chi = []
    aparece = []
    buenas = []
    for z in range(1 << len(vertices)):
        c = [sum(s for m,s in partes if m & z & a == m) for a in listas]
        h = [int(bool(z & a)) for a in listas]
        chi.append(c)
        aparece.append(h)
        if c == h:
            buenas.append(z)
    return listas, chi, aparece, buenas


def prohibiciones():
    listas, chi, aparece, buenas = tablas((2,2,2))
    contador = Counter()
    for z in range(256):
        if any(a.bit_count() == 4 and chi[z][i] != aparece[z][i]
               for i,a in enumerate(listas)):
            contador['cuadrado'] += 1
        elif z not in buenas:
            v = z if z.bit_count() == 2 else 255 ^ z
            x,y = [a.bit_length()-1 for a in bits(v)]
            assert x ^ y == 7
            contador[z.bit_count()] += 1
        else:
            contador['pasa'] += 1
    print('Cubo binario de tres filas', dict(contador))


def filas(t, dims):
    # Las secciones a lo largo de la primera fila se codifican como máscaras.
    listas, chi, aparece, buenas = tablas(dims)
    vecinas = {a:set() for a in buenas}
    for a in buenas:
        for b in buenas:
            if all(x+y-z == w for x,y,z,w in zip(chi[a],chi[b],chi[a & b],aparece[a | b])):
                vecinas[a].add(b)
    cuentas = Counter()
    todas = (1 << prod(dims))-1

    def visitar(capas, mayores):
        if len(capas) < t:
            for a in sorted(mayores):
                visitar(capas + [a], {b for b in mayores & vecinas[a] if b >= a})
            return
        cuentas['multiconjuntos'] += 1
        mult = factorial(t) // prod(factorial(i) for i in Counter(capas).values())
        cuentas['ordenadas'] += mult
        # Recuento directo por caras para todas las listas no cubiertas
        # por las pruebas previas de una o dos secciones.
        for n in range(3,t+1):
            for ix in combinations(range(t), n):
                objetivo = 0
                for j in ix:
                    objetivo |= capas[j]
                actual = [0]*len(listas)
                for k in range(1,n+1):
                    signo = (-1)**(k-1)
                    for js in combinations(ix,k):
                        inter = todas
                        for j in js:
                            inter &= capas[j]
                        for h,w in enumerate(chi[inter]):
                            actual[h] += signo*w
                assert actual == aparece[objetivo]
                cuentas['listas'] += len(listas)
    visitar([], set(buenas))
    print('Filas', (t,)+dims, 'universo', 1 << (t*prod(dims)), dict(cuentas))


def orientaciones():
    for k in (2,3,4):
        # Las bases omiten respectivamente los primeros k puntos.
        bases = [set(range(4))-{i} for i in range(k)]
        listas = [[dict(zip(sorted(b), p)) for p in permutations(range(3))] for b in bases]
        hist = Counter()
        for mapas in product(*listas):
            comp = list(range(k))
            aristas = 0
            for i,j in combinations(range(k),2):
                if all(mapas[i][a] == mapas[j][a] for a in bases[i] & bases[j]):
                    assert comp[i] != comp[j]
                    comp = [comp[i] if v == comp[j] else v for v in comp]
                    aristas += 1
            hist[aristas] += 1
        print('Bases', k, 'orientaciones por número de aristas', sorted(hist.items()))


def restricciones(n):
    listas = [p for p in product(range(3), repeat=n) if len(set(p)) == 3]
    hist = Counter()
    for p,q in combinations(listas,2):
        if any(all(o[x] <= o[y] for x,y in zip(p,q)) for o in permutations(range(3))):
            continue
        if any(len({p[i] for i in b}) == len({q[i] for i in b}) == 3
               and any(p[i] != q[i] for i in b) for b in combinations(range(n),3)):
            hist[3] += 1
            continue
        for s in combinations(range(n),4):
            if not all(p[i] != q[i] for i in s):
                continue
            vistos = []
            for w in (p,q):
                vistos.append({i for i in s if len({w[j] for j in s if j != i}) == 3})
            a,b = vistos
            if len(a) == len(b) == 2 and not (a & b):
                hist[4] += 1
                break
        else:
            raise AssertionError((p,q))
    print('Etiquetas', n, 'parejas por tamaño de testigo', sorted(hist.items()))


if __name__ == '__main__':
    prohibiciones()
    for t,d in [(3,(2,2)), (4,(2,2)), (3,(3,2)), (3,(2,2,2))]:
        filas(t,d)
    orientaciones()
    for n in (4,5,6):
        restricciones(n)
