"""Prueba las seis orientaciones y todos los órdenes de grupos mediante programación dinámica."""
from collections import Counter
from functools import lru_cache
from itertools import accumulate,combinations,permutations
from random import Random
import json
from pathlib import Path

def chains(K,k,sizes):
    """D original, sin dependencia externa."""
    J=max(sizes)-2
    r=[sum(max(m-1-i,0) for m in sizes) for i in range(1,J+1)]
    f=[k]*K+list(range(k-1,0,-1))
    ans=[]
    while any(r):
        p=len(r)
        h=0
        while h<p and h+1<len(f) and r[h]>=f[h+1]:
            h+=1
        t=f[1:h+1]+r[h:]
        ans.append([v for v in t if v])
        if h:
            del f[:h+1]
        for j in range(h,p):
            if r[j]:
                for _ in range(1+(j==0)):
                    f.remove(min(v for v in f if v>=r[j]))
        r=[r[j]-t[j] for j in range(h)]
    return ans

@lru_cache(maxsize=None)
def witness(n,L):
    K=L[0]
    k=n-K
    J=max(L[1:])-2
    c=chains(K,k,L[1:])
    # Orden canónico de cadenas, reordenando cada piso por tamaños.
    S=[]
    for s in range(1,k+1):
        S.append(sorted([1+sum(v>=s for v in chain) for chain in c],reverse=True))
    row=[(size,i) for i,size in enumerate(S[0])]
    row.extend([(1,None)]*(n-1-sum(S[0])))
    rows=[]
    for s in range(k):
        rows.append([v for v,t in row])
        if s+1==k:
            break
        idx=[j for j,(size,tag) in enumerate(row) if tag is not None and S[s+1][tag]<size]
        if not idx:
            row.pop(max(j for j,(_,tag) in enumerate(row) if tag is None))
            continue
        nxt=[]
        for j,(size,tag) in enumerate(row):
            if j not in idx:
                nxt.append((size,tag))
            else:
                nxt.append((size-1,tag if size>2 else None))
                if j!=idx[-1]:
                    nxt.append((1,None))
        row=nxt
    return c,rows

def walls(rows):
    corners=[]
    for z,row in enumerate(rows):
        W=sum(row)
        for l in list(accumulate(row))[:-1]:
            corners.append((W-l-1,l-1,z))
    # La proyección sobre un plano coincide con su sección de altura cero.
    return [list({(c[x],c[y]) for c in corners}) for x,y,z in permutations(range(3))]

def reachable(wall,weights):
    # Nada puede quedar entre dos cortes consecutivos.
    W=sum(weights)
    intervals=sorted({(y+1,W-x-1) for x,y in wall})
    blocks=Counter(weights)
    values=list(blocks)
    @lru_cache(maxsize=None)
    def test(counts):
        if not any(counts): return True
        cut=W-sum(k*v for k,v in zip(values,counts))
        for j,number in enumerate(counts):
            if not number:
                continue
            if any(cut<a and b<cut+values[j] for a,b in intervals):
                continue
            nxt=list(counts)
            nxt[j]-=1
            if test(tuple(nxt)): return True
        return False
    return test(tuple(blocks[v] for v in values))

def candidate(n,blocks):
    covered={}
    for line in blocks:
        for xy in combinations(sorted(line),2):
            assert xy not in covered
            covered[xy]=line
    full=[sorted(line) for line in blocks]+[list(xy) for xy in combinations(range(n),2) if xy not in covered]
    for p in range(n):
        classes=[len(line)-1 for line in full if p in line]
        if max(classes)<3: continue
        lines=[set(line)-{p} for line in full if len(set(line)-{p})>=2]
        sizes=tuple(sorted(map(len,lines),reverse=True))
        if len(sizes)<2: continue
        c,rows=witness(n-1,sizes)
        outcomes=[reachable(w,classes) for w in walls(rows)]
        if not any(outcomes):
            return {'puntos':n,'rectas_grandes':sorted([sorted(x) for x in full if len(x)>2]),
                    'p':p,'pesos_proyectados':sorted(classes),'cadenas':c,'filas':rows,'orientaciones':outcomes}

def main():
    rng=Random(388291)
    for n in range(5,33):
        for repeat in range(450):
            blocks=[]
            for _ in range(n*2):
                size=rng.randint(3,max(4,n//2+1))
                line=set(rng.sample(range(n),size))
                if all(len(line&s)<=1 for s in blocks):
                    blocks.append(line)
            ex=candidate(n,blocks)
            if ex:
                print(json.dumps(ex,ensure_ascii=False))
                return
    print('Sin obstáculo')
if __name__=='__main__':
    main()
