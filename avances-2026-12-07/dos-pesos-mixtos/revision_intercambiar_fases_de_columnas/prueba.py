"""Control de IFC1. Tableros completos y transiciones de etiquetas."""
from random import Random
from itertools import product, combinations
from collections import Counter
from math import gcd

rng=Random(30122026)
stats=Counter()


def labels(b,c):
    g=gcd(b,c)
    assert b%c==g
    for s in range(g,c,g):
        for t in range(0,c,g):
            stats['ternas']+=1
            v=(s-b)%c
            h=(t-b-1)%c+1
            if h<v:
                stats['fallos']+=1
                assert g<t<s
                for S,T in [(s-t,-t),(t,s)]:
                    assert (S-b)%c<=(T-b-1)%c+1


class Strip:
    def __init__(self,b,c,e):
        self.b,self.c,self.e=b,c,e
        self.Y=[0]*e
        self.labels=list(range(e))
        self.marks=set()
        self.nominal=0
        self.d=0
        self.q=Counter()

    def label(self,i):
        return ((i+1)*self.b+self.Y[i])%self.c

    def box(self,i,h):
        if h:
            self.Y[i]+=h
            self.marks.add(((i+1)*self.b,self.Y[i]))

    def plan(self,targets):
        for i,y in enumerate(targets):
            while self.Y[i]<y:
                self.box(i,self.c)
                self.nominal+=1
            assert self.Y[i]==y

    def swap(self,i):
        b,c=self.b,self.c
        labels=[self.label(k) for k in range(self.e)]
        alpha,beta=labels[i:i+2]
        s=(alpha-beta)%c
        if s:
            n=(b-s+c-1)//c
            v=n*c+s-b
            if i+2<self.e:
                h=(self.Y[i+2]-self.Y[i+1]-1)%c+1
                if h<v:
                    stats['caminos']+=1
                    for j in (i+1,i,i+1,i,i+1):
                        self.swap(j)
                    return
            stats['cambios']+=1
            y=max(self.Y)+3*b
            y+=(self.Y[i+1]-y)%c
            target=self.Y.copy()
            target[i:i+2]=[y+b+s-c,y]
            self.plan(target)
            self.box(i,2*c-s)
            self.box(i+1,n*c+s)
            for t in range(n):
                self.marks.add(((i+1)*b+s+t*c,y+b))
            self.nominal+=n+2
        self.labels[i:i+2]=self.labels[i:i+2][::-1]
        labels[i:i+2]=labels[i:i+2][::-1]
        assert labels==[self.label(k) for k in range(self.e)]

    def account(self,group,d):
        b=self.b
        w=[b]*len(group)+([d] if d else [])
        for j in range(sum(w)-1):
            self.q[j]+=(len(w)-1)*(j+1)-sum(max(0,j+1-a) for a in w)

    def insert(self,groups,d):
        self.d+=d
        increments=[0]*self.e
        for group in groups:
            self.account(group,d)
            for u in group:
                increments[u]=sum(t>u for t in group)
        order=list(range(self.e))
        rng.shuffle(order)
        order.sort(key=increments.__getitem__)
        for i,u in enumerate(order):
            for v in reversed(range(i,self.labels.index(u))):
                self.swap(v)
        assert self.labels==order
        target=[]
        y=max(self.Y)+3*self.b
        for z in reversed(self.Y):
            y+=(z-y)%self.c
            target.insert(0,y)
        self.plan(target)
        for i,u in enumerate(order):
            self.box(i,d+self.b*increments[u])

    def finish(self):
        b,c,e=self.b,self.c,self.e
        R=(max(self.Y)+4*b-self.d+c-1)//c
        D=R*c+self.d
        target=[D+(e-i-1)*b for i in range(e)]
        assert min(target)-max(self.Y)>=3*b
        self.plan(target)
        assert self.nominal==R*e
        for u in range(c):
            for v in range(b):
                self.q[u+v]+=e*R
        actual=Counter()
        right=[]
        for x in reversed(range(1,e*b+1)):
            h=target[(x-1)//b]
            col=[10**9]*(h+2)
            for y in reversed(range(1,h+1)):
                if (x,y) in self.marks:
                    col[y]=0
                else:
                    col[y]=1+min(col[y+1],right[y] if y<len(right) else 10**9)
                actual[col[y]]+=1
            right=col
        assert self.q==actual
        stats['tableros']+=1
        stats['celdas']+=sum(actual.values())


def case(b,c,e):
    T=Strip(b,c,e)
    for h in (1,100+3*b):
        for i in range(e):
            T.box(i,h)
            T.account([i],h)
        T.d+=h
    pairs=set(combinations(range(e),2))
    while pairs:
        i,j=rng.choice(sorted(pairs))
        group=[i,j]
        for u in range(e):
            if rng.randrange(3)==0 and all(tuple(sorted((x,u))) in pairs for x in group):
                group.append(u)
        group.sort()
        pairs.difference_update(combinations(group,2))
        if rng.randrange(2):
            T.insert([group],0)
        else:
            T.insert([group]+[[x] for x in range(e) if x not in group],rng.choice([1,2,300]))
    T.finish()


if __name__=="__main__":
    for b in range(3,90):
        for c in range(2,b):
            if b%c==gcd(b,c):
                labels(b,c)
    for c,b in [(2,3),(3,4),(4,5),(5,6),(6,8),(5,11)]:
        for e in range(2,7):
            case(b,c,e)
    print(dict(stats))
