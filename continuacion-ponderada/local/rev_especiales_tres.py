"""Control de paredes prescritas y transiciones ponderadas sobre una recta."""
from collections import Counter
from itertools import accumulate, combinations, product
from math import comb
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'local'))
from pesos import lines,test_ideal
from obstaculo_peso import witness
from conos_exteriores import construct

def board(weights):
    total=sum(weights)
    return {(x,y) for c in accumulate(weights[:-1]) for x in range(total-c) for y in range(c)}

def trial(m,r,t,b,case,rng):
    H=list(range(m,m+t))
    L=set(range(r))|set(H)
    big=[L]
    # Primero introducimos secantes por los centros colineales.
    for h in H:
        for _ in range(3*m):
            maxs=2 if case==1 else 3
            n=rng.randrange(2,maxs+1)
            if m-r<n:continue
            C={h,*rng.sample(range(r,m),n)}
            if all(len(C&B)<=1 for B in big):big.append(C)
    for _ in range(m*2):
        A=set(rng.sample(range(m),rng.randrange(3,min(7,m))))
        if all(len(A&B)<=1 for B in big):big.append(A)
    Ls=lines(m+t,big)
    core={frozenset(B&set(range(m))) for B in Ls if len(B&set(range(m)))>=2}
    def exterior(h):
        return sorted([frozenset(B&set(range(r,m))) for B in Ls if h in B and B!=L],
                      key=lambda C:(-len(C),min(C)))
    if case==1:H.sort(key=lambda h:-sum(len(B)==2 for B in exterior(h)))
    w=[b]*m+[rng.randrange(2*b,2*b+4) if case==2 else rng.randrange(1,5) for _ in H]
    if case==2:w[H[-1]]=rng.randrange(1,b+1)
    groups=([frozenset(range(r))] if r else [])+exterior(H[0])
    sizes=tuple(sorted(map(len,core),reverse=True))
    k=m-sizes[0]; R1=sum(max(0,l-2) for l in sizes[1:])
    if R1<k and max(map(len,groups))>=3:
        base=construct(m,core,groups)
        assert base
        kind='conos'
    else:
        _,rows=witness(m,sizes)
        base=set()
        for h,row in enumerate(rows):
            for c in list(accumulate(row))[:-1]:
                base.update(product(range(h+1),range(sum(row)-c),range(c)))
        kind='lateral' if R1>=k else 'directo'
    E=board(list(map(len,groups)))
    assert all((x,y) in E for x,y,z in base)
    ideal={(x*b+i,y*b+j,z*b+h) for x,y,z in base for i,j,h in product(range(b),repeat=3)}
    seen=set(range(m))
    for p in H:
        g=sum(w[i] for i in seen&L)
        groups=([g] if g else [])+[len(G)*b for G in exterior(p)]
        E=board(groups)
        assert all((x,y) in E for x,y,z in ideal)
        ideal={(x,y,z+w[p]) for x,y,z in ideal}|{(x,y,z) for x,y in E for z in range(w[p])}
        seen.add(p)
    n=sum(w)
    num=Counter({0:1})
    for B in Ls:num[n-sum(w[i] for i in B)]-=1
    for i,c in enumerate(w):num[n-c]+=sum(i in B for B in Ls)-1
    h=tuple(sum(c*comb(j-i+2,2) for i,c in num.items() if i<=j) for j in range(n-2))
    test_ideal(ideal,h)
    return len(ideal),kind,sum(len(G)==3 for p in H for G in exterior(p))

def planes():
    # Núcleo denso: los nueve puntos afines y 0, 1 o 2 direcciones sin peso especial.
    q=3
    A=[{q*x+(d*x+c)%q for x in range(q)}|{9+d} for d in range(q) for c in range(q)]
    A+=[{q*c+y for y in range(q)}|{12} for c in range(q)]
    lineinf=set(range(9,13));A.append(lineinf)
    count=0
    for r in range(3):
        n=9+r
        co={frozenset(l&set(range(n))) for l in A if len(l&set(range(n)))>=2}
        sizes=tuple(sorted(map(len,co),reverse=True))
        assert sum(max(0,l-2) for l in sizes[1:])>=n-sizes[0]
        _,rows=witness(n,sizes)
        I=set()
        for h,row in enumerate(rows):
            for c in list(accumulate(row))[:-1]:
                I.update(product(range(h+1),range(sum(row)-c),range(c)))
        for b in [1,2]:
            full={(b*x+i,b*y+j,b*z+k) for x,y,z in I for i,j,k in product(range(b),repeat=3)}
            w=[b]*n+[1+((2*p+1)%7) for p in range(n,13)]
            for p in range(n,13):
                special=sum(w[9:p])
                groups=([special] if special else [])+[3*b]*3
                E=board(groups)
                assert all((x,y) in E for x,y,z in full)
                full={(x,y,z+w[p]) for x,y,z in full}|{(x,y,z) for x,y in E for z in range(w[p])}
            total=sum(w)
            num=Counter({0:1})
            for l in A:num[total-sum(w[v] for v in l)]-=1
            for i in range(13):num[total-w[i]]+=3
            v=tuple(sum(c*comb(j-i+2,2) for i,c in num.items() if i<=j) for j in range(total-2))
            test_ideal(full,v);count+=len(full)
    return count

def main():
    rng=Random(441107);st=Counter()
    for case in [1,2]:
        for m in range(5,15):
            for _ in range(6):
                a,k,c=trial(m,rng.randrange(m-1),rng.randrange(2,5),rng.randrange(1,4),case,rng)
                st['monomios']+=a;st[k]+=1;st['triples exteriores']+=c;st['sistemas']+=1
    print(dict(st))
    print('seis núcleos densos desde AG(2,3), monomios:', planes())
if __name__=='__main__':main()
