"""Control de los conteos, constantes y rondas en geometrías auténticas dispersas."""
from collections import Counter
from itertools import combinations
from math import comb,isqrt
from random import Random
from una_clase_moderada import algorithm


def check(n,marked,longs,stats):
    t=len(marked);e=comb(n-t,2);N=n+t
    histogram=Counter({2:e,3:t*(n-t),4:comb(t,2)})
    degrees=dict.fromkeys(marked,n-1)
    for i,L in enumerate(longs):
        assert all(len(M&L)<=1 for M in longs[:i]);q=len(L&marked);u=len(L)-q
        assert len(L)>=3
        histogram.subtract({2:comb(u,2),3:q*u,4:comb(q,2)})
        histogram[u+2*q]+=1;e-=comb(u,2)-int(not q)
        for x in L&marked:degrees[x]-=len(L)-2
    hist=+histogram;K=max(hist);hist[K]-=1;J=max(x for x,v in hist.items() if v)-2;k=N-K
    delta=sum(v for w,v in hist.items() if w>=3)
    bp=sum(hist.values())-sum(u-1 for u in degrees.values())
    pairEx=comb(t,2)-sum(comb(len(L&marked),2)-max(0,len(L&marked)-1) for L in longs)
    assert bp==e+t-1-pairEx and pairEx<=comb(t,2) and delta<=e+t*N
    R=[sum(max(0,x-j-1)*v for x,v in hist.items()) for j in range(1,J+1)]
    if J>=2:assert delta==R[0]-R[1]
    if J==k:return
    regimes=[J>=100*(t+1),k>=8*(t+1)*(J+2)**2,t==2 and J>=17]
    if not any(regimes):stats['orilla']+=1;return
    T,ones,*_=algorithm(K,k,R)
    assert T<=k//2 and (J<2 or 3*T<=k+1+isqrt(delta))
    assert bp>=T+comb(J,2)
    for j,b in enumerate(regimes):stats['rango_'+str(j+1)]+=b
    if regimes[0]:
        assert 100*e>=95*J**2 and 100*K<=101*e and 100*k<=106*e and 100*delta<=e**2
    if regimes[1]:assert 2*e>=9*(t+1)*k
    if regimes[2]:assert e>=(J-3)*(J+1) and 400*delta<=9*e**2 and 63*comb(J,2)<=34*e
    stats['geometrías']+=1;stats['rondas_contadas']+=T;stats['máximo_n']=max(stats['máximo_n'],n)

def main():
    r=Random(870);st=Counter()
    for t in (1,2,3,4,7,12):
        for ofs in (-1,0,2):
            v=100*(t+1)+2+ofs
            for shared in (True,False):
                a=set(range(v));b=set(range(v-int(shared),2*v-int(shared)));n=2*v+12
                for q in range(2):
                    mark=set(r.sample(sorted(a|b),t)) if q else set(range(n-t,n))
                    check(n,mark,[a,b],st)
        for m in (4,6,8):
            for ofs in (-2,3,15):
                n=8*(1+t)*m*m+m+ofs
                lines=[set(range(m)),set(range(m,2*m))]
                for k in range(4*m,5*m*m,3):lines.append({k,k+1,k+2})
                check(n,set(range(n-t,n)),lines,st)
    for j in (15,16,17,18,20,25):
        for cross in (True,False):
            a=set(range(j+2));b=set(range(j+2-int(cross),2*j+4-int(cross)));n=2*j+10
            prescribed=[{0,1},{0,max(b)},{max(a),n-1},{n-2,n-1}]
            for mark in prescribed:check(n,mark,[a,b],st)
    print(dict(st))
if __name__=='__main__':main()
