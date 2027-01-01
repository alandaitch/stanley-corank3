"""Dos extremos. Cotas de los perfiles y ejemplos numéricos."""
from collections import Counter
from itertools import accumulate,product
from math import comb

def prof(n):
    states=[tuple(accumulate((0,)+bits)) for bits in product(range(2),repeat=n-1)]
    smaller={x:[y for y in states if sum(x)==sum(y) and
                all(a<=b for a,b in zip(accumulate(x),accumulate(y)))] for x in states}
    cases=0
    def rest(x,y):
        return [i-a-b for i,(a,b) in enumerate(zip(x,y))]
    def allowed(d):
        return all(a<=b+1 for i,a in enumerate(d) for b in d[i+1:])
    for x,y in product(states,repeat=2):
        d=rest(x,y)
        if not allowed(d):continue
        for p,q in product(smaller[x],smaller[y]):
            z=rest(p,q)
            if min(z)<0:continue
            cases+=1
            assert min(d)>=0
            assert all(a<=b for a,b in zip(accumulate(sorted(d,reverse=True)),
                                            accumulate(sorted(z,reverse=True))))
    print('estados',n,cases)

def packets(n,h):
    yield ()
    for l in range(2,min(n,h)+1):
        for tail in packets(n-l,l):
            yield (l,)+tail

def two():
    cases=falls=zero=0
    for n in range(3,18):
        columns={}
        for p in packets(n,n-1):
            if not p:continue
            x=sorted(v for l in p for v in range(1,l))
            columns[p]=[0]*(n-len(x))+x
        for P,x in columns.items():
            for Q,y in columns.items():
                if P<Q or P[0]+Q[0]>n+1:continue
                d=[i-u-v for i,(u,v) in enumerate(zip(x,y))]
                if P[0]+Q[0]==n+1:
                    if len(P)+len(Q)>2:continue
                    assert min(d)>=0
                    zero+=1
                    for t in range(max(d)):
                        assert 2*sum(min(t,z) for z in d)>=n*t
                    continue
                cases+=1
                M=2*sum(d)
                assert min(d)>=0 and M>=n*max(d)
                for i,v in enumerate(d):
                    assert 2*sum(d[:i])>=(i-1)*v
                    assert 2*sum(d[i+1:])>=(n-1-i)*(v+d[-1]-1)
                fails=any(u>v+1 for i,u in enumerate(d) for v in d[i+1:])
                falls+=int(fails)
                for t in range(M//n+1):
                    W=sum(max(z-t,0) for z in d)
                    V=sum(max(z-t-1,0) for z in d)
                    assert (t+2)*W<=M-n*t+t*V
                    assert 2*W*(M+n)<=(M-n*t)*(M+n-n*t)
    print('pares',cases,'inversiones',falls,'rho cero',zero)

def families():
    totals=[0,0,0]
    cuts=0
    for q in (11,13,16,17,19,23,25,27,29,31):
        for p in range(5,q//2+1):
            for mode,l in [(0,l) for l in range(3,q-2)]+[(1,q)]+([(2,q)] if q>=17 and p>=7 else []):
                m=2 if mode==0 else 1
                a=q if not mode else q*q
                n=q*q if not mode else 3*q*q
                x=[0]*(n-m*(a-1))+[i for i in range(1,a) for _ in range(m)]
                if mode==2:
                    tail=sorted(x+[i for i in range(1,q)])
                    x=tail[-n:]
                d=[j-2*y for j,y in enumerate(x)]
                assert min(d)>=0
                if not mode:
                    top=0
                    for z in d:
                        assert z+1>=top
                        top=max(z,top)
                elif mode==1:
                    assert max(d)-d[-1]==a-1
                else:
                    assert max(d)-d[-1]==a-q
                L=comb(n,2)-2*m*comb(a,2)-2*p*q*comb(l,2)-2*(mode==2)*comb(q,2)
                w=(p*q*l+n-1)//n
                z=(2*L+n-1)//n
                assert L>0 and w<=p and sum(d)==2*p*q*comb(l,2)+L
                freq=Counter(d)
                assert sum(sorted((c for r,c in freq.items() if r),reverse=True)[:w+2*l-3])<=p*q
                capacity=[0]
                tail=n
                for r in range(max(d)):
                    tail-=freq[r]
                    capacity.append(capacity[-1]+tail)
                for i,j,k in product(range(l),range(l),range(2)):
                    target=p*q*(i*(2*l-1-i)+j*(2*l-1-j))//2+k*L
                    assert capacity[min(len(capacity)-1,w*(i+j)+k*z)]>=target
                    cuts+=1
                totals[mode]+=1
    print('familias',*totals,'cortes',cuts)

if __name__=='__main__':
    assert __debug__
    for n in range(2,9):prof(n)
    two()
    families()
