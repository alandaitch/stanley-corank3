"""Calcula directamente la pertenencia de las cuatro regiones del núcleo común."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random


def test(rng,m,b,lens):
    ws=[b]*m;blocks=[];used=set();arms=[]
    def add(vertices):
        q=set(combinations(sorted(vertices),2))
        if q&used:return False
        used.update(q);blocks.append(tuple(sorted(vertices)));return True
    for size in lens:
        arm=list(range(len(ws),len(ws)+size));arms.append(arm);ws.extend(rng.randint(1,5) for p in arm)
        if size==2 and rng.randrange(2):add((*arm,rng.randrange(m)))
        for u in arm:
            cells=list(range(m));rng.shuffle(cells)
            for a,c in zip(cells[::2],cells[1::2]):
                if rng.random()<0.48:add((u,a,c))
    C=m*b;rows=[];Ts=[];W=sum(ws)
    for arm in arms:
        counts={u:sum(u in l and sum(x<m for x in l)==2 for l in blocks) for u in arm}
        arm.sort(key=lambda p:counts[p]);record=[];P=0
        for i,p in enumerate(arm):
            later=arm[i+1:];Fset=set(range(m));singles=list(later);paired=[]
            for L in blocks:
                if p not in L:continue
                z=sorted(set(L)-{p})
                if all(v<m for v in z):Fset.difference_update(z);paired.append(2*b)
                elif len(later)==1 and later[0] in z:
                    x=next(v for v in z if v!=later[0]);Fset.discard(x)
                    singles=[(later[0],x)]
            groups=[ws[v] if isinstance(v,int) else ws[v[0]]+b for v in singles]
            groups+=[b]*len(Fset)+paired
            cuts=list(accumulate(groups))[:-1];P+=ws[p]
            if record:
                assert all(any(c<=q<=c+ws[p] for q in record[-1][3]) for c in cuts)
            record.append((P,ws[p],sum(groups),cuts))
        Ts.append(P);rows.append(record)
    # El núcleo exterior uniforme se modela por el tetraedro unitario dilatado.
    def contains(x):
        low=[i for i in range(3) if x[i]<Ts[i]]
        if not low:return sum((v-Ts[i])//b for i,v in enumerate(x))<=m-3
        if len(low)==3:return True
        rr={i:next(v for v in rows[i] if v[0]>x[i]) for i in low}
        if len(low)==2:
            k=next(i for i in range(3) if i not in low)
            return x[k]<Ts[k]+C+sum(Ts[i]-rr[i][0] for i in low)
        i=low[0];j,k=(i+1)%3,(i+2)%3;P,t,s,cuts=rr[i]
        return any(x[j]-Ts[j]<a and x[k]-Ts[k]<s-a for a in cuts)
    H=Counter();vol=0
    for a in range(W-2):
        for c in range(W-2-a):
            for d in range(W-2-a-c):
                x=(a,c,d)
                if not contains(x):continue
                g=sum(x);vol+=1;H[g]+=1
                if g<W-3:
                    assert any(contains(tuple(v+(j==i) for i,v in enumerate(x))) for j in range(3))
                assert all(contains(tuple(v-(j==i) for i,v in enumerate(x))) for j in range(3) if x[j]>0)
    blocks+=list(set(combinations(range(len(ws)),2))-used)
    mat=Counter({0:1})
    for l in blocks:mat[W-sum(ws[v] for v in l)]-=1
    for v,w in enumerate(ws):mat[W-w]+=sum(v in l for l in blocks)-1
    exp=[mat[k] for k in range(W-2)]
    for _ in range(3):exp=list(accumulate(exp))
    assert exp==[H[k] for k in range(W-2)]
    return vol


if __name__=='__main__':
    rng=Random(47148);vol=0;num=0
    for z in range(36):
        sizes=[rng.randint(1,3) for _ in range(3)] if z%3 else [2,2,2]
        vol+=test(rng,rng.randint(4,7),rng.randint(1,2),sizes);num+=1
    print('Certificados sobre núcleo común',num,'monomios',vol)
