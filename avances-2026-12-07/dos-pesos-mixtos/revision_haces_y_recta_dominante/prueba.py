"""Comprobación de Haces y recta dominante, independiente del control original."""
from itertools import combinations, product
from collections import Counter


def bitsets(r):
    return [frozenset(x for x in range(r) if mask>>x&1) for mask in range(1,1<<r)]


def matrices(r):
    """Representaciones previas a la sustitución del §5."""
    n=0
    columns=bitsets(r)
    for C in combinations(columns,r):
        repeated=[S for S in C if len(S)>1]
        if not repeated or any(not any(i in R for R in C) for i in range(r)):
            continue
        # Para el rayo que contiene la columna libre, cada columna debe
        # quedar contenida salvo a lo sumo una de sus incidencias.
        rays=[R for R in columns if all(len(S-R)<=1 for S in repeated)]
        if not any(len(R)==1 for R in rays):
            # Las cinco cubiertas deben ser distintas en esta rama.
            if not any(all(len(A&B)<=1 for A,B in combinations(t,2))
                       for t in combinations(rays,5)):
                continue
        common=set.intersection(*map(set,repeated))
        assert common and all(len(S)==2 for S in repeated)
        x=min(common)
        T=[{i for i,S in enumerate(C) if y in S} for y in range(r)]
        T[x]={i for i in T[x] if len(C[i])==1}|{r}
        assert sorted(map(len,T))==[1]*(r-1)+[2]
        assert set.union(*T)==set(range(r+1))
        n+=1
    return n


def examples():
    # Comparación directa por divisores y por el numerador prescrito.
    stats=Counter()
    for k in range(5,10):
        for first,b in [(2,1),(3,1),(3,2),(5,2)]:
            for other in product([1,2],repeat=k-2):
                u=(first,)+other
                a=sum(u)
                p=max(u)+1
                x=a-b
                n=p+a+x
                sites=[(p,x,a)]
                for j in range(1,k-1):
                    s=sum(u[:j])
                    sites.append((p+s,a-s,x))
                assert len(set(sites))==k-1
                generators=Counter()
                seen=set()
                for t in sites:
                    assert sum(t)==n
                    seen.update(product(*(range(c) for c in t)))
                for v in seen:
                    d=sum(v)
                    for i,q in enumerate([1,-3,3,-1]):
                        generators[d+i]+=q
                expected=Counter({0:1,n:1-k})
                expected[x]-=1
                for w in (p,)+u:
                    expected[n-w-x]-=1
                    expected[n-w]+=1
                expected[n-x]+=k-1
                assert generators==expected
                lines=sorted([p+a]+[x+w for w in (p,)+u])
                assert lines[-1]-lines[-2]==b
                assert b+x<lines[-2] and p+a<2*lines[-2]-x
                stats[k]+=1
    return stats


if __name__=='__main__':
    assert __debug__
    for r in (2,3,4):
        print('Familias de columnas',r,matrices(r))
    print('Certificados por tamaño de la recta',sorted(examples().items()))
