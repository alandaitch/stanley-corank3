"""Comprobaciones de centros de peso cuatro. No se necesitan paquetes."""
from collections import Counter
from itertools import combinations, product


def geometria(s, l):
    # l anclas con una parte de tres cada una y un anfitrión de parejas.
    p = s
    pesos = [2]*s + [4, 3, 3] + [1]*(l+2)
    a = tuple(range(s, len(pesos)))
    ls = [a] + [(p+3+i, 3*i, 3*i+1, 3*i+2) for i in range(l)]
    libres = set(combinations(range(len(pesos)), 2))
    for r in ls:
        for par in combinations(sorted(r), 2):
            libres.remove(par)
    candidatos = list(combinations(range(s), 2))
    for x in (p, p+1, p+2, p+3+l, p+4+l, p+4+l, p+3):
        for i, j in candidatos:
            if (i, j) in libres and (i, x) in libres and (j, x) in libres:
                ls.append((i, j, x))
                libres.difference_update(combinations(ls[-1], 2))
                break
    ls.extend(sorted(libres))
    return pesos, ls


def serie(pesos, ls):
    n = sum(pesos)
    f = Counter(p for r in ls for p in r)
    w = [sum(pesos[p] for p in r) for r in ls]
    for z in range(3, min(7, n)):
        b = [min(z, a) for a in pesos]
        alto = [p for p, valor in enumerate(b) if valor >= z-1]
        costo = [max(0, sum(b[p] for p in r)-z) for r in ls]
        delta = sum(b)-z-sum(costo)
        for p, q in combinations(alto, 2):
            a, = [r for r in ls if p in r and q in r]
            presupuesto = sum(2-b[x] for x in range(len(b)) if x not in a)
            libre = sum(k for k, r in zip(costo, ls) if p not in r and q not in r)
            for v in (p, q):
                d = len(b)-len(a)-(f[v]-1)
                libre += d+(b[v]-z+1)*(f[v]-1)
            assert libre+delta == presupuesto
    def tri(i):
        return (i+1)*(i+2)//2 if i >= 0 else 0
    return [tri(i)-sum(tri(i-n+t) for t in w)+sum(
        (f[x]-1)*tri(i-n+t) for x, t in enumerate(pesos)) for i in range(n-2)]


def maximos(s, l, pesos, ls):
    # Las dos visibles usan solo partes de uno o dos. El núcleo simple
    # solo pierde l monomios del grado final. Dilatamos por dos.
    m = {(2*x+1, 2*y+1, 2*(s-3-x-y)+1)
         for x in range(s-2) for y in range(s-2-x)
         if x+y != s-3 or x >= l}
    a = range(s, len(pesos))
    filas = {x: sorted((len(r)-1 for r in ls if x in r and min(r) < s),
                        reverse=True) for x in a}
    assert all(sum(f) == s for f in filas.values())
    # El único grupo largo de cada fila de la primera lista se mantiene.
    primera = [filas[s]] + sorted([filas[x] for x in range(s+3, s+3+l)],
                                  key=lambda f: -f.count(2))
    pares = filas[s+1].count(2)+filas[s+2].count(2)
    segunda = [[2]*pares+[1]*(s-2*pares), [1]*s]
    segunda += sorted([filas[s+l+3], filas[s+l+4]], key=lambda f: -f.count(2))
    v = 0
    for eje, lista, anchos in ((0, primera, [4]+[1]*l), (1, segunda, [3, 3, 1, 1])):
        for f, ancho in zip(lista, anchos):
            t = v
            cortes = []
            for k in f:
                if t:
                    cortes.append(t)
                t += 2*k
            assert t == 2*s+v
            assert all(any(b[1-eje] < c and b[2] < t-c for c in cortes)
                       for b in m)
            m = {tuple(x+ancho*(i == eje) for i, x in enumerate(b)) for b in m}
            for c in cortes:
                b = [ancho-1]*2+[t-c-1]
                b[1-eje] = c-1
                m.add(tuple(b))
            v += ancho
    return m


def contrastar():
    casos = total = coef = 0
    for s in range(7, 17):
        for l in range(1, min(s//3, (s-5)//2)+1):
            pesos, ls = geometria(s, l)
            h = serie(pesos, ls)
            assert h[-4] >= h[-5]
            m = maximos(s, l, pesos, ls)
            assert all(sum(b) == len(h)-1 for b in m)
            g = set()
            for x, y, z in m:
                g.update(product(range(x+1), range(y+1), range(z+1)))
            hist = Counter(map(sum, g))
            assert h == [hist[j] for j in range(len(h))]
            casos += 1
            total += len(g)
            coef += len(h)
    print("Geometrías", casos, "monomios", total, "coeficientes", coef)


def identidad():
    # Sobre cada geometría varían los pesos de todos los puntos.
    contador = 0
    for s in range(7, 12):
        pesos, ls = geometria(s, 1)
        for x in product(range(1, 6), repeat=3):
            a = [1+(k%5) for k in range(s)] + list(x) + pesos[s+3:]
            serie(a, ls)
            contador += 1
    print("Asignaciones para (2) en cuatro valores de z", contador)


contrastar()
identidad()
