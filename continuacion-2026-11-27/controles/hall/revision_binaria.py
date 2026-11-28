"""D prima virtual, pesos uno y dos. Control independiente sobre incidencias."""
from collections import Counter
from itertools import combinations,product
from math import comb
from random import Random
from control_incidencias import plano
from revision_pegado import cierre,escalera
from revision_ponderada import cuenta_h
from separa_reglas import corrida


def test(a,lines,stats,material):
    n=sum(a); tamanos=sorted([sum(a[v] for v in L) for L in lines],reverse=True)
    K=tamanos[0]; k=n-K; J=tamanos[1]-2
    b=len(lines)-1
    D=sum(sum(v in L for L in lines)-1 for v,w in enumerate(a) if w==2)
    margen=b-D
    B=[sum(w>=i+2 for w in tamanos[1:]) for i in range(J+1)]
    R=[sum(B[i:]) for i in range(J+1)]
    assert K*k+comb(k,2)==margen+R[1]+sum(R[1:]) if J else K*k+comb(k,2)==margen
    for i in range(1,J+1):
        assert R[i]-k <= 2*comb(B[i],2)-(i-1)*B[i]
    stats['examinados']+=1
    if J>=k or margen<k//2+comb(J,2)+J-1:
        stats['fuera']+=1;return
    stats['certificados']+=1
    stats['con_paralelos']+=2 in a
    stats['igualdad_margen']+=margen==k//2+comb(J,2)+J-1
    chains=corrida((K,k,J,B,R),True) if J else []
    for j in range(1,J+1):
        assert sum(c[j-1] for c in chains if len(c)>=j)==R[j]
    assert all(x>y or x==y==k for c in chains for x,y in zip(c,c[1:]))
    assert all(sum(sum(t>=s for t in c)+(c[0]>=s) for c in chains)<=n-s for s in range(1,k+1))
    if not material:return
    parts=[(len(c)+1,j) for j,c in enumerate(chains)]
    parts.extend([(1,None)]*(n-1-sum(w for w,_ in parts)))
    ideal=set()
    for s in range(1,k+1):
        ideal.update((x,y,s-1) for x,y in escalera([w for w,_ in parts]))
        if s==k:break
        change=[pos for pos,(w,j) in enumerate(parts) if j is not None and s in chains[j]]
        if not change: parts.remove((1,None));continue
        new=[]
        for pos,(w,j) in enumerate(parts):
            if pos not in change: new.append((w,j));continue
            new.append((w-1,j if w>2 else None))
            if pos!=change[-1]:new.append((1,None))
        parts=new
    h=[0]*(n-2)
    for vec in ideal:
        h[sum(vec)]+=1
        maximal=True
        for j in range(3):
            v=list(vec);v[j]-=1
            assert v[j]<0 or tuple(v) in ideal
            v[j]+=2
            if tuple(v) in ideal:maximal=False
        if maximal:assert sum(vec)==n-3
    assert h==cuenta_h(a,lines)
    stats['ideales_materializados']+=1;stats['monomios']+=len(ideal)


def main():
    rng=Random(82314);stats=Counter()
    for W in range(3,6):
        posibles=list(combinations(range(W),3))
        for mask in range(1<<len(posibles)):
            triples=[set(t) for j,t in enumerate(posibles) if mask>>j&1]
            if (W==3 and triples) or any(len(u&v)>1 for u,v in combinations(triples,2)): continue
            lines=cierre(W,triples)
            for a in product((1,2),repeat=W):
                test(a,lines,stats,True)
    for rep in range(360):
        W=rng.randint(6,25); lines=[]
        for _ in range(5*W):
            b=set(rng.sample(range(W),rng.randint(3,min(W-1,8))))
            if all(len(l&b)<=1 for l in lines):lines.append(b)
        a=[rng.choice((1,1,1,2)) for _ in range(W)]
        test(a,cierre(W,lines),stats,rep<100)
    for q in (3,5,7,11):
        W=q*q+q+1; L=plano(q)
        for r in range(12):
            a=[1+int(rng.random()<r/12) for _ in range(W)]
            test(a,L,stats,q<=3)
    print(dict(sorted(stats.items())))

if __name__=='__main__':main()
