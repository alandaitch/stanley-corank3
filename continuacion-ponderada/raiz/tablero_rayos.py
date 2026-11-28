"""Construye el tablero de filas restantes para una clase excepcional arbitraria."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from una_clase_doble import finish,affine

def data(lines,x):
    rays=sorted((len(L)-1 for L in lines if x in L),reverse=True)
    lengths=sorted((len(L) for L in lines if x not in L),reverse=True)
    r=rays[0];k=sum(rays[1:])
    holes={sum(max(0,s-u) for s in rays[1:]) for u in range(1,rays[1])}
    board=tuple([k]*r+[s for s in range(k-1,0,-1) if s not in holes])
    target=tuple(sum(max(0,L-i-1) for L in lengths) for i in range(1,lengths[0]-1))
    assert sum(board)==sum(L*(L-1)//2 for L in lengths)
    return board,target,rays,lengths

def allocate(board,target):
    rows=list(board);needs=list(target);chains=[]
    while any(needs):
        while needs and not needs[-1]:needs.pop()
        h=len(needs);k=board[0]
        if len(rows)<=h:return 'cantidad',needs,rows,chains
        u=[min(k,rows[h]+h-i) for i in range(h+1)]
        if any(a>b for a,b in zip(u,rows)):return 'ofertas',needs,rows,chains
        q=0
        while q<h and needs[q]>=u[q+1]:q+=1
        ch=u[1:q+1]+[x for x in needs[q:] if x]
        if not all(a>b or a==b==k for a,b in zip(ch,ch[1:])):return 'orden',needs,rows,chains
        if q:del rows[:q+1]
        for i,z in enumerate(needs[q:],q):
            if not z:continue
            for _ in range(1+(i==0)):
                for j in range(len(rows)-1,-1,-1):
                    if rows[j]>=z:rows.pop(j);break
                else:return 'capacidad',needs,rows,chains
        needs=[x-y for x,y in zip(needs[:q],u[1:])]
        chains.append(ch)
    return 'ok',[],rows,chains

def test():
    rng=Random(302384);stats=Counter();ex=set()
    def check(lines,p):
        board,inputs,rs,ls=data(lines,p);mode,ns,fs,cs=allocate(board,inputs);stats[mode]+=1
        if mode!='ok' and mode not in ex:
            ex.add(mode);print('ejemplo',mode,'rayos',rs,'rectas',dict(Counter(ls)),'restos',ns,'libres',fs,flush=True)
    for _ in range(5500):
        n=rng.randint(4,45);cases=[];used=set()
        for j in range(2*n):
            s=rng.randint(3,min(12,n-1));L=tuple(sorted(rng.sample(range(n),s)))
            es=set(combinations(L,2))
            if not used&es:cases.append(L);used|=es
        ls=finish(n,cases)
        for p in rng.sample(range(n),min(3,n)):check(ls,p)
    for q in [2,3,5,7,11]:
        ls=affine(q);Q=q*q;lines=[(*L,Q+i//q) for i,L in enumerate(ls)]
        lines.append(tuple(range(Q,Q+q+1)))
        for _ in range(40):
            universe=set(rng.sample(range(Q+q+1),rng.randint(4,Q+q+1)))
            kept=[L for t in lines if len(L:=frozenset(universe).intersection(t))>=2]
            if max(map(len,kept))!=len(universe):check(kept,min(universe))
    print(dict(stats))
if __name__=='__main__':test()
