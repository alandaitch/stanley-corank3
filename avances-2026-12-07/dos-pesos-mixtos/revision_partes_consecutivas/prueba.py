from itertools import product,combinations,combinations_with_replacement
from collections import Counter

# Enumeramos fuentes y destinos por etiquetas, admitiendo incluso subconjuntos
# que no provienen de una matroide. El orden de cada recorrido se prueba en
# sus dos extremos lexicográficos. No imponemos balances entre caminos.
def indicator(d, values):
    return tuple(int(k in values) for k in range(d))

count=Counter()
for d in range(3,7):
    for i,j in combinations(range(d),2):
        x=indicator(d,(i,j))
        lines=[s for s in product((0,1),repeat=d) if s[i]==s[j] and sum(s)-s[i]>=2]
        durations=[indicator(d,range(u,v+1)) for u in range(d) for v in range(u,d)]
        goals=[indicator(d,[l]) for l in range(d) if l not in (i,j)]+[x]
        for other in product((-1,0,1),repeat=d-2):
            rho=list(other)
            rho.insert(i,1)
            rho.insert(j,-1)
            for sign, sources in ((1,lines+durations),(-1,durations+lines)):
                for S in sources:
                    R=tuple(s-sign*r for s,r in zip(S,rho))
                    if min(R)<0 or R[i]+R[j]>4: continue
                    for T in goals:
                        F=tuple(r-t for r,t in zip(R,T))
                        if min(F)<0: continue
                        steps=[q for q,m in enumerate(F) for _ in range(m)]
                        for route in {tuple(steps),tuple(reversed(steps))}:
                            gap=list(T)
                            U=[[0]*d for _ in range(d)]
                            for q in reversed(route):
                                if q<=i and any(gap[q:]): break
                                for k,z in enumerate(gap):
                                    U[q][k]+=z
                                gap[q]+=1
                            else:
                                assert T!=x
                                if sign<0:
                                    assert not S[i] and S[j] and S in durations and F[i]==1 and not F[j]
                                    assert any(rho[:i]) and all(k>=0 for k in rho[:i])
                                else:
                                    assert S[i] and not F[i] and F[j] in (1,2)
                                    if j==i+1 and S[:i]==tuple(rho[:i]):
                                        assert sum(T[j+1:])==1
                                        count['destino posterior']+=1
                                assert U[j][j]==int(sign>0 and S[j]==1)
                                for k in range(d):
                                    if k in (i,j): continue
                                    lhs=U[i][k]+U[k][i]
                                    rhs=S[i]*S[k]-sign*S[k]+(sign<0)*rho[k]
                                    assert lhs==rhs
                                    count['identidad por pares']+=1
                                count['negativo' if sign<0 else 'positivo']+=1
print('Caminos',sorted(count.items()))

# Cota de tramos. Extremos de edad menor, igual o mayor que A.
# Cuando el hueco especial no supera A, cada extremo de edad al
# menos A requiere otro hueco de su propio lado.
cases=tight=0
for length in range(7):
    for H in product((-1,0,1),repeat=length):
        for ray in (0,1):
            n=H.count(0)+ray
            if n<=1: continue
            for flags in product((0,1),repeat=length+1):
                if sum(flags)>H.count(1)+1-ray: continue
                C=sum((int(l>=0)+int(r>=0)) for l,r,e in zip((-1,)+H,H+(-1,),flags) if not e)
                assert C>=2*n-2
                cases+=1
                tight+=int(C==2*n-2)
print('Tramos',cases,'igualdad en la relajación',tight)

# Cada positivo con dos pasos consume dos copias de su destino.
# Probar las asignaciones de destinos de ambos tipos hasta 10 positivos.
def assignments(n):
    for p in combinations_with_replacement(range(4),n):
        yield tuple(p.count(k) for k in range(4))
admissible=examined=0
for n in range(1,11):
    for M in range(n+1):
        for f in assignments(M):
            for g in assignments(n-M):
                examined+=1
                loads=[2*u+v for u,v in zip(f,g)]
                if max(loads)>M: continue
                assert M>=2 and sum(t>0 for t in loads)>=2
                admissible+=1
print('Distribuciones',examined,'admisibles por capacidad',admissible)
