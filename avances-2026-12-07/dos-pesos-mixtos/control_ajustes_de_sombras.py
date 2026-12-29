"""Controles de Ajustes de las dos sombras. Python 3.12.
Se reutilizan tres funciones de control_dos_caidas_unitarios.py.
"""
from collections import Counter
from itertools import product
from math import ceil
from platform import python_version
from control_dos_caidas_unitarios import completar, perfil, sombra

def align(W,cuts):
    B=max(cuts,default=0)
    ev=sorted(x for x in cuts if not x%2)
    od=sorted(x for x in cuts if x%2)
    l=W-sum(cuts)
    t=len(od)
    assert l>=0
    if W%2:
        h=(l+t)//2
        small=([0]*l+od)[:h]
        large=([0]*l+od)[h:]
        parts=[v for pair in zip(large,small) for v in pair]+large[-1:]+ev
        L=sum(ev)+2*sum(max(1,x) for x in small)+h+l-4*min(l,h)
    else:
        m=min(l,t)
        parts=[0]*(l-m)+od[:t-m]+[x for w in od[t-m:] for x in (0,w)]+ev
        L=sum(od)+(3*l-t)//2
    if B%2 and ev:parts=ev+parts[:-len(ev)]
    assert not B or parts[-1]==B
    heights=[]
    for size in parts:
        heights.extend([W-len(heights)-size]*max(1,size))
    E={(x,y) for x,h in enumerate(heights) for y in range(h)}
    tiles=Counter((x//2,y//2) for x,y in E)
    squares={p for p,w in tiles.items() if w==4}
    sigma=abs(t-l-W%2)
    assert L==len(E)-4*len(squares)
    assert sigma==2*sum(w%2 for w in tiles.values())
    assert L-sigma//2<=W
    assert (2*L+3*sigma)%4==0
    return E,squares,(2*L+3*sigma)//4,sigma

def partitions(n,minpart=1):
    yield ()
    for k in range(minpart,n+1):
        for rest in partitions(n-k,k):yield (k,)+rest

def small():
    n=0
    for W in range(1,21):
        for parts in partitions(W):
            E,Q,F0,s=align(W,parts)
            n+=1
    print('Particiones y libres',n)

def patch(w,h):
    E=set(product(range(w),range(h)))
    if w==h==6:
        P={(i,j) for i,j in E if i%3==j%3!=0}
    else:
        P={(i,j) for i,j in E if i*j and i%3==j%3}
    assert sombra(sombra(P))==E
    assert len(sombra(P))==3*len(P)
    return P

def slots(W,T,h):
    return [(x,y,6,h) for x in range(0,T-7,6)
            for y in range(0,max(W-T,T-x-7)-h-1,h)]

def capacity():
    n=0
    for W in range(66,181):
        for T in range(8,W+1):
            assert len(slots(W,T,6))>=ceil(W/16)
            available=slots(W,T,12)
            if len(available)<ceil(T/4):
                assert len(available)>=6
                assert len(available)+6>=ceil(T/4)
                assert all((x,y,6,12) in available for x,y in product((0,6),(0,12)))
            n+=1
    print('Pares de dimensiones',n)

def fill(E,Q,rectangles,disarm,want=None):
    # Centros en coordenadas de celda. Los índices de cuadrados son la mitad.
    inside=set()
    safe=set()
    selected=set()
    for x,y,w,h in rectangles:
        block=set(product(range(x//2,(x+w)//2),range(y//2,(y+h)//2)))
        assert not inside&block
        inside|=block
        safe.update(product(range(x//2,(x+w)//2+1),range(y//2,(y+h)//2+1)))
        selected.update((x+i,y+j) for i,j in patch(w,h))
    assert safe<=Q
    free=set(sorted(Q-safe)[:disarm])
    assert len(free)==disarm
    for i,j in Q-inside: selected.add((2*i+1,2*j+1))
    C={(x,y) for x,y in E if (x//2,y//2) not in Q-free}
    for x,y in C:
        if x%2 or y%2 or ((x+1,y) not in C and (x,y+1) not in C):
            if (x//2,y//2) not in free:
                selected.add((x,y))
    selected.update((2*i,2*j) for i,j in free)
    if want is not None:
        assert len(selected)<=want<=len(selected|C)
        selected.update(sorted(C-selected)[:want-len(selected)])
    assert sombra(sombra(selected))==E
    return selected

def synthetic():
    W=86
    T=41
    E,Q,F0,sigma=align(W,[W-T])
    count=0
    for h in (6,12):
        spots=slots(W,T,h)
        for k in range(1,min(len(spots),11)+1):
            rect=spots[:k]
            for b in range(3):
                S=fill(E,Q,rect,b)
                assert 3*len(S)-len(sombra(S))==F0+2*b
                assert len(E)-len(sombra(S))==len(Q)+(3 if h==6 else -3)*k-b
                count+=1
    S=fill(E,Q,[(0,0,12,12),(0,12,12,12),(12,0,6,12)],2)
    assert len(E)-len(sombra(S))==len(Q)-35
    print('Tableros con rectángulos',count+1)

def geometry(u,d,long):
    weights={i:1+(i>=u) for i in range(u+d)}
    lines=completar(weights,long)
    h=perfil(weights,lines)
    W=u+2*d-4
    cuts=[w-4 for L in lines if (w:=sum(weights[x] for x in L))>4]
    E,Q,F0,s=align(W,cuts)
    D=h[-3]-h[-2]
    F=3*h[-1]-h[-2]
    g=h[-2]-h[-1]-2*D
    r=len(Q)-D
    assert r>=0 and F>=F0+4
    p=min(r//3,max(0,ceil((g-F+s)/8)))
    b=r-3*p
    places=slots(W,W-max(cuts,default=0),12)
    assert p<=len(places) and F>=F0+2*b and g>=8*p
    S=fill(E,Q,places[:p],b,h[-1])
    assert len(S)==h[-1] and len(sombra(S))==h[-2] and len(E)==h[-3]
    layer={(x,y,W+1-x-y) for x,y in S}
    for degree in reversed(range(len(h))):
        assert len(layer)==h[degree]
        layer={v[:j]+(v[j]-1,)+v[j+1:] for v in layer for j in range(3) if v[j]}
    print('Unitarios',u,'dobles',d,'largas',len(long),'marcas',len(S),'parches',p)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Se requieren aserciones')
    print('Python',python_version())
    small()
    capacity()
    synthetic()
    for u in (6,7,8):
        geometry(u,32,[])
        geometry(u,32,[(i,u+2*i,u+2*i+1) for i in range(u)])
