"""Paridad de lados y rango de indicadores en ejemplos de rangos uno a ocho."""
from itertools import product
from random import Random
from collections import Counter


def rango(vectores):
    base = {}
    for v in vectores:
        while v:
            if v.bit_length() in base:
                v ^= base[v.bit_length()]
            else:
                base[v.bit_length()] = v
                break
    return len(base)


def repartir(puntos, q):
    if q == 0:
        assert not puntos
        return [()]
    p, a = puntos[-1]
    resto = puntos[:-1]
    filas = []
    if rango(j for j, _ in resto) == q:
        filas.extend(repartir(resto, q))
    grupos = {}
    for z, b in resto:
        k = min(z, z ^ p)
        assert k
        grupos[k] = grupos.get(k, 0) | b
    filas.extend(t+(a,) for t in repartir(sorted(grupos.items()), q-1))
    return filas


azar = Random(11123)
cuenta = Counter()
for q in range(1, 9):
    mascaras = [1 << i for i in range(q)]
    resto = [i for i in range(1, 1 << q) if i not in mascaras]
    for j in range(min(len(resto), 3)+1):
        V = mascaras+azar.sample(resto, j)
        m = len(V)
        familias = repartir([(z, 1 << i) for i, z in enumerate(V)], q)
        soportes = range(1 << m)
        grandes = [rango(z for i, z in enumerate(V) if x >> i & 1) == q for x in soportes]
        K = max(x.bit_count() for x in soportes if not grandes[x])
        T = [(-2)**(x.bit_count()-q) if grandes[x] else 0 for x in soportes]
        for i in range(m):
            for x in soportes:
                if x >> i & 1:
                    T[x] += T[x ^ (1 << i)]
        for x in soportes:
            suma = impares = 0
            for partes in familias:
                suma += int(not x & ~sum(partes) and all(x & b for b in partes))
                impares += int(all((x & b).bit_count() % 2 for b in partes))
            assert suma == grandes[x]
            assert impares == T[x] and bool(T[x]) == grandes[x]
            cuenta["soportes"] += 1
        hiper = [x for x in soportes if not grandes[x] and x.bit_count() == K]
        def revisar(opcion):
            r = rango(opcion)
            assert r >= m-K
            union = 0
            for lado in opcion:
                union |= lado
            assert (r == m-K) == any(not h & union for h in hiper)
        for h in hiper:
            revisar([next(b for b in f if not h & b) for f in familias])
            cuenta["por hiperplano"] += 1
        if q**len(familias) <= 100000:
            for lados in product(*familias):
                revisar(lados)
                cuenta["exhaustivas"] += 1
        else:
            for _ in range(200):
                revisar([azar.choice(f) for f in familias])
                cuenta["muestreadas"] += 1
        cuenta["geometrias"] += 1
for k, v in sorted(cuenta.items()):
    print(k, v)
