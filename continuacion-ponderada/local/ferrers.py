"""Comprueba el perfil por columnas y, separadamente, el numerador de incidencias."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random


def check(ws,edges,triples,long,order,b):
    m=len(ws);W=sum(ws);pos={v:i for i,v in enumerate(order)}
    excluded={tuple(sorted((pos[a],pos[c]))) for a,c in edges}
    within={tuple(sorted((pos[a],pos[c]))) for l in long for a,c in combinations(l,2)}
    prefix=[0]+list(accumulate(ws[v] for v in order));height={};items=Counter();full=0
    for span in range(2,m):
        for i in range(m-span):
            j=i+span;old=prefix[j]-prefix[i+1]
            if (i,j) in excluded or (i,j) in within:
                stored=max(height.get((i+1,j),0),height.get((i,j-1),0))
                if (i,j) in excluded:assert old-stored==b
                else:assert stored==0
            else:stored=old
            height[i,j]=stored
            if not stored:continue
            x,z=ws[order[i]],ws[order[j]]
            # Altura constante en un rectángulo de columnas. Numerador de los intervalos.
            start=prefix[i]+W-prefix[j+1]
            v=[x,z,stored]
            for s in range(8):
                items[start+sum(v[t] for t in range(3) if s>>t&1)]+=(-1)**s.bit_count()
            full+=x*z*stored
    blocks=[tuple(sorted(t)) for t in triples]+long
    pairs=[p for l in blocks for p in combinations(sorted(l),2)]
    assert len(pairs)==len(set(pairs))
    blocks+=list(set(combinations(range(m),2))-set(pairs))
    mat=Counter({0:1})
    for l in blocks:mat[W-sum(ws[i] for i in l)]-=1
    for i,w in enumerate(ws):mat[W-w]+=sum(i in l for l in blocks)-1
    mat[W]+=len(blocks)-1-sum(sum(i in l for l in blocks)-1 for i in range(m))
    assert +(items-mat)==+Counter() and +(mat-items)==+Counter()
    return full


def model(rng,v,w,dense):
    A=list(range(v));B=list(range(v,v+w))
    if dense:bound=[w]*v
    else:bound=[rng.randint(1,w) for a in A]
    cut=[bound[i] for i in A];rng.shuffle(cut)
    edges=[(a,B[j]) for a in A for j in range(cut[a])]
    if not dense:edges += [e for e in combinations(A,2) if rng.random()<0.13]
    locals=[]
    if rng.random()<.5 and w>=3:
        end=rng.randint(3,w);locals=[tuple(B[:end])]
    h=v+w
    used=[set() for _ in range(h)];triples=[]
    for a,c in edges:
        if dense:idx=(a+c-v)%max(v,w)
        else:idx=next((u for u,_ in enumerate(used) if a not in used[u] and c not in used[u]),None)
        if idx is None:idx=len(used);used.append(set())
        assert a not in used[idx] and c not in used[idx]
        used[idx].update((a,c));triples.append((a,c,v+w+idx))
    H=list(range(v+w,v+w+len(used)));b=rng.randint(1,15)
    weights=[rng.randint(1,20) for _ in A+B]+[b]*len(H)
    order=[z for a in A for z in (a,H[a])]+H[v:]+B
    return check(weights,edges,triples,locals,order,b),len(edges),len(locals)


def run():
    rng=Random(512476);e=mon=ll=0
    for j in range(160):
        vol,a,g=model(rng,rng.randrange(2,11),rng.randrange(3,13),j%3==0)
        mon+=vol;e+=a;ll+=g
    print('Espacios',160,'triples',e,'rectas de columnas',ll,'monomios',mon)


def multiple(rng):
    a=rng.randrange(3,9);B=[];chains=[];edges=[];n=a
    for j in range(rng.randrange(2,6)):
        chain=list(range(n,n+rng.randrange(2,7)));n+=len(chain)
        B+=chain;chains.append(chain)
        for i in range(a):
            edges.extend((i,v) for v in chain[:rng.randrange(len(chain)+1)])
    h=max(a+len(chains)-1,len(B))+a
    triples=[];used=[set() for _ in range(h)];b=rng.randint(5,16)
    for u,v in edges:
        f=next(i for i,s in enumerate(used) if u not in s and v not in s)
        used[f].update((u,v));triples.append((u,v,n+f))
    H=list(range(n,n+h))
    ordv=[v for i in range(a) for v in (i,H[i])]
    ordv+=H[a+len(chains)-1:]
    for j,chain in enumerate(chains):
        if j:ordv.append(H[a+j-1])
        ordv+=chain
    wt=[rng.randint(1,20) for i in range(a)]+[rng.randrange(1,b) for v in B]+[b]*h
    return check(wt,edges,triples,[],ordv,b),len(edges)


def rational():
    from fractions import Fraction
    ts=[]
    for t in (Fraction(2),Fraction(4),Fraction(-7,6)):
        for j in range(4):ts.append(t);t=(1+t)/(1-t)
    pts=[(1+t*t,t+t**3) for t in ts]
    area=lambda A,B,C:(B[0]-A[0])*(C[1]-A[1])-(B[1]-A[1])*(C[0]-A[0])
    lines=[e for e in combinations(range(12),3) if area(*(pts[i] for i in e))==0]
    assert len(lines)==16 and all(len({i//4 for i in e})==3 for e in lines)
    weights=[1,13,7,21,11,2,19,6]+[9]*4
    order=[j for i in range(4) for j in (i,8+i)]+list(range(4,8))
    volume=check(weights,[e[:2] for e in lines],lines,[],order,9)
    print('Configuración racional de 12 puntos y 16 triples. Monomios',volume)


if __name__=='__main__':
    run();rng=Random(64302);results=[multiple(rng) for _ in range(80)]
    print('Espacios con varias cadenas',len(results),'triples',sum(x[1] for x in results),
          'monomios',sum(x[0] for x in results))
    rational()
