"""Control independiente de Edades sin cota. Python 3, sin dependencias."""
from itertools import combinations, product
from math import comb
from random import Random

rng=Random(1876)

def dual(lines,w):
    # Actividad de las bases por orden de los índices de los elementos
    pts=[a for a,c in enumerate(w) for _ in range(c)]
    span={tuple(a):set(L) for L in lines for a in combinations(sorted(L),2)}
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

def rect(a,b):
    v=[0]*(a+b-1)
    for i in range(a):
        for j in range(b):
            v[i+j]+=1
    return v

def mats():
    counts=[0,0,0]
    for _ in range(700):
        m=rng.randint(3,10)
        w=[rng.randint(1,5) for p in range(m)]
        rem=set(combinations(range(m),2))
        lines=[]
        for __ in range(m):
            L=sorted(rng.sample(range(m),rng.randint(2,m-1)))
            edges=set(combinations(L,2))
            if edges <= rem:
                rem-=edges
                lines.append(L)
        lines.extend(sorted(rem))
        n=sum(w)
        h=dual(lines,w)
        r=n-3
        if not r or h[-1]>=h[-2]: continue
        # El máximo a la derecha, incluida una meseta
        s=h[::-1].index(max(h))+1
        q=[h[-1]]+[h[-1-i]-h[-i] for i in range(1,s)]
        assert all(x>0 for x in q)
        H=[sum(max(a-1-i,0) for a in w)-n+i+1 for i in range(s)]
        V=[0]*s
        p=w.index(max(w))
        heavy=w[p]>s
        for L in lines:
            a=[w[i] for i in L]
            rng.shuffle(a)
            take=(p not in L) if heavy else sum(a)<=s+1
            if take: assert sum(a)<=s+1
            for d,b in enumerate(a[:-1]):
                for i,c in enumerate(rect(b,sum(a[d+1:]))[:s]):
                    H[i]+=c
                    if take: V[i]+=c
        assert q==H
        assert max(abs(x-y) for x,y in zip(q,V)) <= (0 if heavy else 4*s*n)
        counts[heavy]+=1
        counts[2]+=len(q)
    print("Matroides sin/con peso alto y coeficientes",*counts)

def toro(l):
    # Generar sólo marcas. Calcular distancias sobre el cociente en t,x.
    w=2*l-1
    d=[[0]*w]
    top=[0]*l
    bottom=[0]*l
    for t in range(1,2*l):
        z=set()
        if t<l: z.update(range(l,2*l-t))
        if t==l: z.add(0)
        if t==2*l-1: z.update(range(1,l))
        row=[0 if i in z else 1+min(d[-1][i],d[-1][(i+1)%w]) for i in range(w)]
        assert max(row)<l
        if t<l:
            spec=[min(t,max(0,l-i,i-(2*l-t)+1)) for i in range(w)]
        elif t<2*l-1:
            u=t-l
            spec=[u if i==0 or i>=w-u else max(u+1,l-i,i-l+1+u) for i in range(w)]
        else: spec=[0 if 1<=i<l else l-1 for i in range(w)]
        assert spec==row,(l,t,spec,row)
        for j in row:
            (top if t<l else bottom)[j]+=1
        d.append(row)
    assert top[1:]==[3*l-3*j-1 for j in range(1,l)]
    assert bottom[1:]==[4*j for j in range(1,l)]
    assert top[0]+bottom[0]+w==l*(l+1)//2+w
    return [x+y+(not j)*w for j,(x,y) in enumerate(zip(top,bottom))]

def corrections():
    n=m=h=0
    for l in range(2,129):
        u=toro(l)
        n+=sum(u)
        for a in range(1,(l+1)//2+1):
            b=l+1-a
            rr=rect(a,b)+[0,0]
            for j in range(1,l+2):
                d=(j+1)*rr[j-1]-j*rr[j]
                assert 0<=d<=2*l*l and (d>0)==(a<=j<=l)
            for i in range(l):
                assert rr[i]+max(0,a-1-i)==l-max(b,i+1)+1
            m+=1
        if l<=12:
            for v in product([-1,0,1],repeat=l):
                q=[2*x for x in u]
                for j in reversed(range(l-1)):
                    z=v[j]-v[j+1]+q[j+1]-q[j]
                    if z<0:
                        assert j==0
                        q=[x-z*(1+bool(i)) for i,x in enumerate(q)]
                    else:
                        for i in range(j+1): q[i]+=z
                extra=10*l*l+v[0]-q[0]
                assert extra>=0 and all(x+extra-y==10*l*l for x,y in zip(q,v))
                h+=1
    print("Celdas periódicas, rectángulos y correcciones",n,m,h)

def prueba_franja(s,j):
    width=rng.randint(14*s,20*s)
    g=[rng.randint(7*s,18*s) for _ in range(width)]
    g.sort(reverse=True)
    inside={}
    lifted={}
    for x in reversed(range(width)):
        for y in reversed(range(g[x])):
            inside[x,y]=1+min(inside.get((x+1,y),0),inside.get((x,y+1),0))
            lifted[x,y]=(0 if x%(2*s)==y%s==0 else max(0,j-x%s-y%s))
    def dist(marks):
        d={}
        for x,y in inside:
            d[x,y]=0 if (x,y) in marks else 1+min(d.get((x+1,y),s),d.get((x,y+1),s))
            assert d[x,y]<s
        return d
    marks={c for c in inside if inside[c]<=s or lifted[c]==0}
    init=dist(marks)
    n=max(width,g[0])
    assert sum(a<=2*s for a in inside.values())<=4*s*n
    assert all(inside[c]<=2*s or init[c]==lifted[c] for c in inside)
    periods=[(x,y) for x in range(0,width,2*s) for y in range(0,g[x],s)
             if inside.get((x+2*s-1,y+s-1),0)>2*s]
    assert len(inside)-len(periods)*2*s*s<=4*s*n+4*s*n*2*s*s
    for step in [0,s]:
        corners={(x+step,y) for x,y in periods}
        d=dist(marks ^ corners)
        assert all(d[c]==(j-init[c] if c in corners else init[c]) for c in d)
    return len(periods)

if __name__=="__main__":
    mats()
    corrections()
    print("Períodos con ambos ajustes",sum(prueba_franja(s,j) for s in range(2,14) for j in range(1,s)))
