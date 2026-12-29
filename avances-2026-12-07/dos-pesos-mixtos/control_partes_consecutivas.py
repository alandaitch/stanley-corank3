"""Controles de pares de etiquetas y de edades. Python 3.10+."""
from collections import Counter
from itertools import permutations, product
from platform import python_version


def caminos(rho,i,j):
    # Los índices comienzan en cero. Se ensayan caminos aislados.
    d=len(rho)
    fuentes={S for S in product(range(2),repeat=d) if S[i]==S[j] and any(S)}
    fuentes.update(tuple(int(a<=k<=b) for k in range(d)) for b in range(d) for a in range(b+1))
    destinos={tuple(int(k==z or (k in [i,j] and z in [i,j])) for k in range(d)) for z in range(d)}
    total=Counter()
    for S,T,e in product(fuentes,destinos,[-1,0,1]):
        F=tuple(x-y-e*r for x,y,r in zip(S,T,rho))
        if min(F)<0:
            continue
        flechas=tuple(k for k in range(d) for _ in range(F[k]))
        for orden in set(permutations(flechas)):
            G=list(T)
            U=[[0]*d for _ in range(d)]
            limpio=True
            for a in reversed(orden):
                if a<=i and any(G[a:]):
                    limpio=False
                    break
                for b in range(d):
                    U[a][b]+=G[b]
                G[a]+=1
            if not limpio:
                continue
            total[e]+=1
            assert tuple(G)==tuple(x-e*r for x,r in zip(S,rho))
            if e<0:
                assert S[i]==0 and S[j]==1 and F[i]==1 and F[j]==0
                assert any(T[:i])
            if T[i]:
                assert e==0 and F[i]==F[j]==0
            assert U[j][j]==int(e>0 and S[j]==1)
            for k in range(d):
                if k in (i,j):
                    continue
                inc=S[i]*S[k]-T[i]*T[k]
                if e>0:
                    inc-=S[k]
                if e<0:
                    inc+=S[k]+rho[k]
                assert U[i][k]+U[k][i]==inc
    assert all(total[e] for e in (-1,0,1))
    print('Relación',rho,'caminos limpios por signo',sorted(total.items()))


def tramos():
    total=igualdad=0
    for h in range(1,6):
        for edades in product([1,2,3],repeat=h):
            H=(0,)+edades+(0,)
            for A in set(edades):
                n=edades.count(A)
                for ray in range(1,5):
                    for especiales in set(permutations(edades+(ray,))):
                        # Cada extremo que no admite el hueco especial exige uno adicional.
                        C=sum((a>=t)+(b>=t) for a,b,t in zip(H,H[1:],especiales))
                        minimo=2*n-2*int(ray>A)
                        assert C>=minimo
                        total+=1
                        igualdad+=C==minimo
    print('Tramos sintéticos',total,'igualdades en la cota',igualdad)


def destinos():
    num=0
    for n in range(1,9):
        for M in range(1,n+1):
            for labels in product(range(3),repeat=n):
                cuentas=Counter(labels+labels[:M])
                if max(cuentas.values())<=M:
                    assert len(cuentas)>=2
                    num+=1
    print('Distribuciones admisibles de destinos en tres etiquetas',num)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones')
    print('Python',python_version())
    caminos((1,1,-1,-1,-1),1,2)
    caminos((1,1,0,-1,-1,-1),1,3)
    caminos((0,1,1,-1,0,-1,-1),2,3)
    tramos()
    destinos()
