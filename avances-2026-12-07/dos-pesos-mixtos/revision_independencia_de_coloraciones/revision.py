"""Control independiente ICOLX por bases, cliques maximales y operaciones en Z."""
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


def primitiva(matriz):
    """Pivotes unitarios por reducción de columnas y de filas sobre los enteros."""
    if not matriz:
        return
    m = len(matriz)
    n = len(matriz[0])
    assert m <= n
    for i in range(m):
        fila = matriz[i]
        for k in range(i+1,n):
            while fila[k]:
                cociente = fila[i] // fila[k]
                for v in matriz[i:]:
                    v[i],v[k] = v[k],v[i] - cociente*v[k]
        assert abs(fila[i]) == 1
        # Las entradas anteriores y las posteriores en esta fila son cero.
        for v in matriz[i+1:]:
            v[i] = 0


def control(n, r):
    partes = [sum(1 << i for i in b) for b in combinations(range(n),r)]
    f = [p for p in product(range(r),repeat=n) if len(set(p)) == r]
    mat = [menores(p,r,partes) for p in f]
    adj = grafo(f,r)
    todo = (1 << n) - 1
    restricciones = []
    for s in range(1 << n):
        puntos = list(indices(s))
        filas = [tuple(p[i] for i in puntos) for p in f]
        restricciones.append([p if len(set(p)) == r else None for p in filas])
    sistemas = cliques = propios = 0
    for bases in submatroides(n, partes):
        sistemas += 1
        coord = nbc(n,bases)
        t = [valor(bases,r,s) for s in range(todo+1)]
        assert len(coord) == t[todo]
        aceptadas = sum(1 << i for i,p in enumerate(mat) if p.keys() <= bases)
        for grupo in maximales(adj, aceptadas):
            cliques += 1
            propios += len(grupo) < len(coord)
            primitiva([[mat[i].get(b,0) for b in coord] for i in grupo])
            defecto = [t[s] - len({filas[i] for i in grupo} - {None})
                       for s,filas in enumerate(restricciones)]
            assert min(defecto) >= 0
            assert all(defecto[s] >= defecto[s ^ (1 << j)]
                       for s in range(todo+1) for j in indices(s))
    return sistemas,cliques,propios


total = [0,0,0]
print('m r matroides maximales con_defecto_positivo')
for n in range(1,6):
    for r in range(1,n+1):
        v = control(n,r)
        print(n, r, *v)
        total = [a+b for a,b in zip(total,v)]
print('Totales',*total)
