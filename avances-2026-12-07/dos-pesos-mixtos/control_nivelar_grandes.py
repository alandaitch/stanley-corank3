"""Control auxiliar de NGR1. Se reducen los números de capas a los necesarios."""
from collections import Counter
from itertools import combinations
from math import gcd
from random import Random
from control_tapas_entre_grupos import lists, pairs
from control_orden_de_parejas import Local, verify, stats
from control_sectores_con_exteriores_grandes import Test

rng = Random(301220268)


class Block(Local):
    def use(self, mark=True):
        self.layers += 1
        self.ordinary(self.c, mark)


class Trial(Test):
    def use(self, mark=True):
        self.ordinary(self.c,mark)

    def solve(self, target):
        u,v = self.S[0],self.S[-1]
        assert target % gcd(u,v)==0
        k = next(x for x in range(u) if (target-v*x)%u==0)
        m = Counter({u:(target-v*k)//u})
        m[v] += k
        assert sum(x*n for x,n in m.items())==target
        if any(n<0 for n in m.values()):
            stats["signos negativos"] += 1
        return m

    def stack(self, p, X, Y, counts, extras=()):
        assert counts[self.c]>0
        layers = list(counts.elements())
        layers.remove(self.c)
        rng.shuffle(layers)
        for t in layers+[self.c]+list(extras):
            Y+=t
            self.mark(X,Y)
        return Y

    def trial(self, h, S, custom=None):
        self.S=S
        u=min(S)
        b=self.b
        rem=[Counter() for _ in b]
        pend=[[] for _ in b]
        self.ordinary(53)
        for d,given in (lists(self.e) if custom is None else custom):
            self.place(h,d,given,rem,pend)
        for i,j in sorted(self.left):
            self.place(h,0,[[i,j]],rem,pend)
        assert not self.left
        self.bridge(list(range(self.e)))
        for s in S:
            k = 1-min(m[s] for m in rem)
            for i in range(self.e):
                rem[i][s]+=k
                for _ in range(k):
                    self.line([b[i],s])
        D=self.top+sum(s*n for s,n in rem[-1].items())
        X=0
        profile=[]
        for i,w in enumerate(b):
            X+=w
            if i<h-1:
                y=self.stack(i,X,self.top,rem[i],pend[i])
            else:
                y=self.top
                assert rem[i]==rem[-1]
                for t in list(rem[i].elements())+list(reversed(b[i+1:])):
                    y+=t
                    self.mark(X,y)
            assert y==D+sum(b[i+1:])
            profile.extend([y]*w)
        verify(self,profile)
        stats["tableros"]+=1

    def place(self,h,d,given,rem,pend):
        b=self.b
        Q=set(range(self.e))
        groups=given+[[j] for j in sorted(Q-set(sum(given,[])))]
        groups=[sorted(g) for g in groups]
        rng.shuffle(groups)
        groups.sort(key=lambda g: 0 not in g)
        sec=[]
        for g in groups:
            self.line([b[i] for i in g]+([d] if d else []))
            assert pairs(g)<=self.left
            self.left-=pairs(g)
            if g[0]<h:
                k=max(j for j,i in enumerate(g) if i<h)
                sec.append((g[:k],[g[k:]]))
        for g in groups:
            if g[0]>=h:
                rng.choice(sec)[1].append(g)
        order=[]
        n=Counter({s:1 for s in self.S})
        cm={}
        for act,tail in sec:
            front=act+tail[0]
            for j,i in enumerate(act):
                a=sum(b[t] for t in front[j+1:])
                cm[i]=(a,self.solve(a))
                rem[i].update(cm[i][1])
                for s in self.S:
                    n[s]=max(n[s],cm[i][1][s]+1)
            for g in tail:
                for i,j in pairs(g):
                    pend[i].append(b[j])
            order+=act+sum(tail,[])
            q=len(sum(tail,[]))
            n[self.c]=max(n[self.c],2+q*(q-1)//2)
        self.bridge(order)
        X=0
        Y=self.top
        self.ordinary(self.c,False)
        self.top+=d
        for s in n.elements():
            self.ordinary(s,False)
        goal=self.top
        for act,tail in sec:
            for i in act:
                stats["activos"]+=1
                a,m=cm[i]
                X+=b[i]
                self.mark(X,Y+self.c)
                self.mark(X,Y+self.c+d+a)
                y=self.stack(i,X,Y+self.c+d+a,n-m)
                assert y==goal
            flat=sum(tail,[])
            hw=[b[k] for k in flat]
            loc=Block(hw,self.c)
            loc.spent=[]
            loc.build(d,[[[flat.index(j) for j in g] for g in tail]],False)
            extra=n.copy()
            extra[self.c]-=loc.layers-1
            assert extra[self.c]>=1
            for s in sorted(extra.elements(),reverse=True):
                loc.ordinary(s)
            assert loc.top==goal-Y
            for z in range(1,loc.K+1):
                for y in loc.marks[z]:
                    self.mark(X+z,Y+y)
            X+=loc.K
        assert X==self.K
        stats["listas"]+=1


if __name__=="__main__":
    for e in range(3,9):
        for h in range(1,e+1):
            for S in [(2,3),(3,5),(4,6),(3,)]:
                g=gcd(*S)
                b=[rng.randrange(max(S)//g,max(S)//g+4)*g for i in range(h)]
                b.extend(rng.randint(1,min(S)//g)*g for i in range(e-h))
                Trial(b,min(S)).trial(h,S)
    given=[(0,[[0,1,3]]),(43,[[0,2,4]]),(4,[[1,2,5]])]
    for S in [(4,6),(2,)]:
        b=[9,7,7,1,1,1]
        Trial(b,min(S)).trial(3,S,given)
    print(dict(stats))
