"""Compara cada celda con la contribución de la transversal correspondiente."""
from collections import Counter
from itertools import accumulate,product
from math import gcd
from random import Random
from columnas_transversales import matrix

def check(q,h,b,c,u,st):
    P=h*b;a=h-1;A=matrix(a,q);prev=[];hist=Counter();d=gcd(P,*c);alpha=max(c)
    c.sort(reverse=True);running=list(accumulate([P+x for x in c]))
    if not all(any(z<=t<=z+alpha for t in running) for z in range(P,q*P+1,P)):return
    def scan(parts,heights):
        nonlocal prev
        cols=set(accumulate(parts));edges=set(accumulate(heights));width=sum(parts);height=sum(heights)
        for k in reversed(range(width)):
            now=[0]*height
            for j in reversed(range(height)):
                if not (k+1 in cols and j+1 in edges):
                    now[j]=1+min(now[j+1] if j+1<height else 10**8,prev[j] if j<len(prev) else 10**8)
                hist[now[j]]+=1
            prev=now
    for i,row in enumerate(A,1):
        parts=sorted([j*b for j,m in enumerate(row,1) for _ in range(m)],reverse=True)
        scan(parts,[b]*(i*q))
    scan(c,[P]*q);scan(u,[P+x for x in c])
    target=Counter()
    # La recta por un punto de cada rayo excepcional es única en cualquier TD.
    for x,y in product(c,u):
        prior=0
        for val in [b]*h+[x,y]:
            for i,j in product(range(val),range(prior)):target[i+j]+=1
            prior+=val
    assert hist==target
    st.update(tests=1,rellenos_reales=sum(hist.values()),sin_multiplicidad=any(x%P for x in c),
              criterio_brecha=alpha-c[1]>=P-d,ambos_rayos_distintos=len(set(u))==q and len(set(c))==q)
def main():
    st=Counter();rng=Random(8141)
    for q,h,b in ((2,1,1),(3,1,1),(5,1,1),(7,1,1),(11,1,1),(5,2,1),(5,3,2),(7,4,1),(7,4,2),(11,3,2)):
        for a in range(15):
            c=rng.sample(range(1,3*q+1),q)
            if a%3==0:c=[h*b*x for x in c]
            if a%3==1:c[c.index(max(c))]+=h*b
            u=rng.sample(range(1,2*q+2),q);check(q,h,b,c,u,st)
    print(dict(st))
if __name__=='__main__':main()
