"""Control independiente de EXUR1. Python 3.10+."""
from collections import Counter
from itertools import combinations
from random import Random
rng=Random(301219)
C=Counter()

def run(e,c,r):
    Q=list(range(e))
    k=rng.randint(max(2,r),e)
    b=[rng.choice([i for i in range(1,2*c+2) if i%c]) for _ in range(r)]
    b+=[rng.randint(1,2)*c for _ in range(e-r)]
    K=sum(b)
    D=rng.choice([0,1,13])
    groups=[Q[:k]]
    if D:
        for i in range(k,e,2):
            groups.append(Q[i:i+2])
    else:
        groups.extend([[i] for i in range(k,e)])
    pending=set(combinations(Q,2))
    for group in groups: pending.difference_update(combinations(group,2))
    lists=[]
    while pending:
        row=[]; chosen=set()
        d=rng.choice([0,3,9])
        for pair in sorted(pending):
            if not chosen.intersection(pair):
                group=list(pair)
                if not row and rng.random()<0.5:
                    for i in Q:
                        if i in pair:continue
                        if all(tuple(sorted((i,j))) in pending for j in pair):
                            group.append(i);group.sort();break
                row.append(group)
                chosen.update(group)
                pending.difference_update(combinations(group,2))
                if not d:break
        row.extend([[i] for i in Q if i not in chosen])
        lists.append((d,row))
    lists.append((D,groups))
    P=e*(e-1)//2
    assert len(lists)<=P
    target=Counter(); marks=set(); desired={}
    def prod(u,v):
        for i in range(u):
            for j in range(v):target[i+j]+=1
    def charge(d):
        for w in b:prod(w,d)
    def rectangle(x,y,w,h):
        if h==0:return
        marks.add((x+w-1,y+h-1))
        for i in range(w):
            for j in range(h):
                desired[x+i,y+j]=w+h-2-i-j
    old=Q.copy(); rng.shuffle(old)
    def rotate(order,y):
        count=0
        for i in order[1:]:
            j=old.index(i)
            if j==e-1:continue
            blocks=(b[i]+c-1)//c
            t=y+c*blocks-1
            marks.add((K-1,t))
            for m in range(blocks):
                charge(c)
                x=0
                for h in old[:j]:
                    x+=b[h]
                    marks.add((x-1,t))
                if m:
                    x+=m*c
                    marks.add((x-1,t))
                for h in old[j+1:]:
                    x+=b[h]
                    marks.add((x-1,t))
                t-=c
            count+=blocks
            old.append(old.pop(j))
            y+=blocks*c
            C['movimientos']+=1
        assert old==order and count<=K
        return count,y
    y=rng.randint(1,5)
    x=0
    for i in old:
        rectangle(x,0,b[i],y); x+=b[i]
    charge(y)
    mass=y
    E=[sum(b[i+1:]) for i in Q]
    centers=0
    for m,(d,groups) in enumerate(lists):
        u=[0]*e
        for g in groups:
            for i in g:
                u[i]=sum(b[j] for j in g if j>i)
                prod(b[i],d+u[i])
        end=m==len(lists)-1
        if not end:
            assert all(t%c==0 for t in u)
            extra=max(u)//c
            centers+=extra
            for _ in range(extra):charge(c)
            order=sorted(Q,key=lambda i:u[i])
        else:
            order=Q
            assert all((v-t)%c==0 for v,t in zip(E,u))
            C['cierre con base cero']+=int(d==0)
        rotations,y=rotate(order,y)
        centers+=rotations
        mass+=d
        if end:
            assert y+d==mass+c*centers
            heights=[]
        x=0
        for i in order:
            t=d+u[i]
            rectangle(x,y,b[i],t)
            stop=d+(E[i] if end else extra*c)
            for z in range(t,stop,c):rectangle(x,y+z,b[i],c)
            if end:heights.extend([y+stop]*b[i])
            x+=b[i]
        if not end:y+=d+c*extra
    assert centers<=P*(K+K//c)
    ages=[10**9]*(1+max(heights))
    got=Counter()
    for x in reversed(range(K)):
        for y in reversed(range(heights[x])):
            if (x,y) in marks: ages[y]=0
            else:ages[y]=1+min(ages[y],ages[y+1])
            if (x,y) in desired:assert ages[y]==desired[x,y]
            got[ages[y]]+=1
    assert got==target
    C["tableros"]+=1
    C["celdas"]+=sum(heights)

for e in range(2,9):
    for c in range(1,7):
        for r in range(1 if c==1 else e+1):
            run(e,c,r)
for k,v in C.items():print(k,v)
print("Sin discrepancias.")
