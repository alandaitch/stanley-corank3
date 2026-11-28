"""Contrasta la alineación de grupos excesivos usando incidencias verdaderas y una semilla SAT."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'local/solver'))
from marcas import solve,objetivo
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes


def prueba(rng,u,G,n,t,stats):
    B=set(range(n));A=set(range(n,n+t));U=B|A;w={a:rng.choice((u,u,u+1)) for a in A}|dict.fromkeys(B,1)
    target=lambda g:sum(w[x] for x in g)
    lines=[];seen=set()
    for _ in range(60):
        h=rng.randint(0,min(3,t));b=rng.randint(0,min(6,n));size=b+h
        if size<3:continue
        line=frozenset(rng.sample(sorted(B),b)+rng.sample(sorted(A),h));qmin=min((w[a] for a in A&line),default=G)
        if target(line)-qmin>G:continue
        pairs=set(combinations(sorted(line),2))
        if seen.isdisjoint(pairs):lines.append(line);seen.update(pairs)
    lines.extend(frozenset(p) for p in combinations(sorted(U),2) if p not in seen)
    present=set(U);D=set(A);steps=[];prior=None
    while D:
        profile={}
        for q in D:
            gr=[(l&present)-{q} for l in lines if q in l and len(l&present)>1]
            big=sorted(target(g) for g in gr if target(g)>u+1)
            profile[q]=((len(big),w[q]+min(big,default=0)),gr)
        q=min(D,key=lambda x:profile[x][0]);_,gs=profile[q];big=[g for g in gs if target(g)>u+1];small=[target(g) for g in gs if target(g)<=u+1]
        if small.count(1)<sum(G-target(g) for g in big):return
        # Mover el puente al primer lugar entre las partes chicas.
        guard=0
        if steps and len(steps[-1][1])==len(big)+1:
            on_line=next(l for l in lines if prior in l and q in l);guard=target((present&on_line)-{q});assert guard<=u+1
            assert steps[-1][1][-1]-guard<=w[q]
            if guard>=2:small.remove(guard);small.insert(0,guard)
            stats['crecimientos']+=1
        blocks=sorted(map(target,big),reverse=True);parts=[]
        for v in blocks:
            parts.append(v)
            for _ in range(G-v):small.remove(1);parts.append(1)
        parts+=small;steps.append((q,blocks,parts));D.remove(q);present.remove(q);prior=q
    first,bl,parts=steps[-1];active=B|{first};W=n+w[first]
    seed=[l&active for l in lines if len(l&active)>=2]
    res,marks=solve(parts,objetivo(seed,first,w),3500)
    if res!='sat':stats['sin_semilla_numerica']+=1;return
    boxes=[(y+1,x+1,W-2-x-y) for x,y in marks];assert all(z>=w[first] for x,y,z in boxes)
    for q,big,parts in reversed(steps[:-1]):
        cuts=list(accumulate(parts))[:-1];assert sum(parts)==W
        assert all(any(x<=c<=W-y for c in cuts) for x,y,z in boxes)
        boxes=[(x,y,z+w[q]) for x,y,z in boxes]+[(c,W-c,w[q]) for c in cuts];active.add(q);W+=w[q]
    h=volumeboxes(boxes,W);assert h==ranked(lines,w,U);stats.update(casos=1,monomios=sum(h),pisos=t)
    if any(len(set(v))>1 for _,v,_ in steps):stats['dos_tamanos_misma_fila']+=1


def main():
    r=Random(952198);st=Counter()
    for i in range(145):
        u=2+i%2;prueba(r,u,2*u+1,r.randint(6,12),r.randint(4,12),st)
    print(dict(st))
if __name__=='__main__':main()
