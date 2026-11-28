"""Comprueba la dicotomía en planos recortados y familias auténticas de grandes rectas."""
from collections import Counter
from itertools import combinations,product
from random import Random


def trial(groups,lengths,stats):
    groups=sorted(groups,reverse=True);assert len(groups)>=3 and groups[2]<=3
    W=sum(groups);r=groups[0];H=max(lengths);Q=max(r,H);n=sum(v>=3 for v in groups)
    M=sum((v-2)*cnt for v,cnt in lengths.items() if v>=4);wall= M>=W-r
    if wall:
        Rs=sum(max(0,v-2)*cnt for v,cnt in lengths.items())+sum(max(0,v-2) for v in groups)-(Q-2)
        index=1
        for j,g in enumerate(groups[1:]):
            if j and g>=3 and index<=W-Q:
                assert n>=3 and g==3 and Rs>=index
                stats['grupos_intermedios']+=1
            index+=g
        stats['pared_lateral']+=1
        stats['rayos_mayores_que_exteriores']+=r>H
    else:stats['triángulos']+=1
    stats['geometrías']+=1;stats['pares']+=sum(m*v*(v-1)//2 for v,m in lengths.items())

def main():
    ran=Random(5010);st=Counter()
    for q in (3,5,7,11,13,17):
        for _ in range(50):
            dirs=list(range(q+1));ran.shuffle(dirs);chosen=set()
            for j,d in enumerate(dirs):
                cap=q if j<2 else 3
                for c in ran.sample(range(q),ran.randint(1,cap)):chosen.add((d,c))
            Ls=[{(j,(x+j*y)%q) for j in range(q)}|{(q,y)} for x,y in product(range(q),repeat=2)]
            gs=Counter(j for j,c in chosen);ext=Counter(len(l&chosen) for l in Ls if len(l&chosen)>=2);trial(list(gs.values()),ext,st)
    for n in (10,20,50,100,180):
        for _ in range(16):
            pts=list(range(n));ran.shuffle(pts);rows=[pts[:n//3],pts[n//3:n//2]];ptr=n//2
            while ptr<n:
                e=ran.randint(1,3);rows.append(pts[ptr:ptr+e]);ptr+=e
            used={pair for j in rows for pair in combinations(sorted(j),2)};lines=[]
            for _ in range(2*n):
                gs=ran.sample(rows,ran.randint(3,min(15,len(rows))));line=sorted(ran.choice(row) for row in gs);es=set(combinations(line,2))
                if used.isdisjoint(es):used|=es;lines.append(line)
            ext=Counter(len(L) for L in lines);ext[2]+=n*(n-1)//2-len(used);trial(list(map(len,rows)),ext,st)
    print(dict(st))
if __name__=='__main__':main()
