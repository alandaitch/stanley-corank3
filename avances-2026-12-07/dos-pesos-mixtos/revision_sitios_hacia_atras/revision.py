"""Revisión independiente SHATX1–2. Python 3.10 con aserciones."""
from collections import Counter
from itertools import combinations, accumulate
from random import Random

R = Random(197392)
tot = Counter()


def add_product(C,weight,X,sgn):
    for i in range(8):
        C[weight+sum(x for j,x in enumerate(X) if i>>j&1)] += (-1)**i.bit_count()*sgn


def check_serie(S,M,L):
    D = sum(M)
    U = Counter()
    # Descomposición de la unión por bandas de x con y creciente y techo z.
    a = 0
    for b in sorted({x for x,y,z in S}):
        c = h = 0
        for d,e in sorted({(y,z) for x,y,z in S if x>=b},reverse=True):
            if e>h:
                add_product(U,a+h,(b-a,d,e-h),1)
                h = e
        a = b
    # Rectas completas de la restricción, incluidas las de longitud dos.
    V = list(L)
    for i,j in combinations(range(len(M)),2):
        if not any(i in H and j in H for H in V):
            V.append({i,j})
    H = Counter({0:1})
    for A in V:
        H[D-sum(M[i] for i in A)] -= 1
    for i,w in enumerate(M):
        H[D-w] += sum(i in A for A in V)-1
    H[D] -= 1-len(M)+sum(len(A)-1 for A in V)
    assert U == H
    assert all(min(s)>0 and sum(s)==D for s in S)
    tot['sitios'] += len(S)
    tot['numeradores'] += 1


def construir(B,w,color,E,modo):
    n,m = len(B),len(w)
    F = [dict() for _ in w]
    for i,t in E:
        j = color[i]
        assert j not in F[t] and B[j]==B[E[i,t]]
        F[t][j] = i
    # Las listas de izquierda y derecha de cada sitio son conjuntos.
    grupos = [{i for i,j in enumerate(color) if j==k} for k in range(n)]
    laterales = []
    for k,H in enumerate(grupos):
        A = {i for i in H if i!=F[-1].get(k)}
        P = {i for i in A if R.randrange(2)}
        laterales.append([P,A-P])
    palabras = []
    for t in reversed(range(m)):
        arcos = []
        for k,(P,U) in enumerate(laterales):
            i = F[t].get(k)
            A = set() if i is None else {i}
            assert P|A|U == {v for v in grupos[k] if v<t}
            assert not (P&U or A&P or A&U)
            arcos += [w[v] for v in R.sample(sorted(P),len(P))]
            arcos.append(B[k]+sum(w[v] for v in A))
            arcos += [w[v] for v in R.sample(sorted(U),len(U))]
        # Comparar el multiconjunto efectivo con los rayos reales.
        partes = [B]+[w[:t]]
        rayos = Counter(B+w[:t])
        for (i,j),u in E.items():
            if j==t:
                rayos[B[u]] -= 1
                rayos[w[i]] -= 1
                rayos[B[u]+w[i]] += 1
        assert rayos==Counter(arcos)
        palabras.append([0]+list(accumulate(arcos)))
        if not t:
            break
        g = t-1
        k = color[g]
        for j,H in enumerate(laterales):
            h = F[t].get(j)
            f = F[g].get(j)
            signo = int(j>k)
            if j==k:
                if h==g:
                    signo = R.randrange(2)
                    tot['entradas activas'] += 1
                else:
                    signo = int(g in H[0])
            if h!=f and h is not None and h!=g:
                H[1-signo].add(h)
                tot['suelto a activo'] += 1
            for A in H:
                A.discard(g)
                A.discard(f)
    palabras.reverse()
    assert palabras[0]==[0]+list(accumulate(B))
    for i,(A,U) in enumerate(zip(palabras,palabras[1:])):
        for a in A:
            assert any(a<=x<=a+w[i] for x in U)
            tot['ventanas'] += 1
    # Construcción de los sitios en los tres núcleos.
    L = []
    T = palabras[0]
    if modo=='uniforme':
        S = [(x,y-x,T[-1]-y) for x,y in combinations(T[1:-1],2)]
    elif modo=='recta':
        S = []
        L = [set(range(n))] if n>=3 else []
    else:
        S = [(x,T[-2]-x,B[-1]) for x in T[1:-2]]
        L = [set(range(n-1))] if n>=4 else []
    for i,P in enumerate(palabras):
        assert all(any(x<=b and y<=P[-1]-b for b in P[1:-1]) for x,y,z in S)
        S = [(x,y,z+w[i]) for x,y,z in S]
        S += [(x,P[-1]-x,w[i]) for x in P[1:-1]]
        L += [{u,n+j,n+i} for (j,h),u in E.items() if h==i]
        check_serie(S,B+w[:i+1],L)
    tot[modo] += 1
    tot['pesos distintos en T'] += len(set(B))>1
    tot['último libre menor'] += len(w)>1 and w[-1]<w[-2]
    tot['instancias'] += 1


def caso(n,m,g):
    B = [R.randint(1,6) for _ in range(n)] if g else [R.randint(1,10)]*n
    w = sorted(R.randint(1,12) for _ in range(m-1))+[R.randint(1,12)]
    C = [R.randrange(n) for _ in range(m-1)]
    E = {}
    for i,j in R.sample(list(combinations(range(m),2)),m*(m-1)//2):
        if any(z==j and C[x]==C[i] for x,z in E):
            continue
        L = [k for k in range(n) if B[k]==B[C[i]] and
             not any(E[x,z]==k and ({x,z}&{i,j}) for x,z in E)]
        if L and R.random()<0.8:
            E[i,j] = R.choice(L)
    construir(B,w,C,E,R.choice(['uniforme','recta','exterior']))


if __name__=='__main__':
    for n in range(1,7):
        for m in range(1,10):
            for g in range(10):
                caso(n,m,g%2)
    for m in (4,6,8,10):
        E = {(i,i+1):i%2 for i in range(m-1)}
        E[0,m-1] = 1
        construir([7]*3,list(range(1,m))+[1],list(range(m-2))+[1] if m==4 else
                  [0]*(m-2)+[1],E,'recta')
    for k in sorted(tot):
        print(k,tot[k])
