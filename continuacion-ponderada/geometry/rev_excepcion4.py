"""Comprobación aritmética alternativa por particiones de suma exactamente m."""
from collections import Counter
from math import comb


def particiones(n,lim=None):
    if n==0:yield ()
    else:
        for t in range(1,1+min(n,lim or n)):
            for cola in particiones(n-t,t):
                yield (t,*cola)


def main():
    cuenta=Counter()
    for k in range(3,24):
        maxK=(comb(k,2)-1)//(k//3)+1
        for m in range(k+1):
            for h in particiones(m):
                c=[k-1-j-sum(max(a-j,0) for a in h) for j in range(k)]
                B0=sum(c)
                P=comb(k,2)-sum(comb(a,2) for a in h)
                C1=sum(c[1::3]);C2=sum(c[2::3])
                n1=len(c[1::3]);n2=len(c[2::3])
                for K in range(max(5,len(h)-k+m),maxK+1):
                    B=B0+k*K
                    A1=C1+n1*K; A2=C2+n2*K
                    d1=min(B//3,P)
                    d2=min(B//6,P//3)
                    if A1>=d1 and A2>=d2:cuenta['normal']+=1
                    else:
                        assert k%3==1 and A1+c[-1]+K>=d1 and A2-c[-2]-K>=d2
                        cuenta['modificada']+=1
    print(dict(cuenta),'total',sum(cuenta.values()))
if __name__=='__main__':main()
