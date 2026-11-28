"""Prueba dos ideales con recta compartida, a partir de incidencias y pilas reales."""
from itertools import accumulate,combinations,permutations
from random import Random
from collections import Counter
from tres_rectas_libres import verifica_vector

def piece(common,extra,rng):
    k=len(common);v=len(extra);weights=common+extra;n=k+v
    cells=[tuple(range(k))];used=set(combinations(range(k),2))
    triples=list(combinations(range(n),3));rng.shuffle(triples)
    for t in triples:
        es=set(combinations(t,2))
        if not es&used and rng.random()<.45:cells.append(t);used|=es
    lines=cells+[e for e in combinations(range(n),2) if e not in used]
    for order in permutations(range(k,n)):
        def go(i,alive,cuts,ap,z):
            if i==v:return ap
            p=order[i];rest=alive-{p};newz=z+weights[p]
            gs=[sum(weights[u] for u in set(line)&rest) for line in lines if p in line and set(line)&rest]
            W=sum(gs)
            for op in set(permutations(gs)):
                c=tuple(accumulate(op))[:-1]
                if cuts and not all(any(x<=y<=x+weights[p] for y in cuts) for x in c):continue
                ret=go(i+1,rest,c,ap+[(newz,x,W-x) for x in c],newz)
                if ret is not None:return ret
            return None
        result=go(0,set(range(n)),(),[],0)
        if result is not None:
            return weights,cells,result,[weights[i] for i in order]
    return None

def main():
    rng=Random(157610);stats=Counter()
    for i in range(112):
        base=[rng.randrange(1,7) for _ in range(rng.randint(3,6))];k=len(base)
        def choose():
            for _ in range(15):
                p=piece(base,[rng.randrange(1,7) for _ in range(rng.randint(2,4))],rng)
                if p is not None:return p
            raise AssertionError
        wa,ta,I,oa=choose();wb,tb,J,ob=choose();ca,cb=sum(oa),sum(ob);C=sum(base);V=C+ca+cb
        # I recibe la altura de su pila en x, J en z. Sus otras dimensiones son intercambiables.
        ap=[(x,y,cb+z) for x,y,z in I]+[(ca+z,y,x) for x,y,z in J]
        for x in accumulate(oa):
            for z in accumulate(ob):ap.append((x,V-x-z,z))
        shift=len(wa)-k
        lines=[*ta,*[tuple(u if u<k else u+shift for u in g) for g in tb[1:]]]
        count=verifica_vector(ap,wa+wb[k:],lines)
        stats.update(espacios=1,monomios=count,rectas_mixtas=len(ta)+len(tb)-2,cajas=len(ap))
    print(dict(stats))
if __name__=='__main__':main()
