"""Control por vecindarios de las letras y por esquinas numéricas. Python 3.10+."""

from collections import Counter
from functools import cache
from itertools import permutations, product

PESOS = ((1, 46, 185), (77, 125, 32), (3, 43, 190))
NOMBRES = 'ABC'
POSITIVOS = {
    'ABC': (0,5,24,4,28,14,19,9,8,32,33,18,1,21,25,20,15,29),
    'ACB': (0,5,24,4,28,18,14,8,32,33,9,1,22,15,19,25,29,23),
    'BAC': (0,5,4,32,24,28,8,15,14,33,25,18,1,9,19,29,20,21),
}


def separar(pieza):
    t, tipo = divmod(pieza, 4)
    i, j = divmod(t, 3)
    return i, j, (-i-j) % 3, tipo


def reflejo(pieza):
    i, j, k, tipo = separar(pieza)
    return 4*(3*k+j) + ((tipo+2) % 4)


def indivisible(w):
    def masa(indices):
        return sum(w[k] for k in indices)

    # Estado de una terna. Pares pendientes y movimientos permitidos.
    opciones = []
    for i, j in product(range(3), repeat=2):
        a, b, c = i, j+3, 6+((-i-j) % 3)
        ab, ac, bc = (a, b), (a, c), (b, c)
        opciones.append((
            ((ab, ac, bc), (((ab,), 1), ((bc,), 2))),
            ((ac, bc), (((ac, bc), 3),)),
            ((ab, ac), (((ab, ac), 3),)),
            ((), ()),
        ))
    cont = Counter()

    @cache
    def explorar(estados):
        cont['estados'] += 1
        if min(estados) == 3:
            return 1
        filas = [set() for _ in w]
        columnas = [set() for _ in w]
        for t, k in enumerate(estados):
            for u, v in opciones[t][k][0]:
                filas[u].add(v)
                columnas[v].add(u)
        # Los tramos consecutivos corresponden a vecindarios iguales.
        esquinas = {}
        for u, vec in enumerate(filas):
            if vec:
                limite = min(vec, key=lambda v: len(columnas[v]))
                xs = columnas[limite]
                for v in vec:
                    if columnas[v] == xs:
                        esquinas[u, v] = masa(xs)+masa(vec)
        tope = max(esquinas.values())
        total = 0
        for t, k in enumerate(estados):
            for mov, sig in opciones[t][k][1]:
                # Las dos parejas de un movimiento doble comparten una letra.
                if all(esquinas.get(p) == tope for p in mov):
                    cont['pasos'] += 1
                    total += explorar(estados[:t]+(sig,)+estados[t+1:])
        return total

    assert explorar((0,)*9) == 0
    return tuple(cont[k] for k in ('estados', 'pasos'))


def numerico(w, ids, reflejado):
    def lados(pieza):
        i, j, k, tipo = separar(pieza)
        a, b, c = w[i], w[3+j], w[6+k]
        return ((a, b), (a+b, c), (b, c), (a, b+c))[tipo]

    assert len(ids) == len(set(ids)) == 18
    for t in range(9):
        assert {p % 4 for p in ids if p//4 == t} in ({0, 1}, {2, 3})
    a, b, c = (sum(w[3*i:3*i+3]) for i in range(3))
    ini = ((a, b+c), (a+b, c))

    def buscar(pendientes, frente):
        if not pendientes:
            if not frente:
                yield ()
            return
        dx, dy = lados(pendientes[0])
        alto = max(x+y for x, y in frente)
        for t in (reversed(range(len(frente))) if reflejado else range(len(frente))):
            u, v = frente[t]
            if u+v != alto:
                continue
            x, y = u-dx, v-dy
            izq = frente[t-1][0] if t else 0
            der = frente[t+1][1] if t+1 < len(frente) else 0
            if x < izq or y < der:
                continue
            nuevo = [(x, v)]*(x > izq)+[(u, y)]*(y > der)
            for cola in buscar(pendientes[1:], frente[:t]+tuple(nuevo)+frente[t+1:]):
                yield ((x, y, u, v),)+cola
            return

    r = next(buscar(ids, ini))
    # Verificar el recubrimiento y la monotonía directamente.
    bordes = Counter()

    def delta(x, y, u, v, s):
        bordes[x, y] += s
        bordes[x, v] -= s
        bordes[u, y] -= s
        bordes[u, v] += s

    delta(0, 0, a, b+c, -1)
    delta(a, 0, a+b, c, -1)
    for x, y, u, v in r:
        delta(x, y, u, v, 1)
        for X, Y, U, V in r:
            if x < U and y < V:
                assert u+v <= U+V
    assert not any(bordes.values())
    return r


def cambio():
    w = sum(PESOS, ())+(70,)
    rayos = ((4, 8), (3, 6), (5, 7), (1, 2, 9))
    orden = sum(rayos, ())
    pares = ((0,2), (3,5), (4,6), (2,5), (5,6), (3,4), (2,6), (3,8),
             (0,3), (0,5), (0,4), (0,8), (0,7), (1,2), (2,7), (1,3), (1,4), (1,7))
    turnos = [(0, t) for t in orden]+[(orden[i], orden[j]) for i, j in pares]
    universo = (0,)+orden
    rectas = [{3*i, 3*i+1, 3*i+2, 9} for i in range(3)]
    rectas += [{i, j+3, 6+((-i-j) % 3)} for i, j in product(range(3), repeat=2)]
    bloques = [[{t} for t in universo if t in r] for r in rectas]
    camino = [(d, {t}) for t in universo for d in (1, -1)]
    etiquetas = []
    for a, b in turnos:
        lista, = [z for r, z in zip(rectas, bloques) if a in r and b in r]
        pos, = [k for k in range(len(lista)-1) if a in lista[k] and b in lista[k+1]]
        p, q = lista[pos:pos+2]
        lista[pos:pos+2] = [p|q]
        # Tramos de igual dirección. H tiene signo -1 y V tiene signo +1.
        tramos = []
        for d, t in camino:
            if t and tramos and tramos[-1][0] == d:
                tramos[-1] = (d, tramos[-1][1]|t)
            elif t:
                tramos.append((d, t))
        altura = sum(w)
        tope = {}
        for j, (d, t) in enumerate(tramos):
            altura -= d*sum(w[k] for k in t)
            if d < 0 and j+1 < len(tramos):
                tope[j] = altura
        j, = [k for k in tope if p <= tramos[k][1] and q <= tramos[k+1][1]]
        assert tope[j] == max(tope.values())
        etiquetas.append(tope[j])
        camino = tramos
        camino[j:j+2] = [(-1, tramos[j][1]-p), (1, q), (-1, p), (1, tramos[j+1][1]-q)]
    assert all(len(z) == 1 for z in bloques)
    assert etiquetas[:9] == [sum(w)]*9
    print('Cambio de centro. Etiquetas tras el haz', etiquetas[9:])


def principal():
    for orden in permutations(range(3)):
        nombre = ''.join(NOMBRES[i] for i in orden)
        ids = POSITIVOS.get(nombre)
        if ids is None:
            ids = tuple(map(reflejo, POSITIVOS[nombre[::-1]]))
        for ascenso in (False, True):
            w = [1024*(8*772*a+1)-(1 << (3*i+j)) if ascenso else a
                 for i in orden for j, a in enumerate(PESOS[i])]
            estados, pasos = indivisible(w)
            r = numerico(w, ids, nombre not in POSITIVOS)
            print(nombre, int(ascenso), 'estados', estados, 'pasos', pasos,
                  'piezas numéricas', len(r))


    cambio()


if __name__ == '__main__':
    principal()
