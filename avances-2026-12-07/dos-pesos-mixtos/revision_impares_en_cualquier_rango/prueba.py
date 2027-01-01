"""Ensayos por partición exacta de familias de conjuntos, Python 3.10+."""
from itertools import combinations
from collections import Counter

def sides(x, k):
    if k == 1:
        yield (x,)
    elif x.bit_count() >= k:
        y = (x-1) & x
        while y > x//2:
            for z in sides(x^y, k-1):
                yield (y,) + z
            y = (y-1)&x

def subsets(x):
    y = x
    while y:
        yield y
        y = (y-1)&x

def rows(gens, q):
    # Una fila recibe su soporte. Disminuir éste obliga a probar
    # solamente filas totalmente contenidas en el resto sin cubrir.
    options = {}
    for x in gens:
        opts = []
        for parts in sides(x,q):
            r = frozenset(y for y in subsets(x) if all(y&a for a in parts))
            if r <= gens:
                opts.append((parts,r))
        options[x] = opts
    def solve(remaining):
        if not remaining:
            yield ()
            return
        for parts, r in options[max(remaining)]:
            if r <= remaining:
                for others in solve(remaining-r):
                    yield (parts,) + others
    return solve(gens)

def instance(m, q, missing=()):
    pts = tuple(1<<i for i in range(m))
    allsets = set(range(1<<m))
    # Se dan bases, se comprueba intercambio y simplicidad.
    skip = {sum(pts[i] for i in b) for b in missing}
    bases = {sum(c) for c in combinations(pts,q)}-skip
    for a in bases:
        for b in bases:
            for u in pts:
                if a & u and not b & u:
                    assert any((a^u^v) in bases for v in pts if b&v and not a&v)
    for c in combinations(pts,min(q,2)):
        assert any(b&sum(c)==sum(c) for b in bases)
    assert q>1 or m==1
    gens = {x for x in allsets if any(x&b==b for b in bases)}
    nongens = allsets-gens
    hyper = {x for x in nongens if all((x|u) in gens for u in pts if not x&u)}
    K = max(x.bit_count() for x in hyper)
    large = {x for x in hyper if x.bit_count()==K}
    Tutte = {x:sum((-2)**(b.bit_count()-q) for b in subsets(x) if b in gens)
             for x in allsets}
    assert all(Tutte[x]>0 for x in gens)
    return allsets,gens,nongens,large,K,Tutte

def test(m,q,missing=(),cap=60):
    U, G, NG, large, K, t = instance(m,q,missing)
    ct = Counter()
    for a, parts in enumerate(rows(G,q)):
        if a>=cap:
            break
        ct["repartos"] += 1
        for x in U:
            ct["subconjuntos"] += 1
            rec = sum(all(x&b for b in row) and x|sum(row)==sum(row) for row in parts)
            assert rec == int(x in G)
            odd = sum(all((x&b).bit_count()%2 for b in row) for row in parts)
            assert odd==t[x]
        # Cada estado es el núcleo izquierdo completo. Reunir
        # selecciones distintas con el mismo núcleo permite ir más lejos.
        dp = Counter({frozenset(U):1})
        for row in parts:
            nxt = Counter()
            for H, n in dp.items():
                for b in row:
                    Z = frozenset(x for x in H if (x&b).bit_count()%2==0)
                    nxt[Z] += n
            dp = nxt
        assert sum(dp.values())==q**len(parts)
        ct["elecciones"] += q**len(parts)
        ct["nucleos"] += len(dp)
        avoided = set()
        for H,n in dp.items():
            assert H<=NG
            d = len(H).bit_length()-1
            assert d<=K and len(H)==1<<d
            zero_rows = sum(1<<j for j in range(m) if 1<<j in H)
            assert (d==K)==(zero_rows in large)
            if d==K:
                avoided.add(zero_rows)
                ct["minimas"] += n
            # Una base en las columnas de la matriz del núcleo
            # equivale a que la proyección al conjunto sea inyectiva.
            for D in U:
                if D.bit_count()==d and len({x&D for x in H})==len(H):
                    ct["bases"] += 1
                    assert any(x&D==D for x in H&NG)
        assert avoided==large
    assert ct["repartos"]
    return ct

def main():
    tot=Counter()
    specs=[(1,1)]+[(m,q) for m in range(2,7) for q in range(2,m+1)]
    specs += [(5,3,[(0,1,2)]), (6,3,[(0,1,2),(1,3,4),(2,3,5)]),
              (6,4,[(0,1,2,3),(0,1,4,5),(2,3,4,5)]), (7,5,[(0,2,3,4,6)])]
    for data in specs:
        t=test(*data)
        print(data, t["repartos"],t["nucleos"], t["elecciones"],t["minimas"])
        tot.update(t)
    print(len(specs), sorted(tot.items()))

if __name__=="__main__":
    main()
