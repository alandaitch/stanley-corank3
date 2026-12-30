"""Tableros de PAI1 y PAI2, con pesos distintos y grupos en el primer paso."""
from random import Random
from control_tapas_entre_grupos import Board,pairs
from control_orden_de_parejas import verify,stats

rng=Random(301220270)

class Trial(Board):
    def __init__(self,b,c,m,r):
        super().__init__(b)
        self.c,self.m,self.r=c,m,r
        self.sm=list(range(m))
        self.end=self.e-1
        self.heavy=list(range(m,m+r-1))+[self.end]+list(range(m+r-1,self.end))
        self.extra=[0]*self.e
        self.level=0

    def layer(self,stage=None):
        self.top+=self.c
        self.layers+=1
        for w in self.b:
            self.line([w,self.c])
        if stage:
            seq,H,omit=stage
        else:
            seq,H,omit=self.sm,[0]*self.e,None
        x=0
        for i in seq:
            x+=self.b[i]
            if i!=omit:
                self.mark(x,self.top+self.level+H[i])
        for i in self.heavy:
            x+=self.b[i]
            self.mark(x,self.top+self.extra[i])

    def move(self,i,cut):
        j=self.heavy.index(i)
        if j==len(self.heavy)-1:
            return
        assert all(not self.extra[t] for t in self.heavy[cut:])
        levels=(self.b[i]+self.c-1)//self.c
        for _ in range(levels):
            self.top+=self.c
            self.layers+=1
            for w in self.b:
                self.line([w,self.c])
            x=0
            for t in self.sm:
                x+=self.b[t]
                self.mark(x,self.top+self.level)
            for t in self.heavy[:cut]:
                x+=self.b[t]
                self.mark(x,self.top+self.extra[t])
        off=x
        for q in range(levels):
            x=off
            y=self.top-q*self.c
            for t in self.heavy[cut:j]:
                x+=self.b[t]
                self.mark(x,y)
            if q:
                x+=q*self.c
                self.mark(x,y)
            for t in self.heavy[j+1:]:
                x+=self.b[t]
                self.mark(x,y)
        self.mark(self.K,self.top)
        self.heavy.append(self.heavy.pop(j))
        stats["rotaciones"]+=1

    def insert(self,i):
        n=2+self.b[self.end]//self.c
        for _ in range(n):self.layer()
        cut=self.heavy.index(self.end)
        assert self.heavy[cut+1]==i
        self.move(self.end,cut)
        for k in range(i+1,self.end):
            self.move(k,cut)
        assert self.heavy[cut:cut+2]==[i,self.end]
        for _ in range(n):self.layer()

    def step(self,G,labels,mixed):
        d=rng.choice([1,2,5,139] if mixed and mixed!=G else [0,2,7,141])
        if mixed and mixed!=G:
            stats["mixtos unitarios"]+=1
        small=rng.sample(self.sm,len(self.sm))
        attach=[]
        if mixed:
            attach=[small.pop()]
            while small and rng.randrange(2) and pairs(attach+small[-1:])<=self.left:
                attach.append(small.pop())
        packs=[]
        while small:
            cur=[small.pop()]
            if d:
                while small and rng.randrange(2) and pairs(cur+small[-1:])<=self.left:
                    cur.append(small.pop())
            packs.append(cur)
        allparts=[p[:] for p in packs]
        for grp in [G]+[[q] for q in self.heavy if q not in G]:
            allparts.append(grp+attach if grp==mixed else grp)
        for p in allparts:
            self.line([self.b[t] for t in p]+([d] if d else []))
            assert pairs(p)<=self.left
            self.left-=pairs(p)
        self.sm=sum(packs,[])+attach
        self.layer()
        base=self.top+self.level
        self.top+=d
        x=sum(self.b[:self.m])
        for q in self.heavy:
            x+=self.b[q]
            inc=sum(self.b[j] for j in G[G.index(q)+1:]) if q in G else 0
            self.extra[q]+=inc
            if inc+d:
                self.mark(x,self.top+self.extra[q])
        if attach:
            packs.append(attach)
        self.level+=sum(self.b[t] for t in labels)
        assert self.extra[self.m]<=self.level<=self.extra[self.m]+self.b[self.m]
        H=[0]*self.e
        x=0
        for j,p in enumerate(packs):
            for k,i in enumerate(p):
                x+=self.b[i]
                H[i]=sum(self.b[t] for t in self.sm[self.sm.index(i)+1:])
                start=d+sum(self.b[t] for t in p[k+1:])
                if p==attach:
                    start+=sum(self.b[t] for t in mixed)
                    steps=[]
                else:
                    steps=sum(packs[j+1:],[])+mixed
                steps+=[q for q in labels if q not in mixed]
                y=base+start
                if start:
                    self.mark(x,y)
                for q in steps:
                    y+=self.b[q]
                    self.mark(x,y)
                assert y==self.top+self.level+H[i]
        for k in range(1,self.m):
            for j in reversed(range(k)):
                current=self.sm[:]
                current.insert(j+1,current.pop(k))
                u,v=current[j:j+2]
                assert H[u]==H[v]+self.b[v]
                H[u]=H[v]
                self.layer((current,H,u))
        assert not any(H)
        self.layer()
        stats["listas"]+=1
    def run(self):
        self.layer()
        m=self.m
        first=self.heavy[:self.r]
        self.step(first,first,first)
        pending=[]
        for i in range(m+self.r-1,self.end):
            self.insert(i)
            self.step([i,self.end],pending,pending)
            pending=[]
            for j in reversed(range(m,i)):
                labels=[]
                if j==m:
                    if i+1<self.end and self.b[m]>=self.b[i] and rng.randrange(2):
                        pending=[i]
                    else:
                        labels=[i]
                self.step([j,i],labels,[])
        for p,q in self.left:
            self.line([self.b[p],self.b[q]])
        x=0
        prof=[]
        for i,v in enumerate(self.sm):
            w=self.b[v]
            x+=w
            y=self.top+self.level
            for j in reversed(self.sm[i+1:]):
                y+=self.b[j]
                self.mark(x,y)
            assert y==self.top+self.K-x
            prof.extend([y]*w)
        for t in self.heavy:
            w=self.b[t]
            x+=w
            assert self.top+self.extra[t]==self.top+self.K-x
            prof.extend([self.top+self.extra[t]]*w)
        verify(self,prof)
        stats["tableros"]+=1

if __name__=="__main__":
    for c in [1,3,5]:
        for h in range(2,7):
            for r in range(2,h+1):
                for m in (1,3,5):
                    little=[rng.randint(1,c) for i in range(m)]
                    big=[rng.randint(c+1,c+10) for i in range(h)]
                    big[1:-1]=sorted(big[1:-1],reverse=True)
                    Trial(little+big,c,m,r).run()
    print(dict(stats))
