"""Controles independientes de los argumentos de la nota. Python 3.10+."""
from collections import Counter,defaultdict
from itertools import combinations,product
from math import factorial
from platform import python_version


def numerador(S):
    P=Counter()
    for n in range(1,len(S)+1):
        for U in combinations(S,n):
            X=tuple(map(min,zip(*U)))
            for j in range(4):
                for W in combinations(X,j):
                    P[sum(W)]+=(-1)**(1+n+j)
    return P


def familia(P,u,X):
    K=len(u)+1
    A=sum(u)
    b=A-X
    a=[P]+u
    assert P>max(u) and 0<b<u[0] and min(u)>0
    n=P+A+X
    L=[P+A]+[y+X for y in a]
    S=[(P,X,A)]+[(P+sum(u[:i]),A-sum(u[:i]),X) for i in range(1,K-1)]
    assert len(set(S))==K-1 and all(min(p)>0 and sum(p)==n for p in S)
    C=Counter({0:1,n:1-K})
    C.subtract(n-w for w in L)
    C.update(n-v for v in a+[X]*(K-1))
    assert C==numerador(S)
    w1,w2=sorted(L,reverse=True)[:2]
    assert w1-w2==b
    G=[]
    vidas=Counter()
    for z,t in [(A,X),(X,0)]:
        activos=[i for i,p in enumerate(S) if p[2]>=z]
        K0=sorted(i for i in activos if not any(i!=j and S[j][0]>=S[i][0]
                    and S[j][1]>=S[i][1] for j in activos))
        for i in K0:
            vidas[i]+=z-t
        M=n-z
        gaps=[M-x-y for x,y in zip([0]+[S[i][0] for i in K0],[S[i][1] for i in K0]+[0])]
        G.append(gaps)
    assert G==[[P,X],[P+b]+u]
    assert vidas[0]==A and all(vidas[i]==X for i in range(1,K-1))
    assert max(vidas.values())<w2
    pasos=[(P+A-X,X),(P+A-X-b,b),(A-b,b)]+[(y,X) for y in u]
    assert Counter(pasos)==Counter((v,t) for t,g in zip([b,X],G) for v in g)


def probar_familia():
    casos=0
    for K in range(5,10):
        for u0 in range(1,5):
            for t in range(1,4):
                u=[u0]+[t]*(K-2)
                for b in range(1,u0):
                    familia(8,u,sum(u)-b)
                    casos+=1
        c=factorial(K+1)*K**(K+1)+1
        familia(c**K,[c**(K-1)]+[c**i for i in range(K-2)],c**(K-2))
        casos+=1
    print('Certificados del §7',casos)


def cinco_rayos(r,edges):
    candidatos=[a for a in range(1,1<<r) if all(a&e for e in edges)]
    if any(a.bit_count()==1 for a in candidatos):
        return True
    def busca(Q,k):
        if k==0:
            return True
        for i,v in enumerate(Q):
            if len(Q)-i<k:
                break
            if busca([w for w in Q[i+1:] if (w&v).bit_count()<=1],k-1):
                return True
        return False
    return busca(candidatos,5)


def probar_grafos():
    num=stars=0
    for r in range(2,6):
        pares=[(1<<i)|(1<<j) for i,j in combinations(range(r),2)]
        for t in range(1,1<<len(pares)):
            E=[a for j,a in enumerate(pares) if t&(1<<j)]
            centro=any(all(e&(1<<v) for e in E) for v in range(r))
            assert centro==cinco_rayos(r,E)
            stars+=centro
            num+=1
    print('Grafos no vacíos revisados',num,'con centro común',stars)


def probar_intercambios():
    # Reserve el punto cero para el peso partido.
    for r in range(3,8):
        lista=defaultdict(set)
        for estados in product(range(3),repeat=r-1):
            X={0}|{i for i,v in enumerate(estados,1) if v==1}
            Y={i for i,v in enumerate(estados,1) if v==2}
            for t in range(1<<(r-1)):
                A={i for i in range(1,r) if t&(1<<(i-1))}
                if not A<=X|Y or not Y-A:
                    continue
                v=tuple(int(i in Y)-int(i in A) for i in range(r))
                lista[v].add((frozenset(X),frozenset(Y)))
        admisibles=0
        for v,D in lista.items():
            for (X,Y),(U,V) in combinations(D,2):
                if any(len(a&b)>1 for a in (X,Y) for b in (U,V)):
                    continue
                assert min(v)==0 and max(v)==1 and sum(v)==1
                admisibles+=1
        print('Exteriores',r,'parejas de separaciones compatibles',admisibles)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones')
    print('Python',python_version())
    probar_familia()
    probar_grafos()
    probar_intercambios()
