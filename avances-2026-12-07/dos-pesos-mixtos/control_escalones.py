"""Control de tres pesos con ternas abA, aaA y bbA.
7 de diciembre de 2026. Codex. Ningún humano revisó este código.
"""
from collections import Counter
from itertools import combinations
from math import gcd
from signal import alarm

from control import completar, controlar, exigir, pieza
from control_subsistema import alturas


def equilibrar(real):
    r = real.copy()
    while max(r)-min(r)>2:
        i,j = r.index(max(r)), r.index(min(r))
        r[i] -= 2
        r[j] += 2
    return r


def capacidad(real,k,D):
    r = [0]
    for x in real:
        limite = min(k,r[-1]+D)
        r.append(limite-(limite-x)%2)
    r = r[1:]
    exigir(sum(r)>=sum(real), 'insuficiente')
    while sum(r)>sum(real):
        r[r.index(max(r))] -= 2
    return r


def armar(puntos, q, r, registro):
    # Cada pareja ab procede de una diagonal diferente del cuadrado latino.
    k = len(puntos)//2
    bloques = []
    usados = set()
    for i,centro in enumerate(q):
        for j in range(r[i]):
            terna = (j,k+(j+i)%k,centro)
            usados.update(combinations(terna,2))
            bloques.append(terna)
    for grupo in [puntos[:k],puntos[k:]]:
        for centro in q:
            for x,y in combinations(grupo,2):
                terna = (x,y,centro)
                if not usados.intersection(combinations(terna,2)):
                    usados.update(combinations(terna,2))
                    bloques.append(terna)
                    registro[int(x>=k)] += 1
    return completar(puntos+q,bloques)


def ideal(k, real, a,b,A, modo, tot):
    D = 1+b//a
    d = len(real)
    T = list(range(2*k))
    Q = list(range(2*k,2*k+d))
    cupos = [0,0]
    rectas = armar(T,Q,real,cupos)
    pesos = dict.fromkeys(T[:k],a) | dict.fromkeys(T[k:],b)
    masa = sum(pesos.values())
    # T es uniforme. Usamos la cuadrícula sin rebajas para sus dos colores.
    gt = {(x,y,z+k*a) for x,y,z in pieza(set(T[k:]),rectas,b)}
    gt.update((x+k*b,y,z) for x,y,z in pieza(set(T[:k]),rectas,a))
    for x in range(k*b):
        for z in range(k*a):
            alto = (k-1-x//b)*b+(k-1-z//a)*a
            gt.update((x,y,z) for y in range(alto))
    controlar(gt,pesos,rectas)
    if modo=='balance':
        asignado = equilibrar(real)
    elif modo=='capacidad':
        asignado = capacidad(real,k,D)
    else:
        asignado = real.copy()
    exigir(sum(real)==sum(asignado) and all((x-y)%2==0 for x,y in zip(real,asignado)),'paridades')
    orden = sorted(asignado,reverse=True)+[0]
    saltos = [x-y for x,y in zip(orden,orden[1:])]
    exigir(b%a==0 or max(saltos)<=D or (A>=a+b-gcd(a,b) and saltos[-1]<=D),'criterio')
    G = {(x+d*A,y,z) for x,y,z in gt}
    G.update((x,y,z+masa) for x,y,z in pieza(set(Q),rectas,A))
    previo = None
    for j,r in enumerate(orden[:-1]):
        aa,bb = (min(c,(k-r)//2) for c in cupos)
        cupos[0]-=aa
        cupos[1]-=bb
        lista = [2*a]*aa+[a]*(k-r-2*aa)+[a+b]*r+[b]*(k-r-2*bb)+[2*b]*bb
        f = alturas(lista)
        exigir(len(f)==masa and (previo is None or all(x<=y+A for x,y in zip(f,previo))), 'transición')
        for z,h in enumerate(f):
            G.update((x,y,z) for y in range(h+(d-1-j)*A) for x in range(j*A,(j+1)*A))
        previo = f
    exigir(not any(cupos) and all(y<previo[z] for x,y,z in gt), 'cara')
    controlar(G,pesos | dict.fromkeys(Q,A),rectas)
    tot[modo] += 1
    tot['monomios'] += len(G)
    tot['repartos_modificados'] += int(sorted(real)!=sorted(asignado))


def main():
    alarm(65)
    tot = Counter()
    for k in range(4,9):
        ideal(k,[k]*k,1,2,3,'divisibilidad',tot)
        ideal(k,[k]*3,2,4,5,'divisibilidad',tot)
        ideal(k,[k,0,0,0],2,3,4,'balance',tot)
        ideal(k,[k,0,0,0],2,3,5,'mcd',tot)
        real = list(range(1,k+1))
        real[0],real[-1] = real[-1],real[0]
        ideal(k,real,2,3,4,'capacidad',tot)
    ideal(8,[8,8,8,8,0,0,0,0],2,3,4,'capacidad',tot)
    print(dict(tot))


if __name__=='__main__':
    main()
