# Control independiente con Python 3. Codex para Alan Daitch.
from itertools import product, combinations, accumulate
from random import Random
from collections import Counter
from bisect import bisect_left

rng=Random(292172)
stats=Counter()
def orders(*raw):
    p=[list(map(int,a)) for a in raw]
    for i,j in combinations(p[0],2):
        assert any(a.index(i)>a.index(j) for a in p)
    return p
p4=orders('0123','0321','1320')
p6=orders('012345','351402','425031')
assert len({frozenset(a[i:i+2]) for a in p6 for i in range(5)})==15
assert len({frozenset(a[i:i+2]) for a in p4 for i in [0,2]})==6

def target(w,edges):
    n,m=sum(w),len(w)
    h=[0]*(n+1)
    h[0]=1
    for i,j in combinations(range(m),2):
        h[n-w[i]-w[j]]-=1
    for t in w:
        h[n-t]+=m-2
    for i,j,k in edges:
        h[n-w[i]-w[j]-w[k]]-=1
        for u,v in combinations((i,j,k),2):
            h[n-w[u]-w[v]]+=1
        for u in (i,j,k):
            h[n-w[u]]-=1
    for _ in range(3):h=list(accumulate(h))
    return h[:n-2]

def actual(n,sites):
    heights=[[0]*(n+1) for _ in range(n+1)]
    for x,y,z in sites:
        assert min(x,y,z)>0 and x+y+z==n
        heights[x][y]=max(heights[x][y],z)
    h=[0]*n
    for x in range(n-1,0,-1):
        for y in range(n-x,0,-1):
            z=heights[x][y]=max(heights[x][y],heights[x+1][y],heights[x][y+1])
            if z:
                h[x+y-2]+=1
                h[x+y-2+z]-=1
    return list(accumulate(h))[:n-2]

def nucleus(weights,words):
    return [tuple(sum(w for w,j in zip(weights,q) if j==i) for i in range(3)) for q in words]

def search(p):
    m=len(p[0])
    allowed=[]
    for q in product(range(3),repeat=m):
        if len(set(q))<3:continue
        if all(max(a.index(k) for k in range(m) if q[k]==i) <
               min(a.index(k) for k in range(m) if q[k]==(i+1)%3)
               for i,a in enumerate(p)):allowed.append(q)
    kernels=list(combinations(allowed,(m-1)*(m-2)//2))
    for w in [[1]*m,list(range(1,m+1)),list(range(m,0,-1)),[2**i for i in range(m)]]:
        expect=target(w,[])
        kernels=[k for k in kernels if actual(sum(w),nucleus(w,k))==expect]
    assert kernels
    print('nucleo',m,'compatibles',len(allowed),'conjuntos',len(kernels),
          'elegido',','.join(''.join(map(str,x)) for x in kernels[0]))
    return kernels[0]

core4,core6=search(p4),search(p6)

def split(p,w,edges,cycles,short):
    # Una componente por ciclo. Todas las aristas fuera del ciclo son de árboles.
    groups=[[],[],[]]
    for cy in cycles:
        cc=[edges[frozenset([u,v])] for u,v in zip(cy,cy[1:]+cy[:1])]
        if short:
            h=min(cy,key=lambda i:w[i])
            i=cy.index(h)
            pair={cc[i],cc[i-1]}
            axis=next(x for x in range(3) if pair in (set(p[x][:2]),set(p[x][-2:])))
            groups[axis].append((cy,h))
        else:
            out=[c for e,c in edges.items() if len(set(cy)&e)==1]
            def fits(a):
                l=min(map(a.index,cc))
                r=max(map(a.index,cc))
                return not set(a[l:r+1])&set(out)
            axis=next(x for x in range(3) if fits(p[x]))
            groups[axis].append((cy,None))
    return groups

def component(perm,w,edge,adj,cy,h0,word,emit):
    # Suprimimos una arista del ciclo, probando cada orientación admisible.
    options=[]
    for row in (cy,cy[::-1]):
        for i in range(len(row)):
            v=row[i:]+row[:i]
            c=[perm.index(edge[frozenset((a,b))]) for a,b in zip(v,v[1:]+v[:1])]
            if w[v[-2]]<w[v[0]]:continue
            if h0 is not None:
                if v[0]==h0 and c[-1] in (0,len(perm)-1):
                    options.append((v,c[0]>c[-1],None))
                continue
            for j in range(1,len(v)-1):
                if w[v[j]]>=w[v[0]] and (c[j]-c[0])*(c[-1]-c[0])<=0:
                    options.append((v,c[0]>c[-1],v[j]))
    v,flip,bridge=rng.choice(options)
    h,root=v[0],v[-1]
    B=edge[frozenset((h,root))]
    if flip:
        perm=perm[::-1]
        word=word[::-1]
    pivot={}
    order=[]
    parent={}
    def visit(u,prev):
        children=[t for t in adj[u] if t!=prev and {u,t}!={h,root}]
        rng.shuffle(children)
        if children:
            last=max(children,key=w.__getitem__)
            children.remove(last)
            children.append(last)
            pivot[u]=last
        for t in children:
            parent[t]=u
            visit(t,u)
        order.append(u)
    visit(root,-1)
    def col(x,y):return edge[frozenset([x,y])]
    def pole(u):return col(u,pivot[u])
    def store(x):
        t=parent[x]
        D=col(x,t)
        # Posición más a la izquierda del hueco.
        left=min(perm.index(D),perm.index(D)+(1 if perm.index(D)<perm.index(pole(t)) else -1))
        word.insert(word.index(perm[left])+1,x)
    old=list(accumulate(w[t] for t in word))
    prev=None
    seen=set()
    for u in order:
        if u in pivot:
            assert prev==pivot[u]
            word.insert(word.index(pole(u)),prev)
            for x in adj[u]:
                if x not in seen or x==prev or x==h and u==root:continue
                D=col(x,u)
                word.remove(x)
                word.insert(word.index(D)+(perm.index(D)<perm.index(pole(u))),x)
        elif prev is not None:store(prev)
        if prev==bridge and prev is not None:
            stats['traslado a hoja' if u not in pivot else 'traslado a progenitor']+=1
            if u==root:stats['traslado en raiz']+=1
            word.remove(h)
            word.insert(word.index(B)+(perm.index(B)<perm.index(pole(root))),h)
        if u==root:
            word.remove(h)
            word.insert(word.index(B)+(perm.index(B)<perm.index(pole(root))),h)
        assert len(word)==len(set(word)) and [x for x in word if x in perm]==perm
        erase=set()
        for x in adj[u]:
            if x in seen:
                j,k=word.index(x),word.index(col(u,x))
                assert abs(j-k)==1
                erase.add(min(j,k))
        new=[t for i,t in enumerate(accumulate(w[x] for x in word)) if i not in erase]
        allowance=w[prev] if prev is not None else 0
        for t in old:
            j=bisect_left(new,t)
            assert j<len(new) and new[j]-t<=allowance
        stats['ventanas']+=len(old)
        total=new[-1]
        cuts=new[:-1]
        if flip:cuts=[total-t for t in cuts[::-1]]
        emit(u,cuts)
        if u==v[1]:
            A=col(h,u)
            word.remove(h)
            word.insert(word.index(A)+1,h)
        old,prev=new,u
        seen.add(u)
    word.append(root)
    return word[::-1] if flip else word

def verify(p,core,w,edges,cycles,short=False):
    m=len(p[0])
    col={frozenset((i,j)):c for i,j,c in edges}
    assert len(col)==len(edges)
    adj=[[] for _ in w]
    for i,j,c in edges:adj[i].append(j);adj[j].append(i)
    for i in range(m,len(w)):
        assert len(adj[i])==len({col[frozenset([i,j])] for j in adj[i]})
    groups=split(p,w,col,cycles,short)
    sites=nucleus(w[:m],core)
    orders=[a[:] for a in p]
    active=list(range(m))
    for axis,group in enumerate(groups):
        if not group:continue
        word=orders[axis]
        assert set(word)==set(active)
        mass=sum(w[i] for i in active)
        circ=list(accumulate(w[i] for i in word))
        y,z=(axis+1)%3,(axis+2)%3
        for site in sites:
            assert any(site[axis]<=t and site[y]<=mass-t for t in circ[:-1])
        slabs=[]
        def emit(u,cuts):
            assert u not in active
            active.append(u)
            orders[y].append(u)
            orders[z].insert(0,u)
            slabs.append((u,cuts))
        for cy,h in group:
            word=component(p[axis],w,col,adj,cy,h,word,emit)
        shift=sum(w[u] for u,cuts in slabs)
        for t,site in enumerate(sites):
            q=list(site)
            q[z]+=shift
            sites[t]=tuple(q)
        for u,cuts in slabs:
            for t in cuts:
                q=[0,0,0]
                q[axis],q[y],q[z]=t,mass-t,shift
                sites.append(tuple(q))
            shift-=w[u]
            mass+=w[u]
    assert sorted(active)==list(range(len(w)))
    assert actual(sum(w),sites)==target(w,edges)
    stats['componentes']+=len(cycles)
    stats['sitios']+=len(sites)
    return len(sites)

edges=[]
cycles=[]
t=6
for a,b in combinations(range(6),2):
    cyc=list(range(t,t+4))
    cycles.append(cyc)
    t+=4
    for i,u in enumerate(cyc):
        edges.append((u,cyc[(i+1)%4],(a,b)[i%2]))
        for c in range(6):
            if c not in (a,b):
                edges.append((u,t,c))
                t+=1
for w in [[1]*t,[1+i%3 for i in range(t)]]:
    print('familia',t,'masa',sum(w),'sitios',verify(p6,core6,w,edges,cycles))

def random_case(p,core,short):
    m=len(p[0])
    colors=list(range(m))
    t=m
    edges=[]
    cycles=[]
    for _ in range(rng.randint(1,3)):
        k=rng.randint(3,10)
        cy=list(range(t,t+k))
        cycles.append(cy)
        t+=k
        inside=colors if short else rng.choice(p)[1:-1]
        for i,u in enumerate(cy):
            nxt=cy[(i+1)%k]
            cands=[c for c in inside if not any(c==D and {a,b}&{u,nxt} for a,b,D in edges)]
            edges.append((u,nxt,rng.choice(cands)))
        for u in range(cy[0],t):
            for _ in range(rng.randint(0,2)):
                avail=set(colors)-{c for a,b,c in edges if u in (a,b)}
                if not short:avail-=set(inside)
                if not avail:break
                edges.append((u,t,rng.choice(sorted(avail))))
                t+=1
        for _ in range(rng.randint(0,8)):
            if t==cy[-1]+1:break
            u=rng.randrange(cy[-1]+1,t)
            avail=set(colors)-{c for a,b,c in edges if u in (a,b)}
            if avail:
                edges.append((u,t,rng.choice(sorted(avail))))
                t+=1
    w=[rng.randint(1,5) for _ in range(t)]
    verify(p,core,w,edges,cycles,short)

for i in range(150):
    random_case(p4,core4,True)
    random_case(p6,core6,False)
print(sorted(stats.items()))
