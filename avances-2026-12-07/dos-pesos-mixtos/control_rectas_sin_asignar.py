"""Controles finitos de los argumentos de soportes."""
from itertools import combinations, product
from collections import Counter


def geometrias(m):
    # Particiones de todas las parejas en familias de parejas de completos.
    M=(1<<m)-1
    arcos=list(combinations(range(m),2))
    conjuntos={}
    por=[[] for _ in arcos]
    for s in range(1,M+1):
        if s.bit_count()<2:continue
        e=0
        for j,(p,q) in enumerate(arcos):
            if s>>p & s>>q & 1:
                por[j].append(s)
                e|=1<<j
        conjuntos[s]=e
    def recorrer(resto, lista):
        if not resto:
            yield tuple(sorted(lista))
            return
        j=(resto&-resto).bit_length()-1
        for s in por[j]:
            if conjuntos[s]&resto==conjuntos[s]:
                yield from recorrer(resto^conjuntos[s], lista+[s])
    return list(recorrer((1<<len(arcos))-1,[]))


def forzar(m,L,hist):
    k=len(L)
    f=[sum(r>>i & 1 for r in L) for i in range(m)]
    opciones=[[sum(1<<j for j in J) for J in combinations(range(k),a)] for a in f]
    # Se fija el primer conjunto por simetría de los nodos.
    buenos=0
    for resto in product(*opciones[1:]):
        A=[opciones[0][0]]+list(resto)
        hist['familias']+=1
        if not all(a&b for a,b in combinations(A,2)):continue
        hist['intersectan']+=1
        if not all(any(a>>j&1 for a in A) for j in range(k)):continue
        hist['cubren']+=1
        pasa=True
        elegidos=[]
        for r in L:
            lineas=[A[i] for i in range(m) if r>>i&1]
            un=0
            comun=(1<<k)-1
            b=0
            for a in lineas:
                un|=a
                comun&=a
                b+=a.bit_count()-1
            assert un.bit_count()<=b+1
            if un.bit_count()<=b:
                pasa=False
                break
            assert comun.bit_count()==1
            elegidos.append(comun)
        if pasa:
            hist['recuperadas']+=1
            assert len(set(elegidos))==k
            assert sorted(sum(1<<j for j,a in enumerate(A) if a&e) for e in elegidos)==list(L)
            buenos+=1
    assert buenos


def fusiones(m,L,candidatos,hist):
    # Hipótesis posterior a (3). Se permiten además nodos de un solo punto.
    for P in candidatos:
        if not all(any(s&r==r for s in P) for r in L):continue
        hist['agrupaciones']+=1
        for s in P:
            interiores=[r for r in L if s&r==r]
            diferencia=sum(r.bit_count()-1 for r in interiores)-s.bit_count()+1
            assert diferencia>=0 and (diferencia==0)==(len(interiores)==1)
        usados=len(P)
        for i in range(m):
            copia=sum(r>>i&1 for r in L)-sum(s>>i&1 for s in P)
            assert copia>=0
            usados+=copia
        assert usados>=len(L)
        if usados==len(L):
            hist['sin exceso']+=1
            assert L==P


if __name__=='__main__':
    assert __debug__
    for m in range(3,7):
        G=geometrias(m)
        h=Counter()
        for L in G:
            if len(L)==1:continue
            if m<=4:forzar(m,L,h)
            fusiones(m,L,G,h)
        assert h['sin exceso']==len(G)-1
        print(m,len(G)-1,sorted(h.items()))
    G=geometrias(7)
    F=tuple(sorted(sum(1<<i for i in r) for r in combinations(range(7),3)
                   if (r[0]+1)^(r[1]+1)^(r[2]+1)==0))
    assert F in G
    h=Counter()
    fusiones(7,F,G,h)
    print('Fano',len(G),sorted(h.items()))
