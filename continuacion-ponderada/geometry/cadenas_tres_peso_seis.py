"""Construye las cadenas usando incrementos no negativos y certifica todo con enteros."""
from pathlib import Path
import gzip,json
from collections import Counter
from itertools import accumulate
from scipy.optimize import Bounds,LinearConstraint,milp
from scipy.sparse import csc_matrix
import numpy as np


def certificate(k,K,nums):
    dimensions=4*k
    demands=[sum((u+1)*q for u,q in enumerate(nums[i:])) for i in range(4)]
    upper=[];low=[];rows=[]
    for i,D in enumerate(demands):
        a=[0]*dimensions
        for u in range(k):a[i*k+u]=u+1
        rows.append(a);upper.append(D);low.append(D)
    for i in range(1,4):
        for t in range(k):
            a=[0]*dimensions
            for u in range(t,k):a[i*k+u]=1
            for u in range(min(t+1,k-1),k):a[(i-1)*k+u]=-1
            rows.append(a);upper.append(0);low.append(-np.inf)
    for t in range(k):
        a=[0]*dimensions
        for i in range(4):
            for u in range(t,k):a[i*k+u]=1+(i==0)
        rows.append(a);upper.append(k+K-1-t);low.append(-np.inf)
    res=milp(np.zeros(dimensions),integrality=np.ones(dimensions),bounds=Bounds(0,np.inf),
        constraints=LinearConstraint(csc_matrix(rows),low,upper))
    if not res.success:return None
    grid=[[int(round(x)) for x in block] for block in res.x.reshape(4,k)]
    arr=[list(reversed(list(accumulate(reversed(row))))) for row in grid]
    assert [sum(z) for z in arr]==demands
    assert all(0<=arr[i][t] and (not t or arr[i][t]<=arr[i][t-1]) and
        (not i or arr[i][t]<=arr[i-1][min(t+1,k-1)])
        for i in range(4) for t in range(k))
    assert all(arr[0][t]+sum(row[t] for row in arr)<=k+K-1-t for t in range(k))
    return arr


def main():
    p=Path(__file__).resolve().parent
    stats=Counter()
    with gzip.open(p/'cadenas_tres_peso_seis.jsonl.gz','wt') as out:
        for line in (p/'tres_dobles_peso_seis_filtrado.dat').read_text().splitlines():
            data=list(map(int,line.split()[1:]))
            j,k,K,e,col,*ns=data
            result=certificate(k,K,ns)
            if result is None:
                stats['sin cadena']+=1;print(line,flush=True)
            else:
                stats['certificados enteros']+=1
                print(json.dumps([data,result],separators=(',',':')),file=out)
    print(dict(stats))
if __name__=='__main__':main()
