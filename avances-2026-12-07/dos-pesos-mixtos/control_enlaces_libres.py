"""Pesos en medias unidades. Se usa aritmética entera en todas las pruebas."""
from itertools import product, permutations
from collections import Counter


def norma(v):
    return sum(x*x for x in v)


def margen(m, aristas, borde):
    for s in range(1 << len(m)):
        U = {j for j in range(len(m)) if s >> j & 1}
        w = sum(m[j] for j in U)-sum(x for a,b,x in aristas if a in U and b in U)
        for i, salidas in enumerate(borde):
            yield w-sum(v for j,v in salidas if j in U), U, i


def ternas(s):
    for i in range(s+1):
        for j in range(s-i+1):
            yield (i,j,s-i-j)


def triangulos():
    hist = Counter()
    for a in product(range(1,5),repeat=3):
        d = tuple(2*t for t in a)
        n = sum(d)
        M = tuple(d[j-1]+d[j] for j in range(3))
        assert norma(M)-norma(d) == n*n
        perm = sorted(set(permutations(M)))
        medias = sorted({tuple((x+y)//2 for x,y in zip(p,q)) for p in perm for q in perm})
        for m in medias:
            for z in ternas(sum(d)):
                hist['ensayos'] += 1
                if not all(z[j] <= min(m[j],m[(j+1)%3]) for j in range(3)):continue
                if any(m[j]+m[(j+1)%3]-z[j]<n for j in range(3)):continue
                G = [(j,(j+1)%3,z[j]) for j in range(3)]
                B = [[(j,m[j]),((j+1)%3,n-m[j])] for j in range(3)]
                assert all(v>=0 for v,_,_ in margen(m,G,B))
                hist['factibles'] += 1
                if m not in perm:hist['masas mezcladas'] += 1
                delta = norma(d)-sum(x*y for x,y in zip(d,z))
                assert 2*delta >= norma([x-y for x,y in zip(d,z)]) + norma(M)-norma(m) >= 0
                if delta == 0:
                    assert m == M and z == d
                    hist['optimos'] += 1
    assert hist['optimos']==64 and hist['masas mezcladas']
    print('triángulos',sorted(hist.items()))


def inserciones():
    hist = Counter()
    for a in product((2,4,6),repeat=3):
        for f in (2,4,6):
            n = sum(a)
            G = []
            B = []
            M = [a[j-1]+a[j] for j in range(3)]+[x+f for x in a]
            # El nodo 3+j subdivide la arista j del triángulo.
            for j in range(3):
                t=(j+1)%3
                G.extend([(j,j+3,a[j]),(j+3,t,a[j])])
                B.append([(j,M[j]),(j+3,f),(t,a[t])])
            assert all(sum(x for _,x in arco)==n+f for arco in B)
            for z in ternas(2*f):
                hist['ensayos'] += 1
                E=[(3+j,3+(j+1)%3,z[j]) for j in range(3)]
                if any(x>min(M[j],M[k]) for j,k,x in E):continue
                assert sum(M)-sum(x for _,_,x in G+E)==n+f
                cortes=list(margen(M,G+E,B))
                if min(v for v,_,_ in cortes)<0:continue
                hist['factibles'] += 1
                assert norma(z)<=2*f*f
                usados=[(j,k) for j,k,x in E if x]
                assert len(usados)>=2
                if len(usados)==2:
                    assert sorted(z)==[0,f,f]
                    hist['exactos'] += 1
                    ajustados=[u for v,u,_ in cortes if v==0]
                    for e,l in permutations(usados):
                        assert any(set(e)<=u and not set(l)<=u for u in ajustados)
                        hist['separaciones'] += 1
                        for i,arco in enumerate(B):
                            raiz={j for j,v in arco}
                            T=[u for v,u,c in cortes if c==i and v==0 and raiz<=u and set(e)<=u]
                            if not set(l)<=set.intersection(*T):
                                hist['separaciones libres'] += 1
                                break
                        else:raise AssertionError
                else:
                    hist['tres enlaces'] += 1
    assert hist['exactos']==3*3**4 and hist['tres enlaces']
    print('inserciones',sorted(hist.items()))


if __name__=='__main__':
    assert __debug__
    triangulos()
    inserciones()
