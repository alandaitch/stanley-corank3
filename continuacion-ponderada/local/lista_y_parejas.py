"""Cadenas de direcciones y emparejamientos en restricciones racionales de rejillas."""
from collections import Counter,defaultdict
from itertools import accumulate,combinations
from math import gcd
from random import Random
from recta_y_centro import check_h


def direction(a,b):
    x,y=b[0]-a[0],b[1]-a[1]
    g=gcd(x,y)
    if x<0 or (x==0 and y<0):g=-g
    return x//g,y//g


def refine(old,parts):
    parts=sorted(parts,reverse=True);bins=[[] for _ in old];free=list(old)
    def go(i):
        if i==len(parts):return True
        h=parts[i];seen=set()
        for j,v in enumerate(free):
            if v<h or v in seen:continue
            seen.add(v);free[j]-=h;bins[j].append(h)
            if go(i+1):return True
            bins[j].pop();free[j]+=h
        return False
    if go(0):return [h for box in bins for h in box]


def sample(rng):
    width=rng.choice([3,4]);height=rng.randrange(5,9)
    pts=[(i,j) for i in range(width) for j in range(height) if rng.random()<.81]
    pts=sorted(set(pts)|{(0,i) for i in range(height)})
    k=len(pts);d0=(0,1)
    slopes={direction(a,b) for a,b in combinations(pts,2)}
    groups={}
    for d in slopes:
        t=defaultdict(list)
        for i,(x,y) in enumerate(pts):t[d[1]*x-d[0]*y].append(i)
        groups[d]=list(t.values())
    lens={d:tuple(sorted(map(len,gg),reverse=True)) for d,gg in groups.items()}
    first=[d0];second=[]
    candidates=[d for d in slopes if d!=d0 and max(lens[d])>=3]
    rng.shuffle(candidates);candidates.sort(key=lambda d:len(lens[d]))
    head=list(lens[d0]);orders={d0:head}
    for d in candidates:
        if len(first)>=4:break
        res=refine(head,lens[d])
        if res:head=res;first.append(d);orders[d]=head
    candidates=[d for d in slopes if max(lens[d])==2]
    rng.shuffle(candidates);candidates=candidates[:rng.randrange(2,7)]
    second=sorted(candidates,key=lambda d:len(lens[d]))
    for d in second:orders[d]=list(lens[d])
    dirs=first+second;w=[rng.randrange(1,10) for _ in dirs]
    b=rng.randrange(1,4);core=[]
    for d,gg in groups.items():
        core.extend(g for g in gg if len(g)>=2)
    assert sum(len(g)*(len(g)-1)//2 for g in core)==k*(k-1)//2
    n3=sum(len(g)==3 for d,gg in groups.items() if d!=d0 for g in gg)
    n4=sum(len(g)==4 for d,gg in groups.items() if d!=d0 for g in gg)
    assert all(len(g)<=4 for d,gg in groups.items() if d!=d0 for g in gg)
    E=set()
    for c in list(accumulate(orders[d0]))[:-1]:
        E.update((x,z) for x in range(k-c) for z in range(c))
    D=k-2
    sets=[{(x,z) for x,z in E if (D-x-z)%3==j} for j in range(3)]
    no2=set(rng.sample(sorted(sets[2]),n4))
    required={(a,v) for x,z in no2 for a,v in [(x+1,z),(x,z+1)] if (a,v) in E}
    no1=required|set(rng.sample(sorted(sets[1]-required),n3+2*n4-len(required)))
    unit=[(x+1,D-x-z,z+1) for x,z in E-no1-no2 if D>x+z]
    check_h(unit,k,[g for g in core if len(g)>=3],[1]*k)
    caps=[tuple(b*h for h in box) for box in unit]
    currents=[first[:],second[:]]
    mass=k*b;count=0;windows=0
    while any(currents):
        axis=rng.choice([i for i,s in enumerate(currents) if s])
        d=currents[axis].pop(0);a=w[dirs.index(d)]
        cuts=[h*b for h in list(accumulate(orders[d]))[:-1]]+([k*b] if count else [])
        for box in caps:
            assert any(box[2]<=c<=mass-box[axis] for c in cuts);windows+=1
        new=[]
        for c in cuts:
            v=[mass-c,mass-c,c];v[1-axis]=a;new.append(tuple(v))
        for box in caps:
            v=list(box);v[1-axis]+=a;new.append(tuple(v))
        caps=new;count+=1;mass+=a
    lines=[list(range(k,k+len(dirs)))]
    for d,gg in groups.items():
        for g in gg:
            e=g+([k+dirs.index(d)] if d in dirs else [])
            if len(e)>=3:lines.append(e)
    vol=check_h(caps,k+len(dirs),lines,[b]*k+w)
    return k,len(first),len(second),windows,vol,max(lens[d0]),min(w)<b


def main():
    rng=Random(883251);stats=Counter()
    for _ in range(90):
        k,x,y,c,v,m,small=sample(rng)
        stats.update(sistemas=1,paredes_primera=x,emparejamientos=y,ventanas=c,monomios=v,
                     con_menores=int(small),dos_pasos_primera=int(x>1))
        stats['maximo_exterior']=max(stats['maximo_exterior'],k)
        stats['maximo_grupo']=max(stats['maximo_grupo'],m)
    print(dict(stats))
if __name__=='__main__':main()
