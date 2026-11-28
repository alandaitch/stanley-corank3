"""Prueba numérica autónoma de todos los órdenes de cada fila, sin igualarlas a priori."""
from itertools import permutations,combinations_with_replacement,accumulate
from collections import Counter
def accepts(weights,o,a):
    G=[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
    active=None
    for t,x in enumerate(o):
        groups=[a[i]+sum(weights[y] for y in o[t+1:] if tuple(sorted((x,y))) in g) for i,g in enumerate(G)]
        options={tuple(accumulate(p))[:-1] for p in permutations(groups)}
        if active is not None:
            options={q for q in options if any(all(any(y<=v<=y+weights[x] for v in lo) for y in q) for lo in active)}
        if not options:return False
        active=options
    return True
if __name__=='__main__':
    st=Counter()
    for w in combinations_with_replacement(range(1,8),4):
        U=sum(w)+1
        for o in permutations(range(4)):
            ok=accepts(w,o,[U,2*U,4*U]);assert ok==(w[o[-1]]==w[o[-2]])
            st[ok]+=1
    print('Órdenes rechazados/aceptados',dict(st))
