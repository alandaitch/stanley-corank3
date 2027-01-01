"""Control TTRGX. El generador de familias procede del control independiente ICOLX."""
from collections import Counter, defaultdict
from random import Random
from math import comb, prod
from itertools import combinations, permutations, product
from math import factorial


def indices(bits):
    while bits:
        bit = bits & -bits
        yield bit.bit_length() - 1
        bits ^= bit


def submatroides(n, partes):
    """Todos los sistemas no vacíos de bases sin lazos que cumplen intercambio."""
    todo = (1 << n) - 1
    for mask in range(1, 1 << len(partes)):
        bases = {partes[j] for j in indices(mask)}
        usados = 0
        for b in bases:
            usados |= b
        if usados != todo:
            continue
        if all(any((b ^ (1 << i) ^ (1 << j)) in bases for j in indices(d & ~b))
               for b,d in permutations(bases,2) for i in indices(b & ~d)):
            yield bases


def nbc(n, bases):
    """Evitar que algún elemento exterior sea el mínimo de su circuito fundamental."""
    todo = (1 << n) - 1
    return [b for b in bases if all(
        any((b ^ (1 << i) ^ (1 << j)) in bases for i in indices(b & ((1 << j)-1)))
        for j in indices(todo & ~b))]


def valor(bases, r, s):
    # Suma alternada de las partes generadoras de rango r contenidas en s.
    t = s
    cuenta = 0
    while t:
        if any(t & b == b for b in bases):
            cuenta += (-1)**(t.bit_count()-r)
        t = (t-1) & s
    return cuenta


def menores(p, r, partes):
    respuesta = {}
    for b in partes:
        sec = [p[i] for i in indices(b)]
        if len(set(sec)) == r:
            respuesta[b] = (-1)**sum(x > y for x,y in combinations(sec,2))
    return respuesta


def grafo(f, r):
    # Una pareja es compatible si existe un orden topológico de los r colores.
    aristas = [0] * len(f)
    mascara = [[sum(1 << i for i,o in enumerate(permutations(range(r))) if o[x] <= o[y])
                for y in range(r)] for x in range(r)]
    for i,j in combinations(range(len(f)),2):
        viable = (1 << factorial(r)) - 1
        for a,b in zip(f[i],f[j]):
            viable &= mascara[a][b]
            if not viable:
                break
        if viable:
            aristas[i] |= 1 << j
            aristas[j] |= 1 << i
    return aristas


def maximales(adj, aceptadas):
    def ampliar(actual, quedan, fuera):
        if not (quedan | fuera):
            yield actual
            return
        pivote = next(indices(quedan | fuera))
        for i in indices(quedan & ~adj[pivote]):
            yield from ampliar(actual + (i,), quedan & adj[i], fuera & adj[i])
            quedan ^= 1 << i
            fuera |= 1 << i
    return ampliar((), aceptadas, 0)



generador = Random(3122027)
estadistica = Counter()


def productos(p, r):
    ejes = [sum(1 << i for i,c in enumerate(p) if c == j) for j in range(r)]
    return set(product(*([s for s in range(1, 1 << len(p)) if s & a == s] for a in ejes)))


def signo(b):
    return (-1)**sum(a.bit_count()-1 for a in b)


def ensayo_listas(complejo, n, r, exhaustivo):
    estadistica['complejos'] += 1
    if exhaustivo:
        # Transformada zeta por inclusión de listas simultáneas.
        h = [0] * (1 << (n*r))
        v = [0] * len(h)
        for b in complejo:
            i = sum(a << (n*j) for j,a in enumerate(b))
            h[i] = signo(b)
            v[i] = int(i.bit_count() == r)
        for j in range(n*r):
            salto = 1 << j
            for i in range(0,len(h),salto*2):
                for k in range(i, i+salto):
                    h[k+salto] += h[k]
                    v[k+salto] |= v[k]
        assert h == v
        estadistica['listas exhaustivas'] += len(h)
    else:
        for _ in range(3):
            a = [generador.randrange(1, 1 << n) for _ in range(r)]
            h = [signo(b) for b in complejo if all(x & y == x for x,y in zip(b,a))]
            assert sum(h) == int(bool(h))
            estadistica['listas muestreadas'] += 1


def reducir(complejo, n, r, detallado):
    if r == 0:
        assert complejo == {()}
        return {()}
    if detallado:
        ensayo_listas(complejo, n, r, n*r <= 9)
    proyectadas = defaultdict(set)
    for a,*b in complejo:
        proyectadas[tuple(b)].add(a)
    coef = Counter()
    longitudes = {}
    for b, caras in proyectadas.items():
        u = max(caras, key=int.bit_count)
        assert len(caras) == (1 << u.bit_count()) - 1
        assert all(x & u == x for x in caras)
        coef[u] += signo(b)
        longitudes[b] = u.bit_count()
    assert +coef == Counter({max(coef,key=int.bit_count): 1}) and not -coef
    salida = set()
    for k in range(max(longitudes.values())):
        nuevo = {b for b,l in longitudes.items() if l > k}
        estadistica['umbrales'] += 1
        for cola in reducir(nuevo, n, r-1, detallado):
            salida.add((k,) + cola)
    return salida


def contar(bases, n, r, w):
    """Coeficientes de (1-t)^r H para la expansión, agrupando soportes."""
    num = Counter()
    for soporte in range(1 << n):
        if not any(b & soporte == b for b in bases):
            continue
        ex = sum(w[i] for i in range(n) if not (soporte >> i) & 1)
        t = soporte
        while True:
            num[ex + sum(w[i] for i in indices(t))] += (-1)**t.bit_count()
            if not t:
                break
            t = (t-1)&soporte
    return num


def control(n,r):
    partes = [sum(1 << i for i in b) for b in combinations(range(n),r)]
    f = [p for p in product(range(r),repeat=n) if len(set(p)) == r]
    mat = [menores(p,r,partes) for p in f]
    celdas = [productos(p,r) for p in f]
    adj = grafo(f,r)
    total = (1 << n) - 1
    cuantas = 0
    pesos = tuple(range(1,n+1))
    for bases in submatroides(n, partes):
        objetivo = valor(bases,r,total)
        permitidas = sum(1 << i for i,p in enumerate(mat) if p.keys() <= bases)
        num = contar(bases,n,r,pesos)
        for grupo in maximales(adj, permitidas):
            if len(grupo) != objetivo:
                continue
            cuantas += 1
            completo = (cuantas % 41 == 1)
            c = set().union(*(celdas[i] for i in grupo))
            estadistica['celdas'] += len(c)
            monomios = reducir(c,n,r,completo)
            assert len(monomios) == len(bases)
            reales = set()
            for i in grupo:
                reales.update(product(*(range(f[i].count(j)) for j in range(r))))
            assert reales == monomios
            if completo:
                # Comprobación adicional de la serie con pesos 1..n.
                sitios = set()
                for i in grupo:
                    v = [sum(w for w,x in zip(pesos,f[i]) if x == j) for j in range(r)]
                    sitios.update(product(*(range(m) for m in v)))
                grados = Counter(map(sum,sitios))
                actual = Counter()
                for k,v in grados.items():
                    for l in range(r+1):
                        actual[k+l] += v * (-1)**l * comb(r,l)
                assert actual == num
                estadistica['con pesos'] += 1
    return cuantas


total = 0
print('puntos rango familias_saturadas')
for n in range(1,6):
    for r in range(1,n+1):
        t = control(n,r)
        print(n,r,t)
        total += t
print('Total',total)
for x in sorted(estadistica):
    print(x,estadistica[x])
