"""Reordena un emparejamiento contra una palabra prescrita, sólo con aritmética entera."""
from collections import Counter
from itertools import accumulate,product
from random import Random

def shape(word,bb,bc,cc,b,c):
    reduced=list(word);undo=[]
    for _ in range(bc):
        j=next(i for i in range(len(reduced)-1) if reduced[i]!=reduced[i+1])
        undo.append(sum(b if x==0 else c for x in reduced[:j]));del reduced[j:j+2]
    population=Counter(reduced)
    stacks=[[2]*bb+[1]*(population[0]-2*bb),[2]*cc+[1]*(population[1]-2*cc)]
    emitted=[0,0];seen=[0,0];ordering=[]
    for x in reduced:
        seen[x]+=1
        if seen[x]>emitted[x]:
            a=stacks[x].pop();emitted[x]+=a;ordering.append(a*(b,c)[x])
    for position in reversed(undo):
        cuts=list(accumulate(ordering,initial=0))
        j=next(i for i,p in enumerate(cuts) if p>=position)
        ordering.insert(j,b+c)
    return ordering

def pure(word,bb,cc,b,c):
    n=Counter(word);groups=([2]*bb+[1]*(n[0]-2*bb),[2]*cc+[1]*(n[1]-2*cc))
    remaining=[0,0];orig=[0,0];out=[]
    for x in word:
        if not remaining[x]:
            remaining[x]=orig[x]=groups[x].pop()
            if x==0:out.append(b*orig[x])
        remaining[x]-=1
        if x==1 and not remaining[x]:out.append(c*orig[x])
    return out

def check(word,parts,b,c,span):
    cuts=list(accumulate(parts,initial=0));u=0;j=0
    for x in word:
        u+=(b,c)[x]
        while cuts[j]<u:j+=1
        assert cuts[j]<=u+span

def main():
    rng=Random(34326);stats=Counter()
    for n in range(14):
        for word in product((0,1),repeat=n):
            nB=word.count(0);nC=n-nB
            for _ in range(3):
                b,c=sorted(rng.choices(range(1,19),k=2),reverse=True)
                t=rng.randint(0,min(nB,nC));bb=rng.randint(0,(nB-t)//2);cc=rng.randint(0,(nC-t)//2)
                parts=shape(word,bb,t,cc,b,c);check(word,parts,b,c,b+c)
                expected=[2*b]*bb+[2*c]*cc+[b+c]*t+[b]*(nB-t-2*bb)+[c]*(nC-t-2*cc)
                assert Counter(parts)==Counter(expected)
                baseline=pure(word,bb,cc,b,c);check(word,baseline,b,c,2*b-c)
                stats.update(palabras=1,letras=n,reinserciones=t)
    print(dict(stats))
if __name__=='__main__':main()
