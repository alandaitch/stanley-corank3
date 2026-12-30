"""Control de SINCRONIZAR_COLUMNAS_EXTERIORES. Python 3.10+, sin -O."""

from collections import Counter
from itertools import combinations
from random import Random


def arreglos(e, azar, tipo):
    """Cada grupo lleva un centro (0 identifica a p) o -1 si es exterior."""
    if tipo == 0:
        return [(0, tuple(range(e)))] if e >= 2 else []
    disponibles = set(combinations(range(e), 2))
    usados = [set() for _ in range(5)]
    grupos = []
    for j in range(4*e):
        centro = azar.randrange(-1, 5)
        if tipo == 1 and centro == 0:
            centro = -1
        libres = [x for x in range(e) if centro < 0 or x not in usados[centro]]
        if len(libres) < 2:
            continue
        tam = azar.randrange(2, min(5, len(libres))+1)
        grupo = tuple(sorted(azar.sample(libres, tam)))
        pares = set(combinations(grupo, 2))
        if not pares <= disponibles:
            continue
        disponibles -= pares
        if centro >= 0:
            usados[centro].update(grupo)
        grupos.append((centro, grupo))
    grupos.extend((-1, par) for par in sorted(disponibles))
    return grupos


def geometria(e, b, u, palabra, azar, tipo):
    grupos = arreglos(e, azar, tipo)
    rayos = [grupo for x, grupo in grupos if x == 0]
    cubiertos = {i for grupo in rayos for i in grupo}
    rayos.extend((i,) for i in range(e) if i not in cubiertos)
    azar.shuffle(rayos)
    t = e-len(rayos[0])
    h = sum(len(grupo)-1 for x, grupo in grupos if x < 0)
    h += sum(max([len(grupo)-1 for x, grupo in grupos if x == c]+[0])
             for c in range(1, 5))
    m, resto = divmod(b+sum(palabra), u)
    assert resto == 0 and 1 <= u <= b+1
    centros = [azar.randint(1, 3*b+8) for _ in range(6)]
    centros += [u]*(m*h)+list(palabra)*t
    pesos = centros+[b]*e
    libres = {(i, j) for i, j in combinations(range(len(pesos)), 2)
              if j >= len(centros)}
    lineas = []
    for x, grupo in grupos:
        l = tuple(len(centros)+i for i in grupo)
        if x >= 0:
            l = (x,)+l
        for par in combinations(l, 2):
            libres.remove(par)
        lineas.append(l)
    lineas.extend(sorted(libres))
    trans = [l for l in lineas if 0 not in l]
    q = Counter()
    for l in trans:
        masa = sum(pesos[i] for i in l)
        for j in range(masa-1):
            q[j] += masa-j-1-sum(max(0, pesos[i]-j-1) for i in l)

    listas = []
    for c in range(1, 5):
        inc = sorted(j for l in trans if c in l for j in range(len(l)-1))
        assert len(inc) == e
        listas.append((centros[c], inc))
    for l in trans:
        if l[0] >= len(centros):
            listas.append((0, [0]*(e-len(l))+list(range(len(l)))))
    assert h == sum(max(inc) for _, inc in listas)
    d = sum(centros[1:])
    posterior = e
    alturas = []
    for r in rayos:
        posterior -= len(r)
        alturas.extend([posterior]*len(r))
    columnas = []
    for i, z in enumerate(alturas):
        pasos = [centros[5]]
        for base, inc in listas:
            pasos.append(base+b*inc[i])
            pasos.extend([u]*(m*(max(inc)-inc[i])))
            pasos.extend(palabra*inc[i])
        pasos.extend(palabra*(t-z))
        pasos.extend([u]*(m*z))
        assert sum(pasos) == d+b*z
        columnas.append([p for p in pasos if p])
    return columnas, q, len(trans), h, t


def medir(columnas, b):
    """Recurrencia sobre las vecinas, sin suponer los contactos."""
    d = []
    hist = Counter()
    for pila in reversed(columnas):
        marcas = set()
        altura = 0
        for largo in pila:
            altura += largo
            marcas.add(altura-1)
        d.extend([10**9]*(altura+1-len(d)))
        for i in reversed(range(b)):
            for j in reversed(range(altura)):
                d[j] = 0 if i == b-1 and j in marcas else 1+min(d[j], d[j+1])
                hist[d[j]] += 1
    return hist


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    azar = Random(3110)
    ensayos = [
        (1, 1, []), (3, 3, []), (6, 2, []),
        (5, 2, [7]), (4, 5, [1]), (3, 4, [4, 5]),
        (5, 6, [13]), (4, 3, [7, 7]), (7, 6, [9, 8]),
    ]
    total = Counter()
    for b, u, palabra in ensayos:
        for e in [1, 2, 4, 7, 10, 13]:
            for tipo in range(3):
                columnas, q, n, h, t = geometria(e, b, u, palabra, azar, tipo)
                observado = medir(columnas, b)
                assert observado == q
                total.update(ejemplos=1, celdas=sum(q.values()), transversales=n,
                             H_positivo=int(h > 0), T_nulo=int(t == 0))
    for clave in sorted(total):
        print(clave, total[clave])
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
