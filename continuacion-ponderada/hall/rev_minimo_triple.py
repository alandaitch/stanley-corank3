"""Construye el ideal por columnas para recubrimientos, lápices y triples tricolores."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from math import comb,gcd
from dos_pesos_mixtos import hgeo,lineas_completas

def audit(w,tr,order,cells):
    m=len(w);v=[w[i] for i in order];n=sum(v);P=list(accumulate(v));allpairs=list(combinations(range(m-1),2));K=set(allpairs)-set(cells);assert len(cells)==len(tr);nums=Counter()
    for i,j in allpairs:
        span=max([0]+[P[b]-P[a] for a,b in K if i<=a<b<=j]);drop=P[j]-P[i]-span
        if (i,j) in cells:assert drop==cells[i,j]
        start=(P[i-1] if i else 0)+n-P[j+1];sides=(v[i],span,v[j+1])
        for k in range(4):
            for t in combinations(sides,k):nums[start+sum(t)]+=(-1)**k
    L=lineas_completas(m,tr);ref=hgeo(L,w);assert ref==[sum(z*comb(d-s+2,2) for s,z in nums.items() if s<=d) for d in range(n-2)]
    return sum(ref)

def mixto(w,H,C,tr):
    low=min(w);edges=[tuple(sorted(set(t)-H)) for t in tr];assert all(len(e)==2 for e in edges)
    rest=[e for e in edges if C.isdisjoint(e)];assert len({i for e in rest for i in e})==2*len(rest)
    Hs=sorted(H);order=[v for c,h in zip(sorted(C),Hs) for v in (c,h)];p=None
    if rest:
        p=Hs[len(C)];order.append(p);rest.sort(key=lambda e:-w[e[0]])
        for e in rest:order.extend(e)
    order.extend(i for i in range(len(w)) if i not in set(order));loc={v:i for i,v in enumerate(order)};cells={}
    for e in edges:
        a,b=sorted(e,key=loc.get)
        if a in C:cells[loc[a],loc[b]-1]=low
        else:assert p is not None;cells[loc[p],loc[b]-1]=w[a]
    return audit(w,tr,order,cells)

def cross(a,b):return tuple(a[(k+1)%3]*b[(k+2)%3]-a[(k+2)%3]*b[(k+1)%3] for k in range(3))
def norm(v):
    g=gcd(*v);return tuple(x//g for x in v)

def rational():
    rng=Random(835);H={0,1,2};C={3,4};tr=[t for i in range(3) for t in [(i,3,5+2*i),((i+1)%3,4,6+2*i),((i+2)%3,5+2*i,6+2*i)]]
    for _ in range(500):
        pts=[(rng.randrange(1,70),rng.randrange(1,70),1) for _ in range(5)]
        for i in range(3):
            k=rng.randrange(1,30);u=tuple(c+k*h for c,h in zip(pts[3],pts[i]));v=cross(cross(pts[4],pts[(i+1)%3]),cross(u,pts[(i+2)%3]));pts.extend((norm(u),norm(v)))
        actual={b for b in combinations(range(11),3) if sum(x*y for x,y in zip(cross(pts[b[0]],pts[b[1]]),pts[b[2]]))==0}
        if actual=={tuple(sorted(s)) for s in tr}:return H,C,tr,pts
    raise AssertionError('coordenadas racionales')

def main():
    rng=Random(33412);st=Counter()
    for _ in range(125):
        m=rng.randrange(1,6);n=rng.randrange(max(4,m+1),17);H=set(range(m));O=set(range(m,m+n));C=set(rng.sample(sorted(O),rng.randrange(m)));b=rng.randrange(1,5);w=[b]*m+rng.choices(range(b+1,b+11),k=n);edges=set();tr=[];left=set(O)-C
        for p in H:
            perm=sorted(O);rng.shuffle(perm)
            for x,y in zip(perm[::2],perm[1::2]):
                e=tuple(sorted((x,y)))
                if e in edges or (x not in C and y not in C and not set(e)<=left):continue
                tr.append((p,x,y));edges.add(e)
                if x not in C and y not in C:left-=set(e)
        val=mixto(w,H,C,tr);st.update(espacios=1,monomios=val,triples=len(tr))
    for _ in range(75):
        nA,nb,nC=[rng.randrange(2,10) for _ in range(3)];a=list(range(nA));H=list(range(nA,nA+nb));c=list(range(nA+nb,nA+nb+nC));b=rng.randrange(1,4);A,C=rng.sample(range(b+1,13),2);w=[A]*nA+[b]*nb+[C]*nC
        tr=[(u,H[(i+j)%max(nA,nb,nC)],v) for i,u in enumerate(a) for j,v in enumerate(c) if (i+j)%max(nA,nb,nC)<nb and rng.randrange(3)];k=min(nA,nb);order=[v for u,p in zip(a,H) for v in (u,p)]+a[k:]+H[k:]+c;loc={v:i for i,v in enumerate(order)};pairs=[(loc[u],loc[v]-1) for u in a[:k] for v in c];selected=dict.fromkeys(rng.sample(pairs,len(tr)),b);val=audit(w,tr,order,selected);st.update(tricolores=1,monomios=val)
    H,C,tr,pts=rational();w=[1,1,1,13,8,4,9,3,11,6,7];val=mixto(w,H,C,tr);print('racional',pts,'h volumen',val,'triples',tr)
    print(dict(st))
if __name__=='__main__':main()
