"""Construye y verifica pilas para dos excepciones. Ningún humano revisó este texto."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
import signal
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'avances-2026-12-05' / 'un-eje'))
from verificar import Geo
from gp5_4_ag_lib import full_check_3axis


def construir(g, a):
    X,Y,*W = g.R
    w = a[W[0]]
    r = len(W)
    assert all(a[p] == w for p in W)
    if abs(a[X]-w) > abs(a[Y]-w):
        X,Y = Y,X
    x,y = a[X],a[Y]
    inv = x < w
    cadenas = [[],[]]
    datos = {}
    for q in g.L:
        rayos = g.classes(set(g.R) | {q}, q)
        reservado = next(c for c in rayos if Y in c)
        otros = [c for c in rayos if Y not in c]
        pares = [c for c in otros if len(c) == 2 and X not in c]
        sueltos = [c for c in otros if len(c) == 1 and X not in c]
        especial = [c for c in otros if X in c]
        categoria = 2 if not especial else (1 if len(especial[0]) == 2 else 3)
        perfil = (sum(len(c)==2 for c in otros), categoria)
        cadenas[len(reservado)-1].append((perfil,q))
        datos[q] = reservado, pares, sueltos, especial
    A,B = [sorted(cadena) for cadena in cadenas]
    F = bool(B and B[-1][0][1]==2)
    t = next((2*p for (p,c),_ in B if c == 2), 0)
    if F:
        U = W + [X,Y]
    else:
        U = W[:t] + [Y] + W[t:] + [X]
    if inv:
        U.reverse()
        W = W[::-1]
    if not inv:
        V = [X,Y] + W
    elif F:
        V = W + [X,Y]
    elif t and y >= w:
        V = [X] + W + [Y]
    else:
        V = [X,W[-1],Y] + W[:-1]
    etapas = []
    vivos = set(g.L)
    for normal, cadena in enumerate([A,B]):
        for perfil,q in cadena:
            vivos.remove(q)
            reservado,pares,sueltos,especial = datos[q]
            fila = pares + (sueltos+especial if perfil == cadena[-1][0] else especial+sueltos)
            if F:
                fila.append(reservado)
            else:
                bordes = [0]
                for c in fila:
                    bordes.append(bordes[-1]+len(c))
                fila.insert(bordes.index(t), reservado)
            if inv:
                fila.reverse()
            if vivos:
                fila.append(frozenset(vivos))
            etapas.append((q, normal, (1-normal,2), fila))
    for i,p in enumerate(U[:-2]):
        fila = [frozenset([v]) for v in V if v in U[i+1:]]
        etapas.append((p,2,(1,0),fila))
    return etapas, ('F' if F else ('T+' if t else 'T0'), inv, y>=w)


def cortes(a, row):
    z = 0
    for c in row[:-1]:
        z += sum(a[p] for p in c)
        yield z


def comprobar_paredes(a, etapas):
    # Cada bloque posterior, con los desplazamientos anteriores al bloque,
    # tiene que caber en la escalera que se antepone.
    for i,(_,e,(f,g),fila) in enumerate(etapas):
        M = sum(a[x] for c in fila for x in c)
        K = list(cortes(a,fila))
        corrimiento = [0,0,0]
        for q,j,(u,v),row in etapas[i+1:]:
            N = sum(a[x] for c in row for x in c)
            for l in cortes(a,row):
                ancho = corrimiento[:]
                ancho[j] += a[q]
                ancho[u] += N-l
                ancho[v] += l
                assert any(ancho[f]<=M-k and ancho[g]<=k for k in K), (a,etapas,i,q,l,ancho,K)
            if j == e:
                break
            corrimiento[j] += a[q]


def prueba():
    rng = Random(7951)
    casos = Counter()
    completos = 0
    for i in range(1350):
        k = rng.randint(3,10)
        pares = list(combinations(range(k),2))
        rng.shuffle(pares)
        grupos = []
        for e in pares:
            if i%4==0 and e==(0,1):
                continue
            if i%3 == 1 and rng.random() < .4:
                continue
            compatibles = [f for f in grupos if all(set(e).isdisjoint(h) for h in f)]
            if compatibles and rng.random()<.88:
                rng.choice(compatibles).append(e)
            else:
                grupos.append([e])
        g = Geo(k,grupos,max(2-len(grupos),rng.randrange(3)))
        w,x,y = [rng.randint(1,7) for _ in range(3)]
        h = max(1,min(abs(w-x),abs(w-y)))
        a = {v:w for v in g.R}
        a['r0'],a['r1'] = x,y
        for u in g.L:
            a[u] = 1 if u.startswith('f') else h+rng.randrange(2)
        etapas,caso = construir(g,a)
        comprobar_paredes(a,etapas)
        ok,msg = full_check_3axis(g,a,etapas)
        assert ok,msg
        completos += 1
        casos[caso] += 1
    print(casos)
    print(sum(casos.values()),'pilas y',completos,'ideales completos')


if __name__ == '__main__':
    signal.alarm(145)
    prueba()
