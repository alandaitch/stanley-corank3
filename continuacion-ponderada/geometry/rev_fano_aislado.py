"""Comprueba las capas, las degeneraciones de rango y su polinomio geométrico."""
from ast import literal_eval
from collections import Counter
from itertools import accumulate,combinations
from math import comb
from pathlib import Path
from random import Random


def proper(groups):return list(accumulate(groups))[:-1]


def geometry(lists,F,r,flag):
    points=set(range(8+F));funds=set(range(8,8+F));lines=[set(t) for t in lists]
    free=set(combinations(sorted(points),2))-set(e for line in lists for e in combinations(sorted(line),2))
    def add(tri):
        edges=set(combinations(sorted(tri),2))
        if not edges<=free:return False
        lines.append(set(tri));free.difference_update(edges);return True
    if F==1 and flag:add([7,8,0]);
    if F==2 and flag:add([7,8,9]);
    if F==3 and flag:add([8,9,10]);
    options=[t for t in combinations(sorted(points),3) if sum(u in funds for u in t)>=2 or (7 in t and t[-1] in funds)]
    r.shuffle(options)
    for t in options:
        if r.randrange(5)==0:add(t)
    return lines+[set(e) for e in free],funds


def rank3(S,lines):return len(S)>=3 and not any(S<=L for L in lines)

def extend(corners,parts,weight,n,check=True):
    cut=proper(parts);assert sum(parts)==n and cut
    if check:
        assert all(any(x<=c<=n-z for c in cut) for x,y,z in corners)
    return [(x,y+weight,z) for x,y,z in corners]+[(c,weight,n-c) for c in cut]

def h_truth(lines,weights):
    n=sum(weights.values());r=n-3;deg=Counter(v for l in lines for v in l)
    f=[]
    for j in range(r+1):
        d=n-j;u=comb(n,d)
        for L in lines:
            w=sum(weights[q] for q in L);u-=comb(w,d) if w>=d else 0
        for q,v in weights.items():u+=(deg[q]-1)*(comb(v,d) if v>=d else 0)
        f.append(u)
    return [sum((-1)**(i-j)*comb(r-j,i-j)*f[j] for j in range(i+1)) for i in range(r+1)]

def box_h(corners,n):
    assert all(x+y+z==n and min(x,y,z)>0 for x,y,z in corners)
    heights={}
    for X,Y,Z in corners:
        for x in range(X):
            for y in range(Y):heights[x,y]=max(heights.get((x,y),0),Z)
    d=Counter()
    for (x,y),Z in heights.items():d[x+y]+=1;d[x+y+Z]-=1
    return list(accumulate(d[j] for j in range(n-2)))

def sample(lists,path,F,r,flag,stats):
    lines,B=geometry(lists,F,r,flag);w={i:u for i,u in enumerate(sorted(r.randint(2,8) for _ in range(7)))}
    w[7]=r.randint(2,8);w.update({q:1 for q in B})
    R=B|{7};N=F+w[7];P=None
    if rank3(R,lines):
        parts=[len(L&B) for L in lines if 7 in L and L&B]
        if rank3(B,lines):
            basic=[(x,y,F-x-y) for x in range(1,F-1) for y in range(1,F-x)]
            count=sum(len(L&B)==3 for L in lines)
            removable=[u for u in basic if u[2]%2];r.shuffle(removable)
            assert len(removable)>=count;basic=[u for u in basic if u not in removable[:count]]
            P=extend(basic,parts,w[7],F)
        else:
            P=extend([],parts,w[7],F);stats['fondo_colineal']+=1
        assert max(z for x,y,z in P)<=F-1
    else:stats['inicio_rango_bajo']+=1
    for q,word in path:
        fixed=next(l for l in lines if {q,7}<=l)
        parts=[sum(w[u] for u in fixed&R)]
        rest=[len(L&B) for L in lines if q in L and L&B and L!=fixed];r.shuffle(rest);parts+=rest
        parts+=[sum(w[v] for v in range(7) if mask>>v&1) for mask in word]
        actual=[sum(w[v] for v in L&R) for L in lines if q in L and L&R]
        assert sorted(parts)==sorted(actual)
        if rank3(R|{q},lines):
            P=extend(P or [],parts,w[q],N)
        else:assert P is None
        R.add(q);N+=w[q]
    assert box_h(P,N)==h_truth(lines,w)
    stats['matroides']+=1;stats['monomios']+=sum(box_h(P,N))

def main():
    r=Random(599);stats=Counter();src=Path(__file__).resolve().parents[1]/'hall'/'rev_fano_fondo.log'
    for l in src.read_text().splitlines():
        if not l.startswith('Fano '):continue
        a,b=l[5:].split(' pila ');ls=literal_eval(a);path=literal_eval(b)
        for F in range(7):
            for flag in (0,1):sample(ls,path,F,r,flag,stats)
    print(dict(stats))
if __name__=='__main__':main()
