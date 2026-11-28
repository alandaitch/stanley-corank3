"""Marcas horizontales en las alturas residuales de una franja impar."""
from collections import Counter
from math import comb
from random import Random


def construir(w,c,force_batches=False):
    J=max((j for j,n in c.items() if n),default=0)
    if not J:return []
    mass=sum(k*v for k,v in c.items());assert mass%w==0;h=mass//w;m=w//2
    if J<=3 and not force_batches:
        shift=int(m%3==1)
        threes=[(c[3]+h-1-i)//h for i in range(h)];twos=c[2];rows=[]
        for n in threes:
            rest=w-shift-3*n
            k=min(twos,rest//2);twos-=k
            parts=[1]*shift+[3]*n+[2]*k+[1]*(rest-2*k)
            total=0;out=[]
            for p in parts:total+=p;out.append(total)
            rows.append(tuple(out))
        assert twos==0
    else:
        # Repartimos todos los tamaños no unitarios por tandas consecutivas.
        pool=[j for j in range(J,1,-1) for k in range(c[j])]
        batches=[pool[i:i+h] for i in range(0,len(pool),h)]
        used=sum(b[0] for b in batches);leftovers=w-used
        assert leftovers>=J-1
        seams=[sum(b[0] for b in batches[:i]) for i in range(len(batches)+1)]
        if seams[-1]<=m:shift=m-seams[-1]
        else:shift=m-max(s for s in seams if s<=m)
        assert 0<=shift<=leftovers
        rows=[list(range(1,shift+1)) for _ in range(h)]
        start=shift
        for batch in batches:
            cap=batch[0]
            for i,row in enumerate(rows):
                t=batch[i] if i<len(batch) else 1
                row.extend(range(start+1,start+cap-t+1));row.append(start+cap)
            start+=cap
        for row in rows:row.extend(range(start+1,w+1))
    assert m in rows[0] or m+1 in rows[0]
    for up,down in zip(rows,rows[1:]):
        S=set(down);assert all(a in S or a+1 in S for a in up)
    hist=Counter(v-u for row in rows for u,v in zip([0]+list(row),row))
    assert hist==c
    return rows


def roof(q,m):
    price=Counter();g=[q]*(q+1-m)+[q-1]*m;old=wid=0
    for i,hi in enumerate(g):
        old=wid;wid+=g[i-1] if i else 0
        for k in range((wid+q-1)//q):
            u=min(wid-k*q,q);v=min(max(old-k*q,0),q)
            if u==q and v in (0,q):continue
            extra=(u-v-1) if 0<v<q else 0
            if extra:
                for a in range(v+1,u):price[a]+=1;price[u-a]+=1
            if u!=q:price[u]+=hi-extra
    full,p=divmod(max(0,m-1),q)
    want=Counter({i:full*(2*q-3)+(q-1)*(q-p<=i)+(p-i-1 if p-i>1 else 0)+(p-q+i-1 if p-q+i>1 else 0) for i in range(1,q)})
    assert want==price;return price


def field(q,t,m):
    removed={x:pow(x,t,q) for x in range(min(m,q))}
    ptsinf=m>q;types=Counter()
    for a in range(q):
        hits=Counter((v-a*x)%q for x,v in removed.items())
        for b in range(q):types[q+1-hits[b]-(ptsinf and a==0)]+=1
    assert types.total()==q*q
    b=Counter({j:sum(n for l,n in types.items() if l>j) for j in range(1,q+1)})
    cost=roof(q,m)
    assert min(b[j]-cost[j] for j in range(1,q))>=0
    res=Counter({i:b[i]-cost[i]-b[q-i]+cost[q-i] for i in range(1,(q+1)//2)})
    assert all(res[i]>=res[i+1] for i in range(1,q//2))
    J=max((j for j,n in res.items() if n),default=0)
    if J>3 and q<2*J*comb(J+1,2):return J,0
    rows=construir(q,res)
    return J,len(rows)*q


def main():
    rng=Random(9438);st=Counter()
    for q,t in ((17,2),(23,3),(31,3),(83,4),(97,4),(151,5),(211,5),(257,6)):
        for m in (0,1,2,3,q-2,q-1,q,q+1):
            j,area=field(q,t,m);st['geometrias']+=1;st['area_residual']+=area;st['maximo_residuo']=max(st['maximo_residuo'],j)
    for _ in range(95):
        J=rng.choice([1,2,3,4,5,6,7]);w=(2*J*comb(J+1,2) if J>=4 else 17)+1
        if not w%2:w+=1
        e=[rng.randint(0,30) for j in range(J-1)]+[rng.randint(1,20)]
        c=Counter({j:sum(e[j-1:]) for j in range(1,J+1)});c[1]+=(-sum(k*n for k,n in c.items()))%w
        R=construir(w,c);st['tableros_aritmeticos']+=1
    print(dict(st))
if __name__=='__main__':main()
