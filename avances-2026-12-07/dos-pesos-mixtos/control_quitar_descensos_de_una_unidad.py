"""Control de QUITAR_DESCENSOS_DE_UNA_UNIDAD. Python 3.10+, sin -O."""

from collections import Counter
from itertools import combinations
from random import Random


def arreglos(e, azar, tipo):
    """Cada grupo lleva un centro (0 identifica a p) o -1 si es exterior."""
    if tipo < 3:
        return [(tipo-1, tuple(range(e)))] if e >= 2 else []
    disponibles = set(combinations(range(e), 2))
    usados = [set() for _ in range(5)]
    grupos = []
    for j in range(4*e):
        centro = azar.randrange(-1, 5)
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



def descensos(v, paralelo):
    activos = {i+1 for i in range(len(v)-1) if v[i] > v[i+1]}
    cota = min(sum(v), max(activos)+len(activos)-1)
    turnos = []
    while activos:
        if paralelo:
            reducir = {i for i in activos if i-1 not in activos}
        else:
            reducir = {min(activos)}
        activos.difference_update(reducir)
        activos.update(i-1 for i in reducir if i > 1)
        turnos.append({i-1 for i in reducir})
    assert turnos[-1] == {0} and sum(map(len, turnos)) == sum(v)
    assert not paralelo or len(turnos) <= cota
    return turnos


def geometria(e, b, paralelo, azar, tipo, total):
    grupos = arreglos(e, azar, tipo)
    rayos = [grupo for x, grupo in grupos if x == 0]
    cubiertos = {i for grupo in rayos for i in grupo}
    rayos.extend((i,) for i in range(e) if i not in cubiertos)
    azar.shuffle(rayos)
    posterior = e
    escalera = []
    for r in rayos:
        posterior -= len(r)
        escalera.extend([posterior]*len(r))

    bases = [azar.randint(1, 3*b+8) for _ in range(6)]
    simples = [bases[5]]
    listas = []
    for c in range(1, 5):
        v = [j for x, g in grupos if x == c for j in range(len(g))]
        if not v:
            simples.append(bases[c])
            continue
        v = sorted(v, reverse=True) + [0]*(e-len(v))
        listas.append((bases[c], v, descensos(v, paralelo)))
    for x, g in grupos:
        if x < 0:
            v = list(reversed(range(len(g))))+[0]*(e-len(g))
            listas.append((0, v, descensos(v, paralelo)))
    azar.shuffle(listas)
    assert sum(sum(v) for _, v, _ in listas) == sum(escalera)

    reserva = [azar.randint(b, 3*b+8) if j % 2 else b
               for j in range(sum(len(t) for _, _, t in listas))]
    azar.shuffle(reserva)
    centros = bases + reserva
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

    marcas = [set() for i in range(e)]
    alturas = [0]*e

    def agregar(i, h, marcar=True):
        assert h >= 0
        alturas[i] += h
        if marcar and h:
            marcas[i].add(alturas[i]-1)

    for s in simples:
        for i in range(e):
            agregar(i, s)
    for d, v, turnos in listas:
        for i in range(e):
            agregar(i, d+b*v[i])
        for borrar in turnos:
            c = reserva.pop()
            total.update(pasos=1, simultaneos=int(len(borrar) > 1),
                         piezas_L=len(borrar), piezas_L_positivas=(c > b)*len(borrar))
            for i in range(e):
                if i in borrar:
                    agregar(i, c-b, False)
                else:
                    agregar(i, c)
        assert len(set(alturas)) == 1
    assert not reserva and alturas == [sum(centros[1:])]*e
    for i in range(e):
        for j in range(escalera[i]):
            agregar(i, b)
    total.update(ejemplos=1, celdas=sum(q.values()), transversales=len(trans))
    return marcas, alturas, q


def medir(marcas, alturas, b):
    """Recurrencia sobre las vecinas, sin suponer los contactos."""
    d = []
    hist = Counter()
    for marca, altura in reversed(list(zip(marcas, alturas))):
        d.extend([10**9]*(altura+1-len(d)))
        for i in reversed(range(b)):
            for j in reversed(range(altura)):
                d[j] = 0 if i == b-1 and j in marca else 1+min(d[j], d[j+1])
                hist[d[j]] += 1
    return hist


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    azar = Random(3124)
    total = Counter()
    for b in [1, 2, 3, 5, 8]:
        for e in [1, 2, 4, 7, 10, 13]:
            for tipo in range(6):
                for paralelo in (False, True):
                    m, a, q = geometria(e, b, paralelo, azar, tipo, total)
                    assert medir(m, a, b) == q
    for clave in sorted(total):
        print(clave, total[clave])
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
