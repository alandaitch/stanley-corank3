"""Auditoría por variables de diferencias consecutivas y desigualdades exteriores."""
from itertools import combinations,product
from pathlib import Path
from functools import lru_cache
import json,z3


def incidencias():
    P=sorted(v for v in product(range(3),repeat=3) if any(v) and next(x for x in v if x)==1)
    orden=(12,2,0,8,11,1,6,10,7,9,5,4,3)
    pts=[P[i] for i in orden]
    lineas=set()
    for x,y in combinations(pts,2):
        normal=tuple((x[(j+1)%3]*y[(j+2)%3]-x[(j+2)%3]*y[(j+1)%3])%3 for j in range(3))
        ln=frozenset(i for i,z in enumerate(pts) if sum(a*b for a,b in zip(normal,z))%3==0)
        lineas.add(ln)
    assert len(lineas)==13
    return lineas


def main():
    d=z3.Reals(' '.join(f'd_{j}' for j in range(13)))
    s=z3.SolverFor('QF_LRA')
    s.add(*(v>=0 for v in d))
    # Por homogeneidad, comprobamos incluso la frontera con pesos nulos.
    s.add(sum(d)==1)
    @lru_cache(None)
    def suma(mask):
        return z3.Sum(*[d[j]*(mask&((1<<(j+1))-1)).bit_count() for j in range(13)])
    ls=incidencias();total=0
    file=Path(__file__).resolve().parent.parent/'geometry'/'cono_compacto.json'
    F=json.loads(file.read_text())
    for cadena in F:
        resto=set(range(13));prev=None;fallos=[]
        for v,C in cadena:
            assert v in resto
            assert not any(resto<=l for l in ls)
            resto.remove(v)
            prevmask=0;grupos=[]
            for c in [*C,sum(1<<x for x in resto)]:
                assert prevmask&~c==0 and prevmask!=c
                grupo={x for x in range(13) if c>>x&1 and not (prevmask>>x&1)}
                grupos.append(frozenset(grupo))
                prevmask=c
            assert set(grupos)=={l&resto for l in ls if v in l and l&resto}
            if prev is not None:
                for c in C:
                    b=suma(c)
                    fallos.append(z3.And(*[z3.Or(suma(a)<b,suma(a)>b+suma(1<<v)) for a in prev]))
            prev=C
        assert any(resto<=l for l in ls)
        s.add(z3.Or(*fallos));total+=len(fallos)
    ans=s.check()
    print('pilas',len(F),'ventanas superiores',total,'sin cobertura en el simplex cerrado',ans)
    assert ans==z3.unsat


if __name__=='__main__':main()
