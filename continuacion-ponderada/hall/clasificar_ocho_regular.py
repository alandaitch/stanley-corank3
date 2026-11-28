"""Cubre todos los sistemas regulares de ocho puntos mediante el matching de pares ausentes."""
from itertools import combinations,permutations

def main():
    U=set(range(8))
    def match(S):
        if not S:yield ();return
        x=min(S)
        for y in sorted(S-{x}):
            for t in match(S-{x,y}):yield ((x,y),*t)
    pares=list(combinations(sorted(U),2))
    ix={p:i for i,p in enumerate(pares)}
    triples={sum(1<<ix[p] for p in combinations(t,2)):sum(1<<i for i in t) for t in combinations(U,3)}
    por={i:[e for e in triples if e>>i&1] for i in range(28)}
    todos=set()
    def cubrir(f,L):
        if not f:
            todos.add(tuple(sorted(L)));return
        i=(f&-f).bit_length()-1
        for v in por[i]:
            if f&v==v:cubrir(f^v,L+[triples[v]])
    for m in match(U):cubrir(2**28-1-sum(1<<ix[p] for p in m),[])
    orbit=set()
    for seq in permutations(range(8)):
        orbit.add(tuple(sorted(sum(1<<seq[(i+j)%8] for j in (0,1,3)) for i in range(8))))
    assert todos==orbit
    print('Sistemas etiquetados',len(todos),'emparejamientos',len(list(match(U))))
if __name__=='__main__':main()
