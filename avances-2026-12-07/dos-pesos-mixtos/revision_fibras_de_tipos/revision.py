"""Revisión de FTUPX1–2 sobre configuraciones etiquetadas. Python 3.12."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from runpy import run_path

controles = run_path(str(Path(__file__).resolve().parents[1]/'revision_tipos_por_restriccion'/'revision.py'))
familias = controles['familias']
regla3 = controles['regla3']


def altura(E,L):
    return 1-len(E)+sum(max(len(A & E)-1,0) for A in L)


def geometrias(E,T):
    todos = set()
    for i in range(1<<len(T)):
        B = [t for k,t in enumerate(T) if (i>>k)&1]
        if not B:
            continue
        L = set()
        for p in combinations(E,2):
            A = frozenset(p).union(*(t for t in T if set(p)<=t and t not in B))
            L.add(A)
        if any(len(x&y)>1 for x,y in combinations(L,2)):
            continue
        assert len(L)>=3
        assert i not in todos
        todos.add(i)
        f = tuple(sum(p in A for A in L) for p in E)
        h = altura(E,L)
        assert all(h-altura(E-{p},L)==f[p]-1 for p in E)
        yield i,f,h


def quitar(F,p):
    d = defaultdict(set)
    for P in F:
        d[P[:p]+P[p+1:]].add(P[p])
    usadas = 0
    dos = tres = unica = 0
    faltan = set()
    for U,V in d.items():
        if len(set(U))==2:
            assert V==set(range(3))-set(U)
            faltan.update(V)
            unica += 1
        else:
            usadas += 1
            dos += int(len(V)==2)
            tres += int(len(V)==3)
    assert len(faltan)<=1 and tres<=1 and not (tres and unica)
    assert len(F)-usadas==unica+dos+2*tres
    tipo = "bicolor" if unica else "triple" if tres else "restantes"
    return usadas,tipo


def control(n):
    E = frozenset(range(n))
    T = [frozenset(p) for p in combinations(E,3)]
    G = list(geometrias(E,T))
    datos = Counter()
    for F in familias(n):
        B = sum(1<<j for j,t in enumerate(T) if any(len({P[i] for i in t})==3 for P in F))
        borra = [quitar(F,p) for p in E]
        cierra = regla3(F)
        for mask,f,h in G:
            if B&~mask:
                continue
            datos["pares"] += 1
            deficit = h-len(F)
            assert deficit>=0 and (not deficit)==(cierra and mask==B)
            datos["óptimos"] += int(not deficit)
            for p,(s,tipo) in enumerate(borra):
                datos[tipo] += 1
                assert 0<=h-(f[p]-1)-s<=deficit
                if len(F)-s==f[p]-1:
                    datos["igualdades"] += 1
    print(n,len(G),sorted(datos.items()))


if __name__=='__main__':
    for n in range(3,6):
        control(n)
