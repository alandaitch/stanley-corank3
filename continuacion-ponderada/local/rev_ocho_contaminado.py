"""Revisa el certificado 8_3 con fondo, sin importar el generador de certificados."""
from collections import Counter,defaultdict
from functools import cache
from itertools import combinations,accumulate
from pathlib import Path
from random import Random
from perfil_simple import incidence
from recta_y_centro import check_h

ALL=(1<<8)-1
pairs=list(combinations(range(8),2))
pid={P:i for i,P in enumerate(pairs)}
certpath=Path(__file__).resolve().parent.parent/'hall'/'ocho_regular_fondo.cert'


def perfect(xs):
    if not xs:
        yield ();return
    for v in xs[1:]:
        for tail in perfect([x for x in xs[1:] if x!=v]):yield ((xs[0],v),*tail)


def geometries():
    found={}
    for M in perfect(list(range(8))):
        banned=set(M);tr=[];pcodes=[];through=defaultdict(list)
        for T in combinations(range(8),3):
            if any(P in banned for P in combinations(T,2)):continue
            tr.append(sum(1<<u for u in T));pcodes.append(sum(1<<pid[P] for P in combinations(T,2)))
            for P in combinations(T,2):through[pid[P]].append(len(tr)-1)
        def cover(left,taken):
            if not left:
                assert len(taken)==8
                signature=tuple(sorted(tr[i] for i in taken));assert signature not in found
                found[signature]=M;return
            b=(left&-left).bit_length()-1
            for i in through[b]:
                t=pcodes[i]
                if left&t==t:cover(left^t,(*taken,i))
        cover(sum(1<<pid[P] for P in pairs if P not in banned),())
    return found

@cache
def coefficients(a):
    S,extra=divmod(a,2)
    return (2*S.bit_count()+extra,*[sum((S>>i)&1 for i in range(j,8)) for j in range(8)])

@cache
def in_window(c,d,p):
    left=coefficients(c);mid=coefficients(d);right=coefficients(2*(1<<p))
    return all(x<=z<=x+w for x,z,w in zip(left,mid,right))


def trace(line,expected):
    cols=line.strip().split(' / ');t=cols[0].split();assert t[0]=='cert'
    *ls,mark=map(int,t[1:]);ls=tuple(ls);M=expected[ls]
    assert all(((mark>>u)^(mark>>v))%2==0 for u,v in M)
    mate={u:v for edge in M for u,v in (edge,edge[::-1])}
    prev=0;last=None;upper=[];checks=0;order=[]
    for col in cols[1:]:
        q,*cuts=map(int,col.split());assert not(prev>>q&1)
        grp=[2*(prev&L) for L in ls if L>>q&1 and prev&L]
        u=mate[q]
        if prev>>u&1:grp.append(2*(1<<u)+(mark>>q&1))
        assert sorted(g-f for f,g in zip([0]+cuts,cuts))==sorted(grp)
        eps=int(bool(prev>>u&1 and mark>>q&1))
        assert sum(grp)==2*prev+eps
        if last is not None:
            for c in upper:
                assert any(in_window(c,d,last) for d in cuts)
                checks+=1
        order.append((q,cuts));upper=cuts;last=q;prev|=1<<q
    assert prev==ALL and len(order)==8
    return (ls,mark),order,checks


def compositions(n):
    if n==0:
        yield [];return
    for h in range(1,min(2,n)+1):
        for t in compositions(n-h):yield [h,*t]


def tails():
    checks=0
    for f in range(13):
        for a in range(2):
            for b in range(2):
                if f<max(a,b):continue
                possible_old=set(h for L in compositions(f-a) for h in list(accumulate(L))[:-1])
                for lower in compositions(f-b):
                    avail={0,*list(accumulate(lower))[:-1]}
                    for h in possible_old:
                        t=h+a-b
                        assert t in avail or t-1 in avail
                        checks+=1
    return checks


def geometry(rng,ls,marks,order,matching,case):
    f=case%12;B=list(range(8,8+f));weights=sorted(rng.randint(2,9) for _ in range(8))+[1]*f
    longs=[[i for i in range(8) if L>>i&1] for L in ls]
    extras={}
    # Con fondo vacío sólo es realizable la máscara cero.
    if f==0 and marks:return None
    for u,v in matching:
        if marks>>u&1:
            i=rng.choice(B);extras[u]=i;extras[v]=i;longs.append([u,v,i])
    if f>=3 and case%3:
        longs.append(B[:f//2+2] if case%3==1 else B[:])
    taken={tuple(sorted(P)) for L in longs for P in combinations(L,2)}
    for q in range(8):
        left=list(B);rng.shuffle(left)
        while len(left)>1:
            x=left.pop()
            y=next((u for u in left if all(tuple(sorted(P)) not in taken for P in combinations((q,x,u),2))),None)
            if y is not None and rng.randrange(3):
                left.remove(y);longs.append([q,x,y]);taken.update(tuple(sorted(P)) for P in combinations((q,x,y),2))
    space=incidence(len(weights),longs)
    done=B[:];gen=[];mon=0;cnt=0
    def rk_three(old):return len(old)>=3 and not any(set(old)<=set(L) for L in space)
    if rk_three(done):
        from rectas_privadas import simple_seed
        sub=incidence(f,[tuple(i-8 for i in L) for L in longs if set(L)<=set(B) and len(L)>=3])
        gen=simple_seed(f,sub,1)
    for q,codes in order:
        oldmass=sum(weights[i] for i in done)
        groups=[set(G)&set(done) for G in space if q in G];groups=[G for G in groups if G]
        prefix=[];before=0;sg=[]
        for d in codes:
            mask=(d-before)//2
            # La resta codifica la masa extra sin préstamo al ser los booleanos crecientes.
            extra=(d-before)%2
            G={i for i in range(8) if mask>>i&1}
            if extra:G.add(extras[q])
            assert G in groups;groups.remove(G);sg.append(G)
            before=d
        assert all(G<=set(B) and len(G)<=2 for G in groups)
        rng.shuffle(groups);sg+=groups
        cuts=list(accumulate(sum(weights[i] for i in G) for G in sg))[:-1]
        for x,y,z in gen:
            assert any(x<=c and z<=oldmass-c for c in cuts);cnt+=1
        done.append(q)
        if not rk_three(done):continue
        gen=[(x,y+weights[q],z) for x,y,z in gen]+[(c,weights[q],oldmass-c) for c in cuts]
        rel={v:i for i,v in enumerate(done)}
        Ls=[[rel[v] for v in L if v in rel] for L in longs];Ls=[L for L in Ls if len(L)>=3]
        mon+=check_h(gen,len(done),Ls,[weights[v] for v in done])
    return cnt,mon

if __name__=='__main__':
    allgeo=geometries();assert len(allgeo)==840
    seen=set();checks=0;examples=[];rng=Random(8932497)
    with certpath.open() as f:
        for n,line in enumerate(f):
            sig,steps,a=trace(line,allgeo);assert sig not in seen;seen.add(sig);checks+=a
            if n%113==0:
                v=geometry(rng,*sig,steps,allgeo[sig[0]],len(examples))
                if v:examples.append(v)
    assert len(seen)==840*16
    print('Cubrimientos exactos',len(allgeo),'firmas',len(seen),'ventanas simbólicas',checks,
          'comparaciones de colas',tails())
    print('Pilas genuinas',len(examples),'proyecciones',sum(x[0] for x in examples),
          'monomios',sum(x[1] for x in examples))
