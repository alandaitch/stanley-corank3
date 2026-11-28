from itertools import permutations,combinations,product
from random import Random
def slow_order(p,q):
    # Recepción de cada grupo con q decreciente. Elegimos primera entrada en los empates.
    # Su peso p debe pagar la diferencia contra el peso q anterior.
    prev=None
    for v in sorted(set(q),reverse=True):
        if prev is not None and prev-v>max(a for a,b in zip(p,q) if b==v):return False
        prev=v
    return True
def bracket(a,b):
    m=len(a);A=sum(a);B=sum(b);g=[x+y for x,y in zip(a,b)]
    for mask in range(1,(1<<m)-1):
        c=sum(x for i,x in enumerate(g) if mask>>i&1)
        if c==A:return True
        if 0<A-c<=max(a):
            for j,x in enumerate(g):
                if not mask>>j&1 and mask^(1<<j)!=(1<<m)-1 and 0<=c+x-A<=max(b):return True
    return False
def gen():
    rnd=Random(41409)
    for m in range(3,12):
        count=0
        for rep in range(2800):
            if rep%3<2:
                A=[rnd.randrange(1,30) for i in range(m)];B=[rnd.randrange(1,30) for i in range(m)]
            else:
                A=[1<<rnd.randrange(12) for i in range(m)];B=[1<<rnd.randrange(12) for i in range(m)]
            if not slow_order(A,B) and not slow_order(B,A):
                count+=1
                if not bracket(A,B):
                    print('fallo',m,A,B);break
        else:print('ok',m,count)
if __name__=='__main__':gen()
