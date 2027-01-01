"""Pruebas auxiliares de DMREX. Python 3.12. Aserciones activas."""
from collections import Counter
from random import Random
from propagar_en_rayos import dos, verificar
from asignar_tres_rayos import verificar as verificar_rectas
import json
import sys


def mitad(q, k, t, D, C):
    salida = []
    for j in range(1, k+1):
        u = max(0, j+t-q)
        if j == k and D < (k-1)*C:
            assert j*D <= (j-1)*(D+C) <= j*D+C
            u = 0
        if u:
            salida.append(((j-1)*D+u*C, (q-j+1)*D+(t-u)*C))
        if u*C < D:
            salida.append((j*D, (q-j)*D+(t-u)*C))
        else:
            assert u*C == D and j >= k-1 and t == q-1
    return salida


def unir(q, D, C, sitios, registro):
    r = q//2
    assert D >= (q-r-2)*C
    if D < (q-r-1)*C:
        registro["ajuste final"] += 1
    if D < (q-2)*C:
        registro["fuera de PRYX1"] += 1
    R = [(x,y,z+q*C) for x,y,z in sitios]
    prev = set()
    for t in range(q):
        M = q*D+t*C
        izq = mitad(q, r, t, D, C)
        der = [(b,a) for a,b in reversed(mitad(q, q-r, t, D, C))]
        if t == q-1:
            caidas = sum(D in ((k-1)*C,(k-2)*C) for k in (r, q-r))
            if caidas:
                registro["supresión doble" if caidas == 2 else "supresión simple"] += 1
        fila = izq+der if t else izq+der[1:]
        assert all(any(u >= x and v >= y for u,v in fila) for x,y in prev)
        a,b = 0,M
        huecos = Counter()
        for x,y in fila+[(M,0)]:
            assert a < x and b > y
            huecos[M-a-y] += 1
            a,b = x,y
            if y and x+y < M:
                assert (x,y) in prev
                huecos[M-x-y] -= 1
                registro["herencias"] += 1
            elif y:
                assert x+y == M
                R.append((x,y,(q-t)*C))
        exige = Counter([D]*q+([t*C] if t else []))
        assert huecos == exige
        prev = set(fila)
        registro["filas"] += 1
    return R


def construir(q, w, registro):
    sitios = dos(q, w[0], w[1])
    for j in range(2, len(w)):
        sitios = unir(q, sum(w[:j]), w[j], sitios, registro)
        verificar(q, w[:j+1], sitios)
        registro["sistemas"] += 1
        registro["sitios"] += len(sitios)
    return sitios


def ejemplo():
    # Rayos finitos e infinito. Se conservan todos salvo el cruce.
    q = 13
    w = [31, 29]+list(range(12, 0, -1))
    G = construir(q, w, Counter())
    clases = [[i*q+j for j in range(q)] for i in range(q+1)]
    L = clases.copy()
    for a in range(q):
        for b in range(q):
            L.append([clases[i][(i*a+b) % q] for i in range(q)]+[clases[-1][a]])
    W = [u for u in w for _ in range(q)]
    return verificar_rectas(W, L, G)


def ensayo():
    r = Random(214)
    datos = Counter()
    for q in range(2, 15):
        l = (q+1)//2-2
        for t in range(8):
            C = t+3
            S = max(l+t//4, 1)*C+t % 2
            a = r.randint(1,S-1)
            w = [a, S-a, C]
            w.extend(r.randint(1,C) for _ in range(q-2))
            construir(q, w, datos)
    print(dict(sorted(datos.items())))
    z = ejemplo()
    print("Ejemplo",len(z["pesos"]),sum(z["pesos"]),len(z["largas"]),
          len(z["maximales"]),len(z["h"]),sum(z["h"]))


if __name__ == '__main__':
    if sys.argv[1:] == ["--ejemplo"]:
        print(json.dumps(ejemplo(),separators=(',', ':')))
    else:
        ensayo()
