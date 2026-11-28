"""Comprueba por cada monomio afectado el grafo de divisores y la pureza."""
from itertools import combinations
from collections import Counter
from math import comb
from random import Random
from rev_dos_listas_y_cuotas import rational

def tiles(radius,faces,r):
    m=radius
    L=m*((r-4*faces*m+faces-1)//((faces+1)*m));assert L>=m
    V=set();E=set()
    def connect(u,v):
        V.update([u,v]);E.add(tuple(sorted((u,v))))
    for j in range(faces):
        start=x,y=-j*m,2*j*m
        for dx,dy,length in [(1,0,L),(0,1,m),(-1,1,m),(-1,0,L),(0,-1,m),(1,-1,m)]:
            for _ in range(length):
                p=(x+dx,y+dy);connect((x,y),p);x,y=p
        assert (x,y)==start
    assert len(V)==(faces+1)*L+4*faces*m-faces+1
    for j in range(r-len(V)):connect((0,-j),(0,-j-1))
    assert len(V)==r and len(E)==r+faces-1
    return V,E

def translated(v,dx,dy,D):
    x,y=v;x+=dx;y+=dy;return x,y,D-x-y

def audit(pts,weights,r,stats):
    lines=rational(pts);N=r+sum(weights);d=N-3
    K=max(sum(weights[i] for i in l) for l in lines)+1
    V=[];E=[];y=3*K
    for l in lines:
        w=sum(weights[i] for i in l)
        if w>=3:V.append((2*K,y,N-w-2*K-y))
        y+=4*K
    for i,w in enumerate(weights):
        if w<2:continue
        f=sum(i in l for l in lines)
        raw,wire=tiles(8*K,f,r);xx,yy=zip(*raw)
        dx=2*K-min(xx);dy=y-min(yy);D=d-w+2
        conv=lambda v:translated(v,dx,dy,D)
        V.extend(map(conv,raw));E.extend((conv(a),conv(b)) for a,b in wire)
        y+=max(yy)-min(yy)+4*K
    assert min(min(v) for v in V)>=0
    # Un generador antiguo aislado se cuenta como un vértice con grado propio.
    seen=Counter();components=Counter()
    def add(v,sign):
        x,y,z=v
        for q in range(d-sum(v)+1):
            for a in range(q+1):
                for b in range(q-a+1):
                    s=(x+a,y+b,z+q-a-b)
                    components[s]+=sign
                    if sign==1:seen[s]+=1
    for v in V:add(v,1)
    for u,v in E:add(tuple(map(max,zip(u,v))),-1)
    assert set(components.values())=={1} and components.keys()==seen.keys()
    stats['vecindades de divisores']+=len(seen)
    # Basta examinar predecesores de alguno de los agujeros.
    holes=set(seen);parents=set()
    for v in holes:
        for i in range(3):
            if v[i]:parents.add(v[:i]+(v[i]-1,)+v[i+1:])
    for v in parents-holes:
        assert any(v[:i]+(v[i]+1,)+v[i+1:] not in holes for i in range(3))
    stats['padres candidatos']+=len(parents-holes)
    deficit=Counter(map(sum,seen))
    nu=Counter(sum(weights[i] for i in l) for l in lines)
    for i,w in enumerate(weights):
        nu[w+1]+=r;nu[w]-=sum(i in l for l in lines)-1+r
    for depth in range(K+2):
        h=d-depth
        expect=sum(mult*comb(h-N+w+2,2) for w,mult in nu.items() if h>=N-w)
        assert deficit[h]==expect
    stats['centros y grillas']+=sum(w>1 for w in weights);stats['espacios']+=1

def main():
    rng=Random(91162);stats=Counter()
    p=[(0,0,1),(1,0,1),(2,0,1),(1,1,1),(0,1,1)]
    for t in range(16):
        pts=p[:3+t%3] if t%3 else [p[0],p[2],p[4]]
        w=[rng.randrange(1,4) for _ in pts];w[0]=2+t%2
        r=3200+43*t
        audit(pts,w,r,stats)
    print(dict(stats))
if __name__=='__main__':main()
