"""Reconstrucción independiente de ideales completos. Python 3.12."""
from collections import Counter
from itertools import combinations, product
from math import comb

I=(0,1,2)
others=lambda i:tuple(j for j in I if j!=i)
triples=((0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5))

def examples():
    # Etiquetas de Q desde cero y centros n+i.
    yield 'uniforme',3,[],{},[]
    yield 'compartidas',8,[(0,1,2),(3,4,5,6),(7,)],{},[]
    yield 'privadas',7,[],{0:[(0,1,2),(3,4,5,6)]},[]
    yield 'doble defecto',10,[(8,),(9,)],{
        0:[(0,1,2),(3,4,5),(6,7,8)],
        1:[(0,3,6),(1,4,7),(2,5,9)]},[]
    yield 'paridades',9,[],{
        0:[(0,1,2),(3,6),(4,7),(5,8)],
        1:[(3,4,5),(0,6),(1,7),(2,8)],
        2:[(6,7,8),(0,3),(1,4)]},[]
    yield 'tres activos y libre',7,[],{0:[(0,1,2)],1:[(2,3,4)],2:[(4,5,6)]},[(0,3,5)]
    yield 'dos activos y libres',10,[(1,6),(2,7),(8,)],{
        0:[(0,1,3,4)],1:[(2,3,5)]},[(0,5,6,7),(1,2,9)]
    yield 'un activo y libre',7,[],{0:[(0,1,2)]},[(0,3,4,5)]
    yield 'un activo y compartida',10,[(),(0,1,2),(3,4)],{0:[(5,6,7)]},[(1,3,6,9)]
    yield 'un activo e igualdad',7,[(),(3,),(4,)],{0:[triples[0]]},triples[1:6]
    yield 'sin activos y libre',8,[(0,1,2)],{},[(0,3,4,5)]
    yield 'libre en vertice',7,[],{},triples[:6]

def generate_lines(n,shared,private,free):
    centers={n+i for i in I}
    lines=[set(u) for u in free]
    lines.extend(set(u)|(centers-{n+v}) for v,u in enumerate(shared) if u)
    lines.extend(set(u)|{n+i} for i,parts in private.items() for u in parts)
    assert all(len(A&B)<=1 for A,B in combinations(lines,2))
    assert all(len(A-centers)<n and not centers<=A for A in lines)
    lines.extend({u,v} for u,v in combinations(range(n+3),2) if not any({u,v}<=A for A in lines))
    assert sum(max(0,2*len(A)-len(centers&A)-4) for A in lines)<=2*n-1
    return lines

def placements(n,shared,private,free):
    t=[len(shared[v]) if v<len(shared) else 0 for v in I]
    long=[[len(a) for a in private.get(i,[]) if len(a)>=3] for i in I]
    pairs=[sum(len(a)==2 for a in private.get(i,[])) for i in I]
    F=[n-sum(t[j] for j in others(i))-sum(long[i]) for i in I]
    r=[max([0]+[k-2 for k in G]) for G in long]
    lengths=[len(a)-2 for a in free]
    R,M=sum(lengths),max([0]+lengths)
    assert all(h>=2*p for h,p in zip(F,pairs))
    active=[i for i in I if r[i]]
    def make(end,fill,order,bar=None):
        # end[i,v]: bloque extremo. fill[i,v]: masa pequeña a continuación.
        rows=[]
        for i in I:
            left,right=others(i)
            h=fill[i,left]
            p=pairs[i]
            a=min(h//2,p)
            b=sum(fill[i,v] for v in others(i))-h
            assert 2*(p-a)<=b
            blocks=[end[i,left]]+[2]*a+[1]*(h-2*a)+long[i]+[1]*(b-2*(p-a))+[2]*(p-a)+[end[i,right]]
            blocks=tuple(h for h in blocks if h)
            assert sum(blocks)==n and len(blocks)>=2
            rows.append(blocks)
        extras=[]
        for A,v,s,part in order:
            w=3-A-v
            for length in part:
                g=[0]*3
                g[v]=n-2-s-length
                g[w]=s
                extras.append(tuple(g))
                s+=length
        if bar: extras.append(tuple(bar))
        return tuple(rows),tuple(sorted(extras))
    edge={(i,v):t[v] for i in I for v in others(i)}
    fill={(i,v):int(v==others(i)[0])*F[i] for i in I for v in others(i)}
    if (len(active)==3 or (len(active)==2 and R)):
        byY=sorted(active,key=lambda i:sum(long[i])-r[i]+pairs[i])
        plan=byY if len(active)==3 else [next(i for i in I if i not in active)]+byY
        manual=False
        for A in (I if R else (None,)):
            g=[max(r[i],M,2) if A==i else r[i] for i in I]
            for chosen in product(*(others(v) for v in I)):
                need={(i,v):(g[3-v-i] if chosen[v]==i else 0) for i in I for v in others(i)}
                marg={(i,v):max(0,need[i,v]-t[v]) for i,v in need}
                if A!=None and A not in active:
                    d=[max(t[v]-2,need[A,v]) for v in others(A)]
                    if sum(d)+R>n-2: continue
                if any((h:=sum(marg[i,v] for v in others(i))+int(i==A)*R)>F[i] or
                        (h>0 and h==F[i]==2*pairs[i]) for i in active): continue
                for start in (others(A) if A!=None else (None,)):
                    for i in active:
                        l,h=others(i)
                        f=marg[i,l]+int(i==A and start==l)*R
                        if F[i]==2*pairs[i]: f+=f%2
                        fill[i,l],fill[i,h]=f,F[i]-f
                        assert fill[i,h]>=marg[i,h]+int(i==A and start==h)*R
                    pieces=[]
                    if R:
                        s=max(t[start]-(2 if A not in active else 0),need[A,start])
                        pieces=[(A,start,s,lengths)]
                    if (not R or A==plan[0]) and all(chosen[v]==min(others(v),key=plan.index) for v in I):
                        manual=True
                    yield make(edge,fill,pieces)
        assert manual
        return
    if not R:
        if len(active)==2:
            i,j=active
            v=3-i-j
            for a in active:
                fill[a,v]=F[a]
                fill[a,3-v-a]=0
            if t[v]+F[i]<r[j] and t[v]+F[j]<r[i]:
                a=next(a for a in active if t[3-v-a]==1 and t[v]+F[a]+1==r[3-v-a])
                edge[a,3-v-a]=0
                fill[a,v]+=1
        yield make(edge,fill,[])
        return
    if active:
        i,=active
        A,v=others(i)
        if R+2+r[i]+sum(max(k-2,0) for k in t)<=n:
            s=max(t[v]-2,r[i])
        else:
            fill[i,v]=F[i]+edge[i,A]
            edge[i,A]=fill[i,A]=0
            s=0
        yield make(edge,fill,[(A,v,s,lengths)])
    elif R==n-1:
        yield make(edge,fill,[(0,1,0,lengths[1:])],[n-2-lengths[0],0,0])
    else:
        yield make(edge,fill,[(0,1,max(0,t[1]-2),lengths)])

def pieces(n,rows,extras,lines):
    cones=list(extras)
    B=[]
    for i,row in enumerate(rows):
        v,w=others(i)
        s=0
        cells=set()
        for k in row:
            if k>=3:
                g=[0]*3
                g[v],g[w]=n-s-k,s
                g=tuple(g)
                if g not in cones: cones.append(g)
            s+=k
            if s<n: cells.update(product(range(n-s),range(s)))
        expected=sorted(len(A&set(range(n))) for A in lines if n+i in A and A&set(range(n)))
        assert sorted(row)==expected
        B.append(cells)
    assert sorted(n-sum(g) for g in cones)==sorted(len(A&set(range(n))) for A in lines if len(A&set(range(n)))>=3)
    assert all(sum(map(max,b,c))>=n-2 for b,c in combinations(cones,2))
    G={u for u in product(range(n-2),repeat=3) if sum(u)<=n-3 and
       all(any(x<y for x,y in zip(u,b)) for b in cones)}
    for i in I:
        assert all(tuple(u[l] for l in others(i)) in B[i] for u in G)
    check(G,n-3)
    for U in B: check(U,n-2)
    return G,B

def neighbor(u,i,t):
    return u[:i]+(u[i]+t,)+u[i+1:]

def check(U,D):
    def below(u):
        return all(not x or neighbor(u,i,-1) in U for i,x in enumerate(u))
    def maximal(u):
        return all(neighbor(u,i,1) not in U for i in range(len(u)))
    assert all(map(below,U))
    assert {sum(u) for u in U if maximal(u)}=={D}

def glue(n,G,B,shared,b,weights):
    # Unir las ocho regiones en exponentes originales.
    cells=set()
    for s in product((0,1),repeat=3):
        axes=[i for i in I if s[i]]
        match len(axes):
            case 3: core=G
            case 2: core=B[s.index(0)]
            case 1:
                k=axes[0]
                t=len(shared[k]) if k<len(shared) else 0
                core=[(x,) for x in range(n-t)]
            case 0: core=[()]
        for u in core:
            blocks=list(map(range,weights))
            for i,x in zip(axes,u): blocks[i]=range(weights[i]+x*b,weights[i]+x*b+b)
            cells.update(product(*blocks))
    check(cells,b*n+sum(weights)-3)
    return Counter(map(sum,cells))

def h_vector(n,lines,b,weights):
    # Una cara del dual es un conjunto eliminado cuyo complemento genera.
    # Enumerar soportes restantes en la simplificación y obtener f por convolución.
    a=(b,)*n+weights
    rank=sum(a)-3
    f=Counter()
    masks=[sum(1<<k for k in A) for A in lines if len(A)>=3]
    groups=Counter()
    for pattern in range(1<<(n+3)):
        if pattern.bit_count()<3 or any(pattern&M==pattern for M in masks): continue
        keep=tuple(sorted(a[i] for i in range(n+3) if pattern>>i&1))
        groups[keep]+=1
    for keep,m in groups.items():
        partial={sum(a)-sum(keep):m}
        for w in keep:
            nxt=Counter()
            for q,h in partial.items():
                for j in range(w): nxt[q+j]+=h*comb(w,j)
            partial=nxt
        f.update(partial)
    assert max(f)==rank
    return Counter({d:sum((-1)**(d-j)*comb(rank-j,d-j)*f[j] for j in range(d+1)) for d in range(rank+1)})

def main():
    assert __debug__
    counts=Counter()
    for tag,n,shared,private,free in examples():
        lines=generate_lines(n,shared,private,free)
        data=set(placements(n,shared,private,free))
        assert data,tag
        tests=[(1,(1,1,1)),(2,(2,1,3)),(3,(1,4,2))]
        expected=[h_vector(n,lines,b,weights) for b,weights in tests]
        for rows,extras in sorted(data):
            G,B=pieces(n,rows,extras,lines)
            for (b,weights),H in zip(tests,expected):
                result=glue(n,G,B,shared,b,weights)
                assert result==H
                counts['celdas']+=sum(H.values())
                counts['ideales']+=1
        counts['geometrias']+=1
        print(tag,n,len(data),'diagramas, tamaños',*[sum(f.values()) for f in expected])
    print(dict(counts))

if __name__=='__main__': main()
