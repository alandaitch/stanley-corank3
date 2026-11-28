"""Prueba la pila sobre incidencias genuinas, incluidos órdenes con ciclos insertados."""
from collections import Counter
from functools import cache
from itertools import permutations
from random import Random
from tres_masas_completo import compressed, ordinary, avoiding, groups, pair_order, bounded, witness


def hooked(weights,faces,cap0,cap1,f,L):
    n=len(weights)
    available=Counter(weights);available[cap0]-=1;available[cap1]-=1
    kinds=sorted(available,reverse=True);start=tuple(available[k] for k in kinds)
    def rem(v,k):
        l=list(v);l[k]-=1;return tuple(l)
    for caps in ((cap0,cap1),(cap1,cap0)):
        shape=[Counter(s) for s in faces];vals=[list(c) for c in shape]
        sizes=[tuple(c[x] for x in vs) for vs,c in zip(vals,shape)]
        @cache
        def dfs(p,first,second,was):
            if not sum(p):return ((),-1) if was or L==0 else None
            base=sum(v*(a-b) for v,a,b in zip(kinds,start,p))
            old=[sum(v*(a-b) for v,a,b in zip(values,initial,current))
                 for values,initial,current in zip(vals,sizes,(first,second))]
            for j,h in enumerate(kinds):
                if not p[j] or (p==start and h!=f):continue
                p1=rem(p,j)
                for k in range(j,len(kinds)):
                    if not p1[k]:continue
                    l=kinds[k];total=base+h+l
                    options=[[i for i,x in enumerate(vs) if cur[i] and total<=o+x<=base+h+g]
                          for vs,cur,o,g in zip(vals,(first,second),old,caps)]
                    for b in options[0]:
                        for c in options[1]:
                            hook=all(o+vs[ix]+L<=total+g for o,vs,ix,g in zip(old,vals,(b,c),caps))
                            later=dfs(rem(p1,k),rem(first,b),rem(second,c),was or hook)
                            if later is not None:
                                word,at=later;at=2 if hook else at+2 if at>=0 else -1
                                return (h,l)+word,at
            return None
        out=dfs(start,*sizes,False)
        if out is not None:return list(out[0]),out[1]
    raise AssertionError((weights,faces,L))


def run(w,raw):
    cyc=compressed(raw,w);g0=groups(raw,w)
    assert all(Counter(a)==Counter(b) for a,b in zip(g0,groups(cyc,w)))
    loc={v:i for i,c in enumerate(cyc) for v in c};P=sorted(w,reverse=True)[:3]
    ids=[[v for v,x in enumerate(w) if x==y] for y in P]
    selected=[]
    for m in ids[0]:
        for n in ids[1]:
            if n==m:continue
            for f in ids[2]:
                if f in (m,n):continue
                u,v,t=map(loc.__getitem__,(m,n,f))
                same=u==v
                mode=0 if not same and t!=u else 1 if same and (cyc[u].index(m)-cyc[u].index(n))%2==0 else 2 if same and t!=u else 3
                selected.append((mode,m,n,f))
    mode,m,n,f=min(selected);M,N,F=P
    u,v,t=map(loc.__getitem__,(m,n,f));free=[i for i in range(len(cyc)) if i not in (u,v)]
    by=lambda word:[w[x] for x in word]
    if mode<3:
        prefix=[];extra=[]
        for j in sorted(free,key=lambda j:j!=t):
            c=cyc[j];start=f if j==t else c[0]
            if t in free:prefix+=ordinary(c,w,start)
            else:extra+=ordinary(c,w,start,True)
        if mode==0:
            a,b=cyc[v],cyc[u];beg=f if f in a else next(x for x in a if x!=n)
            word=by(prefix+avoiding(a,w,n,beg,'abrir')+extra+avoiding(b,w,m,None,'centro'))
        elif mode==1:
            c=cyc[u];beg=f if f in c else next(x for x in c if x not in (m,n))
            a,b,x=map(c.index,(m,n,beg));seq,_,_=witness(by(c),a,b,x)
            k=((b-a)%len(c) if 0<(x-a)%len(c)<(b-a)%len(c) else (a-b)%len(c))-1
            word=by(prefix+[c[j] for j in seq[:k]]+extra+[c[j] for j in seq[k:]])
        else:
            c=cyc[u];ww=sorted(by(c),reverse=True)
            word=by(prefix)+([] if len(c)==2 else bounded(ww,groups([c],w),*ww[:3]))
    else:
        core=[cyc[u]] if u==v else [cyc[u],cyc[v]]
        if free:
            pick=max(free,key=lambda j:max(by(cyc[j])));free.remove(pick)
            sample=cyc[pick];L=max(by(sample));core.append(sample)
        else:L=0
        word,at=hooked([w[x] for c in core for x in c],groups(core,w),M,N,F,L)
        insert=[w[x] for j in free for x in ordinary(cyc[j],w,cyc[j][0])]
        if insert:assert at>=0;word[at:at]=insert
    assert sorted(word+[M,N])==sorted(w) and word[0]==F
    assert any(pair_order(g0[0],word,a) and pair_order(g0[1],word,b) for a,b in [(M,N),(N,M)])
    return mode


if __name__=='__main__':
    rng=Random(217710);stats=Counter()
    for n in range(6,32,2):
        for j in range(32):
            vals=sorted(rng.sample(range(1,70),rng.choice((4,5))))
            if j%4==0:code=[0]+[rng.choice(vals) for i in range(n-1)]
            elif j%4==1:code=[vals[-1],vals[-2],vals[-3]]+[rng.choice(vals[:-3]) for i in range(n-3)]
            else:code=[rng.choice(vals) for i in range(n)]
            rng.shuffle(code);seen=set();ms=[]
            for color in range(3):
                while True:
                    p=list(range(n));rng.shuffle(p)
                    ed={tuple(sorted(p[z:z+2])) for z in range(0,n,2)}
                    if not ed&seen:break
                seen|=ed;ms.append({a:b for x,y in ed for a,b in ((x,y),(y,x))})
            m,z=sorted(range(n),key=code.__getitem__,reverse=True)[:2]
            horizontal=next(u for u in ms if u[m]!=z);ms.remove(horizontal)
            used=set();cycles=[]
            for point in range(n):
                if point in used:continue
                c=[];x=point
                while x not in used:
                    c.append(x);used.add(x);x=ms[(len(c)-1)%2][x]
                cycles.append(c)
            stats[run(code,cycles)]+=1
    print('Separadas, pares, inicio libre, gancho',*[stats[i] for i in range(4)])
