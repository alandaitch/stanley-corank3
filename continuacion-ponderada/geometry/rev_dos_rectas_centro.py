"""Reconstruye ambos órdenes y reincorpora los puntos omitidos sobre L."""
from itertools import combinations,accumulate
from collections import Counter
from random import Random
from nbc import href

def construir(m,fa,fb,rnd,modo):
    LA=range(m+fa);TB=range(m+fa,2*m+fa+fb);L=set(LA);T=set(TB);p=2*m+fa+fb
    n=p+1;z=rnd.randint(1,7);a=[rnd.randint(1,10) for _ in LA];b=[rnd.randint(1,10) for _ in TB]
    if modo==1:
        for j in range(1,m):a[j]=max(a[j],z)
    else:
        for j in range(1,m):b[j]=min(b[j],b[j-1]);a[j]=max(a[j],b[j-1]-b[j])
    w=a+b+[z];extraA=list(LA[m:]);extraB=list(TB[m:]);B=list(TB[:m]);A=list(LA[:m])
    F=[L,T]+[{x,y,p} for x,y in zip(A,B)]
    F=[frozenset(l) for l in F if len(l)>=2]
    for pair in combinations(range(n),2):
        if not any(set(pair)<=l for l in F):F.append(frozenset(pair))
    old=None;stack=[]
    for j,x in enumerate(A):
        slots=B[:] if modo==1 else [B[j]]+B[:j]+B[j+1:]
        blocks=[{v,p} if v==B[j] else {v} for v in extraB+slots]
        if A[j+1:]:blocks.append(set(A[j+1:]))
        stack.append((x,blocks));old=slots
    stack.append((p,[{v} for v in extraB+(old or [])]))
    # Reintegrar x libre o con su única recta larga. El centro anterior y ordenan la fila.
    for x in extraA:
        y,row=stack[0];blocks=[]
        if y in L:
            for g in row:
                if g<=L:blocks.append(g|{y})
                else:blocks.extend([{j} for j in sorted(g)])
            if not any(g<=L for g in row):blocks.insert(0,{y})
        else:
            blocks=[{y}]+[{j} for g in row for j in sorted(g)]
        stack.insert(0,(x,blocks))
    rest=set(range(n));prev=None;area=0;num=Counter();hgt=0
    for x,blocks in stack:
        assert not any(rest<=l for l in F)
        rest.remove(x);sz=sum(w[j] for j in rest)
        assert {frozenset(v) for v in blocks}=={l&rest for l in F if x in l and l&rest}
        V=[sum(w[j] for j in g) for g in blocks]
        c=list(accumulate(V))[:-1]
        if prev is not None:assert all(any(t<=q<=t+w[x] for q in prev) for t in c)
        prev=c;start=0
        for cut,length in zip(c,V):
            delta=Counter({0:1})
            for u in (w[x],sz-cut,length):
                for j,val in list(delta.items()):delta[j+u]-=val
            for j,val in delta.items():num[j+hgt+start]+=val
            area+=w[x]*(sz-cut)*length;start=cut
        hgt+=w[x]
    assert rest==T
    vals=[num[i] for i in range(sum(w)-2)]
    for _ in range(3):vals=list(accumulate(vals))
    assert vals==href(F,w) and sum(vals)==area
    return area

if __name__=='__main__':
    rnd=Random(22019)
    for mode in (1,2):
        total=0;n=0
        for i in range(80):
            m=i%9;fa=rnd.randrange(max(0,2-m),5);fb=rnd.randrange(max(0,2-m),5)
            total+=construir(m,fa,fb,rnd,mode);n+=1
        print('orden',mode,'instancias',n,'monomios',total)
