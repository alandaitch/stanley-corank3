"""Un centro pesado exterior a una recta con pesos independientes."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from perfil_simple import incidence,numerator
from prolongar_maxima import allocate


def seed(rays,ext,a):
    sizes=sorted(map(len,rays),reverse=True);r=sizes[0];W=sum(sizes);k=W-r
    K=max(map(len,ext));C=allocate(sizes,ext)
    holes=[sum(max(0,t-j) for t in sizes[1:]) for j in range(1,sizes[1])]
    def ht(j,s):
        if j==-1:return a+sum(x>=s for x in holes)
        return 1+sum(x>=s for x in C[j])
    order=[-1,*range(1,len(C))];parts=[(j,ht(j,1)) for j in order]
    filler=W+a-1-sum(v for _,v in parts)-(ht(0,1) if C else 0)
    parts.extend([(None,1)]*filler)
    if C:parts.append((0,ht(0,1)))
    gen=[];before=None
    for s in range(1,k+1):
        size=W+a-s;cuts=list(accumulate(v for j,v in parts))[:-1]
        if before is not None:assert all(c in before or c+1 in before for c in cuts)
        before=set(cuts);gen.extend((c,size-c,s) for c in cuts)
        if s==k:break
        changes=[i for i,(j,v) in enumerate(parts) if j is not None and ht(j,s+1)<v]
        if changes:
            update=[]
            for i,(j,v) in enumerate(parts):
                if i in changes:
                    assert ht(j,s+1)==v-1
                    update.append((None if j!=-1 and v==2 else j,v-1))
                    if i!=changes[-1]:update.append((None,1))
                else:update.append((j,v))
            parts=update
        else:parts.pop(next(i for i,(j,v) in enumerate(parts) if j is None))
    assert max(x for x,y,z in gen)<=W+a-K and max(z for x,y,z in gen)<=k
    return gen



def doubled(n,lines,p,ell,g):
    N=n+1;ms=sorted((len(L)+(p in L) for L in lines),reverse=True)
    H,H2=ms[:2];floor=N-H;J=H2-2
    if J==floor:
        branches=[len(L)-1 for L in lines if p in L]
        assert len(branches)==2
        gen=[(i,N-i-j,j) for i in range(1,branches[0]+1) for j in range(1,branches[1]+1)]
    else:
        # Inventario firmado. La corrección de peso dos cae después del h.
        ch=allocate([H]+[1]*floor,[range(x) for x in ms[1:]])
        def length(i,s):return 1+sum(v>=s for v in ch[i])
        parts=[(j,length(j,1)) for j in range(1,len(ch))]
        parts.extend([(None,1)]*(N-1-sum(v for _,v in parts)-(length(0,1) if ch else 0)))
        if ch:parts.append((0,length(0,1)))
        gen=[]
        for s in range(1,floor+1):
            gen.extend((c,N-s-c,s) for c in list(accumulate(v for j,v in parts))[:-1])
            if s==floor:break
            drops=[i for i,(j,v) in enumerate(parts) if j is not None and length(j,s+1)<v]
            if not drops:parts.remove((None,1));continue
            seq=[]
            for i,(j,v) in enumerate(parts):
                if i not in drops:seq.append((j,v));continue
                seq.append((j if v>2 else None,v-1))
                if i!=drops[-1]:seq.append((None,1))
            parts=seq
    assert all(sum(v)==N for v in gen)
    if any(x>N-ell or z>N-2-g for x,y,z in gen):gen=[(z,y,x) for x,y,z in gen]
    assert all(x<=N-ell and z<=N-2-g for x,y,z in gen)
    return gen


def check_h(gen,n,ls,weights):
    N=sum(weights);full=incidence(n,ls);num=numerator(weights,full,0)
    want=[num[j] for j in range(N-2)]
    for _ in range(3):want=list(accumulate(want))
    cols={}
    for x,y,z in gen:
        assert x+y+z==N
        for i in range(x):
            for j in range(z):cols[i,j]=max(y,cols.get((i,j),0))
    d=Counter()
    for (i,j),y in cols.items():d[i+j]+=1;d[i+j+y]-=1
    got=list(accumulate(d[j] for j in range(N-2)))
    assert got==want,(ls,weights,[(i,a,b) for i,(a,b) in enumerate(zip(want,got)) if a!=b][:3])
    return sum(want)


def sample(rng,signed=False):
    K=rng.randrange(3,9);T=rng.randrange(4,14);W=K+T;p=W;a=rng.randrange(1,30)
    if signed:a=2
    L=list(range(K));rays=[[v] for v in L];extra=[[] for _ in range(rng.randrange(2,5))]
    for v in range(K,W):
        rng.choice(extra+(rays if rng.randrange(2) else [])).append(v)
    rays+=list(filter(bool,extra))
    occupied={tuple(sorted(edge)) for G in rays+[L] for edge in combinations(G,2)}
    other=[]
    for _ in range(20*W):
        l=rng.randrange(3,min(K,W-1)+1);B=rng.sample(range(W),l)
        edges={tuple(sorted(v)) for v in combinations(B,2)}
        if not edges&occupied:occupied|=edges;other.append(B)
    old=incidence(W+1,[L]+other+[[p,*G] for G in rays if len(G)>=2])
    ext=[v for v in old if p not in v]
    weights=[1]*W+[a];ids=[j for j,G in enumerate(rays) if not set(L)&set(G)]
    rays.extend([] for _ in range(rng.randrange(2,5)));ids.extend(j for j,G in enumerate(rays) if not G)
    ids.sort(key=lambda j:-len(rays[j]))
    gen=doubled(W+1,old,p,len(L),len(rays[ids[0]])) if signed else seed(rays,ext,a)
    check_h(gen,len(weights),[L]+other+[[p,*G] for G in rays if len(G)>=2],weights)
    pop=0;stages=0;ramps=0;large=0;mon=0;prev=1
    for j in ids:
        n=len(weights);N=sum(weights);w=rng.randrange(1,16);G=rays[j];g=len(G)
        rest=sorted(set(range(n))-{p}-set(L)-set(G))
        rng.shuffle(rest);mid=[]
        # Un grupo previo largo sólo puede prolongar una recta ya existente.
        for oldL in list(other):
            if 3<=len(oldL)<=prev+1 and set(oldL)<=set(rest) and rng.randrange(2):
                for v in oldL:rest.remove(v)
                occupied.update(tuple(sorted((n,v))) for v in oldL)
                mid.append(len(oldL));oldL.append(n);large+=1
        while rest:
            b=rest.pop();size=rng.randint(1,2);B=[b]
            for v in list(rest):
                if len(B)>=size:break
                if all(tuple(sorted((v,t))) not in occupied for t in B):
                    rest.remove(v);B.append(v)
            if len(B)>1:
                if len(B)>2:large+=1
                other.append([n,*B]);occupied.update(tuple(sorted(edge)) for edge in combinations([n,*B],2))
            mid.append(len(B))
        weights.append(w);rays[j].append(n);L.append(n)
        occupied.update(tuple(sorted((n,i))) for i in set(L[:-1]+G[:-1]))
        parts=[a+g,*mid,sum(weights[i] for i in L[:-1])]
        cuts=list(accumulate(parts))[:-1]
        assert sum(parts)==N
        for x,y,z in gen:
            assert any(x<=c and z<=N-c for c in cuts);pop+=1
        gen=[(x,y+w,z) for x,y,z in gen]+[(c,w,N-c) for c in cuts]
        ls=[L]+other+[[p,*G] for G in rays if len(G)>=2]
        mon+=check_h(gen,len(weights),ls,weights);stages+=1;ramps+=bool(g);prev=w
    return pop,stages,ramps,large,mon

if __name__=='__main__':
    rng=Random(28319711)
    for signed in (False,True):
        q=[sample(rng,signed) for _ in range(135)]
        print('Firmado',signed,'geometrías',len(q),'proyecciones, inserciones, rayos previos, grupos mayores y monomios',
              [sum(v[i] for v in q) for i in range(5)])
