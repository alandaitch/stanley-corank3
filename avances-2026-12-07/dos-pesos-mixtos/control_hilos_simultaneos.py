#!/usr/bin/env python3
"""Control de HILOS_SIMULTANEOS.md. Ningún humano revisó este archivo.

Python 3.12. Se ejecuta junto a los dos controles que importa.
Comprueba disposiciones y transiciones en ejemplos. No prueba G1.
"""
import itertools as it
import random

import control_dominancia_un_lado as ul
from control_punto_aislado import una_pila, bloques_de


def pref(d):
    return [()] + ul.prefijos(d)


def revisa(D, S, modo):
    """Cada palabra y cada transición se reconstruyen desde la lista de ternas."""
    orden = sorted(D)
    for i, c in enumerate(orden):
        b = ul.bloques(orden, S, i)
        assert sorted(map(sorted, D[c])) == sorted(map(sorted, b))
        if i:
            p = orden[i-1]
            for X in pref(D[p]):
                assert any(ul.sirve(X, V, p, modo) for V in pref(D[c]))


def hilos(D, S, modo):
    """Un hilo testigo por cada par admitido de esta pila."""
    orden = sorted(D)
    ocupados = {tuple(sorted(p)) for t in S for p in it.combinations(t, 2)}
    hitos = {(): [()]}
    res = {}
    for j in range(1, len(orden)):
        g, b = orden[j-1:j+1]
        V = pref(D[b])
        siguientes = {}
        for X, hilo in hitos.items():
            ok = [ul.sirve(X, Y, g, modo) for Y in V]
            for k, Y in enumerate(V):
                if ok[k]:
                    siguientes[Y] = hilo + [Y]
                if k and ok[k-1] and ok[k] and len(D[b][k-1]) == 1:
                    a = D[b][k-1][0]
                    if (a,b) not in ocupados:
                        res[a,b] = dict(zip(orden[:j], hilo))
        hitos = siguientes
    return res


def insertar(D, a, b, z, Q, modo):
    h = min(i for i in D if i > z)
    E = {i:d for i,d in D.items() if i < z}
    E[z] = [(x,) for bl in D[h] for x in bl]
    for i in sorted(D):
        if i < z:
            continue
        d = D[i]
        V = pref(d)
        if i == b:
            k = d.index((a,))
            E[b] = d[:k] + [(a,z)] + d[k+1:]
            R = V[k+1]
        else:
            if i < b:
                X = Q[i]
            else:
                R = next(Y for Y in V if ul.sirve(R, Y, g, modo))
                X = R
            k = V.index(X)
            E[i] = d[:k] + [(z,)] + d[k:]
        g = i
    return E


def caso(D, S, modo, pares, orden):
    """El orden contiene índices originales y, para cada punto nuevo, su par."""
    assert len(set(orden)) == len(orden) == len(D)+len(pares)
    assert len(orden) <= 12
    r = {x:i for i,x in enumerate(orden)}
    assert [r[x] for x in sorted(D)] == sorted(r[x] for x in D)
    E = {r[x]:[tuple(r[i] for i in b) for b in d] for x,d in D.items()}
    T = [tuple(r[i] for i in t) for t in S]
    objetivos = [(r[a],r[b],r[a,b]) for a,b in pares]
    objetivos.sort(key=lambda t:-t[1])
    anteriores = hilos(E,T,modo)
    for a,b,z in objetivos:
        assert z < b
        E = insertar(E,a,b,z,anteriores[a,b],modo)
        T.append(tuple(sorted((a,b,z))))
        revisa(E,T,modo)
        actuales = hilos(E,T,modo)
        assert all(y>b or (x,y)==(a,b) or (x,y) in actuales for x,y in anteriores)
        anteriores = actuales
    return E


def ejemplo():
    S = [tuple(int(x) for x in s) for s in '026 057 127 136 145 235 467'.split()]
    D = {i:[(j,) for j in range(i)] for i in range(5)}
    D[5] = [(0,),(1,4),(2,3)]
    D[6] = [(0,2),(1,3),(4,),(5,)]
    D[7] = [(0,5),(1,2),(3,),(4,6)]
    revisa(D,S,'uno')
    assert (3,7) in hilos(D,S,'uno')
    # Sin suponer alcanzables las disposiciones de 5 y 6, tampoco hay punta.
    ds = [list(it.permutations(D[i])) for i in (5,6,7)]
    for c,b,a in it.product(*ds):
        if a[0] == (3,):
            assert not (ul.transicion(pref(c),pref(b),5,'uno') and
                        ul.transicion(pref(b),pref(a),6,'uno'))
    for j in range(8):
        o = list(range(8))
        o.insert(j,(3,7))
        caso(D,S,'uno',[(3,7)],o)
    print('Ejemplo interior. Ocho rangos y ninguna punta.')


def ordenes(o,pares):
    if not pares:
        yield o
    else:
        p = pares[0]
        for j in range(o.index(p[1])+1):
            yield from ordenes(o[:j]+[p]+o[j:],pares[1:])


def pequenos(modo):
    por_tamano = [0,0,0]
    for n in range(2,5):
        o = list(range(n))
        for S in ul.todos_los_sistemas(n):
            for pila in ul.admite(o,S,modo,todas=True):
                D = {i+1:bloques_de(p) for i,p in enumerate(pila)}
                D[0] = []
                revisa(D,S,modo)
                h = hilos(D,S,modo)
                for k in (1,2):
                    for pares in it.combinations(h,k):
                        for final in ordenes(o,pares):
                            caso(D,S,modo,pares,final)
                            por_tamano[k] += 1
    print('Hasta 4 puntos de partida.', modo, 'Un par y dos pares:', *por_tamano[1:])


def muestras(modo):
    rng = random.Random(20261219)
    casos = varios = mismos = 0
    for _ in range(1200):
        n = rng.randint(5,9)
        S = ul.espacio_azar(n,rng,3)
        o = list(range(n))
        p = una_pila(o,S,modo)
        if p is None:
            continue
        D = {i+1:bloques_de(v) for i,v in enumerate(p)}
        D[0] = []
        h = list(hilos(D,S,modo))
        if not h:
            continue
        pares = rng.sample(h,min(len(h),12-n))
        for a,b in pares:
            o.insert(rng.randrange(o.index(b)+1),(a,b))
        caso(D,S,modo,pares,o)
        casos += 1
        varios += len(pares)>1
        mismos += len({b for a,b in pares})<len(pares)
    print('Muestra.',modo,'Casos, con varios pares, con segundo punto repetido:',casos,varios,mismos)


if __name__ == '__main__':
    print('Control de los hilos simultáneos. Ningún humano revisó el archivo.')
    if not __debug__:
        raise RuntimeError('Este control necesita las aserciones.')
    ejemplo()
    for modo in ('uno','dos'):
        pequenos(modo)
        muestras(modo)
    print('Todas las comprobaciones pasaron.')
