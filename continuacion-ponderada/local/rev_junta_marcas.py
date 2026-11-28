"""Pega rayos ponderados y compara distancias con cada recta del espacio resultante."""
from itertools import accumulate,combinations,product
from collections import Counter
from random import Random
rng=Random(847391)
def stairs(parts):
    W=sum(parts)
    cuts=list(accumulate(parts))[:-1]
    corners={(W-x-1,x-1) for x in cuts}
    return set().union(*({(x,y) for x in range(a+1) for y in range(b+1)} for a,b in corners)),corners
def run(k,st):
    comp=[];allR=[];w=[];exlines=[]
    for s in range(k):
        kind=rng.randrange(3)
        if kind==0:groupsizes=[rng.randrange(2,6)] # Rayo único.
        elif kind==1:groupsizes=[1]*rng.randrange(3,7) # Recta exterior entera.
        else:groupsizes=[rng.randrange(1,4) for _ in range(rng.randrange(2,5))]
        rays=[];V=set()
        for z in groupsizes:
            P=list(range(len(w),len(w)+z));V.update(P);w.extend(rng.randrange(1,5) for _ in P);rays.append(P)
        comp.append(V);allR.append(rays)
        if kind==1:exlines.append(V)
    real=[];fusions=0
    for j,R in enumerate(allR):
        if j and rng.randrange(3):
            real[-1]=real[-1]+R[0];real.extend(R[1:]);fusions+=1
        else:real.extend([r[:] for r in R])
    if len(real)<2:return
    W=sum(w);M=[]
    for j,rays in enumerate(allR):
        a=[p for r in reversed(rays) for p in rng.sample(r,len(r))]
        b=[p for r in rays for p in rng.sample(r,len(r))]
        board,c=stairs([sum(w[p] for p in r) for r in rays])
        if comp[j] in exlines:marks=c
        else:
            xx=list(accumulate([w[p] for p in a]));yy=list(accumulate([w[p] for p in b]))
            marks={(x-1,y-1) for x,y in product(xx,yy) if (x-1,y-1) in board}
        M.append((a,b,marks))
    board,c=stairs([sum(w[p] for p in r) for r in real])
    marks=set();mass=[sum(w[i] for i in V) for V in comp]
    for i,(a,b,local) in enumerate(M):
        y=sum(mass[:i]);x=sum(mass[i+1:])
        marks.update((x+u,y+v) for u,v in local)
        for j in range(i+1,k):
            xx=sum(mass[j+1:]);col=list(accumulate([w[p] for p in M[j][0]]));row=list(accumulate([w[p] for p in b]))
            marks.update((xx+u-1,y+v-1) for u,v in product(col,row) if (xx+u-1,y+v-1) in board)
    assert c<=marks<=board
    direct=Counter(min(a+b-x-y for a,b in marks if a>=x and b>=y) for x,y in board)
    idray={p:i for i,r in enumerate(real) for p in r}
    lines=[set(L) for L in exlines]
    for i,j in combinations(range(len(w)),2):
        if idray[i]!=idray[j] and not any(i in F and j in F for F in exlines):lines.append({i,j})
    expected=Counter()
    for F in lines:
        n=sum(w[v] for v in F)
        local,_=stairs([w[v] for v in sorted(F)])
        for a,b in local:expected[n-2-a-b]+=1
    assert direct==expected
    st['geometrías']+=1;st['celdas']+=len(board);st['fusiones']+=fusions;st['rectas_exteriores']+=len(lines)
if __name__=='__main__':
    st=Counter()
    for j in range(75):run(rng.randrange(2,6),st)
    print(dict(st))
