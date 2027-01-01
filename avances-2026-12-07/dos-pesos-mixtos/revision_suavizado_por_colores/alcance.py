"""Revisión de Suavizado. Enumera cadenas de estados sin usar precios ni flujos."""
from collections import Counter
from itertools import product, permutations, accumulate
from functools import lru_cache

def gap(x,y):
    return tuple(b-a for a,b in zip(x,y))

@lru_cache(None)
def histos(h,area,positions):
    if not h:
        return [()] if not area else []
    return [pre+(n,) for n in range(1+min(area//h,positions))
            for pre in histos(h-1,area-h*n,positions-n)]

def pedidos(n,M,H,area):
    if not M:
        if not area:
            yield ()
        return
    for a in range(area+1):
        for x in histos(H[0],a,n*M[0]):
            for tail in pedidos(n,M[1:],H[1:],area-a):
                yield (x,)+tail

def hall(d,M,X):
    return all(sum(sum(min(i+1,j)*c for i,c in enumerate(x)) for x,j in zip(X,J))
               <=sum(min(a,sum(j*m for j,m in zip(J,M))) for a in d)
               for J in product(*(range(len(x)+1) for x in X)))

def step(A,B,m,x):
    d=gap(A,B)
    return (sum(d)==sum(i*c for i,c in enumerate(x,1)) and
            all(sum(max(0,a-j*m) for a in d)<=sum(max(0,i-j)*c for i,c in enumerate(x,1))
                for j in range(1,len(x)+1)))

def check(n,M,H,full=False):
    st=[tuple(accumulate((0,)+bits)) for bits in product((0,1), repeat=n-1)]
    pairs=[(st[0],st[-1])] if full else [(a,b) for a in st for b in st if min(gap(a,b))>=0]
    pal=sorted(set(permutations(sum(((g,)*m for g,m in enumerate(M)),()))))
    k=len(M)
    out=[0]*6
    for A,B in pairs:
        d=gap(A,B)
        S=[x for x in st if min(gap(A,x)+gap(x,B))>=0]
        mult=sorted(Counter(q for q in d if q).values(),reverse=True)
        reaches=set()
        for X in pedidos(n,M,H,sum(d)):
            out[0]+=1
            if not hall(d,M,X):
                continue
            out[1]+=1
            for order in permutations(range(k)):
                reach={A}
                for g in order:
                    reach={b for a in reach for b in S if min(gap(a,b))>=0 and step(a,b,M[g],X[g])}
                assert B in reach
            if all(all(c>=sum(mult[:m+sum(H)-2]) for c in x[:-1]) for m,x in zip(M,X)):
                reaches.add(X)
                out[2]+=1
                out[3]+=int(any(any(x[1:]) for x in X))
                out[4]+=int(any(any(x[1:]) and min(x[:-1])<n-1 for x in X))
        if not reaches:
            continue
        # Alcanzabilidad de los histogramas por enumeración de los estados
        # internos de cada palabra. Se cuentan todos los órdenes de colores.
        @lru_cache(None)
        def run(x,w):
            if not w:
                return {tuple((0,)*h for h in H)} if x==B else set()
            g=w[0]
            R=set()
            for y in S:
                col=gap(x,y)
                if min(col)<0 or max(col)>H[g]: continue
                for Y in run(y,w[1:]):
                    z=tuple(c+col.count(i) for i,c in enumerate(Y[g],1))
                    R.add(Y[:g]+(z,)+Y[g+1:])
            return R
        for w in pal:
            assert reaches<=run(A,w)
            out[5]+=len(reaches)
        run.cache_clear()
    print(n,M,H,len(pairs),*out,flush=True)

print('n anchos alturas pares candidatos Hall cota con_altas mejora pedidos_por_orden')
for n in range(2,6):
    for M,H in [((1,1),(2,3)),((2,1),(1,3)),((2,2),(2,2)),((1,1,1),(1,1,2))]:
        check(n,M,H)
for M,H in [((2,1),(2,3)),((1,1,1),(2,2,2)),((1,1,1),(3,1,1))]:
    check(6,M,H,True)
check(7,(2,2),(2,2),True)
check(8,(2,2),(3,1),True)
