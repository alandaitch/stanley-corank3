"""Panales donde cada generador representa entre una y B unidades sobre la misma recta."""
from collections import Counter
from itertools import accumulate,combinations,product
from math import comb
from random import Random
from rev_dos_listas_y_cuotas import rational

def pane(segments,f,K):
    r=sum(segments);freq=Counter(segments);b=freq.most_common(1)[0][0]
    A=(8*K//b+1)*b;B=A+1
    L=15*A+b-1 # ambas fronteras horizontales pertenecen a su segmento
    verts=set();edges=set();groups=[]
    def trace(u,di,n):
        x,y=u;dx,dy=di
        return [(x+i*dx,y+i*dy) for i in range(n+1)]
    def block(seq):
        assert len(seq)%b==0
        groups.extend(seq[j:j+b] for j in range(0,len(seq),b))
    dirs=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
    for j in range(f):
        p=(-j*B,j*(A+B))
        for e,(direction,n) in enumerate(zip(dirs,(L,A,B,L,A,B))):
            path=trace(p,direction,n);p=path[-1];verts.update(path)
            edges.update(tuple(sorted((u,v))) for u,v in zip(path,path[1:]))
            if e==0:
                if j==0:block(path)
            elif e==3:block(path)
            elif e in (1,4):block(path[1:])
            else:block(path[1:-1])
    assert sorted(sum(groups,[]))==sorted(verts)
    assert len(groups)<=freq[b]
    freq[b]-=len(groups)
    x=L;y=A
    for h,num in sorted(freq.items()):
        for _ in range(num):
            path=trace((x,y),(1,0),h);x+=h
            verts.update(path);edges.update(tuple(sorted((u,v))) for u,v in zip(path,path[1:]))
            groups.append(path[1:])
    assert len(verts)==r and Counter(map(len,groups))==Counter(segments)
    ids={v:j for j,G in enumerate(groups) for v in G}
    pairs={tuple(sorted((ids[u],ids[v]))) for u,v in edges if ids[u]!=ids[v]}
    assert len(pairs)==len(groups)+f-1
    return groups,pairs

def main():
    rng=Random(13840);stats=Counter()
    # Entre unidades usamos planos afines sobre F_q; cada núcleo posee una dirección.
    # Las direcciones reales de las rectas mixtas son todas distintas.
    for q in (83,89,97):
        base=[(0,0,1),(1,0,1),(2,0,1),(0,1,1)]
        lines=rational(base);W=[2,1,3,2];r=q*q+1
        # La unidad adicional está sobre una vieja recta de tres clases.
        old=next(l for l in lines if len(l)==3)
        N=r+sum(W);d=N-3;K=1+max(sum(W[i] for i in l)+(l==old) for l in lines)
        groups_by=[];pure=0
        extra=len(W)+q*q; germ=[]
        for l in lines:germ.append(tuple(l)+( (extra,) if l==old else () ))
        def point(x,y):return len(W)+x*q+y%q
        for p in range(len(W)):
            lengths=[]
            for off in range(q):
                b=1+(q+p)%4
                a=[point(x,p*x+off) for x in range(q)]
                bins=[]
                for i in range(0,q-8,b):bins.append(a[i:min(i+b,q-8)])
                k=q-8
                while k<q:
                    h=rng.randrange(1,5);bins.append(a[k:k+h]);k+=h
                lengths.extend(map(len,bins));germ.extend((p,*bin_) for bin_ in bins if len(bin_)>1)
            if p not in old:lengths.append(1)
            groups_by.append(lengths)
        # Nueva dirección libre, dividida en triples efectivas.
        pure=q*(q//3);base_holes=Counter();active_edges=Counter()
        for off in range(q):
            for j in range(q//3):germ.append(tuple(point(x,len(W)*x+off) for x in range(3*j,3*j+3)))
        # Catálogo geométrico independiente; las parejas sobrantes son ordinarias.
        allw=W+[1]*r;usedpairs=set();mm=Counter();degs=[len(allw)-1]*len(W)
        masses=Counter(allw)
        for a,va in masses.items():
            for b,vb in masses.items():
                if a>b or a+b<3:continue
                mm[a+b]+=comb(va,2) if a==b else va*vb
        for l in germ:
            if len(l)<=2:continue
            E={tuple(sorted((i,j))) for i,j in combinations(l,2)}
            assert not (usedpairs&E);usedpairs.update(E)
            for i,j in E:
                if allw[i]+allw[j]>=3:mm[allw[i]+allw[j]]-=1
            mm[sum(allw[i] for i in l)]+=1
            for i in l:
                if i<len(W):degs[i]-=len(l)-2
        for a,s in zip(W,degs):mm[a]-=s-1
        stats['rectas largas reales']+=sum(len(l)>2 for l in germ)
        all_gens=[];ys=4*K
        for l in lines:
            w=sum(W[i] for i in l)+(l==old)
            if w>=3:all_gens.append((K,ys,N-w-K-ys))
            ys+=5*K
        delta=Counter()
        for l in lines:delta[sum(W[i] for i in l)+(l==old)]+=1
        for p,lengths in enumerate(groups_by):
            f=sum(p in l for l in lines);a=W[p];Kp=max(K,a+max(lengths)+1)
            G,edges=pane(lengths,f,Kp)
            stage=[v for g in G for v in g];xx,yy=zip(*stage);dx=K-min(xx);dy=ys-min(yy)
            # Al desplazar franjas muy grandes permitimos usar un n de muestra holgado.
            D=d-a+2;gens=[]
            for P in G:
                gg=tuple(map(min,zip(*[(x+dx,y+dy,D-x-dx-y-dy) for x,y in P])))
                assert sum(gg)==D-len(P)+1;gens.append(gg)
            for i,j in edges:
                m=tuple(map(max,zip(gens[i],gens[j])));assert sum(m)==D+1
                active_edges[m]+=1
            all_gens.extend(gens)
            for l in lengths:delta[a+l]+=1
            delta[a]-=len(lengths)+f-1
            ys+=max(yy)-min(yy)+5*K
            stats['segmentos contraidos']+=len(G);stats['panales']+=1
        assert all(min(v)>=0 for v in all_gens)
        # Unión de conos truncados; Euler de la subgráfica vale 1 en todo monomio omitido.
        def expand(v):
            for t in range(d-sum(v)+1):
                for i in range(t+1):
                    for j in range(t+1-i):
                        yield v[0]+i,v[1]+j,v[2]+t-i-j
        for g in all_gens:base_holes.update(expand(g))
        for g,k in active_edges.items():
            for u in expand(g):base_holes[u]-=k
        assert set(base_holes.values())=={1}
        holes=set(base_holes);parents=set()
        for h in holes:
            for i in range(3):
                if h[i]:parents.add(h[:i]+(h[i]-1,)+h[i+1:])
        # Cada superviviente fronterizo conserva al menos un hijo.
        assert all(any(h[:i]+(h[i]+1,)+h[i+1:] not in holes for i in range(3)) for h in parents-holes)
        # Cobro de las triples nuevas lejos de todos los agujeros viejos.
        degd={v for v in holes if sum(v)==d};near=set(degd)
        for v in degd:
            for i,j in product(range(3),repeat=2):
                h=list(v);h[i]-=1;h[j]+=1;near.add(tuple(h))
        new=[]
        for x in range(d+1):
            for y in range(0,d-x+1):
                v=x,y,d-x-y
                if (x+2*y)%3 and v not in near:new.append(v)
                if len(new)==pure:break
            if len(new)==pure:break
        assert len(new)==pure
        holes.update(new);delta[3]+=pure
        for v in new:
            for i in range(3):
                if not v[i]:continue
                h=v[:i]+(v[i]-1,)+v[i+1:]
                assert h in holes or any(h[:j]+(h[j]+1,)+h[j+1:] not in holes for j in range(3))
        assert all(mm[w]==delta[w] for w in range(3,max(mm)+1)),(mm,delta)
        dd=Counter(map(sum,holes))
        for u in range(K+6):
            target=sum(cnt*comb(d-u-N+w+2,2) for w,cnt in delta.items() if d-u>=N-w)
            assert dd[d-u]==target
        stats['monomios omitidos']+=len(holes);stats['padres de borde']+=len(parents-holes);stats['triples puras']+=pure
    print(dict(stats))
if __name__=='__main__':main()
