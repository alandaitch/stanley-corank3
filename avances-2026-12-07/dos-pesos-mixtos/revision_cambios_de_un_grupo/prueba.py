"""Control CDUG por suma mínima en esquinas, sin código de la nota."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random

rng = Random(3012)
stats = Counter()


def rect(p, q, k=1):
    return Counter({i:k*min(p,q,i+1,p+q-1-i) for i in range(p+q-1)})


def line(L):
    q = Counter()
    for j, x in enumerate(L):
        q.update(rect(x, sum(L[:j])))
    return q


def C(L):
    q = line(L)
    for x,y in combinations(L,2):
        q.subtract(rect(x,y))
    return q


class Board:
    def __init__(self,B,c):
        self.B = B
        self.c = c
        self.height = self.layers = 0
        self.marks = []
        self.W = sum(B)
        self.change = Counter()

    def ordinary(self,B):
        self.last = B
        self.height += self.c
        self.layers += 1
        for x in accumulate(B):
            self.marks.append((x,self.height))

    def negative(self,x,L,rest):
        c,w = self.c,sum(L)
        assert 0 < w <= c
        B = [x]+L+rest
        self.ordinary(B)
        self.height += c
        self.layers += 1
        h = self.height
        for r in accumulate([0]+L[:-1]):
            self.marks.append((x,h-(c-w+r)))
        for k,r in enumerate(accumulate(L)):
            shift = (c-(w-r))%c
            self.marks.append((x+r,h-shift))
        for r in accumulate(rest):
            self.marks.append((x+w+r,h))
        self.ordinary(B)
        self.change.update(C(L))
        self.change.subtract(C(L+[x]))
        stats["incrementos negativos"] += 1

    def parallel(self,D,groups,d):
        c = self.c
        B = D+[t for G in groups for L in G for t in L]
        assert sorted(B)==sorted(self.B)
        self.ordinary(B)
        base = self.height
        ref = base+d
        n = max([len(D)*(len(D)-1)//2]+[len(G)-1 for G in groups])
        for x in accumulate(D):
            y = ref+sum(D)-x
            if y>base:
                self.marks.append((x,y))
        # En cada paso de la pareja j,r los índices a su izquierda
        # no se han reducido. La cola ya nivelada recupera su orden.
        k = 0
        for r in range(1,len(D)):
            for j in reversed(range(r)):
                k += 1
                y = ref+k*c
                for i,x in enumerate(accumulate(D[:j])):
                    self.marks.append((x,y+sum(D[r:])))
                end = sum(D[:j+1])+D[r]
                self.marks.append((end,y+sum(D[r+1:])))
                for t in accumulate(D[j+1:r]):
                    self.marks.append((end+t,y+sum(D[r+1:])))
                for i in range(r+1,len(D)):
                    self.marks.append((sum(D[:i+1]),y+sum(D[i+1:])))
        for a in range(k+1,n+1):
            self.marks.extend((x,ref+a*c) for x in accumulate(D))
        offset = sum(D)
        self.change.update(C(D))
        self.change.update(rect(d,sum(D)))
        for G in groups:
            t = len(G)-1
            for i,L in enumerate(G):
                assert L[0]==max(L)
                assert sum(L)-L[0]<=c
                if i:
                    assert sum(L)==c
                y = ref+(t-i)*c
                if y>base:
                    self.marks.append((offset+sum(L),y))
                for x in accumulate(L):
                    self.marks.extend((offset+x,ref+a*c) for a in range(t-i+1,n+1))
                offset += sum(L)
            flat = sum(G,[])
            self.change.update(rect(d,sum(flat)))
            self.change.update(C(flat))
            for i,L in enumerate(G):
                self.change.subtract(C(L))
                for j in range(i+1,len(G)):
                    for x in L:
                        self.change.subtract(C(G[j]+[x]))
                        self.change.update(C(G[j]))
        self.height = ref+n*c
        self.layers += n
        self.ordinary(B)

    def complement(self,L):
        rest = self.B.copy()
        for x in L:
            rest.remove(x)
        rng.shuffle(rest)
        return rest

    def plus(self,L):
        if len(L)>2:
            self.parallel(L,[[[t]] for t in self.complement(L)],0)
            stats['C positivos'] += 1

    def minus(self,L):
        L = sorted(L)
        for j in range(2,len(L)):
            self.negative(L[j],L[:j],self.complement(L[:j+1]))

    def complete(self,G):
        for j,L in enumerate(G):
            self.plus(L)
            for x in sum(G[:j],[]):
                self.plus(L+[x])
                self.minus(L)

    def verify(self,stair=False):
        K,c = self.W,self.c
        q = self.change.copy()
        for t in self.B:
            q.update(rect(c,t,self.layers))
        edge = [self.height]*K
        if stair:
            for i,x in enumerate(accumulate(self.last)):
                if x<K:
                    self.marks.extend((x,self.height+t) for t in accumulate(reversed(self.last[i+1:])))
                    edge[x-self.last[i]:x] = [self.height+K-x]*self.last[i]
            for x,y in combinations(self.B,2):
                q.update(rect(x,y))
        assert len(set(self.marks))==len(self.marks)
        row = [[] for _ in range(max(edge)+1)]
        for x,y in self.marks:
            row[y].append(x)
        val = [10**9]*(K+2)
        for y in reversed(range(1,len(row))):
            for x in row[y]:
                val[x] = x+y
            for x in reversed(range(1,K+1)):
                val[x] = min(val[x],val[x+1])
                if y <= edge[x-1]:
                    assert val[x]<10**9
                    q[val[x]-x-y] -= 1
        assert not any(q.values()),q
        stats['celdas'] += sum(edge)
        stats['tableros'] += 1


def composition(n):
    return [1]*n if n<=2 else sorted([1,1,n-2],reverse=True)


for c in range(1,8):
    for w in range(1,c+1):
        for mask in range(2**(w-1)):
            cuts = [0]+[k for k in range(1,w) if (mask>>(k-1))&1]+[w]
            L = [v-u for u,v in zip(cuts,cuts[1:])]
            for x in (1,c):
                board = Board([x]+L+[c],c)
                board.negative(x,L,[c])
                board.verify()

for c in range(1,10):
    for k in range(4):
        D = [c,1+rng.randrange(c),c][:2+k%2]
        groups = [
            [[c]+composition(c),composition(c),composition(c)],
            [sorted([c,1],reverse=True),[c],composition(c)],
            [[c]],
        ]
        B = D+sum((sum(G,[]) for G in groups),[])
        heavy = sum(sum(sum(G,[]))-max(sum(G,[]))>c for G in groups)
        assert heavy >= 2
        stats['grupos grandes'] += heavy
        d = [1,2,13,295][k]
        board = Board(B,c)
        board.parallel(D,groups,d)
        for G in groups:
            board.complete(G)
        target = Counter()
        for G in [D]+[sum(G,[]) for G in groups]:
            target.update(C(G))
            target.update(rect(d,sum(G)))
        target.subtract(board.change)
        assert not any(target.values())
        e = len(B)
        P = e*(e-1)//2
        assert board.layers <= P*((e+1)*(2+P)+e**2*(2+P+3*e))
        board.verify(True)

print(dict(stats))
