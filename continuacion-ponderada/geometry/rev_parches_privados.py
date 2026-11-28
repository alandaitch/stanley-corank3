"""Recuenta los monomios concretos que pierde cada parche de cupos."""
import json
from itertools import combinations,product,accumulate
from pathlib import Path

def main():
    src=Path(__file__).resolve().parents[1]/'hall'/'parches_mas.jsonl'
    for line in src.read_text().splitlines():
        bits,goal,off=json.loads(line)
        w=[1+x for x in bits];n=len(w);N=sum(w)
        p=list(accumulate(w));ret=set(map(tuple,off))
        X=list(combinations(range(n-1),2))
        own={}
        for i,j in X:
            for v in product(range(p[i]),range(p[j]-p[i]),range(N-p[j])):
                own.setdefault(v,[]).append((i,j))
        perdidos={v for v,V in own.items() if all(u in ret for u in V)}
        assert all(len(own[v])==1 for v in perdidos)
        # Clasificación por histograma: lados privados 1 ó 2; k cuenta los lados dos.
        datos=[0]*4
        for s in ret:
            priv=[v for v in perdidos if own[v][0]==s]
            assert len(priv) in (1,2,4,8)
            tipo=len(priv).bit_length()-1;datos[tipo]+=1
        assert datos==goal
        print(n,sum(bits),*datos)
if __name__=='__main__':main()
