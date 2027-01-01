"""Control de Reparto de los triples borrados. Python 3, C++17."""
from collections import Counter
from itertools import accumulate
from pathlib import Path
from random import Random
from subprocess import check_call
from tempfile import TemporaryDirectory

def sumas(A):
    return [0,*accumulate(A)]

def serie(listas,v,s):
    # Numerador de cada escalera por sus franjas, traslado y tres copias.
    out=Counter()
    for j,A in enumerate(listas):
        U=[v+3*j,*A]
        base=s+U[0]
        for i,t in enumerate(sumas(U)[:-1]):
            d=base-t-U[i]
            if not d:continue
            for r in range(3):
                z=t+r+3*(len(listas)-1-j)
                out[z]+=1
                out[z+d+U[i]]+=1
                out[z+U[i]]-=1
                out[z+d]-=1
    return {k:v for k,v in out.items() if v}

def control(listas,s,v,C):
    G=v-4
    W=s+G
    W0=min(W,s)
    d=len(listas)
    E=sum(min(m-1,3) for A in listas for m in A)
    L=sorted((m for A in listas for m in A if m>=5),reverse=True)
    h=len(L)
    j=(h+1)//2
    A1=sum(L[:j])
    assert W0>=C-E and A1<=s
    if h:
        assert E>=4*j+1
        nuevas=[L[:j],L[j:]]+[[] for _ in range(d-2)]
        cortas=sorted(m for A in listas for m in A if 1<m<5)
        unos=sum(A.count(1) for A in listas)
        assert unos>=3*(d-1)
        for r in [0,*range(2,d)]:
            libre=s-sum(nuevas[r])
            while cortas and cortas[-1]<=libre:
                libre-=cortas[-1]
                nuevas[r].append(cortas.pop())
            assert unos>=libre
            nuevas[r].extend([1]*libre)
            unos-=libre
        cortas+=[1]*unos
        B=[]
        for i,m in enumerate(nuevas[1]):
            t=sum(L[:i])
            while sum(B)<t-3:
                B.append(cortas.pop())
            assert t-3<=sum(B)<=t
            B.append(m)
        nuevas[1]=B+cortas
    else:nuevas=listas
    assert sorted(sum(nuevas,[]))==sorted(sum(listas,[]))
    assert all(sum(A)==s for A in nuevas)
    for A,B in zip(nuevas,nuevas[1:]):
        for t in sumas(A):
            assert any(t-3<=b<=t for b in sumas(B))
    assert serie(nuevas,v,s)==serie(listas,v,s)
    reserva=C-E-(A1-4*j)
    assert 0<=reserva<=s-(A1 if h else 4)
    alturas=[W-x for x in range(W0)]
    intervalos=[(0,reserva)]
    for m,t in zip(L[:j],sumas(L[:j])):
        intervalos.append((s-t-m,s-t-4))
    for a,b in intervalos:
        assert 0<=a<=b<=s-4
        for x in range(a,b):
            alturas[x]=min(alturas[x],W-b)
    assert all(alturas[x]>=3 for x in range(s-4))
    for m,t in zip(nuevas[0],sumas(nuevas[0])):
        assert max(alturas[s-t-m:min(s-t,W0)],default=0)<=v+t
    return h

def ensayos():
    R=Random(7012026)
    largos=Counter()
    for _ in range(2000):
        s=R.randrange(10,101)
        a=R.randint(2,s//3)
        d=R.randint(2,min(s//a-1,7))
        v=3+R.randrange(7)
        extra=s-a*(d+1)
        listas=[]
        for i in range(d):
            e=R.randint(0,extra)
            extra-=e
            t=a+e
            if R.randrange(2):
                a1=sorted([0,s,*R.sample(range(1,s),s-t-1)])
                grupos=[b-a for a,b in zip(a1,a1[1:])]
            else:
                grupos=[]
                while t:
                    gasto=R.randint(1,min(t,s-len(grupos)-t)) if s>len(grupos)+t else t
                    grupos.append(gasto+1)
                    t-=gasto
                grupos+=[1]*(s-sum(grupos))
            assert sum(grupos)==s
            listas.append(grupos)
        C=s-R.randint(0,extra)
        largos[control(listas,s,v,C)]+=1
    print('Repartos por cantidad de partes largas',sorted(largos.items()),flush=True)

if __name__=='__main__':
    ensayos()
    with TemporaryDirectory() as d:
        exe=Path(d)/'control'
        check_call(['c++','-std=c++17','-O3',str(Path(__file__).with_suffix('.cpp')),'-o',str(exe)])
        check_call([str(exe)])
