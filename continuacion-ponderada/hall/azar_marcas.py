import json
from collections import Counter
from random import Random
from itertools import combinations,permutations
from marcas import completo,objetivo,solve

def main():
    rng=Random(829874);stats=Counter();ejemplo=None
    for rep in range(400):
        n=rng.randrange(5,11);p=n
        pts=list(range(n));rng.shuffle(pts);A=rng.randint(1,n-2);B=rng.randint(1,n-A-1)
        rays=(pts[:A],pts[A:A+B],pts[A+B:])
        lines=[set(g)|{p} for g in rays if len(g)>=2]
        triples=[[x,y,z] for x in rays[0] for y in rays[1] for z in rays[2]]
        rng.shuffle(triples)
        for t in triples:
            T=set(t)
            if rng.random()<.75 and all(len(T & l)<=1 for l in lines):lines.append(T)
        L=completo(n+1,lines)
        wt=[rng.choice([1,1,2,2,3,4]) for _ in range(n)]+[1]
        g=tuple(sum(wt[i] for i in r) for r in rays)
        h=objetivo(L,p,wt);stats['casos']+=1;res=[]
        for w in sorted(set(permutations(g))):
            if w>w[::-1]:continue
            ans,U=solve(w,h,250)
            stats[ans]+=1;res.append(ans)
            if ans=='sat':break
            if ans=='unsat' and ejemplo is None:
                ejemplo=dict(n=n,weights=wt,lines=[sorted(l) for l in lines],fixed=w,target=h)
                print('primer_orden_imposible',json.dumps(ejemplo),flush=True)
        if all(x=='unsat' for x in res):
            print('todos_imposibles',rep,wt,lines,g,h,flush=True);break
        if rep%50==49:print(rep+1,stats,flush=True)
    print(stats)

if __name__=='__main__':main()
