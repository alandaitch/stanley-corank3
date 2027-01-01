"""Controles DSUPX. Python 3.12 con aserciones activas."""
from collections import Counter
from itertools import combinations, permutations
from math import lcm
from fibras_de_tipos import grafo
from tipos_por_restriccion import tres_reglas


def maximales(F,G):
    """Extensiones por índices crecientes. Se retienen incluso los candidatos de menor índice."""
    def paso(A,R,M):
        if not M:
            yield tuple(sorted(A))
        while R:
            i = R&-R
            R -= i
            j = i.bit_length()-1
            yield from paso(A+[F[j]],R&G[j],M&G[j])
    total = (1<<len(F))-1
    yield from paso([],total,total)


def mascara(S):
    return sum(1<<i for i in S)


def control(n,L,F,datos):
    E = range(n)
    T = list(combinations(E,3))
    P = list(combinations(E,2))
    todo = (1<<n)-1
    A = [mascara(Y) for Y in L]
    faltan = [t for t in T if all(len({p[i] for i in t})<3 for p in F)]
    perdidas = [mascara(t) for t in faltan]
    b = []
    defectos = []
    for S in range(1<<n):
        t = S.bit_count()
        h = (t-1)*(t-2)//2 if t>=3 else 0
        for C in A:
            m = (C&S).bit_count()
            if m>=3:
                h -= (m-1)*(m-2)//2
        listas = {tuple(x for i,x in enumerate(p) if S&(1<<i)) for p in F}
        b.append(sum(len(set(u))==3 for u in listas))
        defectos.append(h-b[-1])
    den = lcm(*range(1,n+1))
    cota = 0
    for i,j in P:
        x,y = 1<<i,1<<j
        linea = next((B for B in A if x&B and y&B),x|y)
        M = x|y
        for U in perdidas:
            if U&x and U&y:
                M |= U
        assert linea&M==linea
        cota += 2*den//linea.bit_count()-2*den//M.bit_count()
        S = todo^(x|y)
        while True:
            assert b[S|x|y]-b[S|x]-b[S|y]+b[S]<=int(S>0 and not S&M)
            z = defectos[S|x|y]-defectos[S|x]-defectos[S|y]+defectos[S]
            assert z>=int(not S&linea and bool(S&M))
            datos["pares y subconjuntos"] += 1
            if not S:
                break
            S = (S-1)&(todo^(x|y))
    assert defectos[-1]*den>=cota
    geometria = all(sum(set(t)<=set(H) for t in faltan) in (0,1,4) for H in combinations(E,4))
    cubierta = set(T)-set(faltan)
    assert (defectos[-1]*den==cota)==(not F or geometria and tres_reglas(F,n,cubierta))
    datos["igualdades"] += int(defectos[-1]*den==cota)
    datos["familias"] += 1
    return len(F),len(faltan)-len(L),cota,den


def prioridades():
    def opciones(B):
        soporte = {}
        for i,j,k in permutations(range(3)):
            soporte[B[i]] = {i}
            soporte[B[i]^B[j]] = {i,j}
            soporte[B[i]^B[j]^B[k]] = {0,1,2}
        for r in permutations(range(3)):
            yield tuple(next(x for x in r if x in soporte[e]) for e in range(1,8))
    return {tuple(sorted(opciones(B))) for B in permutations(range(1,8),3)
            if B[0]^B[1]^B[2]}


def ensayos():
    datos = Counter()
    for n in range(3,7):
        F = [tuple(int(i>=a)+int(i>=b) for i in range(n)) for a,b in combinations(range(1,n),2)]
        for m in range(1<<len(F)):
            G = tuple(P for j,P in enumerate(F) if m&(1<<j))
            control(n,[],G,datos)
    print("Uniformes",sorted(datos.items()))
    fano = sorted({tuple(sorted((i-1,j-1,(i^j)-1))) for i,j in combinations(range(1,8),2)})
    for k in (7,6):
        datos.clear()
        L = fano[:k]
        F = set(maximales(*grafo(7,L)))
        if k==7:
            assert F==prioridades() and len(F)==168
        K = Counter(control(7,L,G,datos) for G in sorted(F))
        print(k,"rectas",sorted(datos.items()))
        print("Cardinal, bases ausentes, numerador y denominador",sorted(K.items()))


if __name__=='__main__':
    ensayos()
