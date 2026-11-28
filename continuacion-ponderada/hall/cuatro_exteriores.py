"""Construcción modular directa y control por conteo etiquetado de generadores."""
from collections import Counter
from itertools import combinations,product
from math import comb
from random import Random


def escal(pesos):
    W=sum(pesos);s=0;E=set()
    for a in pesos[:-1]:
        s+=a;E.update(product(range(W-s),range(s)))
    return E


def clases_completas(grupos,otras):
    p=sum(map(len,grupos))
    L=[frozenset({p,*g}) for g in grupos]+list(map(frozenset,otras))
    pending=set(combinations(range(p+1),2))
    for l in L:
        pairs=set(combinations(sorted(l),2))
        assert pairs<=pending
        pending-=pairs
    return L+[frozenset(z) for z in pending]


def test(grupos,L,q,a,comprobar_h):
    p=sum(map(len,grupos));W=p*q;pesos=[q]*p+[a]
    e3=sum(len(l)==3 and p not in l for l in L)
    e4=sum(len(l)==4 and p not in l for l in L)
    E=escal(list(map(len,grupos)))
    C={j:sorted(v for v in E if (p-2-sum(v))%3==j) for j in range(3)}
    assert len(E)-3*len(C[1])==(p%3==2)-sum(len(g)%3==2 for g in grupos)
    assert len(E)//6<=len(C[2]) and len(E)//3<=len(C[1])
    A=set(C[2][:e4])
    succ=set((a,b) for x,y in A for a,b in ((x+1,y),(x,y+1)) if (a,b) in E)
    B=succ|set([v for v in C[1] if v not in succ][:e3+2*e4-len(succ)])
    U=E-A-B
    board=escal([q*len(g) for g in grupos])
    marks={(q*x+q-1,q*y+q-1) for x,y in U}
    D={}
    for v in sorted(board,key=sum,reverse=True):
        x,y=v
        if v in marks:D[v]=0
        else:D[v]=1+min(D[z] for z in ((x+1,y),(x,y+1)) if z in board)
    target=Counter()
    for l in L:
        if p in l:continue
        Q=escal([q]*len(l))
        target.update(len(l)*q-2-sum(v) for v in Q)
    assert Counter(D.values())==target
    if not comprobar_h:return len(board),0
    n=sum(pesos);d=n-3;cnt=Counter()
    for r in range(3,p+2):
        for S in combinations(range(p+1),r):
            if any(set(S)<=l for l in L):continue
            pol=Counter({0:1})
            for i in S:
                b=pesos[i];tmp=Counter()
                for j,h in pol.items():
                    for k in range(1,b+1):
                        tmp[j+k]+=h*comb(b,k)
                pol=tmp
            cnt.update({n-j:h for j,h in pol.items()})
    targeth=[sum(cnt[j]*(-1)**(i-j)*comb(d-j,i-j) for j in range(i+1)) for i in range(d+1)]
    h=Counter()
    for (x,y),k in D.items():
        alto=W-2-(x+y)-k+a
        h.update(x+y+j for j in range(alto))
    assert [h[i] for i in range(d+1)]==targeth
    return len(board),sum(h.values())


def main():
    rng=Random(31607);c=Counter()
    for rep in range(450):
        n=rng.randint(4,13);g=rng.randint(2,min(7,n));cuts=sorted(rng.sample(range(1,n),g-1))
        start=(0,*cuts);end=(*cuts,n);G=[set(range(a,b)) for a,b in zip(start,end)]
        big=[];available=set(combinations(range(n),2))
        for grp in G:available-=set(combinations(sorted(grp),2))
        for sz in (4,3):
            cand=list(combinations(range(n),sz));rng.shuffle(cand)
            for T in cand:
                pairs=set(combinations(T,2))
                if pairs<=available and rng.random()<0.55:
                    available-=pairs;big.append(T)
        L=clases_completas(G,big)
        q=rng.randint(1,4);a=rng.randint(1,15)
        v,m=test(G,L,q,a,n<=9);c.update(dict(ejemplos=1,celdas=v,monomios_contados=m))
        if n<=9:c['h_recalculados']+=1
        if any(len(l)>5 and n in l for l in L):c['recta_larga_por_centro']+=1
    print(dict(c))
    g=[[3*i+j for j in range(3)] for i in range(4)]
    big=[(o,3+(u+o)%3,6+(2*u+o)%3,9+u) for u,o in product(range(3),repeat=2)]
    L=clases_completas(g,big)
    print('PG(2,3)',test(g,L,2,7,True))
    g=[list(range(10)),[10],[11],[12]]
    L=clases_completas(g,[(0,10,11,12)])
    print('once por el centro',test(g,L,2,5,True))


if __name__=='__main__':main()
