"""Reconstruye las paredes certificadas sobre extensiones genuinas del sistema 8_3."""
from pathlib import Path
from itertools import combinations,accumulate
from collections import Counter
from random import Random
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes

def corte(c,ws):
    return c%2+sum(ws[k] for k in range(8) if c>>(k+1)&1)

def comprobar(line,r,stats):
    header,*slices=line.split(' / ');_,*h=header.split();*raw,marca=map(int,h)
    F=frozenset(range(9,9+r.randrange(4,18)));A=set(range(8));U=A|F|{8}
    E=lambda mask:frozenset(i for i in range(8) if mask>>i&1)
    lines=[];mask=set()
    def app(P):
        P=frozenset(P);pairs=set(combinations(sorted(P),2))
        if not mask.isdisjoint(pairs):return False
        mask.update(pairs);lines.append(P);return True
    for m in raw:assert app(E(m))
    for i,j in combinations(range(8),2):
        if (i,j) not in mask and marca>>i&1:assert app((i,j,r.choice(sorted(F))))
    sucios=0
    for i in A:
        if r.randrange(3):
            cand=[v for v in F if (i,v) not in mask and (8,v) not in mask]
            if cand:sucios+=int(app((i,8,r.choice(cand))))
    for i in A|{8}:
        pairs=list(combinations(sorted(F),2));r.shuffle(pairs)
        for x,y in pairs:
            if r.randrange(5)==0:app((i,x,y))
    pool=list(combinations(sorted(F),3));r.shuffle(pool)
    for P in pool:
        if r.randrange(4)==0:app(P)
    lines+=list(map(frozenset,set(combinations(sorted(U),2))-mask))
    w={z:k for z,k in enumerate(sorted(r.randrange(2,14) for i in range(8)))}|{s:1 for s in F}|{8:r.randrange(2,45)}
    W=len(F);E3=[(x+1,y+1,W-2-x-y) for x in range(W-2) for y in range(W-2-x)]
    top=[e for e in E3 if e[2]%2];r.shuffle(top)
    rm=set(top[:sum(l<=F and len(l)>2 for l in lines)])
    E3=[e for e in E3 if e not in rm]
    alive=set(F)
    parts=[len(l&F) for l in lines if 8 in l and l&F]
    cuts=list(accumulate(parts))[:-1]
    assert all(any(x<=c<=W-z for c in cuts) for x,y,z in E3)
    E3=[(x,y+w[8],z) for x,y,z in E3]+[(c,w[8],W-c) for c in cuts]
    assert all(x<=W-1 for x,y,z in E3)
    alive.add(8);W+=w[8]
    for row in slices:
        q,*codes=map(int,row.split())
        groups=[s&alive for s in lines if q in s and s&alive]
        prefix=[corte(code,w) for code in codes]
        heavy=[sum(w[x] for x in S) for S in groups if S&A]
        assert sorted(y-x for x,y in zip([0]+prefix,prefix))==sorted(heavy)
        suf=[len(s) for s in groups if s<=F];r.shuffle(suf)
        last=next(sum(w[i] for i in g) for g in groups if 8 in g)
        gaps=[y-x for x,y in zip([0]+prefix,prefix)]+suf+[last]
        assert sum(gaps)==W
        P=list(accumulate(gaps))[:-1]
        ww=w[q];assert all(any(x<=c<=W-y for c in P) for x,y,z in E3)
        E3=[(x,y,z+ww) for x,y,z in E3]+[(c,W-c,ww) for c in P]
        W+=ww;alive.add(q)
    got=volumeboxes(E3,W);assert got==ranked(lines,w,U)
    stats.update(espacios=1,monomios=sum(got),contaminaciones=marca.bit_count()//2,
                 ancla_con_unidad=sucios, triples_un_pesado=sum(len(l)==3 and len(l&F)==2 for l in lines))

def main():
    p=Path(__file__).with_name('ocho_regular_fondo.cert')
    rows=p.read_text().splitlines();r=Random(823541);st=Counter()
    for i in r.sample(range(len(rows)),180):comprobar(rows[i],r,st)
    print(dict(st))

if __name__=='__main__':main()
