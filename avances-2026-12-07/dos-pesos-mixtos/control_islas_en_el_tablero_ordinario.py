"""Identidades de ITO1 en geometrías con rectas grandes. Python 3.12."""
from collections import Counter
from itertools import combinations
from random import Random


def geometria(a, s, M, t, comun, azar):
    # t rectas grandes, disjuntas o formando un haz, y otras rectas de dos puntos.
    pesos=[azar.randint(1,s-1)] if comun else []
    grandes=[]
    for _ in range(t):
        recta=[0] if comun else []
        while sum(pesos[i] for i in recta)<=M:
            recta.append(len(pesos))
            pesos.append(azar.choice((a,a,a,azar.randint(1,s-1))))
        grandes.append(tuple(recta))
    pesos.extend([a]*(3*a)+[azar.randint(1,s-1) for _ in range(2*a)])
    pares=set(combinations(range(len(pesos)),2))
    for recta in grandes:
        for p in combinations(recta,2):
            pares.remove(p)
    return pesos,grandes+sorted(pares)


def numerador(n,pesos,w,f):
    # Coeficientes de h por diferencias acumuladas desde grados bajos.
    num=Counter({0:1})
    for tam in w:
        num[n-tam]-=1
    for i,b in enumerate(pesos):
        num[n-b]+=f[i]-1
    h=[]
    p=q=r=0
    for j in range(n-2):
        p+=num[j]
        q+=p
        r+=q
        h.append(r)
    return h


def fila(n,R0,a,w,pesos,ultima):
    R=[R0+(b-R0)%a for b in w[:-1]]
    especiales=[i for i in range(len(pesos)) if i not in ultima]
    while len(especiales)>=a:
        residuos={0:0}
        s=0
        for j in range(1,a+1):
            s=(s+pesos[especiales[j-1]])%a
            if s in residuos:
                del especiales[residuos[s]:j]
                break
            residuos[s]=j
    prefijo=[pesos[i] for i in especiales]
    S=n-sum(w)+sum(R)
    assert S>=sum(prefijo) and (S-sum(prefijo))%a==0
    prefijo.extend([a]*((S-sum(prefijo))//a))
    centros=prefijo+[a]*((n-w[-1]-S)//a)+[w[-1]-a]
    assert sum(centros)==n-a
    return centros,R,S


def verificar(a,t,comun,azar):
    s=2*a+azar.randrange(4)
    R0=s+2*a+1
    M=R0+3*a+2
    pesos,L=geometria(a,s,M,t,comun,azar)
    n=sum(pesos)
    G=n-a
    w=[sum(pesos[i] for i in l) for l in L]
    assert all(b>M for b in w[:t]) and all(b<=M for b in w[t:])
    f=Counter(i for l in L for i in l)
    h=numerador(n,pesos,w,f)
    g,R,S=fila(n,R0,a,w[:t],pesos,L[t-1])
    altura=[]
    x=0
    for b in g:
        x+=b
        altura.extend([G-x]*b)
    diag=Counter(x+y for x,m in enumerate(altura) for y in range(m))
    # Vía independiente de (5) usando la identidad de las columnas.
    v=Counter({n-2-j:diag[j]-h[j]+(h[j-1] if j else 0) for j in range(n-2)})
    v[0]=h[-1]
    assert sum(v.values())==sum(altura)
    def J(b,j):
        return max(0,b-j-1)
    for j in range(n-1):
        assert v[j]==(sum(J(b,j) for b in w)-
                      sum((f[i]-1)*J(b,j) for i,b in enumerate(pesos))-
                      sum(J(a+b,j) for b in g)+(len(g)-1)*J(a,j))
    vertices=[]
    x=0
    for b in g[:-1]:
        x+=b
        if x>S:
            vertices.append((x-1,G-x-1))
    celdas=Counter()
    restos=altura.copy()
    for i,r in enumerate(R):
        m=w[i]-r
        assert m%a==0
        Y=G-S-w[i]
        assert Y>=a
        sitios=[(xx,y) for xx in range(S,S+m) for y in range(Y,altura[xx])]
        edades=Counter(min(p-xx+q-y for p,q in vertices if p>=xx and q>=y)
                       for xx,y in sitios)
        for j in range(a-1,n-1):
            assert edades[j]==J(w[i],j)-J(r,j)
        assert all(edades[j]==(j+1)*edades[0] for j in range(a))
        celdas+=edades
        restos[S:S+m]=[Y]*m
        S+=m
    assert all(c>=b for c,b in zip(restos,restos[1:]))
    v.subtract(celdas)
    assert sum(v.values())==sum(restos)
    for j in range(2*a-1,n-1):
        assert v[j]==(sum(J(b,j) for b in w[t:]+R)-
                      sum((f[i]-1)*J(b,j) for i,b in enumerate(pesos))-
                      sum(J(a+b,j) for b in g[:-1] if b!=a))
    for j in range(1,a):
        assert (j+1)*v[0]-v[j]==(sum((f[i]-1)*max(j+1-b,0) for i,b in enumerate(pesos))-
                                  sum(max(j+1-b,0) for b in w))
    return sum(altura),sum(celdas.values())


if __name__=='__main__':
    assert __debug__
    azar=Random(31713)
    resultados=[verificar(a,t,c,azar) for a in range(2,8)
                for t in range(2,7) for c in (True,False) for _ in range(2)]
    print('Geometrías',len(resultados))
    print('Celdas de los tableros',sum(r[0] for r in resultados))
    print('Celdas en las islas',sum(r[1] for r in resultados))
