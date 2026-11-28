"""Usa incidencias transversales genuinas, flujo inverso y el numerador de cada recta."""
from collections import Counter, defaultdict
from itertools import accumulate, combinations,product
from math import comb
from random import Random
from rev_matriz_transversal import matrix


def complete(n, lines):
    pairs = set(combinations(range(n), 2))
    used = set()
    for line in lines:
        adds = set(combinations(sorted(line), 2))
        assert not used & adds
        used |= adds
    return list(map(tuple, lines)) + sorted(pairs - used)


def inflated(macro, g):
    actual = []
    seen = set()
    for edge in macro:
        assert len(edge) <= g+1
        for slope, intercept in product(range(g), repeat=2):
            line = [(p, (intercept+i*slope)%g if i<g else slope) for i,p in enumerate(edge)]
            pairs=set(combinations(sorted(line), 2))
            assert seen.isdisjoint(pairs)
            seen |= pairs
            actual.append(line)
    n = max(p for line in macro for p in line) + 1
    assert len(seen) == comb(n,2)*g*g
    return actual


def strata(n,g,lines):
    idx = [Counter() for _ in range(n)]
    for line in lines:
        for j,p in enumerate(sorted(line)):
            if j:idx[p][j]+=1
    A=matrix(n-1,g)
    for t in range(1,n):
        words=[]
        for u in range(1,n):
            for j,m in idx[u].items():words.extend([j]*(A[t][u]*m))
        assert sum(words)==g
        yield t,sorted(words,reverse=True)


def audit_board(wall, seeds, lines, weights):
    rem=wall-seeds; front=seeds; assigned=Counter();depth=0
    while front:
        assigned[depth]=len(front);depth+=1
        front=rem & ({(x-1,y) for x,y in front}|{(x,y-1) for x,y in front})
        rem-=front
    assert not rem
    # Numerador reverso de rango dos, por suma sobre soportes generadores.
    num=Counter()
    for line in lines:
        ws=[weights[p] for p in line]
        num[0]+=len(ws)-1;num[sum(ws)]+=1
        for z in ws:num[z]-=1
    num={i:c for i,c in num.items() if c}
    got=Counter()
    for i,c in assigned.items():
        got[i]+=c;got[i+1]-=2*c;got[i+2]+=c
    assert {i:c for i,c in got.items() if c}==num
    return len(wall)


def cut(r,n,g,macro,stats):
    lines=inflated(macro,g);target=[]
    for line in lines:
        if len(line)<=2 or r.randrange(4)==0:target.append(line);continue
        k=r.randrange(2,len(line)+1);t=r.sample(line,k);target.append(t)
        target.extend(pair for pair in combinations(line,2) if not set(pair)<=set(t))
    blocks=[]
    for t,word in strata(n,g,macro):
        X=(n-1-t)*g
        for j in word:blocks.append((j,X,t*g));X+=j
    avail=sorted((j,i) for i,(j,x,h) in enumerate(blocks) for _ in range(h))
    desired=sorted([j for line in target for j in range(2,len(line))],reverse=True)
    replacements=defaultdict(list)
    for k in desired:
        j,i=avail.pop();assert j>=k;replacements[i].append(k)
        stats['recortes_intermedios']+=1<k<j
    for j,i in avail:replacements[i].append(1)
    wall=set();marks=set()
    for i,(j,x,h) in enumerate(blocks):
        v=sorted(replacements[i]);assert len(v)==h
        for y,new in enumerate(v):
            for k in range(j):
                point=(x+k,y);wall.add(point)
                if k<j-new or k==j-1:marks.add(point)
    weights={p:1 for L in target for p in L}
    stats.update(recortes=1,sitios_recortados=audit_board(wall,marks,target,weights))


def last_ray(r,n,g,macro,b,stats):
    # Renumerar para que un punto de la recta anterior más larga quede último.
    base=[tuple(p for p in line if p<n-1) for line in macro]
    base=[L for L in base if len(L)>1]
    H=max(map(len,base));u=r.choice(next(L for L in base if len(L)==H))
    conv=lambda x:n-2 if x==u else u if x==n-2 else x
    macro=[tuple(sorted(map(conv,line))) for line in macro]
    base=[tuple(sorted(map(conv,line))) for line in base]
    true=inflated(macro,g)
    last=n-1;ws=[r.randrange(1,8) for _ in range(g)];C=sum(ws)
    wall=set();marks=set()
    for t,word in strata(n-1,g,base):
        X=C+(n-2-t)*g*b;assert t<n-2 or word[0]==H-1
        for j in word:
            for x in range(X,X+j*b):
                for y in range(t*g*b):
                    a=(x,y);wall.add(a)
                    if x==X+j*b-1 and y%b==b-1:marks.add(a)
            X+=j*b
    heights=[(len(line)-1)*b for line in macro if last in line for _ in range(g)]
    r.shuffle(heights);assert sum(heights)==(n-1)*g*b
    markrows={q-1 for q in accumulate(heights)}
    X=0
    for c in ws:
        for x in range(X,X+c):
            for y in range(sum(heights)):
                a=(x,y);wall.add(a)
                if x==X+c-1 and y in markrows:marks.add(a)
        X+=c
    weights={p:(ws[p[1]] if p[0]==last else b) for line in true for p in line}
    stats.update(rayoponderado=1,sitios_ponderados=audit_board(wall,marks,true,weights),
                 rectas_de_largos_distintos=len(set(map(len,macro)))>1,
                 pesos_distintos_en_rayo=len(set(ws))>1)


def main():
    r=Random(59876);out=Counter()
    for case in range(72):
        n=r.randint(4,9);g=r.choice([q for q in [3,5,7,11] if q>=n-1])
        if case%5==0:macro=[tuple(range(n))]
        else:
            proposed=[tuple(r.sample(range(n),r.randint(3,n-1))) for _ in range(15)]
            sel=[];pairs=set()
            for trial in proposed:
                e=set(combinations(sorted(trial),2))
                if not e & pairs:sel.append(trial);pairs|=e
            macro=complete(n,sel)
        cut(r,n,g,macro,out);last_ray(r,n,g,macro,r.randint(1,3),out)
    # g=h-2 es posible cuando las líneas con g+2 puntos están excluidas.
    for n,g in [(5,3),(7,5),(9,7)]:
        macro=complete(n,[tuple(range(n-1))]);last_ray(r,n,g,macro,3,out)
    print(dict(out))

if __name__=='__main__':main()
