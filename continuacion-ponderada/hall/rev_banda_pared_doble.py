"""Comprueba ambas paredes mediante las cadenas, sin importar constructores de bandas."""
from collections import Counter
from itertools import combinations,accumulate
from math import comb
from random import Random
from pesos_firmados import verificar_cadenas


def trial(ray_sizes,rng,stats):
    G=ray_sizes[-1];W=sum(ray_sizes);V=W-G;S=ray_sizes[-2]-1
    rays=[];start=0
    for g in ray_sizes:rays.append(list(range(start,start+g)));start+=g
    paired={pair for ray in rays for pair in combinations(ray,2)};ext=[]
    for _ in range(W*4):
        t=rng.randint(3,min(8,len(rays)))
        line=sorted(rng.choice(gr) for gr in rng.sample(rays,t));edges=set(combinations(line,2))
        if not paired&edges:paired.update(edges);ext.append(line)
    ext.extend(pair for pair in combinations(range(W),2) if pair not in paired)
    H=max(map(len,ext));J=H-2
    B=[len(ext)+sum(comb(g,2) for g in ray_sizes[:-1])-V*S]+[sum(len(line)>=q+2 for line in ext) for q in range(1,J+1)]
    R=[sum(B[q:]) for q in range(J+1)]
    assert B[0]>=V//2+comb(J,2)+J-1
    chains=verificar_cadenas((G-S,V,J,B,R));order=list(range(1,len(chains)))+[0]
    names=[(i,len(chains[i])+1) for i in order];names=[(None,1)]*(G-S+V-1-sum(x[1] for x in names))+names
    a=rng.randint(1,50);boxes=set();floor=0
    for ray in rays[:-1]:
        for h in range(len(ray)-1,-1,-1):
            prefix=([h] if h>0 else [])+[1]*(S-h);floor+=1
            row=prefix+[w for i,w in names]
            assert sum(row)==W-floor and row[-1]>=H-floor
            for cut in list(accumulate(row))[:-1]:boxes.add((cut+a,W-floor-cut,floor))
            stats['pisos']+=1
            if floor==V:break
            moves=[i for i,(name,w) in enumerate(names) if name is not None and floor in chains[name]]
            if moves:
                new=[]
                for idx,(name,length) in enumerate(names):
                    if idx not in moves:new.append((name,length));continue
                    new.append((name,length-1));
                    if idx!=moves[-1]:new.append((None,1))
                names=new
            else:names.pop(next(i for i,(_,w) in enumerate(names) if w==1))
    for c in list(accumulate(ray_sizes))[:-1]:boxes.add((a,W-c,c))
    assert all(x+y+z==W+a and x<=W+a-H and z<=V for x,y,z in boxes)
    stats.update(geometrias=1,cajas=len(boxes));stats['rayo_cerca_del_umbral']+=4*G-3*V<4


def main():
    rng=Random(390362);stats=Counter()
    for case in range(120):
        sides=sorted(rng.randint(1,5) for _ in range(rng.randint(3,7)));V=sum(sides)
        sides.append(max(sides[-1],(3*V+3)//4)+case%5)
        trial(sides,rng,stats)
    print(dict(stats))
if __name__=='__main__':main()
