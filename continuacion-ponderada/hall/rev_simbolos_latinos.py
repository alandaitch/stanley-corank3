"""Orden radial de arcos, y dos secciones nativas sobre ejemplos latinos."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from rev_nucleo_comun import volumeboxes
from disenos_y_caps import ranked


def radial(n,l,origen):
    B=sorted(range(n),key=lambda i:min((4*(i-origen)-1)%(4*n),(1-4*(i-origen))%(4*n)))
    arcos=[{(t+j)%n for j in range(l)} for t in range(n)]
    R=sorted(range(n),key=lambda i:min((4*(i-origen)+2*(l-1)-1)%(4*n),(1-4*(i-origen)-2*(l-1))%(4*n)))
    ant=[1]*n
    for ii,q in enumerate(R):
        ahora=list(accumulate(int(z in arcos[q]) for z in B))
        if ii:assert all(0<=a-b<=1 for a,b in zip(ant,ahora))
        ant=ahora
    assert set(B[-l:])==arcos[R[-1]]
    return B,R


def probar(a,b,c,ap,ordenA,filas,latino):
    n=len(a);W=sum(a+b+c)+ap;R=0;marcas=set()
    for i in ordenA:
        R+=a[i]
        marcas.update((R-1,z-1) for z in accumulate(filas[i]))
    marcas.update((R+y-1,z-1) for y in accumulate(sorted(b,reverse=True)) for z in accumulate(c))
    L=[{3*n,*range(i*n,(i+1)*n)} for i in range(3)]
    L.extend({i,n+j,2*n+latino[i][j]} for i in range(n) for j in range(n))
    pares={q for l in L for q in combinations(sorted(l),2)}
    L.extend(set(q) for q in combinations(range(3*n+1),2) if q not in pares)
    C=[(y+1,W-2-y-z,z+1) for y,z in marcas]
    h=volumeboxes(C,W);assert h==ranked(L,a+b+c+[ap],set(range(3*n+1)))
    return sum(h)


if __name__=='__main__':
    st=Counter();g=Random(99831)
    for n in range(3,62):
        for l in range(1,n):
            O=g.randrange(n);B,A=radial(n,l,O);st['arcos']+=1
            if n>11:continue
            b=[g.randrange(1,8) for j in range(n)]
            if 3*l>n:b[O]=max(b)+1
            else:b[O]=max(b)
            c=[2]*l+[1]*(n-l);a=[g.randrange(1,7) for _ in range(n)]
            T=[[(j-i)%n for j in range(n)] for i in range(n)]
            filas=[[b[j]+c[T[i][j]] for j in B] for i in range(n)]
            st['monomios']+=probar(a,b,c,g.randrange(1,9),A,filas,T);st['tableros']+=1
    for i in range(40):
        n=g.randrange(3,10);d=g.randrange(2,14);b=sorted([g.randrange(1,17) for j in range(n)],reverse=True)
        a=[g.randrange(1,7)]+[max(1,x-y)+g.randrange(1,6) for x,y in zip(b,b[1:])]
        c=[d]+[1]*(n-1);elem=list(range(n));g.shuffle(elem)
        T=[[elem[(j-i)%n] for j in range(n)] for i in range(n)]
        A=sorted(range(n),key=lambda i:T[i].index(0))
        pesos=[a[A.index(r)] for r in range(n)]
        filas=[]
        for r in range(n):
            k=T[r].index(0);filas.append([d+b[k]]+[1+v for j,v in enumerate(b) if j!=k])
        st['monomios']+=probar(pesos,b,c,g.randrange(1,9),A,filas,T);st['simbolo_libre']+=1
    print(dict(st))
