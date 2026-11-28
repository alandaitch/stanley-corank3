"""Verifica el certificado simbólico por umbrales y construye matroides genuinas."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
from random import Random
import json
from rev_minimo_triple import audit

def plane(m):
    if m in (3,9):
        vectors=list(product(range(3),repeat={3:1,9:2}[m]));inside={tuple(sorted((i,j,vectors.index(tuple((-x-y)%3 for x,y in zip(vectors[i],vectors[j])))))) for i,j in combinations(range(m),2)}
    elif m==7:inside={tuple(sorted((i,(i+1)%7,(i+3)%7))) for i in range(7)}
    else:inside={(0,1,2),(2,3,4)}
    tr=[tuple(c*m+i for i in S) for c in range(3) for S in inside]
    for i,j in product(range(m),repeat=2):
        if m in (3,9):k=vectors.index(tuple((-a-b)%3 for a,b in zip(vectors[i],vectors[j])))
        else:k=(-i-j)%m
        tr.append((i,m+j,2*m+k))
    return tr

def verify(row):
    m=row['m'];w=list(map(int,row['word']));n=len(w);deleted=set(map(tuple,row['celdas']));H={};count=Counter();assert Counter(w)=={0:m,1:m,2:m}
    for gap in range(2,n):
        for i in range(n-gap):
            j=i+gap
            if (i,j) not in deleted:continue
            code=w[i] if w[i]==w[j] else 3-w[i]-w[j];amount=code+1;options=[(w[i+1]+1,H.get((i+1,j),0)),(w[j-1]+1,H.get((i,j-1),0))]
            assert any(a==amount and b==0 for a,b in options) and all(max(a,b)>=amount for a,b in options)
            H[i,j]=amount;count[tuple(sorted((w[i],w[j],code)))]+=1
    assert count=={(0,0,0):row['monocromas'],(1,1,1):row['monocromas'],(2,2,2):row['monocromas'],(0,1,2):m*m}
    tr=plane(m);points=[iter(range(c*m,(c+1)*m)) for c in range(3)];order=[next(points[c]) for c in w];total=0
    for ws in [(1,4,13),(3,4,5),(2,2,7),(1,1,1)]:
        total+=audit([a for a in ws for _ in range(m)],tr,order,{(i,j-1):ws[a-1] for (i,j),a in H.items()})
    print('m',m,'triples',len(tr),'cuatro realizaciones',total)
def main():
    for row in json.loads(Path(__file__).with_name('steiner_tres.cert').read_text()):verify(row)
if __name__=='__main__':main()
