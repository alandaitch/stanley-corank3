"""Controles de REDUCCION_PESOS. Ningún humano revisó este código."""
from collections import Counter
from itertools import accumulate, combinations
from signal import alarm

from control import completar, controlar, exigir, pieza
from control_escalones import armar, equilibrar
from control_subsistema import alturas


def uniforme(palabra):
    extremos = list(accumulate(palabra))
    D = extremos[-1]
    return {(x, y, z) for i, j in combinations(extremos[:-1], 2)
            for x in range(j-i) for y in range(D-j) for z in range(i)}


def probar(nombre, pesos, A, real, perfiles, gt, tot, exigir_i=False):
    D = sum(pesos.values())
    d = len(perfiles)
    Q = list(range(len(pesos), len(pesos)+d))
    controlar(gt, pesos, real)
    if exigir_i:
        exigir(all(y+z <= D-max(pesos.values())-1 for x,y,z in gt), 'invariante de entrada')
    G = {(x+d*A, y, z) for x,y,z in gt}
    G.update((x,y,z+D) for x,y,z in pieza(set(Q),real,A))
    anterior = None
    for j, partes in enumerate(perfiles):
        P = alturas(partes)
        exigir(len(P) == D, 'masa')
        if anterior is not None:
            exigir(all(r <= s+A for s,r in zip(anterior,P)), 'transición', j)
        G.update((x,y,z) for z,h in enumerate(P)
                 for y in range(h+(d-1-j)*A) for x in range(j*A,(j+1)*A))
        anterior = P
    exigir(all(y < anterior[z] for x,y,z in gt), 'cara')
    controlar(G, pesos | dict.fromkeys(Q,A), real)
    exigir(all(y+z <= D+d*A-A-1 for x,y,z in G), 'invariante de salida')
    tot[nombre] += 1
    tot['monomios'] += len(G)
    tot['bases'] += len(gt)


def dos_pesos(k, a,b,A, r, tot, separar=False):
    T = list(range(2*k))
    pesos = dict(enumerate([a]*k+[b]*k))
    cantidad = list(r)
    P = list(range(2*k+len(r)+int(separar)))
    cupos = [0,0]
    if separar:
        L = [T[:k], T[k:]] + [(j,k+(j+i)%k,2*k+i)
                              for i,h in enumerate(r) for j in range(h)]
        L = completar(P,L)
        gt = {(x,y,z) for x in range(k*b) for z in range(k*a)
              for y in range((k-1-x//b)*b+(k-1-z//a)*a)}
    else:
        L = armar(T, P[len(T):], r, cupos)
    perfiles = []
    for h in sorted(equilibrar(cantidad),reverse=True):
        i,j = [min(v,(k-h)//2) for v in cupos]
        cupos[0] -= i
        cupos[1] -= j
        partes = [[a,a]]*i+[[a]]*(k-h-2*i)+[[a,b]]*h+[[b]]*(k-h-2*j)+[[b,b]]*j
        perfiles.append(list(map(sum,partes)))
    exigir(not any(cupos), 'pares sin colocar')
    final = [p for g in partes for p in g]
    if separar:
        perfiles.append(final)
    else:
        gt = uniforme(final)
    probar('dos rectas' if separar else 'dos pesos', pesos,A,L,perfiles,gt,tot,separar)


def varios(v,A,tot,separar):
    # Un ciclo de longitud seis seguido por un camino en un grupo distinto.
    pesos = dict(enumerate(v))
    inicio = min(range(6), key=pesos.get)
    ciclo = [(inicio+j)%6 for j in range(6)]
    grupos = [ciclo, [1,4,0,3,5,2]]
    perfiles = []
    L = []
    for g,seq in enumerate(grupos):
        for paso in [1,0]:
            indices = seq[paso:]+seq[:paso] if not g else seq
            if g:
                partes = [[indices[0]]]+[indices[1:3],indices[3:5]]+[[indices[-1]]] if paso else [indices[j:j+2] for j in range(0,6,2)]
            else:
                partes = [indices[j:j+2] for j in range(0,6,2)]
            L.extend(tuple(b)+(6+len(perfiles),) for b in partes if len(b)==2)
            perfiles.append([sum(pesos[p] for p in b) for b in partes])
        if not g or separar:
            perfiles.append([pesos[p] for p in seq])
    L = completar(list(range(6+len(perfiles))),L)
    if separar:
        gt = {(z,x,y) for x,y,z in uniforme(sorted(v,reverse=True))}
    else:
        gt = uniforme([pesos[p] for p in grupos[1]])
    probar('ciclo y camino con separación' if separar else 'ciclo y camino sin separación final',
           pesos,A,L,perfiles,gt,tot,separar)


def intervalos(a,b,c,A,tot):
    # Tres intervalos, el primero colineal y el último monocromo con una terna interna.
    palabra = [a,b,c,b,c,a]+[b]*4
    pesos = dict(enumerate(palabra))
    L = completar(list(range(11)), [(0,1,2), (6,7,8), (2,3,10), (4,5,10), (8,9,10)])
    final = [a,b,b+c,c+a,b,b,2*b]
    gt = uniforme(palabra)
    for l,r in [(0,3),(6,10)]:
        pref = sum(palabra[:l])
        suf = sum(palabra[r:])
        base = set() if l==0 else pieza(set(range(l,r)),L,b)
        borrar = {(x,y+suf,z+pref) for x,y,z in uniforme(palabra[l:r])}
        exigir(borrar <= gt, 'borrado')
        gt.difference_update(borrar)
        gt.update((x,y+suf,z+pref) for x,y,z in base)
    probar('intervalos',pesos,A,L,[final],gt,tot)


if __name__ == '__main__':
    alarm(90)
    tot = Counter()
    for a,b,A in [(2,3,4),(3,4,5),(4,5,7)]:
        for r in [[5,5,5,5,5],[5,0,4],[5,1,0,0]]:
            dos_pesos(5,a,b,A,r,tot)
        for r in [[5,5,5],[5,1,1]]:
            dos_pesos(5,a,b,A,r,tot,True)
        intervalos(a,b,1,A,tot)
    for v in [[1,2,3,4,5,6],[6,4,5,4,3,2],[2,5,3,1,6,4]]:
        for sep in (False,True):
            varios(v,7,tot,sep)
    print(dict(tot))
