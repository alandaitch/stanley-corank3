"""Controles CPCOX1–3. Python 3.12 con aserciones activas."""
from collections import Counter
from itertools import product, combinations, permutations
from math import inf
from random import Random


def cajas(F,a,w):
    for T,Q in F:
        yield tuple(T.count(i)*a+sum(b for b,j in zip(w,Q) if j==i) for i in range(3))


def contiene(x,F):
    return any(all(a<=b for a,b in zip(x,P)) for P in F)


def A(F):
    for p in range(2):
        for a,b in product(range(1,3),range(1,7)):
            w = [b,b]
            w[p] = 0
            U = [list(cajas([P for P in F if P[1][p]==i],a,w)) for i in range(3)]
            for i,j in combinations(range(3),2):
                for x,y in product(U[i],U[j]):
                    z = tuple(min(x[k] if i!=k else inf,y[k] if j!=k else inf) for k in range(3))
                    if min(z)>0 and not (contiene(z,U[i]) and contiene(z,U[j])):
                        return False
    return True


def numerador(G):
    K = Counter()
    for j in range(1,len(G)+1):
        for I in combinations(G,j):
            d = [min(v) for v in zip(*I)]
            for b in product((0,1),repeat=3):
                h = sum(u for u,x in zip(d,b) if x)
                if h!=inf:
                    K[h] += (-1)**(j-1+sum(b))
    return K


def B(F,L):
    for S in product((0,inf),repeat=2):
        K = numerador(list(cajas(F,1,S)))
        W = {j+2 for j in range(2) if S[j]}
        for U in (set(),{0},{1},{0,1}):
            V = U|W
            if len(V)<3 or V<=L:
                continue
            for e in product((0,1),repeat=len(U)):
                K[2-len(U)+sum(e)] -= (-1)**sum(e)
        if any(K.values()):
            return False
    return True


def compatible(P,Q):
    for t in permutations(Q[0]):
        for r in permutations(range(3)):
            if all(r[i]<=r[j] for i,j in zip(P[0]+P[1],t+Q[1])):
                return True
    return False


def esperado(w,L):
    n = sum(w)
    K = Counter({0:1})
    usos = Counter()
    R = L+[set(t) for t in combinations(range(len(w)),2) if not any(set(t)<=X for X in L)]
    for X in R:
        K[n-sum(w[i] for i in X)] -= 1
        usos.update(X)
    for i,f in usos.items():
        K[n-w[i]] += f-1
    K[n] = -sum(K.values())
    return K


def ensayo1():
    perfiles = sorted({(tuple(sorted(T)),Q) for T,Q in product(product(range(3),repeat=2),repeat=2)
                       if len(set(T+Q))==3})
    def muestras(F,L):
        for a,b,c in product(range(1,4),(1,2,5,7,31),(1,3,8,11,49)):
            K = numerador(list(cajas(F,a,[b,c])))
            if K!=esperado([a,a,b,c],[L] if L else []):
                return False
        return True

    datos = Counter()
    for L in [set()]+[set(t) for t in combinations(range(4),3)]:
        for F in combinations(perfiles,2 if L else 3):
            datos["familias"] += 1
            vale = A(F) and B(F,L)
            assert vale==muestras(F,L)
            if vale:
                datos["válidas"] += 1
                for P,Q in combinations(F,2):
                    assert compatible(P,Q)
                    datos["pares"] += 1
    print("CPCOX1–2",sorted(datos.items()))


def por_barrido(P):
    K = Counter()
    t = 0
    for z in sorted({c for _,_,c in P}):
        h = 0
        for x,y in sorted(((a,b) for a,b,c in P if c>=z),reverse=True):
            if y>h:
                for b,signo in ((t,1),(z,-1)):
                    K[b+h] += signo
                    K[b+h+x] -= signo
                    K[b+y] -= signo
                    K[b+y+x] += signo
                h = y
        t = z
    return K


def ensayo3():
    rng = Random(282)
    datos = Counter()
    for m in range(2,7):
        n = max(m if m%2 else m-1,2)
        for fines in product(*(range(i,m) for i in range(m))):
            colores = m if m%2 else m-1
            L = [set(range(n))]
            for i in range(m):
                for j in range(i+1,fines[i]+1):
                    t = (i+j)%colores if j<colores else 2*i%colores
                    assert all(not {n+i,t}<=R and not {n+j,t}<=R for R in L)
                    L.append({n+i,n+j,t})
            F = []
            for j in range(m):
                # Posiciones fijas para las letras anteriores y las n plazas anónimas.
                bloques = []
                for i in range(n):
                    if i<j and fines[i]<j:
                        bloques.append(({i},0))
                    bloques.append(({i} if i<j<=fines[i] else set(),1))
                for u in range(1,len(bloques)):
                    R = set.union(*(x for x,b in bloques[:u]))
                    b = sum(b for x,b in bloques[:u])
                    Q = tuple(2 if i>=j else int(i not in R) for i in range(m))
                    F.append(((0,)*b+(1,)*(n-b),Q))
            datos["grafos"] += 1
            for a,w in [(1,[1]*m),(2,[2*(n+1)*(1<<i) for i in range(m)]),
                        (7,[rng.randint(1,80) for _ in range(m)])]:
                P = list(cajas(F,a,w))
                assert len(set(P))==len(P)
                assert por_barrido(P)==esperado([a]*n+w,L)
                datos["series"] += 1
                datos["sitios"] += len(P)
    print("CPCOX3",sorted(datos.items()))


def cortes(w,n,B):
    partes = [u+2*int(i in B) for i,u in enumerate(w)]+[2]*(n-len(B))
    for v in sorted(set(permutations(partes))):
        yield {sum(v[:i]) for i in range(1,len(v))}


def transiciones():
    datos = Counter()
    for j in range(1,5):
        n = 2
        w = [2*(n+1)*(1<<i) for i in range(j)]
        A = {p:list(cortes(w,n,p)) for k in range(3) for p in combinations(range(j),k)}
        B = {p:list(cortes(w+[1],n,p)) for k in range(3) for p in combinations(range(j+1),k)}
        for I,J in product(A,B):
            posibles = {frozenset(t) for t in A[I]}
            buenos = any(any(x<={t-t%2 for t in y} for x in posibles) for y in B[J])
            assert buenos==(set(J)-{j}<=set(I))
            datos["posibles" if buenos else "imposibles"] += 1
    print("Transiciones",sorted(datos.items()))



def uniforme(r,n):
    """Candidatas con dos letras de peso libre y una composición inicial por sitio."""
    familias = {}
    ordenados = sorted({tuple(sorted(a)) for a in product(range(r),repeat=n)})
    for T in ordenados:
        for Q in product(range(r),repeat=2):
            v = tuple((T+Q).count(i) for i in range(r))
            if min(v):
                familias.setdefault(v,[]).append((T,Q))

    def pasa_A(F):
        for a,b in product((1,2),range(1,2*n+3)):
            for p in (0,1):
                W = []
                for T,Q in F:
                    W.append(tuple(a*T.count(i)+b*(Q[1-p]==i) for i in range(r)))
                for i,j in combinations(range(len(F)),2):
                    x,y = F[i][1][p],F[j][1][p]
                    if x==y:
                        continue
                    K = tuple(W[j][t] if t==x else W[i][t] if t==y else min(W[i][t],W[j][t])
                              for t in range(r))
                    if not all(contiene(K,(v for P,v in zip(F,W) if P[1][p]==u)) for u in (x,y)):
                        return False
        return True

    datos = Counter()
    for F in product(*familias.values()):
        datos["candidatas"] += 1
        if pasa_A(F):
            datos["válidas"] += 1
            for a,b in product((0,1),repeat=2):
                V = set()
                for T,Q in F:
                    z = tuple(T.count(i)+a*(Q[0]==i)+b*(Q[1]==i) for i in range(r))
                    if min(z):
                        V.add(z)
                assert V=={c for c in product(range(1,n+3),repeat=r) if sum(c)==n+a+b}
    print("CPCOX4",r,n,sorted(datos.items()))

if __name__=='__main__':
    ensayo1()
    ensayo3()
    transiciones()
    uniforme(4,3)
    uniforme(3,2)
