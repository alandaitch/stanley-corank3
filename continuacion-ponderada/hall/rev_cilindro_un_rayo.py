"""Ensaya directamente el diagrama de dos cilindros, usando rectas genuinas y marcas comprobadas."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'local/solver'))
from marcas import solve,objetivo
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes
from una_septuple_por_doble import completo


def distances(width,height,marks):
    e=Counter()
    for x in range(width):
        for z in range(height):
            e[min(u-x+v-z for u,v in marks if u>=x and v>=z)]+=1
    return e


def test(rng,width,stats):
    Bsize=rng.randint(4,10)
    A=set(range(width));B=set(range(width,width+Bsize));p=width+Bsize
    w=[1]*p+[1];rect=[A|{p}];seen=set(combinations(sorted(rect[0]),2))
    rays=[];pts=list(sorted(B));rng.shuffle(pts)
    while pts:
        length=rng.randint(1,min(3,len(pts)))
        ray=set(pts[:length]);del pts[:length];rays.append(ray)
        if len(ray)>1:rect.append(ray|{p});seen.update(combinations(sorted(rect[-1]),2))
    if len(rays)<2:return
    for _ in range(Bsize*2):
        size=rng.randint(2,min(4,len(rays)));L={rng.choice(sorted(ray)) for ray in rng.sample(rays,size)}
        if rng.random()<.7:L.add(rng.choice(sorted(A)))
        pairs=set(combinations(sorted(L),2))
        if len(L)>2 and not pairs&seen:seen|=pairs;rect.append(L)
    mats=completo(w,rect);seed=[L&(B|{p}) for L in mats if len(L&(B|{p}))>=2]
    comp=list(map(len,rays));ans,marks=solve(comp,objetivo(seed,p,w),2000);assert ans=='sat'
    lines=[L for L in mats if p not in L and L&A];ts=sorted((len(L&B) for L in lines if L&B),reverse=True)
    assert sum(ts)==width*Bsize
    target=Counter(j for t in ts for j in range(t));big=[t for t in ts if t>=2]
    U=set();full_right=False
    if width==1:
        end=0
        for t in ts:end+=t;U.add((0,end-1))
    else:
        batches=[big[i:i+Bsize] for i in range(0,len(big),Bsize)]
        if sum(max(b) for b in batches)>width:return
        start=0
        for batch in batches:
            s=max(batch);lengths=sorted(batch+[1]*(Bsize-len(batch)))
            for z,t in enumerate(lengths):
                for x in range(start,start+s-t):U.add((x,z))
                U.add((start+s-1,z))
            start+=s
        U.update((x,z) for x in range(start,width) for z in range(Bsize))
        full_right=True
    assert distances(width,Bsize,U)==target
    for a in (max(ts),1 if full_right else max(1,max(ts)-1)):
        w[p]=a;W=len(w)-1+a
        boxes=[(W-2-y-z,y+1,z+1) for y,z in marks]+[(x+1,W-2-x-z,z+1) for x,z in U]
        h=volumeboxes(boxes,W);assert h==ranked(mats,w,set(range(len(w))))
        stats['pruebas']+=1;stats['monomios']+=sum(h);stats['borde_derecho']+=full_right
        stats['rayo_unitario']+=width==1
def main():
    rng=Random(9343);stats=Counter()
    for i in range(100):test(rng,1 if i%2 else rng.randint(4,11),stats)
    print(dict(stats))
if __name__=='__main__':main()
