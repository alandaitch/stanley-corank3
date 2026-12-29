"""Control independiente de la inserción de un cuarto unitario en una terna."""

from itertools import combinations, product, accumulate
from math import comb
from collections import Counter
from platform import python_version


def capacidades(n,b,a,d,f):
    return (n-b-a,n-a-d-f,n-b-d,n-b-f)


def reparto():
    escasos=Counter()
    holgados=0
    for n in (32,33,41):
        for b in range(19):
            for x,y,z in combinations(range(-2,12),3):
                a,d,f=x+2,z,y+1
                assert 0<=a<=f<=d
                X=a+d+f
                if X+b>n:
                    continue
                g=sum(k>0 for k in (a,d,f))
                s=n-b-X+g
                cap=capacidades(n,b,a,d,f)
                assert min(cap[0],cap[2])>=s-1 and cap[1]>=s-3
                assert cap[0]>=max(cap[2:])
                if s>=10:
                    assert (2*s+7)//4<=min(cap)
                else:
                    assert max(b,d)>=3
                    if b==0 and f<=1:
                        assert cap[0]>=2*s+1
                assert sum(cap[:3])-3>2*s+1
                holgados+=1
                for H in range(19):
                    for T in range(H//3+5):
                        if T<H+b-2*(b>0)+2*X-4*g:
                            continue
                        assert H+b+X<=21 and T+b+X<=19
                        # d y f deben tener paridades coincidentes.
                        for D,F,A in ((d,f,a),(d,a,f),(f,a,d)):
                            if (D-F)%2:
                                continue
                            p=tuple(i%2 for i in capacidades(n,b,A,D,F))
                            assert p[2]==p[3] and cap[3]>=0
                            for q in range(H//3+1):
                                o=sum(p)
                                if T+q<o or (T+q-o)%2:
                                    continue
                                minima=[]
                                for q3 in (0,1):
                                    for q2 in range(q-q3+1):
                                        q1=q-q2-q3
                                        c1=(p[0]-q1)%2
                                        c2=(p[1]-q2)%2
                                        c3=(p[2]-q3)%2
                                        c4=c3+q3
                                        if c4%2==p[3]:
                                            minima.append(c1+c2+c3+c4)
                                assert min(minima)<=T
                                assert not (T==0 and p[3])
                                assert capacidades(n,b,A,D,F)[3]-T>=12
                                escasos[(T>=o,p[3])]+=1
                            break
    print("Capacidades con margen",holgados)
    print("Repartos con pocos unos por T>=o y paridad de la cuarta capacidad",dict(sorted(escasos.items())))


def geometria(n,b,a,d,f):
    # Una recta común a los centros 1,3,4 y tres rectas incidentes al centro 2.
    L=[]
    i=0
    for k,E in zip((b,a,d,f),((1,3,4),(1,2),(2,3),(2,4))):
        L.append({n+j for j in E}|set(range(i,i+k)))
        i+=k
    assert i<=n
    puntos=list(range(n))+list(range(n+1,n+5))
    for x,y in combinations(puntos,2):
        if not any(x in l and y in l for l in L):
            L.append({x,y})
    pesos=[sum(1+(v<n) for v in l) for l in L]
    N=2*n+4
    h=[0]*(N-2)
    for i in range(N-2):
        # El complemento tiene al menos tres elementos, más que cualquier clase.
        j=N-i
        bases=comb(N,j)-sum(comb(w,j)for w in pesos)
        for k in range(i,N-2):
            h[k]+=bases*comb(N-3-i,k-i)*(-1)**(k-i)
    return h


def cortes(lista):
    total=sum(lista)
    return [(c-1,total-c-1) for c in list(accumulate(lista))[:-1]]


def muestras(n,b,a,d,f):
    objetivo=geometria(n,b,a,d,f)
    # Colocamos los tamaños en orden, aunque difieran de los iniciales.
    a,f,d=sorted((a,d,f))
    u,v,w,t=capacidades(n,b,a,d,f)
    assert w+d-f==t
    G=[[a]+[1]*u+[b],[a]+[f]+[1]*v+[d],[b]+[1]*w+[d]]
    esquinas={(2*x+2,2*y+2,2*(n-3-x-y)+2)for x in range(n-2)for y in range(n-2-x)}
    for i,lista in enumerate(G):
        for p,q in cortes([2*k for k in lista if k]):
            par=[p+1,q+1]
            par.insert(i,0)
            esquinas.add(tuple(par))
    for i,k in enumerate((d,b,a)):
        if not k:
            esquinas.add(tuple(2*n*(j==i)for j in range(3)))
    E=cortes([2*b+2]+[2]*t+[2*f+1])
    assert all(any(p>=x and q>=y for p,q in E)for x,y,z in esquinas)
    M={(x,y,z+1)for x,y,z in esquinas}|{(x,y,0) for x,y in E}
    alturas={}
    for i,j,k in M:
        for x in range(i+1):
            for y in range(j+1):
                alturas[x,y]=max(alturas.get((x,y),-1),k)
    h=Counter()
    for (x,y),z in alturas.items():
        h.update(range(x+y,x+y+z+1))
    assert [h[i] for i in range(2*n+2)]==objetivo
    return len(objetivo)


if __name__=='__main__':
    assert __debug__
    print("Python",python_version())
    reparto()
    cuenta=0
    coef=0
    for n in (4,6,9,10,12):
        for b,a,d,f in product((0,1,2),repeat=4):
            if a+b+d+f>n or 2*max(b-1,0)+(b>0)+2*sum(k==2 for k in (a,d,f))>2*n:
                continue
            coef+=muestras(n,b,a,d,f)
            cuenta+=1
    print("Geometrías",cuenta,"coeficientes",coef)
