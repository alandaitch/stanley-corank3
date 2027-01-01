"""Sitios en sentido inverso. Python 3.12 con aserciones activas."""
from collections import Counter
from itertools import combinations, permutations, product
from random import Random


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


def filas(B,w,F,c,rng,d):
    n,m = len(B),len(w)
    lado = {}
    R = {}
    for t in reversed(range(m)):
        activos = {c[i]:i for i in F[t]}
        assert len(activos)==len(F[t])
        if t==m-1:
            lado = {i:rng.randrange(2) for i in range(t) if i not in F[t]}
        partes = []
        for j in range(n):
            grupos = [[],[]]
            for i,u in lado.items():
                if c[i]==j:
                    grupos[u].append(w[i])
            for v in grupos:
                rng.shuffle(v)
            b = w[activos[j]] if j in activos else 0
            partes.extend(grupos[0]+[B[j]+b]+grupos[1])
        real = B.copy()
        for i in F[t]:
            real.remove(B[F[t][i]])
        real += [w[i]+(B[F[t][i]] if i in F[t] else 0) for i in range(t)]
        assert sorted(partes)==sorted(real)
        R[t] = [sum(partes[:i]) for i in range(len(partes)+1)]
        if t<m-1:
            for x in R[t]:
                assert any(x<=y<=x+w[t] for y in R[t+1])
                d["ventanas"] += 1
        if t:
            g = t-1
            nuevo = {}
            for i in range(g):
                if i in F[g]:
                    continue
                if i in lado:
                    nuevo[i] = lado[i]
                else:
                    assert i in F[t]
                    if c[i]!=c[g]:
                        nuevo[i] = int(c[i]<c[g])
                    else:
                        nuevo[i] = lado.get(g,rng.randrange(2))
            lado = nuevo
    return R


def control(B,w,F,c,col,rng,d):
    n,m = len(B),len(w)
    assert sorted(w[:-1])==w[:-1]
    assert len(F)==m and len(c)==m-1
    lineas = [set(range(n))] if col and n>=3 else []
    for t in range(m):
        for i,j in F[t].items():
            assert 0<=i<t and 0<=j<n and B[j]==B[c[i]]
            lineas.append({j,n+i,n+t})
    assert all(len(u&v)<2 for u,v in combinations(lineas,2))
    assert n+m>max([2]+[len(l) for l in lineas])

    R = filas(B,w,F,c,rng,d)
    P = []
    if not col:
        for x,y in combinations(R[0][1:-1],2):
            P.append((x,sum(B)-y,y-x+sum(w)))
    for t in range(m):
        P.extend((x,R[t][-1]-x,sum(w[t:])) for x in R[t][1:-1])
    assert len(set(P))==len(P)
    assert all(min(u)>0 and sum(u)==sum(B)+sum(w) for u in P)
    assert por_barrido(P)==esperado(B+w,lineas)
    d["series"] += 1
    d["cajas"] += len(P)


def grafos(rng):
    d = Counter()
    m = 5
    for grafo in product((0,1),repeat=10):
        F = [{} for _ in range(m)]
        for (i,j),a in zip(combinations(range(m),2),grafo):
            if a:
                F[j][i] = (i+j)%m
        for col in (False,True):
            c = rng.sample(range(m),m-1)
            w = sorted(rng.choices(range(1,8),k=m-1))+[1]
            control([30]*m,w,F,c,col,rng,d)
    print("Grafos de cinco centros",sorted(d.items()))


def ciclos(rng):
    d = Counter()
    for m in (4,6,8):
        for v in permutations(range(1,m)):
            if v[0]>v[-1]:
                continue
            u = [0]+list(v)+[0]
            F = [{} for _ in range(m)]
            for j in range(m):
                x,y = sorted(u[j:j+2])
                F[y][x] = j%2
            c = []
            for i in range(m-1):
                posibles = set(range(3))
                for f in F:
                    if i in f:
                        posibles -= {c[h] for h in f if h<i}
                c.append(rng.choice(sorted(posibles)))
            w = sorted(rng.choices(range(1,20),k=m-1))+[rng.randint(1,101)]
            control([rng.choice((1,11,41))]*3,w,F,c,True,rng,d)
    print("Ciclos sobre tres marcas",sorted(d.items()))


def arboles(rng):
    d = Counter()
    m = 7
    for padres in product(*(range(i+1,m) for i in range(m-1))):
        F = [{} for _ in range(m)]
        for i,t in enumerate(padres):
            F[t][i] = i
        for col in (False,True):
            B = rng.sample(range(1,201),m-1)
            w = sorted(rng.choices(range(1,60),k=m-1))+[1]
            control(B,w,F,list(range(m-1)),col,rng,d)
    print("Árboles con marcas de pesos distintos",sorted(d.items()))


def una_marca(rng):
    d = Counter()
    m = 8
    for u in range(1,5):
        F = [{} for _ in range(m)]
        for i in range(u):
            F[i+u][i] = 0
        for b in (1,50,300):
            control([b],[1,2,2,2,4,6,9,3],F,[0]*(m-1),True,rng,d)
    print("Una marca",sorted(d.items()))


if __name__=="__main__":
    generador = Random(571)
    grafos(generador)
    ciclos(generador)
    arboles(generador)
    una_marca(generador)
