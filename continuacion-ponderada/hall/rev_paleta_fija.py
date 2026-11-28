"""Identidades exactas de la paleta y reducción de las tres subfamilias."""
from fractions import Fraction
from math import comb,lcm
from random import Random
from collections import Counter

def paleta(ell,stats):
    h=2*ell*ell+2
    F={i:Fraction(comb(ell-i,2),h-i) if i<=ell-2 else Fraction(0) for i in range(1,ell+1)}
    N=lcm(*(x.denominator for x in F.values()))
    nw={j+1:N*(F[j]-2*F[j+1]+F[j+2]) for j in range(1,ell-1)}
    assert all(v.denominator==1 and v>=0 for v in nw.values())
    for v in range(1,ell):
        count=sum((h-v)*max(0,w-v)*cnt for w,cnt in nw.items())
        assert count==N*comb(ell-v,2)
    area=sum(w*n*h for w,n in nw.items())
    assert 2*area<=N*(2*comb(ell,2)-1)
    stats['longitudes']+=1

def grupos(t,n,C,rng,stats):
    T=(t-1)*n-t-C+rng.randrange(max(1,C))
    if T<3*n-t-C:return
    vals=[];x=T
    while x:
        z=rng.randint(1,min(n+C+1,x));vals.append(z);x-=z
    rng.shuffle(vals)
    for v in [vals,list(sorted(vals)),list(sorted(vals,reverse=True))]:
        bins=[0,0,0];k=0
        for z in v:
            bins[k]+=z
            if k!=2 and bins[k]>=2*C+1:k+=1
        assert min(bins)>=2*C+1 and all(bins[i]+bins[j]+2*C<T for i in range(3) for j in range(i))
        stats['distribuciones']+=1

def main():
    st=Counter();r=Random(7354)
    for ell in range(3,101):paleta(ell,st)
    for t in range(4,36):
        d=t-3;b=comb((2*d+1)+2,2);C=(d+1)*d*(b-1)+3*d+3
        for k in range(100):
            n=10*C+2*t+12+r.randrange(2*C);grupos(t,n,C,r,st)
    print(dict(st))
if __name__=='__main__':main()
