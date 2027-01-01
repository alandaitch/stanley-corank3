"""Control de proyecciones, multiconjuntos y esquinas de las dos paredes."""
from collections import Counter
from pathlib import Path
from random import Random
import sys

base=Path(__file__).resolve().parents[1]
carpeta=base/'revision_prefijos_dobles'
if not carpeta.is_dir():
    carpeta=base.parent/'rev_prefijos_dobles'/'revision_prefijos_dobles'
sys.path.insert(0,str(carpeta))
from control import geometria, datos, cadenas


def fichas(F):
    return Counter(i for g in F for i in range(g))


def montos(C,j):
    return sum(v for i,v in C.items() if i>=j)


def ajustar(T,k,F,tag,K,s,cuenta):
    C=fichas(F)
    pagos=tag+[0]*K
    fichas_libres=C.copy()
    hilera=[]
    completo=False
    for j in range(max(C),1,-1):
        cota=k if T=='q' else min(k,k+K-s-2-(j-1))
        assert not completo or pagos[j-2]>=cota
        completo=pagos[j-2]>=cota
        if not completo:
            cuenta['etapas ajustadas']+=1
        while fichas_libres[j] and (completo or len(hilera)<pagos[j-1]):
            hilera.extend(range(j,-1,-1))
            for h in range(j+1):
                fichas_libres[h]-=1
                assert fichas_libres[h]>=0
        hilera.extend([j]*fichas_libres[j])
        fichas_libres[j]=0
    hilera.extend([1,0]*fichas_libres[1])
    hilera.extend([0]*(fichas_libres[0]-fichas_libres[1]))
    assert Counter(hilera)==C and len(hilera)>=k
    n=K+k
    alturas=[n-j-1-x for j,x in enumerate(hilera)]
    assert alturas[-1]>=0
    for j,(u,v) in enumerate(zip(alturas,alturas[1:]+[0])):
        assert u>=v
        parte=1+sum(t>j for t in tag)
        if j<k:
            assert n-j-1-parte<=u
        if u>v and j+u<n-1:
            assert j<k and u==n-j-1-parte
            cuenta['esquinas '+T]+=1


def evaluar(ej,cuenta):
    if not ej:
        return
    n,K,B,A,d,P,S=ej
    k=n-K
    s=max(P+S)-2
    if s<=0:
        return
    sec=fichas(B)
    R=[0]+[montos(sec,i+1) for i in range(1,B[0]-1)]
    H,L=fichas(P),fichas(S)
    anterior=True
    for j in range(2,s+2):
        if H[j]:
            if R[j-1]<k+montos(H,j):
                return
            anterior &= R[j-1]>=k+min(k,montos(H,j)+j*(H[j]-1))
        if L[j] and R[j-1]<k:
            v=montos(sec,j+1)-montos(L,j+1)
            x=R[j-1]-montos(L,j)
            if x<j*min(L[j]-1,(v+j)//(j+1)):
                return
            anterior &= x>=j*(L[j]-1)
    _,sol=cadenas(n,K,R,s)
    ajustar('q',k,S,sol[0],K,s,cuenta)
    ajustar('p',k,P,sol[1] if len(sol)>1 else [],K,s,cuenta)
    cuenta['casos']+=1
    if not anterior:
        cuenta['fuera de (1) anterior']+=1


def main():
    rnd=Random(6271)
    for b in [3,5,7,11,13]:
        U,L=geometria(b)
        cuenta=Counter()
        if b>=5:
            Q=set(U)-{(-1,i) for i in (1,2,3)}
            evaluar(datos(Q,L),cuenta)
            assert cuenta['fuera de (1) anterior']==1
        for _ in range(500):
            Q=set(rnd.sample(U,rnd.randint(b+1,len(U))))
            evaluar(datos(Q,L),cuenta)
        print(b,dict(sorted(cuenta.items())))


if __name__=='__main__':
    assert __debug__
    main()
