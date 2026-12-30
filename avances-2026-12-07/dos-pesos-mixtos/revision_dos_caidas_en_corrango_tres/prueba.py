"""Controles independientes de la síntesis de dos caídas. Python 3.10+."""
from collections import Counter
from functools import lru_cache
from itertools import product,combinations,combinations_with_replacement,accumulate
from math import comb


def geometria(n,longitud):
    pares=set(combinations(range(n),2))
    for a in longitud:
        for p in combinations(sorted(a),2):
            pares.remove(p)
    return tuple(longitud)+tuple(sorted(pares))


def geometrías(s):
    lineas=[a for k in range(3,s) for a in combinations(range(s),k)]
    def rec(prev,p):
        yield geometria(s,prev)
        for j in range(p,len(lineas)):
            a=lineas[j]
            if all(len(set(a)&set(b))<2 for b in prev):
                yield from rec(prev+[a],j+1)
    return rec([],0)


@lru_cache(None)
def generadores(s,L):
    total=(1<<s)-1
    fuera=[total^sum(1<<i for i in a) for a in L]
    return [tuple(i for i in range(s) if t>>i&1)
            for t in range(1,total+1) if all(t&b for b in fuera)]


@lru_cache(None)
def aporte(masas):
    # Para cada soporte se cuentan primero los subconjuntos por cardinal.
    # Se cambia después a la base del polinomio h.
    W=sum(masas)
    f=[1]
    for a in masas:
        ff=[0]*(len(f)+a)
        for j,z in enumerate(f):
            if z:
                for k in range(1,a+1):
                    ff[k+j]+=z*comb(a,k)
        f=ff
    ret=[0]*(W-2)
    for j in range(3,W+1):
        for l in range(j-2):
            ret[W-j+l]+=f[j]*(-1)**l*comb(j-3,l)
    return ret


def vector(w,L):
    n=sum(w)
    h=[0]*(n-2)
    for a in generadores(len(w),L):
        m=tuple(sorted(w[i] for i in a))
        off=n-sum(m)
        for j,t in enumerate(aporte(m)):
            h[j+off]+=t
    return h


def escala(h,d,dim):
    a=[0]*(d*(len(h)-1)+1)
    a[::d]=h
    for _ in range(dim):
        old=a
        a=[sum(old[max(0,j-d+1):j+1]) for j in range(len(old)+d-1)]
    return a


def clasificar(w,L):
    if max(w)>3:
        return 0
    t={i for i,a in enumerate(w) if a==3}
    if not t:
        return 1
    if len(t)<=2:
        return 2
    if any(t<=set(a) for a in L):
        return 3
    return 4


def ordinarias():
    g=0
    divisiones=Counter()
    escala_total=0
    for s in (3,4,5):
        for L in geometrías(s):
            g+=1
            f=[sum(i in a for a in L) for i in range(s)]
            # Geometrías etiquetadas. Basta mantener los pesos ordenados.
            for w in combinations_with_replacement(range(1,6),s):
                n=sum(w)
                h=vector(w,L)
                D=[v-y for v,y in zip(h,[0]+h)]
                assert all(x<0 for i,x in enumerate(D) if min(D[:i],default=0)<0)
                if n>=5:
                    delta=n-4-sum(max(0,sum(w[i] for i in a)-4) for a in L)
                    delta+=sum((c-1)*max(x-4,0) for c,x in zip(f,w))
                    assert delta==D[n-5]
                    assert (delta>=0)==(sum(x<0 for x in D)<=2)
                else:
                    delta=0
                if delta>=0:
                    divisiones[clasificar(w,L)]+=1
                for i,v in enumerate(w):
                    if v>=4:
                        assert (delta>=0)==all(sum(w[j] for j in a)<=4 for a in L if i not in a)
                for d in (2,3):
                    hd=vector(tuple(v*d for v in w),L)
                    assert hd==escala(h,d,3)
                    if n>=5:
                        j=d*n-4*d-1
                        assert hd[j]-(hd[j-1] if j else 0)==d*delta
                    escala_total+=1
    print('Geometrías etiquetadas',g,'reparto favorable',*[divisiones[k] for k in range(5)])
    print('Comparaciones de escala común',escala_total)


def distancia(E,M):
    edades={}
    for x,y in sorted(E, reverse=True):
        edades[x,y]=0 if (x,y) in M else min(edades.get((x+1,y),99999),edades.get((x,y+1),99999))+1
    assert max(edades.values())<99999
    return edades


def por_marcas(w,L,E,M,d,p):
    # El centro tiene índice cero. Se dilatan las marcas a la vez que el tablero.
    base=distancia(E,M)
    E2={(d*x+i,d*y+j) for x,y in E for i,j in product(range(d),repeat=2)}
    M2={(d*x+d-1,d*y+d-1) for x,y in M}
    edad=distancia(E2,M2)
    for (x,y),v in edad.items():
        assert v==d*base[x//d,y//d]+2*d-2-x%d-y%d
    pesos=[p]+[d*x for x in w]
    r=sum(pesos)-3
    # Secciones por altura. Se acumulan las cajas completas desde el origen.
    alturas={}
    for x,y in M2:
        for a,b in product(range(x+1),range(y+1)):
            alturas[a,b]=max(alturas.get((a,b),0),r-x-y+1)
    assert set(alturas)==E2
    h=[0]*(r+1)
    for (x,y),m in alturas.items():
        assert m==r+1-x-y-edad[x,y]
        for j in range(m):
            h[x+y+j]+=1
    assert h==vector(tuple(pesos),L)
    return len(h),sum(x>y for x,y in zip(h,h[1:]))


def centro():
    casos,total,mayor=0,0,0
    # Cada rayo tiene aquí un punto. Se prueban una terna y la eliminación
    # de rango dos además de las geometrías uniformes.
    for w,largas in [
            ([2]*3,[]),([2]*5,[]),([2]*7,[]),
            ([3,1,1,1],[]),([1]*4,[(1,2,3)]),([1]*4,[(1,2,3,4)])]:
        L=geometria(len(w)+1,largas)
        G=sum(w)
        b=[0]+list(accumulate(w))
        E=set()
        M=set()
        for i in range(len(w)):
            for j in range(i+1,len(w)):
                E.update(product(range(b[i],b[i+1]),range(G-b[j+1],G-b[j])))
                M.add((b[i+1]-1,G-b[j]-1))
        if largas and len(largas[0])==3:
            M.remove((0,0))
        if largas and len(largas[0])==4:
            M={p for p in E if sum(p)==G-2}
        for d in (1,2,3,5):
            for p in (1,d+1,4*d+1):
                cifra,baja=por_marcas(w,L,E,M,d,p)
                if min(w)==max(w)==2 and p==4*d+1:
                    assert baja==4*d-2
                    mayor=max(mayor,baja)
                total+=cifra
                casos+=1
    print('Centros libres',casos,'coeficientes',total,'máximo de caídas del ejemplo',mayor)


if __name__=='__main__':
    ordinarias()
    centro()
