"""Etiquetas y subárboles de CITX. Python 3.12."""
from itertools import product
from random import Random
from caminos_de_dos import I, libre, lista, sitios, comprobar, una


def juntar(L,S,i):
    # Las ternas ocupan bloques consecutivos al ignorar los puntos libres.
    if not S:
        return libre(L,i)
    if len(S)==1:
        return una(L,S[0],i)
    t=min(S,key=lambda u:min(L.index(p) for p in u))
    j=1+max(L.index(p) for p in t)
    return {i:una(L[:j],t,i),(i+1)%3:juntar(L[j:],[s for s in S if s!=t],i)}


def separar(partes,S,i,repetir=False):
    hijos={}
    for j,L in zip(((i-1)%3,i,(i+1)%3),partes):
        internas=[s for s in S if s<=set(L)]
        if repetir and len(L)>2:
            hijos[j]=separar([L[:-2],L[-2:-1],L[-1:]],internas,i)
        else:
            hijos[j]=juntar(L,internas,i)
    return hijos


def arbol(m):
    n=8*m
    S=[{i,(i+1)%n,(i+3)%n} for i in range(n)]
    T=10*m
    h=m-1
    colores=[1,0,0,2,0,1,1,2]*m
    etiquetas=[]
    for i in range(m):
        b=(3*T+1)*i
        s=T+1 if i else -h*(T+1)
        t=T if i<h else -h*T
        etiquetas.extend([-i-b+s,b-s,b,i,b+t,-i-b,-i-b-t,i-t])
    A={}
    for i in I:
        L=sorted((j for j in range(n) if colores[j]==i),key=etiquetas.__getitem__)
        assert len({etiquetas[p] for p in L})==len(L)
        Q=[t for t in S if t<=set(L)]
        if i==2 or (i==0 and h==1):
            A[i]=juntar(L,Q,i)
        elif i==0 or h==1:
            A[i]=separar([L[:1],L[1:2],L[2:]],Q,i,i==0)
        else:
            k=sum(-etiquetas[p]>=(3*T+2)*((h+1)//2) for p in L)
            A[i]=separar([L[:1],L[1:k],L[k:]],Q,i)
        assert L==lista(A[i],i)
    for t in S:
        if len({colores[p] for p in t})>1:
            assert sum(etiquetas[p] for p in t)==0
    return A,S


def perfiles():
    for n in range(7,201):
        adm=[]
        for v in product(I,repeat=3):
            L=list(v)
            for i in range(n):
                L.append((-L[i]-L[i+1])%3)
            if L[-3:]==L[:3] and len(set(L))>1:
                adm.append(L[:n])
        assert len(adm)==24*int(n%8==0)
    print('Recurrencia verificada desde siete hasta doscientos puntos')
    rng=Random(12126)
    sitios_totales=0
    for m in range(2,21):
        A,S=arbol(m)
        for w in [[1]*(8*m),[rng.randrange(1,5) for _ in range(8*m)]]:
            R=sitios(w,A,S)
            comprobar(w,S,R)
            sitios_totales+=len(R)
    print('Árboles',19,'asignaciones',38,'maximales',sitios_totales)


if __name__=='__main__':
    perfiles()
