"""Familias entre dos columnas nativas para la altura doce."""
from itertools import product
from collections import Counter
from functools import lru_cache
from time import monotonic
import sys
K=12
BASE=64
key=lambda h:h[0]+BASE*(h[1]+BASE*h[2])
def row(n,east,mask,w):
    state=0;dists=[0]*4
    for i in range(w):
        d=0 if mask>>i&1 else 1+min(n%4,east)
        if d>3:return
        n//=4;east=d;state|=d<<(2*i);dists[d]+=1
    return state,east,key(dists[1:])
@lru_cache(None)
def module(w,left,right):
    t0=monotonic()
    if w==0:return int(all((y%left if left else 0)<=1+(y%right if right else 4) for y in range(K)))
    st={0:1}
    for z in range(1,K):
        east=z%right if right else 4;minwest=z%left-1 if left else -1;nxt={}
        for n,P in st.items():
            for mask in range(1<<w):
                q=row(n,east,mask,w)
                if q is None or q[1]<minwest:continue
                s,_,e=q;nxt[s]=nxt.get(s,0)|(P<<e)
        st=nxt
    hits=0
    for P in st.values():hits|=P
    return hits

def solve(counts,mask,W):
    N1,N2,N3,N4=counts
    for l,r in [(3,4),(4,3),(3,0),(4,0),(0,3),(0,4),(0,0)]:
        if not all(t in (l,r) for t in mask):continue
        for ul in range(int(bool(l)),(counts[l-1]*l//12+1) if l else 1):
            for ur in range(int(bool(r)),(counts[r-1]*r//12+1) if r else 1):
                k=sum(i*v for i,v in enumerate(counts,1))//12-ul-ur
                if not 0<=k<=W:continue
                s=counts[:]
                if l:s[l-1]-=ul*12//l
                if r:s[r-1]-=ur*12//r
                f=key([sum(s[i:]) for i in (1,2,3)])
                if module(k,l,r)>>f&1:return k,l,r,ul,ur
    return None

if __name__=='__main__':
    cap=int(sys.argv[1]) if len(sys.argv)>1 else 2
    w=int(sys.argv[2]) if len(sys.argv)>2 else 4
    count=0;bad=[];st=Counter()
    for q3,q4,N1,N2,R3,R4 in product(range(cap+1),range(cap+1),range(12),range(6),range(4),range(3)):
        c=[N1,N2,R3+4*q3,R4+3*q4]
        if sum(i*v for i,v in enumerate(c,1))%12:continue
        need={t for t,q in ((3,q3),(4,q4)) if q==cap}
        good=solve(c,need,w);count+=1
        if good:st[(int(3 in need),int(4 in need))]+=1
        else:bad.append(c)
    print('cap',cap,'ancho',w,'perfiles',count,'confirmados',dict(st),'faltan',len(bad))
    print('primeros',bad[:25],flush=True)
