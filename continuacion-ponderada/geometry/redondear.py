"""Compara redondeado de esquinas y auténtico descenso del polinomio."""
from itertools import product,permutations

def Hil(xs):
    G=set()
    for v in xs:
        G.update(product(*(range(h) for h in v)))
    out=[0]*(max(map(sum,G))+1)
    for u in G:out[sum(u)]+=1
    return out

def grupos(v,b):
    lo=[c//b for c in v]
    posibles=[(q,) if b*q==a else (q,q+1) for q,a in zip(lo,v)]
    return [u for u in product(*posibles) if sum(u)*b==sum(v)]

if __name__=='__main__':
    X=[(3,5,6),(4,6,4),(5,4,5),(6,5,3)]
    esperado=[1,3,6,7,4]
    adecuados=[]
    for sol in product(*(grupos(v,2) for v in X)):
        if Hil(sol)==esperado:adecuados.append(sol)
    print('opciones locales',len(list(product(*(grupos(v,2) for v in X)))),'buenas',len(adecuados))
    for perm in permutations(range(3)):
        for r in range(2):
            sol=[]
            for v in X:
                a,b,c=(v[i] for i in perm)
                x=(a+r)//2
                z=(a+b+r)//2-x
                sol.append((x,z,(a+b+c)//2-x-z))
            if Hil(sol)==esperado: print('orden y residuo que funciona',perm,r)
    print('primer redondeo local valido:',adecuados[0] if adecuados else None)
