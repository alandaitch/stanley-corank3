"""Control independiente de los dos cuartetos binarios. Python 3.12."""
from itertools import combinations, permutations, accumulate, product
from collections import Counter
from random import Random
from bisect import bisect_left


def masa(G,w):
    return sum(w[u] for u in G)


def pares(h,A):
    return [(x,x^h) for x in sorted(A) if x<(x^h)]


def cortes(M,w):
    return list(accumulate(masa(g,w) for g in M))


def filas(O,w):
    p,q,r,s = O[:4]
    A = set(O)
    plano = p^q^r^s==0
    R = A-{p,q,r,s} if plano else {q,r,s,q^r^s}
    L = A-R
    assert len(L)==len(R)==4 and p in L
    a,b,c,d = [x for x in reversed(O) if x in R]
    assert plano or [a,b,c,d]==[q^r^s,s,r,q]
    izq = [x^p^d for x in (a,b,c,d)]
    assert set(izq)==L and izq[-1]==p
    I = [izq[0]^x for x in (a,b,c,d)]
    K = set(range(1,8))-set(I)
    assert K=={x^y for x,y in combinations(R,2)}
    M = {h:[(x,x^h) for x in izq] for h in I}
    amplitude = w[p]-w[O[-1]]
    eps = w[izq[2]]-w[izq[1]]
    assert abs(eps)+w[c]-w[b]<=amplitude
    F = w[d]-w[a]
    rama = 0 if abs(eps)>F else (2 if eps>=0 else 1)
    if rama:
        bloques = M[I[rama]]
        bloques[1],bloques[2] = bloques[2],bloques[1]
    C = [x for x in O if (x in L)==(q in L)]
    D = [x for x in O if x not in C]
    j1 = C[0]^C[1]
    def desvio(h):
        return max(masa(t,w) for t in pares(h,D))
    j3 = max(sorted(K-{j1}),key=desvio)
    j2, = K-{j1,j3}
    J = [j1,j2,j3]
    for j,h in enumerate(J):
        dc = sorted(pares(h,D),key=lambda t:masa(t,w),reverse=j>=1)
        cc = sorted(pares(h,C),key=lambda t:(masa(t,w),q in t),reverse=j==2)
        M[h] = (dc+cc)[::-1]
    for h in I+J:
        assert len(M[h])==4 and {u for t in M[h] for u in t}==A
        assert all(x^y==h for x,y in M[h])
    assert p in M[I[0]][-1] and q in M[J[0]][0]
    cotas = {}
    for grupo,signo in ((I,1),(J,-1)):
        for h,k in zip(grupo,grupo[1:]):
            saltos = [signo*(y-x) for x,y in zip(cortes(M[h],w),cortes(M[k],w))]
            assert 0<=min(saltos)<=max(saltos)<=amplitude and saltos[-1]==0
            cotas[h] = max(saltos)
    assert len(cotas)==5
    return I,J,M,cotas,(plano,rama)


def ordenes():
    # Normalizar primero la traslación y después una base de diferencias.
    for S in permutations([13,14,15]):
        yield (8,9,10,11,12)+S
    for S in permutations([11,13,14,15]):
        yield (8,9,10,12)+S


def probar_filas():
    c = Counter()
    for O in ordenes():
        for dif in product((0,1,3),repeat=7):
            w = dict(zip(O,list(accumulate(dif,initial=1))[::-1]))
            c[filas(O,w)[-1]] += 1
    print('Listas con 30 órdenes normalizados y 2187 vectores de saltos',sum(c.values()))
    print('Frecuencias por caso y fila intercambiada',sorted(c.items()))


def proyeccion(R,ejes,lista):
    C = list(accumulate(lista))
    for p in R:
        i,j = (p[e] for e in ejes)
        assert i<=C[-1] and j<=C[-1]-C[bisect_left(C,i)]


def base(O,w,M,N):
    p,q = O[:2]
    assert p in M[-1] and q in N[0]
    borrar = [q]+[x for t in N for x in t if x not in (p,q)]
    orden = []
    paso = False
    for t in M:
        if q in t:
            orden.extend(x for x in t if x!=q)
            paso = True
        else:
            orden.extend(sorted(t,key=lambda x:(w[x],x==p),reverse=not paso))
    assert orden[-1]==p
    R = set()
    D = masa(O,w)
    x = 0
    for v in borrar[:-1]:
        x += w[v]
        if v!=q:
            orden.remove(v)
        for z in list(accumulate(w[u] for u in orden))[:-1]:
            R.add((x,D-z-x,z))
    proyeccion(R,(2,1),[masa(t,w) for t in M])
    proyeccion(R,(0,2),[masa(t,w) for t in N])
    return R


def insertar(O,w,I,J,M):
    D = masa(O,w)
    R = base(O,w,M[I[0]],M[J[0]])
    viejo = 0
    for h in I+J:
        b = w[h]
        lista = [masa(t,w) for t in M[h]]
        if h in I:
            fila = lista+([viejo] if viejo else [])
            proyeccion(R,(2,1),fila)
            R = {(x+b,y,z) for x,y,z in R}
            R.update((b,D+viejo-z,z) for z in list(accumulate(fila))[:-1])
        else:
            fila = [viejo]+lista
            proyeccion(R,(0,2),fila)
            R = {(x,y+b,z) for x,y,z in R}
            R.update((x,b,D+viejo-x) for x in list(accumulate(fila))[:-1])
        viejo += b
    assert max(z for x,y,z in R)==D
    U = [w[v] for v in I[::-1]+J]
    assert {(x,y) for x,y,z in R if z==D}=={(c,viejo-c) for c in list(accumulate(U))[:-1]}
    return R


def fano(w):
    P,Q = sorted(range(1,8),key=lambda i:-w[i])[:2]
    E = P^Q
    O = sorted(set(range(1,8))-{P,Q,E},key=lambda i:-w[i])
    a,b = O[:2]
    M = {h:sorted(pares(h,O),key=lambda t:(a in t)) for h in (Q,E)}
    M[E].reverse()
    M[P] = sorted(pares(P,O),key=lambda t:b not in t)
    assert 0<=cortes(M[E],w)[0]-cortes(M[Q],w)[0]<=w[Q]
    R = {(x,z,y) for x,y,z in insertar(O,w,[Q,E],[P],M)}
    assert min(z for x,y,z in R)>=w[P]
    serie(w,R,7)
    return R


def serie(w,R,m):
    n = masa(range(1,m+1),w)
    assert all(sum(p)==n and min(p)>0 for p in R)
    triples = [(i,j,i^j) for i,j in combinations(range(1,m+1),2) if i^j>j]
    assert len(triples)*6==m*(m-1)
    K = 1-m+2*len(triples)
    assert len(R)==K
    esperado = Counter({0:1,n:-K})
    for i in range(1,m+1):
        esperado[n-w[i]] += (m-3)//2
    for t in triples:
        esperado[n-masa(t,w)] -= 1
    # Alturas por unión de rectángulos en cada plano de x fijo.
    inc = [0]*(n+1)
    for x in range(1,max(p[0] for p in R)+1):
        z = 0
        for y,v in sorted(((y,z) for u,y,z in R if u>=x),reverse=True):
            if v<=z:
                continue
            # El tramo de niveles de z entre el máximo anterior y el nuevo mide y.
            for k in range(z,v):
                inc[x-1+k] += 1
                inc[x-1+k+y] -= 1
            z = v
    for _ in range(2):
        inc = [a-b for a,b in zip(inc,[0]+inc)]
    assert inc==[esperado[i] for i in range(n+1)]


def completos():
    rng = Random(427)
    cantidad = universales = 0
    for O in ordenes():
        for modo in range(8):
            pesos = sorted((rng.randint(1,19) for _ in O),reverse=True)
            if modo==0:
                pesos = [3]*8
            if modo==1:
                pesos = sorted(rng.sample(range(1,25),8),reverse=True)
            w = dict(zip(O,pesos))
            I,J,M,cotas,_ = filas(O,w)
            for h in range(1,8):
                w[h] = max(1,cotas[h]) if h in cotas else rng.randint(1,17)
            F = fano(w)
            if modo in (0,1):
                for U in permutations(range(1,8)):
                    proyeccion(F,(0,1),[w[i] for i in U])
                    universales += 1
            proyeccion(F,(0,1),[w[i] for i in I[::-1]+J])
            R = insertar(O,w,I,J,M)
            D = masa(O,w)
            R.update((x,y,z+D) for x,y,z in F)
            serie(w,R,15)
            cantidad += 1
    print('Fano y quince puntos. Ensayos por tamaño',cantidad)
    print('Proyecciones adicionales en los 7! órdenes',universales)


if __name__=='__main__':
    probar_filas()
    completos()
