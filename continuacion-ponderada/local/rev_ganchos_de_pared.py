"""Método local: cuenta divisores de cada monomio y comprueba sus vecinos."""
from collections import Counter
from itertools import combinations,permutations
from random import Random

def plus(x,i,inc=1):
    return tuple(v+(i==j)*inc for j,v in enumerate(x))

def hook(m):
    # Árbol unitario previo al único ciclo; recorremos el hexágono en sentido inverso.
    pts={(0,0)};edges=set();pos=0,0
    for dx,dy,steps in [(1,0,3*m),(0,1,4*m),(-1,1,m),(0,1,m),(1,0,m),(1,-1,m),(0,-1,m),(-1,0,m)]:
        for _ in range(steps):
            nxt=pos[0]+dx,pos[1]+dy
            edges.add(tuple(sorted((pos,nxt))));pts.add(nxt);pos=nxt
    assert pos==(3*m,4*m) and len(pts)==len(edges)==13*m
    return pts,edges

def check_hook(g,exception,stats):
    w=1400;D=w-3;m=8*(g+2)
    h,e=hook(m);corner=[0,0,w-g]
    if not exception:corner=[0,w//6,w-g-w//6]
    def pos(v):return corner[0]+v[0],corner[1]+v[1],corner[2]-1-sum(v)
    cnt=Counter();forbid=set();cand=set()
    def expand(u,sign):
        for slack in range(D-sum(u)+1):
            for a in range(slack+1):
                for b in range(slack-a+1):
                    u1=(u[0]+a,u[1]+b,u[2]+slack-a-b)
                    cnt[u1]+=sign
                    if sign>0:forbid.add(u1)
    for v in h:expand(pos(v),1)
    for x,y in e:expand(tuple(max(a,b) for a,b in zip(pos(x),pos(y))),-1)
    assert set(cnt)==forbid and all(v==1 for v in cnt.values())
    assert tuple(corner) in forbid
    for v in forbid:
        for j,n in enumerate(v):
            if n>0:
                u=plus(v,j,-1)
                if u not in forbid:cand.add(u)
    assert all(any(plus(v,j) not in forbid for j in range(3)) for v in cand)
    stats['monomios_prohibidos']+=len(forbid);stats['padres_exteriores']+=len(cand);stats['ganchos']+=1

def walls_case(seed,st):
    rng=Random(seed);r=3500
    # Matroide simple auténtica; completamos todos los demás pares ordinariamente.
    n=rng.randrange(11,18);E=set(range(3));Q=set(range(3,n));ls=[{0,1,3},{1,2,4,5},{0,2,6,7}]
    used={tuple(sorted(p)) for l in ls for p in combinations(l,2)}
    for _ in range(35):
        group=set(rng.sample(range(n),rng.choice((3,4))))
        if E<=group or any(len(group&old)>=2 for old in ls):continue
        ls.append(group);used.update(tuple(sorted(p)) for p in combinations(group,2))
    ls.extend(set(p) for p in combinations(range(n),2) if p not in used)
    wt={p:rng.choice((1,2,3,4)) for p in Q};W=sum(wt.values())+r;anchors={}
    w=lambda a:sum(wt[p] for p in a)
    axis={};mass={}
    for i in E:
        j,k=sorted(E-{i})
        first=next(l&Q for l in ls if i in l and j in l)
        last=next(l&Q for l in ls if i in l and k in l)
        g=[l&Q for l in ls if i in l and l&Q and l&Q not in (first,last)]
        groups=[first] if first else []
        # Las unidades simbólicas se reparten incluyendo los extremos libres.
        for t in range(len(g)+1):
            groups.extend([None]*(r//(len(g)+1)+(t<r%(len(g)+1))))
            if t<len(g):groups.append(g[t])
        if last:groups.append(last)
        c=0
        for group in groups:
            v=w(group) if group else 1
            if v>=3:
                corner=[0,0,0];corner[j]=c;corner[k]=W-c-v
                if c==0 or c+v==W:
                    h=tuple(corner);key=frozenset(group)
                    if h in axis:assert axis[h]==key;st['esquinas_comunes']+=1
                    axis[h]=key
                else:assert min(c,W-c-v)>=r//(len(g)+1)
                st['cuadrantes']+=1
            c+=v
        assert c==W
        for f,other in [(first,j),(last,k)]:
            key=tuple(sorted((i,other)))
            if key in mass:assert mass[key]==w(f)
            mass[key]=w(f)
    st['geometrias']+=1

if __name__=='__main__':
    st=Counter()
    for g in range(3,8):
        for placement in (0,1):check_hook(g,placement,st)
    for seed in range(34):walls_case(seed,st)
    print(dict(st))
