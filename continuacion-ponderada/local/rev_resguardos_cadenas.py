"""Control de cadenas por asignación ordenada de solicitudes individuales."""
from gzip import open as gzopen
from pathlib import Path
from collections import Counter
import sys

def main(source):
    st=Counter()
    with gzopen(source,'rt') as stream:
        for r in stream:
            chunks=r.strip().split('/')
            first=chunks[0].split();assert first[0]=='w'
            j,k,K,*target=map(int,first[1:]);assert len(target)==j
            sums=[0]*j;requests=[]
            for rest in chunks[1:]:
                labels=list(map(int,rest.split()))
                assert 0<len(labels)<=j and all(1<=v<=k for v in labels)
                assert all(x>y or x==y==k for x,y in zip(labels,labels[1:]))
                for u,label in enumerate(labels):sums[u]+=label
                requests.extend([labels[0],*labels]);st['cadenas']+=1
            assert sums==target
            available=sorted(list(range(1,k))+[k]*K,reverse=True)
            ordered=sorted(requests,reverse=True);assert len(ordered)<=len(available)
            assert all(r<=v for r,v in zip(ordered,available))
            st['testigos']+=1;st['filas_asignadas']+=len(requests)
    print(dict(st))
if __name__=='__main__':main(sys.argv[1])
