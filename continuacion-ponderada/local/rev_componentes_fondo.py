"""Concatena prefijos ponderados sobre un fondo común. Busca localmente las filas de Fano."""
from collections import Counter
from itertools import accumulate,combinations,permutations
from random import Random
from pathlib import Path
from perfil_simple import incidence
from recta_y_centro import check_h
from rectas_privadas import simple_seed
from rev_ocho_contaminado import certpath


def local_search(points,lines,w,B,terminal):
    def work(done,prior,width):
        if len(done)==len(points):return []
        for q in points:
            if q in done or (q==terminal and len(done)<len(points)-1):continue
            G=[set(L)&(set(done)|B) for L in lines if q in L]
            G=[g for g in G if g-B]
            for seq in permutations(G):
                cuts=list(accumulate(sum(w[i] for i in g) for g in seq))
                if any(not any(c<=d<=c+width for d in cuts) for c in prior):continue
                nx=work([*done,q],cuts,w[q])
                if nx is not None:return [(q,list(seq))]+nx
        return None
    return work([],[],0)


def sample(rng,F,certs,generic):
    B=set(range(F));w=[1]*F;longs=[]
    if F>=3 and rng.randrange(2):longs.append(tuple(range(rng.randrange(3,F+1))))
    utilized={tuple(sorted(P)) for L in longs for P in combinations(L,2)}
    stack=[];kind=[];nblocks=rng.randrange(2,5)
    for bl in range(nblocks):
        k=rng.choice([7,8]) if not generic else rng.choice([4,5,6])
        pts=list(range(len(w),len(w)+k));w.extend(sorted(rng.randint(2,7) for _ in range(k)))
        if k==8:
            ls,mark,steps=rng.choice(certs[F==0])
            LL=[[pts[i] for i in range(8) if x>>i&1] for x in ls]
            for i in range(8):
                m=next(j for j in range(8) if j!=i and not any((L>>i&1) and (L>>j&1) for L in ls))
                if i<m and mark>>i&1:LL.append([pts[i],pts[m],rng.choice(list(B))])
        elif k==7:LL=[sorted(pts[v-1] for v in T) for T in combinations(range(1,8),3) if T[0]^T[1]^T[2]==0]
        else:
            LL=[pts[:3]] if rng.randrange(2) else []
        longs+=LL
        for L in LL:utilized.update(tuple(sorted(P)) for P in combinations(L,2))
        for q in pts:
            rem=list(B);rng.shuffle(rem)
            while rem:
                u=rem.pop();cand=[v for v in rem if all(tuple(sorted(P)) not in utilized for P in combinations((q,u,v),2))]
                if cand and rng.randrange(4):
                    v=rng.choice(cand);rem.remove(v);longs.append([q,u,v]);utilized.update(tuple(sorted(P)) for P in combinations((q,u,v),2))
        partial=incidence(len(w),longs)
        if k==8:
            rows=[];seen=set()
            for z,raw in steps:
                q=pts[z];G=[set(L)&(seen|B) for L in partial if q in L];G=[L for L in G if L-B];pre=[]
                for x,y in zip([0,*raw],raw):
                    mask=(y-x)//2
                    need={pts[v] for v in range(8) if mask>>v&1}
                    batch=next(L for L in G if L-B==need);pre.append(batch)
                rows.append((q,pre));seen.add(q)
        else:
            rows=local_search(pts,partial,w,B,pts[-1] if generic else None);assert rows
        stack.append(rows);kind.append(k)
    full=incidence(len(w),longs);done=list(sorted(B));gen=[];prefix=[];hist=Counter()
    def r3(v):return len(v)>=3 and not any(set(v)<=set(L) for L in full)
    if r3(done):
        ls=incidence(F,[L for L in longs if set(L)<=B])
        gen=simple_seed(F,ls,1)
    lastc=None;lastq=None
    for k,rows in zip(kind,stack):
        for j,(q,pre) in enumerate(rows):
            oldmass=sum(w[v] for v in done);act=[set(L)&set(done) for L in full if q in L];act=[L for L in act if L]
            seq=[{v} for v in prefix]+pre
            for G in seq:act.remove(G)
            assert all(L<=B and len(L)<=2 for L in act);rng.shuffle(act);seq+=act
            cuts=list(accumulate(sum(w[v] for v in group) for group in seq))[:-1]
            if lastc is not None:
                assert all(any(c<=d<=c+w[lastq] for d in cuts) for c in lastc)
                if j==0:hist['fronteras']+=1
            for x,y,z in gen:
                assert any(x<=d and z<=oldmass-d for d in cuts);hist['proyecciones']+=1
            done.append(q);lastq=q;lastc=cuts
            if r3(done):gen=[(x,y+w[q],z) for x,y,z in gen]+[(d,w[q],oldmass-d) for d in cuts]
        q,top=rows[-1]
        if generic:
            assert w[q]>=max(w[v] for v,_ in rows)-1
            order=[v for v,_ in rows];rng.shuffle(order);prefix+=order
        else:
            order=[q]
            for G in top:order+=sorted(G-B)
            assert set(order)=={v for v,_ in rows};prefix+=order
    hist['monomios']=check_h(gen,len(w),longs,w);hist['geom']=1;hist['bloques']=len(stack)
    return hist


def main():
    byempty=[[],[]]
    for line in certpath.read_text().splitlines()[::13]:
        pieces=line.split(' / ');a=list(map(int,pieces[0].split()[1:]))
        rows=[]
        for x in pieces[1:]:
            q,*codes=map(int,x.split());rows.append((q,codes))
        tpl=(a[:-1],a[-1],rows);byempty[0].append(tpl)
        if not a[-1]:byempty[1].append(tpl)
    rng=Random(752948)
    for generic in (False,True):
        stats=Counter()
        for t in range(24):stats.update(sample(rng,t%9,byempty,generic))
        print('Frontera por peso' if generic else 'Frontera por refinamiento',dict(stats),flush=True)
if __name__=='__main__':main()
