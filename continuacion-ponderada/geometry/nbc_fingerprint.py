"""Compara numeradores en F_p. Una discrepancia modular certifica desigualdad."""
from itertools import combinations,permutations,accumulate
from collections import Counter
from nbc import href
P=1000000007
X=832031

def analizar(w,lines):
    m=len(w); n=sum(w)
    x=[pow(X,i,P) for i in range(n+1)]
    ref=sum(c*x[i] for i,c in enumerate(href(lines,w))) % P * pow(1-X,3,P) % P
    pares=set(combinations(range(m),2))
    for L in lines: pares-=set(combinations(sorted(L),2))
    efectivos=list(lines)+[set(t) for t in pares]
    cnt=0
    for o in permutations(range(m)):
        ordp={p:i for i,p in enumerate(o)}
        bad=set()
        for L in lines: bad.update(combinations(sorted(ordp[p] for p in L)[1:],2))
        Y=[0]+list(accumulate(w[v] for v in o))
        val=0
        outer=[0]*m
        for i in reversed(range(1,m)):
            new=[0]*m
            for j in range(i+1,m):
                new[j]=max(new[j-1],outer[j],Y[j]-Y[i] if (i,j) not in bad else 0)
                val+= x[Y[i-1]+n-Y[j+1]]*(1-x[w[o[i-1]]])%P *((1-x[w[o[j]]])*(1-x[new[j]])%P)
            outer=new
        if val%P==ref: cnt+=1
    return cnt

if __name__=='__main__':
    fan=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
    for w in ([1,2,3,4,5,6,7],[1,2,4,8,16,32,64],[1,4,7,17,29,53,89]):
        print(w,'órdenes compatibles mod P:',analizar(w,fan))
