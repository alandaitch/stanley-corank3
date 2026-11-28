"""Compara las distancias locales y la unión de cajas con el polinomio geométrico."""
from collections import Counter
from itertools import accumulate,combinations,permutations,product
from random import Random
from rev_dos_listas_y_cuotas import complete

def verify(sets,weights,flats,order,rows,stat):
    A,B,C=sets;P=sum(weights);u=0;marks=[]
    for a,pp in zip(order,rows):
        u+=weights[a];assert sum(pp)==sum(weights[i] for i in B+C)
        marks.extend((u,z) for z in accumulate(pp))
    xx=accumulate(sorted((weights[i] for i in B), reverse=True))
    yy=list(accumulate(sorted((weights[i] for i in C), reverse=True)))
    marks.extend((u+x,y) for x in xx for y in yy)
    width=sum(weights[i] for i in A+B);height=max(z for x,z in marks)
    wall=[[0]*(height+2) for _ in range(width+2)]
    for x,y in marks:
        assert P>x+y
        wall[x][y]=P-x-y
    h=Counter()
    for x in range(width,0,-1):
        for y in range(height,0,-1):
            z=max(wall[x][y],wall[x+1][y],wall[x][y+1]);wall[x][y]=z
            h[x+y-2]+=1;h[x+y+z-2]-=1
            stat['monomios']+=z
    # h es (1-t)H. Aplicar dos diferencias más y comparar con Möbius.
    N=Counter();target=Counter({0:1})
    for j,c in h.items():N[j]+=c;N[j+1]-=2*c;N[j+2]+=c
    for L in flats:target[P-sum(weights[i] for i in L)]-=1
    for i,a in enumerate(weights):target[P-a]+=sum(i in L for L in flats)-1
    target[P]-=sum(target.values())
    assert {j:c for j,c in N.items() if c}=={j:c for j,c in target.items() if c}
    stat['geometrias']+=1

def network(n,rng,partial=False):
    A=list(range(n));B=list(range(n,2*n));C=list(range(2*n,3*n));p=3*n
    pi=list(range(n));rng.shuffle(pi)
    op=(lambda i,j:i^j) if n==4 and rng.randrange(2) else (lambda i,j:(i+j)%n)
    matches={a:[(b,C[pi[op(a,j)]]) for j,b in enumerate(B) if not partial or a==A[-1] or rng.randrange(3)] for a in A}
    flats=complete(p+1,[v+[p] for v in (A,B,C)]+[[a,b,c] for a,m in matches.items() for b,c in m])
    return (A,B,C),matches,flats

def two_symbols(n,rng,stats):
    sets,pairs,flats=network(n,rng);A,B,C=sets
    w=[rng.randrange(1,7) for _ in A+B]+[2,2]+[1]*(n-2)+[rng.randrange(1,12)]
    M=max(w[i] for i in B);old_heights=set(accumulate(sorted((w[c] for c in C),reverse=True)))
    # Busca un orden de cortes, sin usar la construcción por plegado.
    for perm in permutations(B):
        rows={a:[w[b]+w[dict(pairs[a])[b]] for b in perm] for a in A}
        X={a:list(accumulate(row)) for a,row in rows.items()}
        order=sorted(A,key=X.get,reverse=True)
        if not all(all(0<=p-q<=1 for p,q in zip(X[v],X[u])) for v,u in zip(order,order[1:])):continue
        cuts=X[order[-1]]
        if not all(min(c-y for c in cuts if c>=y)<=M for y in old_heights):continue
        return verify(sets,w,flats,order,[rows[a] for a in order],stats)
    raise ArithmeticError((n,w,pairs))

def dominant(n,rng,stats):
    sets,pairs,flats=network(n,rng,True);A,B,C=sets
    last=A[-1];v=next(b for b,c in pairs[last] if c==C[0])
    other=[rng.randrange(1,4) for _ in C[1:]]
    ww=[rng.randrange(1,5) for _ in B];ww[B.index(v)]=max(sum(other),ww[B.index(v)])
    cap=max(ww)+max(other)-1
    w=[rng.randrange(1,8)]+[rng.randrange(cap,cap+3) for i in A[1:]]+ww+[max(other)+rng.randrange(1,8)]+other+[rng.randrange(1,15)]
    rows=[]
    for a in A:
        groups=list(pairs[a]);used=set().union(*map(set,groups)) if groups else set()
        groups.extend((z,) for z in B+C if z not in used)
        rng.shuffle(groups);groups.sort(key=lambda G:C[0] not in G)
        rows.append([sum(w[z] for z in G) for G in groups])
    verify(sets,w,flats,A,rows,stats)

def main():
    rng=Random(765930);stats=Counter()
    for n in range(3,8):
        for _ in range(8):two_symbols(n,rng,stats)
    for n in range(3,11):
        for _ in range(8):dominant(n,rng,stats)
    print(dict(stats))
if __name__=='__main__':main()
