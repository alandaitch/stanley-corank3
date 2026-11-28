"""Control de los ápices publicados, sin construir por SAT ni usar bibliotecas externas."""
import gzip,json
from pathlib import Path
from math import comb
from collections import Counter
from sys import argv


def main():
    p=Path(__file__).resolve().parent
    src=Path(argv[1]) if len(argv)>1 else p.parent/'raiz/anticipadas_5_2.dat'
    seen=set();size=0
    if len(argv)>2:
        records=[]
        for l in Path(argv[2]).read_text().splitlines():
            assert l.startswith('ok ')
            head,tail=l[3:].split('|')
            records.append((list(map(int,head.split())),[list(map(int,s.split(','))) for s in tail.split()]))
    else:
        records=[json.loads(row) for row in gzip.open(p/'apices_tres_dobles_5.jsonl.gz','rt')]
    for data,apices in records:
        j,k,K,e,col,*numbers=data
        assert len(numbers)==j
        N=k+K;D=N-3
        top=set(map(tuple,apices))
        assert len(top)==len(apices)
        assert all(min(v)>=0 and sum(v)==D for v in top)
        lines={m:cnt for m,cnt in enumerate(numbers,3)}
        lines[K]=lines.get(K,0)+1
        # Descender un grado implica exactamente tomar la unión de los tres divisores inmediatos.
        current=top
        for d in range(D,-1,-1):
            deficit=sum(cnt*comb(d-N+m+2,2) for m,cnt in lines.items() if d>=N-m)
            assert len(current)==comb(d+2,2)-deficit
            size+=len(current)
            current={tuple(x-int(s==t) for s,x in enumerate(v)) for v in current
                     for t in range(3) if v[t]}
        assert tuple(data) not in seen
        seen.add(tuple(data))
    counts=Counter()
    for line in src.read_text().splitlines():
        if not line.startswith('f '):continue
        data=tuple(map(int,line.split()[1:]))
        if data in seen:counts['con ideal']+=1;continue
        j,k,K,e,col,*ns=data
        assert len(argv)<=2 and not col and (K>=4)+sum(ns[1:])<3
        counts['imposibles por las tres secantes de dobles']+=1
    assert len(seen)==counts['con ideal']
    print(dict(counts),'monomios graduados verificados',size)

if __name__=='__main__':main()
