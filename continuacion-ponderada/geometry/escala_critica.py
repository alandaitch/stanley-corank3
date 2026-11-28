"""Triángulos efectivamente colocados para varias escalas de rectas genuinas."""
from collections import Counter,defaultdict
from itertools import combinations
from math import comb,isqrt
from random import Random

rand=Random(152646)

def ensayo(m):
    # Las rectas grandes comparten distintos puntos por parejas.
    sets=[set() for _ in range(m)]
    ray=defaultdict(list)
    point=0
    for i,j in combinations(range(m),2):
        color=i+j
        sets[i].add(point);sets[j].add(point);ray[color].append(point);point+=1
    base=102*m+41
    for i,l in enumerate(sets):
        forbidden={color for color,points in ray.items() if l.intersection(points)}
        for color in range(base+24*(i%4)):
            if color in forbidden:continue
            sets[i].add(point);ray[color].append(point);point+=1
    # Introducimos rayos pesados ajenos al aparato anterior.
    for j in range(3):
        for _ in range(base//3):
            ray[base+200+j].append(point);point+=1
    mid=[]
    for i in range(2+m//3):
        line=set()
        for color in range(2*isqrt(point)+1):
            if len(line)>isqrt(point)+3:break
            l=rand.choice(ray[color])
            if any(l in old and old & line for old in sets+mid):continue
            line.add(l)
        if len(line)>2:mid.append(line)
    W=point
    sizes=sorted(map(len,ray.values()),reverse=True)
    P=(W*W-sum(g*g for g in sizes))//2
    for l in sets+mid:
        assert all(len(l.intersection(g))<=1 for g in ray.values())
    assert all(len(x&y)<=1 for x,y in combinations(sets+mid,2))
    major=[L for L in sets+mid if (len(L)-1)**2>=64*W]
    assert set(map(id,major))==set(map(id,sets))
    V=W-sizes[0]
    width=[[len(L)-1 for L in major[j::3]] for j in range(3)]
    q=[sum(row) for row in width]
    assert all(a+b<=V for a,b in combinations(q,2))
    tr=[]
    for row,(x,y) in zip(width,((0,0),(V-q[1],0),(0,V-q[2]))):
        for w in row:
            tr.append((x,y,w-1));x+=w
    assert len(tr)==m
    assert all(x>=0 and y>=0 and x+y+d<V for x,y,d in tr)
    for (x,y,d),(a,b,e) in combinations(tr,2):
        assert max(x,a)+max(y,b)>min(x+y+d,a+b+e)
    ordinary=P-sum(comb(len(l),2) for l in sets+mid)
    assert ordinary>=0
    S=P-sum(comb(len(l),2) for l in major)
    assert 32*S>=W*W
    # Cada pareja de rayos no asignada se completa por su única línea ordinaria.
    return W,sizes[2],len(major),len(mid),ordinary

if __name__=='__main__':
    results=[ensayo(m) for m in (3,4,5,6,7,8,9,10,12,16,19)]
    print('Espacios',len(results),'puntos máximos',max(v[0] for v in results))
    print('Tercer rayo máximo',max(v[1] for v in results),'triángulos reservados',sum(v[2] for v in results))
    print('Exteriores intermedias',sum(v[3] for v in results),'ordinarias determinadas',sum(v[4] for v in results))
