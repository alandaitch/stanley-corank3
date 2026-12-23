# En cada caso minimo, mira todas las continuaciones: lugar de la pareja de S contra los huecos de Y.
from itertools import permutations
from collections import Counter
from literal import leer
def L(X): return [sum(r<t for r in X) for t in range(1,10)]
ge=lambda a,b: all(x>=y for x,y in zip(a,b))
C=Counter();tot=0
for l in open('minimos_bruto.txt'):
    bl=leer(l.strip()); s=[r for b in bl for r in b]; N=len(s); k=0
    for b in bl:
        if len(b)==2: j=k+1
        k+=len(b)
    LS=[L(s[:m]) for m in range(N+1)]; lo=[r for r in s if r%2==0]+[9]
    for o in (0,1):
        for h1 in range(1,N-1):
            for h2 in range(h1+2,N+1):
                for z in set(permutations(lo)):
                    y=list(z); y[h1-1:h1-1]=[(1,3),(5,7)][o]; y[h2-1:h2-1]=[(5,7),(1,3)][o]
                    LY=[L(y[:m]) for m in range(N+2)]
                    I=lambda m: ge(LS[m],LY[m]); II=lambda m: ge(LY[m+1],LS[m]); h=(h1,h2)
                    if all((m not in h and I(m)) or (m+1 not in h and II(m)) for m in range(1,N) if m!=j):
                        tot+=1
                        c='h_i, modo I a los dos lados' if j in h and I(j-1) and I(j+1) else 'h_i-1, modo II a los dos lados' if j+1 in h and II(j-1) and II(j+1) else 'alineada, otro modo' if j in h or j+1 in h else 'no alineada'
                        C[c]+=1
print('continuaciones',tot,dict(C))
