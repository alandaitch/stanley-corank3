"""Revisión de las transiciones de CPTX1. Aritmética entera, sin dependencias."""
from collections import Counter
from math import gcd

n = Counter()


def coord(c, tipo, r):
    r %= c
    if r == 0 or 2*r == c:
        return {}
    return {(tipo, min(r, c-r)): 1 if 2*r < c else -1}


def sumar(*filas):
    ans = Counter()
    for k, fila in filas:
        for p, v in fila.items():
            ans[p] += k*v
    return {p: v for p, v in ans.items() if v}


def escalon(c, tipo, r):
    return sumar((1, coord(c, tipo, r)), (-1, coord(c, tipo, r-1)))


def rango(filas):
    base = {}
    for z in filas:
        while z:
            p = min(z)
            if p not in base:
                base[p] = z
                break
            a, b = z[p], base[p][p]
            d = gcd(a, b)
            z = sumar((b//d, z), (-a//d, base[p]))
    return len(base)


# Un código 1 o 2 es IAL en esa posición. El código negativo indica IFC.
# Para p tomamos precio cero. Para x,t tomamos respectivamente f y -g.
def simular(c, orden, inicio, palabra):
    anchos = {'p': c+1, 'x': c+2, 't': c+3}
    precios = {'p': ('f', 0), 'x': ('f', 1), 't': ('g', -1)}
    fases = [k % c for k in inicio]
    fases0 = fases[:]
    coste = Counter()
    for operacion in palabra:
        i = abs(operacion)-1
        Y = anchos[orden[i+1]]
        a, b = fases[i:i+2]
        u, v = (b, a) if operacion > 0 else ((b+Y) % c, (a-Y) % c)
        r = (v-b) % c
        if r != 0 and i == 0:
            Z = anchos[orden[2]]
            h = (fases[2]-b) % c or c
            V = r
            while V < Y:
                V += c
            if V > Z+h:
                n['rechazos'] += 1
                return None
            n['contactos'] += 1
            n['igualdades'] += V == Z+h
        for letra, signo in [(orden[i], -1), (orden[i+1], 1)]:
            tipo, precio = precios[letra]
            for variable, valor in coord(c, tipo, r).items():
                coste[variable] += valor*precio*signo
        fases[i:i+2] = [u, v]
        n['pasos'] += r != 0
    assert fases == fases0, (orden, c, inicio, fases)
    return {k: v for k, v in coste.items() if v}


def par(c):
    eq = []
    # La primera fase vale r y la fase de llegada es cero.
    cuadrado = [1, -1, 2, -2, -1, 1, -2, 2]
    for r in [1, *range(2, c-2)]:
        previs = sumar((1, escalon(c, 'g', r)), (-1, escalon(c, 'g', r+2)))
        ida = simular(c, 'txp', (r, 0, r), cuadrado)
        vuelta = simular(c, 'txp', (r, 0, r), cuadrado[::-1])
        assert vuelta == sumar((-1, previs))
        if r == 1:
            assert ida is None
            especial = vuelta
        else:
            assert ida == previs
            eq.append(ida)
        n['cuadrados_pares'] += 1
    trenzas = [(1, 1)] if c == 4 else [(1, 2)]
    trenzas += [(r, s) for r in range(2, c-3) for s in range(2, c-1-r)]
    brecha = []
    for r, s in trenzas:
        def defecto(t):
            return sumar((1, coord(c, t, r)), (1, coord(c, t, s)),
                         (-1, coord(c, t, r+s)))
        for orden, k in [('xpt', -1), ('pxt', 2)]:
            coste = simular(c, orden, (r+s, s, 0), [1, 2]*3)
            assert coste == sumar((1, defecto('g')), (k, defecto('f')))
            n['trenzas'] += 1
        if (r, s) == ((1, 1) if c == 4 else (2, 2)):
            brecha = defecto('g')
        eq.append(defecto('f'))
    # La desigualdad de la vuelta y la media de ambas trenzas se anulan
    # en suma, módulo las igualdades reversibles de g.
    solo_g = [z for z in eq if all(k[0] == 'g' for k in z)]
    assert rango(solo_g) == rango(solo_g+[sumar((1, brecha), (1, especial))])
    assert rango(solo_g+[brecha]) == c//2-1
    assert rango(eq+[brecha]) == c-2
    n['pares'] += 1


def impar(c):
    eq = []
    bajar = [-2, 2]*((c+1)//2)
    lazo = [1]+bajar+[-1]+bajar[::-1]
    for r in range(c):
        ida = simular(c, 'tpx', (r, 0, r-2), lazo)
        vuelta = simular(c, 'tpx', (r, 0, r-2), lazo[::-1])
        assert ida is not None and vuelta == sumar((-1, ida))
        assert all(k[0] == 'f' for k in ida)
        eq.append(ida)
        n['lazos_impares'] += 1
    assert rango(eq) == (c-1)//2
    n['impares'] += 1


def densidad(c, t, tipo):
    p, x = c+1, c+2
    w = p+x
    if tipo == 0:
        partes = [(x, c, [(x, c)]), (p, p, [(p, p)])]
        ceros, edad = c+p, c*p+p*c
    elif tipo == 1:
        partes = [(x, c, [(x, c)]), (p, 2*c-1, [(c, c), (p, 2*c-1)])]
        ceros, edad = 4*c-1, 2*c*(2*c-1)
    elif tipo == 2:
        partes = [(p, c, [(p, c)]), (x, 2*c+1, [(p, p), (x, 2*c+1)])]
        ceros, edad = 4*c+1, c*(2*c+1)+2*c*p
    else:
        partes = [(c, c, [(c, c)]), (c+3, 2*c-1, [(c+2, c), (c+3, 2*c-1)])]
        ceros, edad = 4*c-1, (2*c-1)*(c-1)+2*c*c
    h = c*partes[-1][1]
    marcas = set()
    l = 0
    for ancho, alto, puntos in [(t, c, [(t, c)])]+partes:
        for b in range(0, h, alto):
            marcas.update((l+i, b+j) for i, j in puntos)
        l += ancho
    assert l == t+w
    # Dos vueltas. En la segunda se miden las edades de todo el cilindro.
    inf = 2*(l+h)
    dist = [inf]*(l+2)
    izquierda, derecha = Counter(), Counter()
    for vuelta in range(2):
        for y in range(h, 0, -1):
            for xx in range(l, 0, -1):
                dist[xx] = 0 if (xx, y) in marcas else 1+min(dist[xx], dist[xx+1])
                if vuelta:
                    if xx <= t:
                        izquierda[dist[xx]] += 1
                    else:
                        derecha[dist[xx]] += 1
    ref = Counter(i+j for i in range(t) for j in range(c))
    assert izquierda == {k: a*(h//c) for k, a in ref.items()}
    assert max(derecha) <= 2*c
    assert all(derecha[k] == (k+1)*ceros for k in range(c))
    assert derecha[c] == edad
    n['comparaciones'] += 1
    n['celdas'] += l*h


for c in range(2, 26):
    for t in (c+3, 2*c+2, 3*c+5):
        for tipo in range(4):
            densidad(c, t, tipo)


for c in range(3, 102):
    if c % 2:
        impar(c)
    else:
        par(c)
for k in sorted(n):
    print(k, n[k])
