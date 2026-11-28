"""Control de las dimensiones físicas y del reparto de grupos al umbral uniforme."""
from collections import Counter
from random import Random
def check(t,K,r,rng,stats):
    q=32*K*K;bound=2**20*(t+1)*(t+K*K)*K**3
    assert r>=bound
    d=128*(t*q+t*t+1)*K
    assert (d+2*K+4)*256 <= 2*r//K**2
    assert d+r//q+200*(t+1)*K+20*K+2*K+4 < (r-1)//(K*(K-1))
    assert (r-K*(t-1))//K>=(125*t+167*q)*K
    b=rng.randint(1,K);a=b*((20*K)//b+1);l=b*((40*K+1+b-1)//b)-1
    for f in (1,t-1):
        perimeter=(f+1)*(l+1)+2*f*(2*a)
        assert perimeter%b==0 and perimeter<=(125*f+42)*K
    stats['parametros']+=1
def main():
    rng=Random(102732);stats=Counter()
    for t in [3,4,5,7,11,20,100,1000,2**71]:
        for K in [3,5,9,15,20,27,54,257,1000,2**83]:
            for j in range(20):
                r=2**20*(t+1)*(t+K*K)*K**3+rng.randrange(j+1)
                check(t,K,r,rng,stats)
    for _ in range(10000):
        q=rng.randint(2,25);B=rng.randint(2,80)
        loads=[rng.randrange(1,5)*B for _ in range(q)];initial=max(loads)
        for _ in range(rng.randrange(100)):loads[loads.index(min(loads))]+=rng.randrange(1,B+1)
        assert max(loads)<=max(initial,sum(loads)//q+B)
        stats['repartos']+=1
    print(dict(stats))
if __name__=='__main__':main()
