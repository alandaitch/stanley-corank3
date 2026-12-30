"""Control propio de FPI1 y FPI2 sin dependencias externas."""
from collections import Counter


def exposiciones(a,B):
    # Filas posibles de un sistema de ecuaciones ortogonales en el dual del espacio.
    tipos=[(p,p+c-1) for p in range(a,B+1) for c in range(p,B+3-p)]
    for p,d in tipos:
        v=Counter(i+j for i in range(p) for j in range(d+1-p))
        assert all((j+1)*v[j-1]-j*v[j]>=0 for j in range(1,B+2))
        assert [j for j in range(1,B+2) if (j+1)*v[j-1]-j*v[j]]==list(range(p,d+1))
    total=0
    def familia(fila):
        # Propagación hacia la derecha, con prefijos sucesivos y filas unitarias.
        filas=set()
        for p,h in fila:
            filas.add(tuple(i+1 if i<p else 0 for i in range(B+1)))
            for j in range(p,h):
                filas.add(tuple(int(i==j) for i in range(B+1)))
        filas={v[:1]+v[a:] for v in filas}
        for n in range(B+2-a):
            f=next(v for v in filas if v[n])
            filas={tuple(v[i]*f[n]-v[n]*f[i] for i in range(B+2-a)) for v in filas}
    def cubrir(h,ps):
        if h==B+1:
            familia(ps)
            return 1
        return sum(cubrir(u,ps+[(p,u)]) for p,u in tipos if p<=h+1<=u)
    return cubrir(a-1,[])


def partes(n,u=1):
    if n==0:
        yield ()
    for i in range(u,n+1):
        for t in partes(n-i,i):
            yield (i,)+t


def proyeccion(a,A,w):
    total=0
    for pesos in partes(w):
        if len(pesos)<2:
            continue
        grandes=[i for i in pesos if i>A]
        if len(grandes)>1 or grandes and w-grandes[0]<a:
            continue
        h=grandes[0] if grandes else 0
        cuenta=Counter()
        for t,p in enumerate(pesos[:-1]):
            cuenta.update(i+j for i in range(p) for j in range(sum(pesos[t+1:])))
        extra=Counter()
        n=w
        while n>(h if h else A+1):
            u=n-h if h and n-h<2*a else a
            n-=u
            assert min(u,n)>=a and u<=A
            extra.update(i+j for i in range(u) for j in range(n))
        assert all(cuenta[j]==extra[j] for j in range(A,w))
        total+=1
    return total


if __name__=='__main__':
    assert __debug__
    cubiertas=sum(exposiciones(a,B) for a in range(2,8) for B in range(2*a-2, min(13,2*a+6)))
    print('Cubiertas que se verificaron por eliminación entera',cubiertas)
    tablas=sum(proyeccion(a,A,w) for a in range(2,9) for A in range(2*a-1,17) for w in range(A+2,21))
    print('Particiones en que se comprobó la proyección',tablas)
