"""Reconstruye grupos de una pila física y contrasta el polinomio con incidencias."""
import gzip,sys
from collections import Counter
from math import factorial
from pathlib import Path
from random import Random
from rev_pilas_compactas_reales import caso,leer,permutacion


def ordenar(word,base):
    base=sorted(base);key=0
    for x in word:
        q=base.index(x);key=key*len(base)+q;base.pop(q)
    return key


def traducir(lines,path,rank):
    phi=permutacion(rank,range(9))
    def actual(g):return sum(1<<phi[i] for i in range(9) if g>>i&1)
    rows=leer(lines,path);centers=[phi[q] for q,_ in rows]
    key=ordenar(centers,range(9));scale=factorial(9)
    for q,gr in rows:
        gs=[actual(g) for g in gr];key+=scale*ordenar(gs,gs);scale*=factorial(len(gs))
    return sorted(map(actual,lines)),key


def main():
    rng=Random(1928395);counts=Counter()
    for arg in sys.argv[1:]:
        pool=[];hist=[]
        with gzip.open(arg,'rt') as stream:
            lines=list(map(int,next(stream).split()))
            for index,row in enumerate(stream):
                tokens=row.split();perm=int(tokens[0]);keys=[]
                for tok in tokens[1:]:
                    if tok[0]=='+':keys.append(len(hist));hist.append(int(tok[1:]))
                    else:keys.append(int(tok))
                if index<12:pool.append((perm,keys))
                else:
                    pos=rng.randrange(index+1)
                    if pos<12:pool[pos]=(perm,keys)
        for i,(p,keys) in enumerate(pool):
            paths=[traducir(lines,hist[k],p) for k in keys];mapped=paths[0][0]
            data=' '.join(map(str,mapped))+' : '+' '.join(str(z) for _,z in paths)
            n=(0,1,2,4,7,11)[i%6];wide=rng.randrange(4,n) if n>=7 else 0
            caso(counts,data,n,rng,wide)
        print(Path(arg).name,len(pool),'geometrías',flush=True)
    print(dict(counts))
if __name__=='__main__':main()
