"""Control directo por esquinas del argumento de los cuatro centros incompatibles."""
from itertools import permutations,combinations,accumulate
from collections import Counter
from concatenar import completo,local,verificar

def comprobar(n=4):
    X=tuple(range(n));A=tuple(range(n,2*n));z=2*n
    P=set(range(z+1))
    w={x:1 for x in X};w[z]=2*n
    w.update({a:8*n*(2**i) for i,a in enumerate(A)})
    XY=[(i+1,1) for i in X]+[(2*(i+1),2) for i in X]+[(0,0)]
    L=completo(P,[X,A,*[(x,a,z) for x,a in zip(X,A)]])
    for u,v,r in combinations(sorted(P),3):
        a,b,c=[XY[i] for i in (u,v,r)]
        det=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        assert (det==0)==any({u,v,r}<=l for l in L)
    Q=P.copy();filas=[]
    for x in X:
        Q.remove(x)
        grupos=[sum(w[v] for v in l&Q) for l in L if x in l and l&Q]
        perm=sorted({tuple(accumulate(v))[:-1] for v in permutations(grupos)})
        filas.append(perm)
    cnt=Counter()
    for s,t in combinations(range(n),2):
        compatibles=sum(all(any(b<=a<=b+(t-s) for a in anterior) for b in nueva)
                        for anterior in filas[s] for nueva in filas[t])
        print('centros',s,t,'pares de escaleras',len(filas[s])*len(filas[t]),'compatibles',compatibles)
        assert compatibles==0
    # Un orden distinto, sin condición exterior, admite una pila ordinaria.
    p=local(P,L,w,primer=z);assert p
    print('pila alternativa',[(x,list(map(sorted,c))) for x,c in p])
    print('monomios',verificar(P,L,w,p))
if __name__=='__main__':comprobar()
