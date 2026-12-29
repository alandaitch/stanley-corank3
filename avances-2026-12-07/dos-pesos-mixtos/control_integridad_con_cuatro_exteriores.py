"""Controles finitos auxiliares del caso 4. Solo biblioteca estándar."""
from itertools import combinations, combinations_with_replacement, product
from math import comb
from collections import Counter


def diagonal():
    n=0
    excepciones=[]
    for r in range(1,10):
        K=max(5,2*r-3)
        for c in combinations_with_replacement(range(8),r):
            if max(c)<=1:
                continue
            n+=1
            minimo=(K-1)*sum(comb(x,2) for x in c)
            if minimo<=sum(c)-1:
                excepciones.append((K,c))
    assert excepciones==[(5,(1,1,1,2))]
    print('Diagonales',n,'única frontera',excepciones)


def patrones():
    n=0
    for r in range(1,12):
        K=max(5,2*r-3)
        for X,a,b,c in product(range(1,r+1),range(r+1),range(r+1),range(1,r+1)):
            if X+a+b+c>r:
                continue
            # Se ignoran las restricciones de los demás índices.
            # c cuenta soportes de la columna intermedia.
            for Q in range(X+b,X+b+c+1):
                for ell in (0,1):
                    if max(Q,X+a)<=2:
                        assert X*(K-1)-ell-a*b > Q-1
                        n+=1
                    for outA,outB in product(range(min(1,a)+1),range(min(1,b)+1)):
                        if ell and outA+outB>0:
                            continue
                        maxE=a*b-(a-outA)*(b-outB)
                        if X*(K-1)-ell-maxE<=Q-1:
                            assert K==5 and Q==r==4 and ell==1 and maxE==0
                            # Todas las columnas j caen en U y gamma_k=0.
                            # Por tanto eta_k=1, prohibido por gamma_j=1.
                        n+=1
    print('Conteos de tres columnas',n)


def det(M):
    if not M:
        return 1
    if len(M)==1:
        return M[0][0]
    return sum(((-1)**i)*x*det([row[:i]+row[i+1:] for row in M[1:]])
               for i,x in enumerate(M[0]) if x)


def matrices():
    cuentas=Counter()
    for r in range(1,5):
        d=r+1
        filas=[tuple(int(u<=i<v) for i in range(d)) for u,v in combinations(range(d+1),2)]
        for C in combinations(filas,r):
            Q=tuple(map(sum,zip(*C)))
            if min(Q[1:])==0:
                continue
            cofactores=[(-1)**i*det([f[:i]+f[i+1:] for f in C]) for i in range(d)]
            if not any(cofactores):
                continue
            for g in product(range(2),repeat=d):
                D=sum(i*j for i,j in zip(g,cofactores))
                if not D or (Q[0]==0 and not g[0]):
                    continue
                delta=[g[j]+Q[j]-1 for j in range(d)]
                if any(Q[k]*g[j]>delta[j] for j in range(d) for k in range(j+1)):
                    continue
                def vale(eta):
                    return all(h>=0 and (not h or Q[k]==0 or not any(g[k:]))
                               for k,h in enumerate(eta))
                # Todas las posibilidades de U duración o recta.
                if any(vale([a-b for a,b in zip(I,delta)]) for I in filas):
                    assert abs(D)==1
                    cuentas['duración']+=1
                for bits in product(range(2),repeat=r):
                    if vale([1-g[j]-sum(c[j] for c,t in zip(C,bits) if t)
                             for j in range(d)]):
                        assert abs(D)==1
                        cuentas['recta']+=1
                        break
    print('Matrices admitidas por los filtros',dict(cuentas))


if __name__=='__main__':
    diagonal()
    patrones()
    matrices()
