"""Verifica el redondeo común y las holguras en franjas impares."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

def reserve(r):
    return r*(r-1)//4

def split(width, counts, stat):
    h, rem = divmod(sum((j+1)*x for j,x in enumerate(counts)),width)
    assert rem==0
    if not h or width<5:
        return
    assert counts[0]-counts[1]>=reserve(width)
    small=counts[:width//2]
    for size in range(1,(width-1)//2+1):
        opposite=counts[width-size-1]
        assert small[size-1]>=opposite
        small[size-1]-=opposite
    e=len(small);f=width-e
    if e==f:
        split(e,small,stat)
        return
    h,rem=divmod(sum((j+1)*x for j,x in enumerate(small)), width)
    assert rem==0
    valid=[]
    for rotation in range(width):
        x=[0]+[(e*r+rotation)//width for r in small[1:]]
        x[0]=e*h-sum((j+2)*t for j,t in enumerate(x[1:]))
        y=[u-v for u,v in zip(small,x)]+[0]
        if x[0]-x[1]>=reserve(e) and y[0]-y[1]>=reserve(f):
            assert min(x+y)>=0
            assert all(u>=v for u,v in zip(x,x[1:]))
            assert all(u>=v for u,v in zip(y,y[1:]))
            valid.append((rotation,x,y))
    assert valid,(width,counts)
    rotation,x,y=valid[len(valid)//2]
    stat['redondeos']+=1
    stat['solo_interiores']+=all(v[0]>0 for v in valid) and all(v[0]<width-1 for v in valid)
    split(e,x,stat);split(f,y,stat)

def subareas(ns,b,H,st):
    # Prueba directa de las áreas y reservas tras cada corte.
    arr=[x for x,area in ns]
    if len(ns)==1:
        w=ns[0][0];split(w,b+[0]*(w-len(b)),st)
        return
    r,A=ns[0];B=sum(y for _,y in ns[1:])
    reserve_left=reserve(r);margin=comb(H,2)
    reserve_right=sum(map(reserve,arr[1:]))+(len(arr)-2)*margin
    if A<=reserve_left:
        x=[A]+[0]*(len(b)-1)
    elif B<=reserve_right+margin:
        x=[b[0]-B]+b[1:]
    else:
        u=A-reserve_left
        q=u+B-reserve_right-margin
        x=[0]+[n*u//q for n in b[1:]]
        x[0]=A-sum((j+2)*t for j,t in enumerate(x[1:]))
    y=[n-v for n,v in zip(b,x)]
    assert min(x+y)>=0
    if A>reserve_left:
        assert x[0]-x[1]>=reserve_left
        split(r,x+[0]*(r-len(x)),st)
    if B>reserve_right+margin:
        assert y[0]-y[1]>=reserve_right
        subareas(ns[1:],y,H,st)
    st['separaciones']+=1

def genuine(rng,i,st):
    # Se hacen coincidir rayos y secantes únicamente en parejas únicas.
    m=rng.randrange(3,7);r=rng.randrange(5,13);width=[r+rng.randrange(3) for _ in range(m)]
    rays=[];start=0
    for q in width:
        rays.append(list(range(start,start+q)));start+=q
    seen=set();lines=[]
    for _ in range(2*start):
        chosen=rng.sample(rays,rng.randrange(3,min(6,m)+1))
        line=sorted(rng.choice(g) for g in chosen);pairs=set(combinations(line,2))
        if not pairs&seen:lines.append(line);seen|=pairs
    bsize=sum(len(x)*len(y) for x,y in combinations(rays,2))
    e2=bsize-len(seen)
    H=max(map(len,lines),default=2)
    sizes=Counter({2:e2});sizes.update(map(len,lines))
    demands=[sum(q for t,q in sizes.items() if t>j) for j in range(1,H)]
    areas=Counter()
    for j,q in enumerate(width):
        areas[q]+=q*sum(width[j+1:])
    ns=sorted((x,y) for x,y in areas.items() if y)
    if e2>=sum(reserve(x) for x,a in ns)+(len(ns)-1)*comb(H,2):
        st['geometrias']+=1
        subareas(ns,demands,H,st)

if __name__=='__main__':
    rng=Random(434789);st=Counter()
    for width in range(5,100):
        for _ in range(25):
            b=sorted([rng.randrange(5*width) for _ in range(width-1)],reverse=True)
            b.append(rng.randrange(5*width))
            b[0]+=reserve(width)
            b[0]+=(-sum((j+1)*t for j,t in enumerate(b)))%width
            split(width,b,st);st['perfiles']+=1
    for i in range(160):genuine(rng,i,st)
    print(dict(st))
