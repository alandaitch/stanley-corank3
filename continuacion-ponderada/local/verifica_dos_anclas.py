"""Valida palabras explícitas y cobertura, independientemente del programa de búsqueda."""
from pathlib import Path
from gzip import open as gzopen
from itertools import combinations
from collections import Counter
def parse():
    path=Path(__file__).with_name('cert_dos_anclas.txt.gz');table=set()
    with gzopen(path,'rt') as fh:
        for line in fh:
            n,i,j,k,l,*word=map(int,line.split());edges=list(combinations(range(n),2));distinguished=[(edges[i],edges[j]),(edges[k],edges[l])]
            sep=set(distinguished[0]+distinguished[1]);blocks=distinguished+[(e,) for e in edges if e not in sep]
            assert len(sep)==4 and all(len({v for e in b for v in e})==4 for b in distinguished)
            assert sorted(word)==list(range(len(blocks)))
            sums=[[0]*n for _ in range(n)]
            for a in word:
                for u,v in blocks[a]:
                    for m in range(v,n):sums[u][m]+=1
                assert all(0<=sums[r][m]-sums[r+1][m]<=1 for r in range(n-1) for m in range(r+1,n))
            key=n,tuple(sorted(tuple(sorted(b)) for b in distinguished));assert key not in table;table.add(key)
    return table
def models(n):
    groups=[]
    for a,b,c,d in combinations(range(n),4):groups.extend([((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))])
    for a,b in combinations(groups,2):
        if set(a)&set(b):continue
        if {v for e in a+b for v in e}==set(range(n)):yield(a,b)
def shrink(n,model,positions,first):
    # Etiquetas pares representan especiales, impares representantes ordinarios.
    long=[tuple(tuple(2*y+2 for y in e) for e in g) for g in model]
    speclist=list(range(2,2*n+1,2));chosen=2+2*first
    full=[chosen]+[v for v in range(1,2*n+1) if v!=chosen and (v%2==0 or (v-1)//2 in positions)]
    seq=[x for x in full if not x%2];keepers=set(speclist)
    for block in long:
        opener={next(v for v in seq if v in e) for e in block}
        lo,hi=sorted(full.index(v) for v in opener);gap=full[lo+1:hi]
        if gap and all(v%2 for v in gap):keepers.add(gap[0])
    out=[v for v in full if v in keepers]
    coded=sorted(tuple(sorted(tuple(sorted(out.index(v) for v in e)) for e in b)) for b in long)
    return len(out),tuple(coded)
def main():
    table=parse();stats=Counter()
    for h in (4,5,6,7):
        for B in models(h):
            for ns in range(h+1):
                for loc in combinations(range(h),ns):
                    assert any(shrink(h,B,loc,f) in table for f in range(h))
                    stats[h]+=1
    print('Listas leídas',len(table),'h y perfiles cubiertos',sorted(stats.items()),'total',sum(stats.values()))
if __name__=='__main__':main()
