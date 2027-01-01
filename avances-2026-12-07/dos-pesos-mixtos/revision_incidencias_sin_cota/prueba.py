"""Incidencias, control por bases y contracciones. Python 3."""
from itertools import combinations
from random import Random

def dual(lines,w):
    # Calcular h por inactividad externa de bases de rango tres.
    pts=[p for p,a in enumerate(w) for _ in range(a)]
    span={e:set(L) for L in lines for e in combinations(sorted(L),2)}
    n=len(pts)
    def basis(x,y,z):
        a,b,c=pts[x],pts[y],pts[z]
        return a!=b and c not in span[min(a,b),max(a,b)]
    h=[0]*(n-2)
    for x,y,z in combinations(range(n),3):
        if basis(x,y,z):
            e=sum((i>x and basis(i,y,z)) or (i>y and basis(x,i,z)) or
                  (i>z and basis(x,y,i)) for i in range(n) if i not in (x,y,z))
            h[e]+=1
    return h

def T(L,w):
    z=[0]*(sum(w[x] for x in L)-1)
    a=0
    for x in L:
        for i in range(a):
            for j in range(w[x]):z[i+j]+=1
        a+=w[x]
    return z

def geometries():
    rng=Random(17719)
    for _ in range(500):
        m=rng.randint(4,9)
        w=[rng.choice([1,1,1,2,2,3,4]) for x in range(m)]
        rem=set(combinations(range(m),2))
        lines=[]
        for __ in range(m):
            L=sorted(rng.sample(range(m),rng.randint(3,m-1)))
            edges=set(combinations(L,2))
            if edges<=rem:
                rem-=edges
                lines.append(tuple(L))
        lines.extend(sorted(rem))
        yield lines,w

def test():
    pairs=coef=coll=ordinary=point=0
    for lines,w in geometries():
        n=sum(w)
        m=len(w)
        f=[sum(x in L for L in lines) for x in range(m)]
        h=dual(lines,w)
        W={L:sum(w[x] for x in L) for L in lines}
        F=sum((f[x]-1) for x in range(m) if w[x]==1)
        assert F==3*h[-1]-h[-2]
        assert all(F<=2*m*(m-len(L)) for L in lines)
        q=[h[-1]]+[a-b for a,b in zip(h[-2::-1],h[::-1]) if a>b]
        s=len(q)
        t={L:T(L,w) for L in lines}
        for L,z in t.items():
            assert 2*z[0]-sum(z[1:2])==sum(w[x]==1 for x in L)
            for j in range(1,len(z)+1):
                D=(j+1)*z[j-1]-j*sum(z[j:j+1])
                assert D>=0 and (D>0)==any(w[x]<=j for x in L)
                coef+=1
        if max(w)<=s:
            ordinary+=1
            assert sum(max(0,z-s-1) for z in W.values())<=n-s-1
            for L in lines:
                for x,y in combinations(L,2):
                    pairs+=1
                    assert n-W[L]<=(s+1)*(f[x]+f[y]-2)
            for j in range(1,s):
                H={x for x in range(m) if w[x]>=j+2}
                if j+1<s:
                    t1=sum(W[L]>=j+2 and not H.intersection(L) for L in lines)
                    t2=1-len(H)+sum(max(0,len(H.intersection(L))-1) for L in lines)
                    assert q[j]-q[j+1]==t1-t2
                    if H and any(H.issubset(L) for L in lines):
                        assert not t2
                for p in H:
                    assert q[j]>=sum(f[x]-1 for x in H-{p})
                if max(w)<=j:
                    e=q[j:]+[0,0]
                    assert all(a+c>=2*b for a,b,c in zip(e,e[1:],e[2:]))
                    coll+=1
        for p in range(m):
            G=[L for L in lines if p not in L]
            d=max(2,max(len(t[L]) for L in G))
            v=[sum(t[L][j] for L in G if j<len(t[L])) for j in range(d)]+[0,0]
            assert 2*v[0]-v[1]==F-(w[p]==1)*(f[p]-1)
            for j in range(1,d):
                H={x for x in range(m) if x!=p and w[x]>=j+1}
                assert sum(f[x]-1 for x in H)<=v[j]
                if not H:
                    assert v[j]+v[j+2]>=2*v[j+1]
                assert v[j]-v[j+1]==sum((W[L]>=j+2)-sum(w[x]>=j+2 for x in L) for L in G)
                if w[p]>=j+1 and j<s:
                    assert q[j]==sum(max(0,sum(min(w[x],j+1) for x in L)-j-1) for L in G)
                point+=1
    print("Pendientes, casos ordinarios, parejas, colas convexas y cortes por punto")
    print(coef,ordinary,pairs,coll,point)

def triangles(b):
    for i in range(1,b+1):
        d={}
        z=[0]*(b+1)
        for flip in range(2):
            q=[0]*(b+1)
            for x in reversed(range(-1,b+2)):
                for y in reversed(range(-1,b+2)):
                    mark=min(x,y)<0 or x+y>=i or (flip and x==y==0)
                    d[x,y]=a=0 if mark else min(d[x+1,y],d[x,y+1])+1
                    q[a]+=1
            if flip:
                z[0]+=1; z[i]-=1
                assert z==q
            else:
                assert q[1:i+1]==list(range(i,0,-1))
                z=q
if __name__=='__main__':
    test()
    triangles(60)
    print("Triángulos con cuatro bordes y ajustes",60)
