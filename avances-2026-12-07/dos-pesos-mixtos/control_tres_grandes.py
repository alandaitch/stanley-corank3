"""Control de TGR1 y TGR2 mediante construcción completa de tableros."""
from itertools import permutations
from random import Random
from control_tapas_entre_grupos import Board, pairs
from control_sectores_con_exteriores_grandes import Test
from control_orden_de_parejas import verify, stats

rng=Random(301220269)

class Right(Test):
    def use(self,mark=True):
        self.layers+=1
        self.ordinary(self.c,mark)

    def bridge(self,goal):
        def move(i):
            if i==self.order[-1]:
                return
            z=0
            while z<self.b[i]:
                z+=self.c
                self.use(False)
            j=self.order.index(i)
            for l in range(0,z,self.c):
                x=0
                for k in self.order[:j]:
                    x+=self.b[k]
                    self.mark(x,self.top-l)
                x+=l
                if l:
                    self.mark(x,self.top-l)
                for k in self.order[j+1:]:
                    x+=self.b[k]
                    self.mark(x,self.top-l)
            self.mark(self.K,self.top)
            self.order.append(self.order.pop(j))
            assert self.order[0]<=1
        if self.order==goal:
            return
        if self.order[0]!=goal[0]:
            stats["cambios del primero"]+=1
            for i in range(2,self.e):
                move(i)
            move(self.order[0])
        for i in goal[1:]:
            move(i)
        assert self.order==goal


def attempt(c,wide=False):
    e=rng.randint(3,9)
    data=[rng.randrange(1,c+1) for _ in range(e-3)]
    X,Z=[rng.randrange(c+1,2*c+4) for _ in range(2)]
    Y=rng.randint(c+1,3*c+4)
    if wide:
        X=max(X,Z)
        Y=X+sum(data)+c
    b=[X,Y,Z]+data
    board=Board(b)
    tail=Right(b[1:],c)
    d=[]; p=[]; s=[]
    blocks=[]
    E=set(range(3,e))
    for pair,i in [([0,1],2),([0,2],1),([1,2],0)]:
        h=rng.choice([0,1,3,7,19,98])
        groups=[pair,[i]]
        for j in range(3,e):
            g=rng.choice([[],[]]+(groups if h else groups[:1]))
            if g and pairs(g+[j])<=board.left:
                g.append(j)
            else:groups.append([j])
        for g in groups:
            assert pairs(g)<=board.left
            board.left-=pairs(g)
            if 0 in g:
                E-=set(g)
            board.line([b[j] for j in g]+([h] if h else []))
        d.append(h)
        p.append(sum(b[k] for k in groups[0][2:]))
        s.append(sum(b[k] for k in groups[1][1:]))
        blocks.append([[k-1 for k in g if k] for g in groups if any(g)])
    for i,j in board.left:
        board.line([b[i],b[j]])
    H=(d[0]+Y+p[0],d[1]+Z+p[1],d[2]+s[2])
    caps=[[H[0],d[0]+Z+s[0]],[d[1]+Y+s[1],H[1]],[Y+Z+d[2]+p[2]]*2]
    for take in range(20):
        extra=[[] for _ in range(4)]
        for j in sorted(E):
            extra[3 if take==19 else rng.randrange(4)].append(b[j])
        L=H if take==19 else rng.choice(list(permutations(H)))
        z=[]; first=[]; tiny=0
        for t in range(3):
            z.append((sum(L[:t])-sum(d[:t])+sum(sum(extra[j]) for j in range(t+1)))%c)
            if z[t]+L[t]<=max(caps[t]):
                first.append(caps[t].index(max(caps[t])))
            elif L[t]<=max(Y,Z)+1:
                first.append(int(Y<Z)); tiny+=1
            else:break
        if len(first)==3:break
    if len(first)<3:
        assert not wide
        return False
    stats["permuta no trivial"]+=L!=H
    stats["cota corta"]+=tiny
    stats["desfases positivos"]+=sum(x>0 for x in z)
    gap=(4*board.K+4*c+4+c-1)//c
    lev=0
    for t in range(3):
        for _ in range(gap):tail.use()
        sectors=tail.prepare(d[t],blocks[t],t==2)
        if first[t]:
            if t==2:
                g=sectors[0][0]
                g.remove(1);g.insert(0,1)
            else:sectors.reverse()
        tail.bridge(sum(sum(sectors,[]),[]))
        B=tail.top+c
        if t==2:tail.use()
        tail.build(d[t],sectors,t==2)
        for w in extra[t]:
            lev+=w
            board.mark(X,lev)
        aim=B+z[t]
        assert lev<=aim and (aim-lev)%c==0
        while lev<aim:
            lev+=c
            board.mark(X,lev)
        if L[t]:
            lev+=L[t]
            board.mark(X,lev)
    for _ in range(gap):
        x=0
        tail.use(False)
        for i in tail.order:
            x+=tail.b[i]
            tail.mark(x,tail.profile[x-1]+c)
        tail.profile=[q+c for q in tail.profile]
    for w in extra[3]:
        lev+=w
        board.mark(X,lev)
    aim=tail.top+tail.K
    assert lev<=aim and (aim-lev)%c==0
    while lev<aim:
        lev+=c
        board.mark(X,lev)
    for x in range(1,tail.K+1):
        for y in tail.marks[x]:
            board.mark(X+x,y)
    for _ in range(tail.layers):
        for t in b:
            board.line([t,c])
    assert tail.top==sum(d)+c*tail.layers
    verify(board,[aim]*X+tail.profile)
    stats["TGR1" if wide else "TGR2"]+=1
    return True

if __name__=="__main__":
    for c in range(1,9):
        for wide in [True,False]:
            k=0
            while k<10:
                k+=int(attempt(c,wide))
    print(dict(stats))
