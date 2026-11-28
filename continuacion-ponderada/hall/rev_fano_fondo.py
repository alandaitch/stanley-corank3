"""Certifica cada orden de masas del plano de Fano por dominancia de prefijos."""
from itertools import permutations,accumulate,combinations
from functools import cache
from collections import Counter
from random import Random
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes

def variantes():
    orig=[((i+0)%7,(i+1)%7,(i+3)%7) for i in range(7)]
    return sorted({tuple(sorted(tuple(sorted(p[i] for i in l)) for l in orig)) for p in permutations(range(7))})

@cache
def menor(a,b):
    return all((a>>k).bit_count()<=(b>>k).bit_count() for k in range(7))

def certificado(ls):
    @cache
    def dfs(S,cs,anterior):
        if S==127:return ()
        for q in range(7):
            if S>>q&1:continue
            gs=[sum(1<<v for v in L if S>>v&1) for L in ls if q in L]
            g=[s for s in gs if s]
            for word in permutations(g):
                cuts=tuple(accumulate(word))[:-1]
                if all(any(menor(c,d) and menor(d,c|anterior) for d in cuts) for c in cs):
                    rest=dfs(S|1<<q,cuts,1<<q)
                    if rest is not None:return ((q,word),)+rest
        return None
    got=dfs(0,(),0)
    assert got
    return got

def space(ls,path,r,stats):
    f=r.randrange(4,12);A=set(range(7));B=set(range(7,7+f));core=set();used=set(combinations(sorted(A),2));lines=list(ls)
    def add(L):
        ed=set(combinations(sorted(L),2))
        if ed&used:return False
        used.update(ed);lines.append(tuple(L));return True
    for a in A:
        points=list(B);r.shuffle(points)
        for x,y in zip(points[::2],points[1::2]):
            if r.randrange(4):add((a,x,y))
    tris=list(combinations(B,3));r.shuffle(tris)
    for t in tris:
        if r.randrange(4) and add(t):core.add(t)
    R=A|B;alllines=[frozenset(t) for t in lines]+[frozenset(t) for t in combinations(sorted(R),2) if t not in used]
    w={a:v for a,v in zip(sorted(A),sorted(r.randrange(2,17) for a in A))}|{v:1 for v in B}
    # Núcleo de triples simple: retirar t generadores altos con altura par en exponentes.
    P=[(x+1,y+1,f-2-x-y) for x in range(f-2) for y in range(f-2-x)]
    rem=[p for p in P if p[2]%2];r.shuffle(rem);P=[p for p in P if p not in rem[:len(core)]]
    alive=B.copy();N=f
    for q,word in path:
        parts=[sum(w[v] for v in A if z>>v&1) for z in word]
        tail=[len(B&l) for l in alllines if q in l and l&B]
        r.shuffle(tail);parts+=tail
        cuts=list(accumulate(parts))[:-1];u=w[q]
        assert sorted(parts)==sorted(sum(w[v] for v in L&alive) for L in alllines if q in L and L&alive)
        assert all(any(x<=k<=N-y for k in cuts) for x,y,z in P)
        P=[(x,y,z+u) for x,y,z in P]+[(c,N-c,u) for c in cuts]
        N+=u;alive.add(q)
    h=volumeboxes(P,N);assert h==ranked(alllines,w,R)
    stats.update(espacios=1,monomios=sum(h),triples_mixtos=sum(len(set(t)&B)==2 for t in lines))

def main():
    r=Random(19171);S=Counter();vs=variantes();assert len(vs)==30
    for l in vs:
        got=certificado(l)
        print('Fano',l,'pila',got)
        for _ in range(2):space(l,got,r,S)
    print(dict(S),'30 órdenes hasta automorfismos; 5.040 etiquetas originales.')
if __name__=='__main__':main()
