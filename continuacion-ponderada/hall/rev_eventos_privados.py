"""Busca por programación dinámica las decisiones privadas, columna a columna."""
from itertools import combinations,product
from random import Random
from collections import Counter

def integrate(n,events):
    assigned={e:k for k,s in enumerate(events) for e in s};E=set(combinations(range(n),2));H=set();ph=[set()]
    for s in events:ph.append(ph[-1]|set(s))
    for j in range(1,n):
        # Para cada fila i calculamos los valores ya fijos por fase, limitado al umbral j.
        base=[[sum(x==i for x,y in H)+sum(x==i and y<=j for x,y in vs) for i in range(j+1)] for vs in ph]
        reachable={0:[]}
        for i in reversed(range(j)):
            nxt={}
            for below,word in reachable.items():
                for u in ([0] if (i,j) in assigned else [0,1]):
                    if all(0<=b[i]+u-b[i+1]-below<=1 for b in base):nxt[u]=[u,*word]
            reachable=nxt
        assert reachable;word=next(iter(reachable.values()));H.update((i,j) for i,x in enumerate(word) if x)
    def single(T):
        # Elegimos cada próximo arco directamente comprobando todas las diferencias graduales.
        done=set();out=[]
        for j in range(n):
            pending=sorted(t for t in T if t[1]==j)
            while pending:
                chosen=None
                for e in pending:
                    d=[0]*n
                    for x,y in done|{e}:d[x]+=1
                    if all(d[i]-d[i+1] in (0,1) for i in range(n-1)):
                        chosen=e;break
                assert chosen;out.append((chosen,));done.add(chosen);pending.remove(chosen)
        return out
    slots=single(H)+list(events)+list(reversed(single(E-H-set(assigned))))
    for mask in range(1,n+1):
        d=[0]*n
        for g in slots:
            for i,j in g:
                if j<mask:d[i]+=1
            assert all(0<=d[i]-d[i+1]<=int(i+1<mask) for i in range(n-1))
    return len(H)

def main():
    rng=Random(843);st=Counter()
    for n in range(5,26):
        for rep in range(10):
            destinations=set(range(1,n));edges=[]
            for u in range(n-1):
                choices=sorted(v for v in destinations if v>u)
                if choices and rng.randrange(4):v=rng.choice(choices);destinations.remove(v);edges.append((u,v))
            rng.shuffle(edges);groups=[]
            for e in edges:
                valid=[s for s in groups if all(set(f).isdisjoint(e) for f in s)]
                if valid and rng.randrange(4):rng.choice(valid).append(e)
                else:groups.append([e])
            rng.shuffle(groups);V=integrate(n,[tuple(s) for s in groups]);st.update(sistemas=1,aristas_privadas_previas=V,bloques=len(groups))
    print(dict(st))
if __name__=='__main__':main()
