"""Construcción universal. Usa las incidencias reales y permite ceros formales."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from tres_masas_completo import avoiding, ordinary
from ciclo_sin_inicio import construct as untethered


def arcs(w,c,M,N,start):
    # El inicio puede pesar más que las dos guardas. Ya pertenece a todos los K iniciales.
    m,n,s=map(c.index,(M,N,start))
    if not (0<(s-m)%len(c)<(n-m)%len(c)):m,n=n,m
    a=[c[(m+j)%len(c)] for j in range(1,(n-m)%len(c))]
    b=[c[(n+j)%len(c)] for j in range(1,(m-n)%len(c))]
    assert len(a)%2 and len(b)%2 and start in a
    i=j=a.index(start);word=[start]
    while j-i<len(a)-1:
        if i and j+1<len(a):
            word+=sorted((a[i-1],a[j+1]),key=w.__getitem__);i-=1;j+=1
        elif i:
            word.extend((a[i-1],a[i-2]));i-=2
        else:
            word.extend((a[j+1],a[j+2]));j+=2
    r=len(b)//2;rest=[b[r]]
    for j in range(1,r+1):rest+=sorted((b[r-j],b[r+j]),key=w.__getitem__,reverse=True)
    return word,rest


def proof_order(w,cyc,top,triangle):
    loc={v:i for i,c in enumerate(cyc) for v in c};counts=Counter(loc[v] for v in top)
    if len(counts)==1:
        q=loc[top[0]];c=cyc[q]
        if triangle:
            f,a,b=top
        else:
            a,b=next((v,u) for i,v in enumerate(top) for u in top[:i] if (c.index(v)-c.index(u))%2==0)
            f=next(v for v in top if v not in (a,b))
        assert (c.index(a)-c.index(b))%2==0
        first,last=arcs(w,c,a,b,f)
        mid=[v for j,d in enumerate(cyc) if j!=q for v in ordinary(d,w,d[0],True)]
        return a,b,f,first+mid+last,'triángulo' if triangle else 'un ciclo'
    if len(counts)==2:
        a,b=[v for v in top if counts[loc[v]]==2]
        f=next(v for v in top if v not in (a,b));j=loc[a]
        others=sorted([i for i in range(len(cyc)) if i!=j],key=lambda i:i!=loc[f])
        start=[v for i in others for v in ordinary(cyc[i],w,f if i==loc[f] else cyc[i][0])]
        c=cyc[j];M,N=sorted((a,b),key=w.__getitem__,reverse=True)
        end=[] if len(c)==2 else [c[t] for t in untethered([w[v] for v in c],c.index(M),c.index(N))]
        return a,b,f,start+end,'dos ciclos'
    a,b,f=top;da,db=loc[a],loc[b]
    others=sorted([i for i in range(len(cyc)) if i not in (da,db)],key=lambda i:i!=loc[f])
    start=[v for i in others for v in ordinary(cyc[i],w,f if i==loc[f] else cyc[i][0])]
    b0=next(v for v in cyc[db] if v!=b)
    return a,b,f,start+avoiding(cyc[db],w,b,b0,'abrir')+avoiding(cyc[da],w,a,None,'centro'),'tres ciclos'


def wall_for(sizes,tau,margin):
    # Busca una permutación numérica de los grupos; el teorema construye estos cortes sin búsqueda.
    # Se memoizan únicamente fracasos de una composición residual.
    from functools import cache
    possible=sorted(set(sizes));counts=tuple(sizes.count(s) for s in possible);pre=list(accumulate(tau))
    @cache
    def visit(rem):
        j=len(sizes)-sum(rem);current=sum((a-b)*v for a,b,v in zip(counts,rem,possible))
        if 2*j==len(tau):return ()
        for k,g in enumerate(possible):
            z=current+g
            if rem[k] and pre[2*j+1]<=z<=pre[2*j]+margin:
                new=list(rem);new[k]-=1;after=visit(tuple(new))
                if after is not None:return (z,)+after
        return None
    return visit(counts)


def padded(w,actual,rng):
    n=len(w);out=[]
    for ed in actual:
        paired={p for e in ed for p in e};ids=list(range(n,n+n));rng.shuffle(ids);row=list(ed)
        for i in sorted(set(range(n))-paired):row.append((i,ids.pop()))
        for j in range(0,len(ids),2):row.append(tuple(ids[j:j+2]))
        out.append(row)
    return w+[0]*n,out


def certificate(real,actual,rng):
    w,cols=padded(real,actual,rng);top=sorted(range(len(real)),key=w.__getitem__,reverse=True)[:3]
    ideal=lambda row:next((set(e) for e in row if len(set(e)&set(top))==2),None)
    hashes=[ideal(row) for row in cols]
    triangle=all(hashes)
    if triangle:
        assert len({frozenset(g) for g in hashes})==3
        A=hashes.index(set(top[1:]))
    else:A=hashes.index(None)
    B,C=[j for j in range(3) if j!=A]
    mates=[{a:b for x,y in cols[j] for a,b in ((x,y),(y,x))} for j in (B,C)]
    used=set();cyc=[]
    for first in range(len(w)):
        if first in used:continue
        word=[];v=first
        while v not in used:
            used.add(v);word.append(v);v=mates[(len(word)-1)%2][v]
        cyc.append(word)
    a,c,f,tau,mode=proof_order(w,cyc,top,triangle)
    assert tau[0]==f and sorted(tau+[a,c])==list(range(len(w)))
    tw=[w[v] for v in tau];W=sum(w)
    for x,y in ((a,c),(c,a)):
        bc=wall_for([w[i]+w[j] for i,j in cols[B]],tw,w[y])
        if bc is None:continue
        cc=wall_for([w[i]+w[j] for i,j in cols[C]],tw,w[x])
        if cc is not None:a,c=x,y;break
    else:raise AssertionError((w,cols,tau,mode))
    row=cols[A];left=next(e for e in row if a in e);right=next(e for e in row if c in e)
    ef=next(e for e in row if f in e)
    if triangle:
        assert left==right and ef!=left
        ordA=[left,*[e for e in row if e not in (left,ef)],ef]
        u=next(v for v in ef if v!=f)
        pi=[a,*[v for g in ordA[1:-1] for v in g],u,c]
    else:
        assert left!=right
        ordA=[left,*[e for e in row if e not in (left,right)],right]
        j=ordA.index(ef)
        pi=[v for i,g in enumerate(ordA) for v in sorted(g,key=w.__getitem__,reverse=i<j) if v!=f]
        # Igualdades pueden permutarse en los grupos extremos.
        if pi[0]!=a:pi[0],pi[1]=pi[1],pi[0]
        if pi[-1]!=c:pi[-1],pi[-2]=pi[-2],pi[-1]
    ac=tuple(accumulate(w[u]+w[v] for u,v in ordA))[:-1]
    z=0;box=[]
    for i in tau:
        z+=w[i]
        if i in pi:pi.remove(i)
        x=0
        for j in pi[:-1]:
            x+=w[j];y=W-z-x
            if min(x,y,z)<=0:continue
            assert any(x<=s<=W-y for s in ac)
            assert any(z<=s<=W-x for s in bc)
            assert any(z<=s<=W-y for s in cc)
            box.append((x,y,z))
    return box,(ac,bc,cc),(A,B,C),mode


def histogram(real,actual,centers,box,walls,which):
    n=len(real);W=sum(real);A,B,C=which;dims=(centers[C],centers[B],centers[A])
    seeds=[tuple(t+s for t,s in zip(dims,v)) for v in box]
    for cuts,(i,x,y) in zip(walls,((2,0,1),(1,2,0),(0,2,1))):
        for cut in set(cuts):
            if cut in (0,W):continue
            v=list(dims);v[x]+=cut;v[y]+=W-cut;seeds.append(v)
        v=list(dims);v[i]+=W;seeds.append(v)
    full=sum(real+centers);height={}
    for x,y,z in seeds:
        assert x+y+z==full
        for i in range(x):
            for j in range(y):height[i,j]=max(z,height.get((i,j),0))
    num=Counter()
    for (i,j),h in height.items():num[i+j]+=1;num[i+j+h]-=1
    hh=list(accumulate(num[d] for d in range(full-2)))
    labels=centers+real;non=[(i,u+3,v+3) for i,s in enumerate(actual) for u,v in s]
    marked={tuple(sorted((u,v))) for e in non for u,v in combinations(e,2)}
    lines=non+[e for e in combinations(range(n+3),2) if e not in marked]
    expected=Counter({0:1})
    for e in lines:expected[full-sum(labels[a] for a in e)]-=1
    for u,v in enumerate(labels):expected[full-v]+=sum(u in L for L in lines)-1
    mat=[expected[d] for d in range(full-2)]
    for _ in range(3):mat=list(accumulate(mat))
    assert mat==hh
    return sum(hh)


if __name__=='__main__':
    rng=Random(357154);stats=Counter()
    for n in range(3,27):
        for i in range(26):
            w=[rng.randrange(1,8 if i<7 else 1000) for _ in range(n)]
            top=sorted(range(n),key=w.__getitem__,reverse=True)[:3]
            actual=[];seen=set()
            for c in range(3):
                mandatory=tuple(sorted([top[c-1],top[c]])) if i%3==0 else None
                fac=[mandatory] if mandatory else []
                vertices=[p for p in range(n) if not mandatory or p not in mandatory];rng.shuffle(vertices)
                for j in range(1,len(vertices),2):
                    e=tuple(sorted(vertices[j-1:j+1]))
                    if (not mandatory or not set(e)<=set(top)) and e not in seen and rng.random()<0.84:
                        fac.append(e)
                assert not seen&set(fac);seen.update(fac);actual.append(fac)
            box,walls,pos,mode=certificate(w,actual,rng);stats[mode]+=1;stats['cajas']+=len(box)
            if n<=14 and i<7:stats['monomios']+=histogram(w,actual,[rng.randint(1,5) for c in range(3)],box,walls,pos)
    print(dict(stats))
