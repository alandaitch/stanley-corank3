"""Comprueba las celdas y los tipos del testigo contra la incidencia de AG(3,3)."""
from ast import literal_eval
from collections import Counter
from itertools import combinations,product
from pathlib import Path

def main():
    p=Path(__file__).resolve().parents[1]/'hall'/'steiner_pendientes9.log'
    line=p.read_text().strip();s,cut=line.split('testigo ')[1].split(' borrados ')
    omitted=set(literal_eval(cut));c=list(map(int,s));V=list(product(range(3),repeat=3))
    assert Counter(c)==Counter({0:9,1:9,2:9})
    pts=set(tuple(sorted((x,y,tuple((-a-b)%3 for a,b in zip(x,y))))) for x,y in combinations(V,2))
    wanted=Counter(tuple(sorted(v[0] for v in L)) for L in pts)
    def verify(w):
        pref=[0]
        for j in c:pref.append(pref[-1]+w[j])
        d={};got=Counter()
        for n in range(2,27):
            for i in range(27-n):
                j=i+n;full=pref[j]-pref[i+1]
                if (i,j) not in omitted:d[i,j]=full;continue
                d[i,j]=max(d.get((i+1,j),0),d.get((i,j-1),0))
                delta=full-d[i,j];assert delta in w
                got[tuple(sorted((c[i],w.index(delta),c[j])))]+=1
        assert got==wanted
    anchor=32**4
    for weights in ((1,2,3),(11,12,37),(1,19,78),tuple(anchor**(4**k) for k in range(3))):verify(weights)
    print('Puntos',len(V),'rectas',len(pts),'triples por color',dict(wanted),'escalas',4)
if __name__=='__main__':main()
