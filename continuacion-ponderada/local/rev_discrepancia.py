"""Control entero de palabras balanceadas sobre geometrías afines finitas."""
from itertools import accumulate
from math import comb
class Split:
    def __init__(self,left,right,w):
        self.lo=left;self.hi=right;self.n=0
        self.weight=sum(w[left:right]);self.a=self.b=None
        if right>left+1:
            mid=(left+right)//2;self.a=Split(left,mid,w);self.b=Split(mid,right,w)
    def next(self):
        if self.a is None:return self.lo
        n=self.n;self.n+=1
        assert self.weight>0
        chosen=self.a if self.n*self.a.weight//self.weight!=n*self.a.weight//self.weight else self.b
        return chosen.next()
def run(m,d):
    # AG(d,m), truncada a rango 3 y con un centro libre p.
    W=m**d;k=W-m;J=m-2
    A=1+J.bit_length()
    target=1+8*(J+1)*A*comb(m,2)
    assert k>=target
    secondary=comb(W,2)//comb(m,2)-1
    F=[secondary*(m-1-j) for j in range(J+1)]
    B=sum(F);M=W-1;S=2*M*A
    assert B==k*(W-1)-comb(k,2) and F[0]-F[1]>=2*S*(J+1)
    den=B-S*(J+1);q=[0]+[x+S for x in F[1:]]
    q[0]=den-sum(q)
    ds=[q[i]-(q+[0])[i+1] for i in range(J+1)]
    assert min(ds)>=0
    tree=Split(0,J+1,ds);used=0;counts=[0]*(J+1);cap=[0]*(J+1)
    while used<k:
        h=tree.next()
        for j in range(h+1):
            counts[j]+=1;cap[j]+=W-1-used;used+=1
            for v in range(1,J+1):
                assert abs(counts[v]*den-used*q[v])<=A*(den+(J+1)*q[v])
            if used==k:break
    assert all(cap[i]>=F[i] for i in range(1,J+1))
    return k
if __name__=='__main__':
    tests=[]
    for m in [3,5,7,11,13]:
        target=1+8*(m-1)*(1+(m-2).bit_length())*comb(m,2);d=3
        while m**d-m<target:d+=1
        tests.append((m,d,run(m,d)))
    print('Geometrías afines (orden,dimensión,k)',tests)
