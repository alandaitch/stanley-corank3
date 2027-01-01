"""Pruebas de OCREX1. Python 3.12 con aserciones activas."""
from collections import Counter
from itertools import product
from math import gcd


def dentro(q,D,x,y):
    return (x+D-1)//D+(y+D-1)//D<=q


def candidatos(q,D,C):
    """Coordenadas físicas en pesos originales. Se guarda también el rectángulo virtual."""
    S = D+C
    for i,j,h,k in product(range(q),repeat=4):
        x,y = i*D+h*C,j*D+k*C
        if dentro(q,D,x+1,y+1):
            continue
        for a,b in [(1,0),(0,1),(0,0)]:
            medidas = [(0,1)] if a else [(1,0)] if b else [
                (u,q-h-k-u) for u in range(1,q-h-k)]
            for u,v in medidas:
                X,Y = x+a*D+u*C,y+b*D+v*C
                if max(i+a,h+u,j+b,k+v)>=q or not dentro(q,S,X,Y):
                    continue
                if max(i+a,h+u)>q-(Y+S-1)//S or max(j+b,k+v)>q-(X+S-1)//S:
                    continue
                yield (x,y,X,Y,h,k,u,v)


def control_local(q,D,C):
    lista = list(candidatos(q,D,C))
    S = C+D
    arriba = {}
    derecha = {}
    for x,y,X,Y,*_ in lista:
        for i in range(q):
            if x<=i*D<X:
                arriba[i*D,y] = max(arriba.get((i*D,y),0),X+Y)
            if y<=i*D<Y:
                derecha[x,i*D] = max(derecha.get((x,i*D),0),X+Y)
    n = 0
    for x,y,X,Y,h,k,u,v in lista:
        if h or k or not u*v:
            continue
        if X+Y==q*S:
            if max(u,v)*C>S:
                assert (arriba.get((x,Y),0)<X+Y if u>v else derecha.get((X,y),0)<X+Y)
            continue
        assert X+Y==q*S-D
        n += 1
        if u*C>S and v*C>S:
            assert min(arriba.get((x,Y),0),derecha.get((X,y),0))<X+Y
        if (u-1)*C>S:
            assert min(arriba.get((x,Y),0),arriba.get((x,Y+C),0))<X+Y
        if (v-1)*C>S:
            assert min(derecha.get((X,y),0),derecha.get((X+C,y),0))<X+Y
    return n


def construir(q,D,C):
    S = D+C
    m = q//2
    T = []
    for j in range(1,m+1):
        T.extend(((j-1)*D,(q-j)*D+h*C,D,C) for h in range(q-j))
        if j<m:
            T.extend((j*D+h*C,(q-j-1)*S,C,D) for h in range(j))
            T.append((j*D,(q-j)*S-C,j*C,C))
    T += [(y,x,b,a) for x,y,a,b in T]
    n = m*D
    T.append((n,n,m*C,(q-m)*C))
    if q%2:
        T.append((n+m*C,n,C,m*C))
        T.extend((n+i*C,n+(m+1)*C,C,D) for i in range(m))
        T.extend((n+(m+1)*C,n+i*C,D,C) for i in range(m))
    return T


def verificar(q,D,C,T):
    S = D+C
    assert len(T)==q*q-1
    area = 0
    K = Counter()
    contactos = 0
    for x,y,a,b in T:
        assert min(a,b)>0 and min(x,y)>=0
        assert dentro(q,S,x+a,y+b) and not dentro(q,D,x+1,y+1)
        area += a*b
        K[a+b] += 1
        K[a] -= 1
        K[b] -= 1
        for r,s,u,v in T:
            if (x,y,a,b)==(r,s,u,v):
                continue
            dx = min(x+a,r+u)-max(x,r)
            dy = min(y+b,s+v)-max(y,s)
            assert min(dx,dy)<=0
            if dx>0 and y+b==s or dy>0 and x+a==r:
                assert x+y+a+b<=r+s+u+v
                contactos += 1
    assert len(set(T))==len(T)
    assert 2*area==q*(q-1)*(S*S-D*D)
    K[q*C] -= 1
    K[C] += q*q
    K[D] += q*(q-1)
    K[S] -= q*(q-1)
    assert not any(K.values())
    return contactos


def ensayo():
    datos = Counter()
    for q in range(2,12):
        for D in range(q+1,q+6):
            for C in range(2,D):
                if gcd(D,C)==1:
                    datos["raíces de etiqueta qs-d"] += control_local(q,D,C)
                    datos["cocientes"] += 1
    print("OCREX1",sorted(datos.items()))
    datos.clear()
    for q in range(2,21):
        for C in [1,2,5]:
            for e in [0,1,C-1,C+1,3*C+2]:
                D = max(1,(q//2-1)*C+e)
                T = construir(q,D,C)
                datos["teselaciones"] += 1
                datos["contactos"] += verificar(q,D,C,T)
                datos["baldosas"] += len(T)
                datos["igualdades"] += D==(q//2-1)*C
    print("OCREX2",sorted(datos.items()))


if __name__=='__main__':
    ensayo()
