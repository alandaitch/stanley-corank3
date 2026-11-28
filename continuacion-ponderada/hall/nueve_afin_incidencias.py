"""Expande las pilas simbólicas sobre extensiones genuinas del plano afín parcial."""
from itertools import accumulate,combinations
from pathlib import Path
from random import Random
from collections import Counter
import gzip
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes

def expand(line,fmt,r,st):
    h,*steps=line.split(' / ');parts=h.split(' : ');masks=list(map(int,parts[0].split()[1:]))
    A=set(range(9));F=set(range(9,9+r.randrange(6,14)));U=F|A
    lines=[];taken=set()
    def app(t):
        t=frozenset(t)
        ps=set(combinations(sorted(t),2))
        if ps&taken:return False
        lines.append(t);taken.update(ps);return True
    for m in masks:assert app({i for i in A if m>>i&1})
    holes=[(i,j) for i,j in combinations(range(9),2) if (i,j) not in taken]
    if len(parts)>1:
        vals=list(map(int,parts[1].split()));lo=vals[0];hi=vals[-1];active=lo|(r.randrange(2**len(holes))&hi)
    else:active=r.randrange(2**len(holes))
    for j,(x,y) in enumerate(holes):
        if not active>>j&1:continue
        opt=[f for f in F if (x,f) not in taken and (y,f) not in taken]
        assert app((x,y,r.choice(opt)))
    for q in A:
        opts=list(combinations(sorted(F),2));r.shuffle(opts)
        for x,y in opts:
            if r.randrange(5)==0:app((q,x,y))
    opts=list(combinations(sorted(F),3));r.shuffle(opts)
    for t in opts:
        if r.randrange(4)==0:app(t)
    lines.extend(map(frozenset,set(combinations(sorted(U),2))-taken))
    w=dict(enumerate(sorted(r.randrange(2,14) for _ in A)))|{s:1 for s in F}
    f=len(F);G=[(x+1,y+1,f-2-x-y) for x in range(f-2) for y in range(f-2-x)]
    alt=[g for g in G if g[2]%2];r.shuffle(alt)
    rem=set(alt[:sum(l<=F and len(l)>2 for l in lines)])
    G=[g for g in G if g not in rem];base=set(F);W=f
    last=0
    for row in steps:
        q,*codes=map(int,row.split());groups=[L&base for L in lines if q in L and L&base]
        hgroups={sum(1<<i for i in z&A):z for z in groups if z&A}
        tail=[len(s) for s in groups if s<=F];r.shuffle(tail)
        pre=[z//16 if fmt=='saturado' else z for z in codes];old=0;parts=[]
        for j in pre:
            take=hgroups.pop(j^old);parts.append(sum(w[i] for i in take));old=j
        assert not hgroups
        off=len(F)-sum(tail);cuts=list(accumulate(parts+tail))[:-1]
        st['subidas_de_dos_o_mas']+=off-last>=2;last=off
        assert all(any(x<=c<=W-y for c in cuts) for x,y,z in G)
        ww=w[q];G=[(x,y,z+ww) for x,y,z in G]+[(c,W-c,ww) for c in cuts]
        base.add(q);W+=ww
    H=volumeboxes(G,W);assert H==ranked(lines,w,U)
    st.update(espacios=1,monomios=sum(H),etiquetas=active.bit_count())

def main():
    r=Random(718291);st=Counter()
    root=Path(__file__).parent
    for f in ['nueve_afin_saturado.cert','nueve_afin_menos_una.cert.gz','nueve_dos_paralelas.cert.gz','nueve_dos_secantes.cert.gz','nueve_seis_ciclo_a.cert.gz','nueve_seis_ciclo_b.cert.gz']:
        p=root/f
        if not p.exists():continue
        with (gzip.open(p,'rt') if f.endswith('.gz') else p.open()) as v:rows=v.read().splitlines()
        for row in r.sample(rows,50):
            expand(row,'saturado' if 'saturado' in f else 'normal',r,st)
    print(dict(st))
if __name__=='__main__':main()
