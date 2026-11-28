"""Ubica triángulos por búsqueda exacta y mide cada distancia noreste."""
from random import Random
from itertools import combinations
from collections import Counter
from dos_pesos_mixtos import lineas_completas,hgeo

def tablero(gs):
    s=0;W=sum(gs);E=set()
    for a in gs:s+=a;E.update((x,z) for x in range(W-s) for z in range(s))
    return E

def check(E,quads,t,rs):
    parts=[];allp=set();inte=set();pred={p:[v for v in ((p[0]+1,p[1]),(p[0],p[1]+1)) if v in E] for p in E}
    for a,b,m in quads:
        T={(a+i,b+j) for i in range(m+1) for j in range(m+1-i)};assert T<=E and T.isdisjoint(allp);allp|=T;inte|={p for p in T if sum(p)<a+b+m};parts.append(T)
    bad={p for p in E-allp if pred[p] and all(v in inte for v in pred[p])};assert not bad
    pool=[p for p in E-allp-bad if pred[p]]
    if len(pool)<2*t:return None,len(bad)
    half=max(([p for p in pool if sum(p)%2==c] for c in (0,1)),key=len);marks=(E-inte)-set(rs.sample(half,t));obs=Counter()
    for x,z in E:
        dist=min(a-x+b-z for a,b in marks if a>=x and b>=z);obs[dist]+=1
    assert obs[1]==t+sum(m for a,b,m in quads)
    for j in range(2,1+max(obs)):
        assert obs[j]==sum(max(m-j+1,0) for a,b,m in quads)
    return marks,len(bad)

def solve(E,ms):
    def pack(i,used,out):
        if i==len(ms):return out
        m=ms[i]
        for a,b in sorted(E):
            S={(a+x,b+y) for x in range(m+1) for y in range(m+1-x)}
            if S<=E-used:
                got=pack(i+1,used|S,[*out,(a,b,m)])
                if got is not None:return got
        return None
    return pack(0,set(),[])

def main():
    r=Random(11201);stats=Counter()
    for n in range(8,19):
        for j in range(7):
            used=set();lines=[]
            for s in [5,4,4]+[3]*(n*2):
                p=sorted(r.sample(range(n),s));g=set(combinations(p,2))
                if g.isdisjoint(used):used|=g;lines.append(set(p))
            L=lineas_completas(n,lines);p=r.randrange(n);ext=[s for s in L if p not in s];gs=sorted(len(s)-1 for s in L if p in s);E=tablero(gs);ms=sorted([len(s)-2 for s in ext if len(s)>3],reverse=True);tri=solve(E,ms)
            if tri is None:continue
            t=sum(len(s)==3 for s in ext);U,bad=check(E,tri,t,r)
            if U is None:continue
            W=n-1;a=r.randrange(1,13);w=[1]*n;w[p]=a;D=W+a-3
            tops=[(v,s,D-v-s) for v,s in U];cells=set().union(*({(i,j,k) for i in range(x+1) for j in range(y+1) for k in range(z+1)} for x,y,z in tops));h=Counter(map(sum,cells));assert [h[d] for d in range(D+1)]==hgeo(L,w)
            stats.update(espacios=1,sitios_malos=bad,monomios=len(cells),triángulos=len(tri))
    E=tablero([2]*12);_,bad=check(E,[(4,1,2),(1,4,2)],2,r);assert not bad
    print(dict(stats))
if __name__=='__main__':main()
