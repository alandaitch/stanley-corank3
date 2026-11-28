"""Expande una recta con pesos puntuales independientes en una inflación macroscópica."""
from collections import Counter
from itertools import accumulate,combinations,product
from random import Random
from columnas_transversales import matrix

def check(q,macro,h,wc,b,st):
    old=[set(l)-{h-1} for l in macro if len(set(l)-{h-1})>=2]
    last=max(old,key=len);endpoint=next(iter(last))
    perm=[i for i in range(h-1) if i!=endpoint]+[endpoint,h-1]
    remap={t:i for i,t in enumerate(perm)}
    macro=[sorted(remap[x] for x in l) for l in macro]
    D=[Counter() for _ in range(h-2)]
    for l in macro:
        for j,x in enumerate(v for v in l if v<h-1):
            if j:D[x-1][j]+=1
    A=matrix(h-2,q);prev=[];hist=Counter()
    def scan(width,height,mark):
        nonlocal prev
        for x in reversed(range(width)):
            now=[0]*height
            for y in reversed(range(height)):
                if not mark(x,y):now[y]=1+min(now[y+1] if y+1<height else 10**8,prev[y] if y<len(prev) else 10**8)
                hist[now[y]]+=1
            prev=now
    for t,vec in enumerate(A,1):
        parts=sorted([j*b for src,num in zip(D,vec) for j,qty in src.items() for _ in range(num*qty)],reverse=True)
        assert sum(parts)==q*b
        if t==h-2:assert parts[0]==(len(last)-1)*b
        X={v-1 for v in accumulate(parts)}
        scan(q*b,t*q*b,lambda x,y:x in X and y%b==b-1)
    rays=[(len(l)-1)*b for l in macro if h-1 in l]*q
    assert sum(rays)==(h-1)*q*b
    X={v-1 for v in accumulate(wc)};Y={v-1 for v in accumulate(rays)}
    scan(sum(wc),sum(rays),lambda x,y:x in X and y in Y)
    goal=Counter();pairs=set();line_spectra=Counter()
    for l in macro:
        for u,v in product(range(q),repeat=2):
            L=[p*q+((i*u+v)%q if i<q else u) for i,p in enumerate(l)]
            for e in combinations(L,2):assert e not in pairs;pairs.add(e)
            masses=tuple(b if p//q<h-1 else wc[p%q] for p in L);line_spectra[masses]+=1
    assert len(pairs)==h*(h-1)//2*q*q
    for masses,num in line_spectra.items():
        P=0
        for x in masses:
            for i,j in product(range(x),range(P)):goal[i+j]+=num
            P+=x
    assert hist==goal
    st.update(geometrias=1,rectas_exteriores=sum(line_spectra.values()),celdas1=sum(hist.values()),masas_diferentes=len(set(wc)),macros_mezcladas=len(set(map(len,macro)))>=3)
def main():
    rng=Random(990);st=Counter()
    for h,q in ((4,3),(6,5),(8,7),(12,11)):
        for trial in range(8):
            macro=[]
            for _ in range(2*h):
                l=set(rng.sample(range(h),rng.randrange(3,min(h,7)+1)))
                if all(len(l&s)<=1 for s in macro):macro.append(l)
            for u,v in combinations(range(h),2):
                if not any(u in s and v in s for s in macro):macro.append({u,v})
            check(q,macro,h,rng.sample(range(1,3*q+2),q),rng.randrange(1,5),st)
    print(dict(st))
if __name__=='__main__':main()
