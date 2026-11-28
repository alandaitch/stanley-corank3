from ancla_doble_siempre import *
rng=Random(194790);tests=0
for n in range(2,9):
    sizes=[4+rng.randrange(2) for i in range(n)]
    X=[];blocks=()
    for m in sizes:
        o=len(X);U=list(range(o,o+m))
        v=sorted(rng.sample(U,4));a,b,c,d=v
        H=rng.choice([((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))])
        loc=construct(m,tuple(tuple(y-o for y in x) for x in H))
        loc=tuple(tuple((a+o,b+o) for a,b in B) for B in loc)
        blocks=concatenate(X,blocks,U,loc) if X else loc
        X+=U;validate(X,blocks);tests+=1
print('Pilas dominantes',tests,'máximo de módulos',n,'máximo exterior',len(X))
