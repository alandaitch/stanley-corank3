"""Control de restitución con secantes terciarias. Recorre cajas y monomios."""
from itertools import accumulate,combinations
from collections import Counter
from random import Random
from perfil_simple import incidence,numerator
from rev_quitar_rayospobres import bins


def trial(rng):
    m=rng.randrange(5,10);p=m;a=rng.randint(1,30);N=m+a
    blocks=[tuple(range(rng.randint(3,min(6,m))))]
    rays=[[v] for v in range(m)];gen=bins(m,blocks)
    gen=[(x,y+a,z) for x,y,z in gen]+[(m-c,a,c) for c in range(1,m)]
    assert gen
    Ls=list(blocks);W=m;extra=rng.randrange(2)
    rays.extend([] for _ in range(extra))
    events=checks=mon=0
    for ray in sorted(range(len(rays)),key=lambda j:-len(rays[j])):
        for _ in range(rng.randrange(2 if not rays[ray] else 0,3)):
            g=len(rays[ray]);new=W+1;assert p==m and len(set(v for G in rays for v in G))==W
            alive=sorted(v for G in rays for v in G if G is not rays[ray])
            blocked={tuple(sorted(v)) for L in Ls for v in combinations(L,2)}
            blocked|={tuple(sorted(v)) for G in rays for v in combinations(G,2)}
            groups=[];rng.shuffle(alive)
            for u in alive:
                if any(u in G for G in groups):continue
                possible=[v for v in alive if u!=v and (min(v,u),max(v,u)) not in blocked
                          and not any(v in G for G in groups)]
                if possible and rng.randrange(4):
                    v=rng.choice(possible);groups.append([u,v]);Ls.append((u,v,new));events+=1
                else:groups.append([u])
            rng.shuffle(groups)
            ordered=[len(G) for G in groups]+[g+a]
            cuts=list(accumulate(ordered))[:-1]
            for x,y,z in gen:
                assert sum((x,y,z))==N and any(z<=c and x<=N-c for c in cuts)
                checks+=1
            gen=[(x,y+1,z) for x,y,z in gen]+[(N-c,1,c) for c in cuts]
            rays[ray].append(new);W+=1;N+=1
            complete=incidence(W+1,Ls+[(p,*G) for G in rays if len(G)>1])
            w=[1]*(W+1);w[p]=a;num=numerator(w,complete,0)
            exp=[num[i] for i in range(N-2)]
            for _ in range(3):exp=list(accumulate(exp))
            cols={}
            for x,y,z in gen:
                for i in range(x):
                    for j in range(y):cols[i,j]=max(cols.get((i,j),0),z)
            diff=Counter()
            for (i,j),z in cols.items():diff[i+j]+=1;diff[i+j+z]-=1
            assert list(accumulate(diff[i] for i in range(N-2)))==exp
            mon+=sum(exp)
    return events,checks,mon

if __name__=='__main__':
    rng=Random(44135);rr=[trial(rng) for _ in range(70)]
    print('Geometrías',len(rr),'triples restauradas',sum(r[0] for r in rr),
          'proyecciones',sum(r[1] for r in rr),'monomios',sum(r[2] for r in rr))
