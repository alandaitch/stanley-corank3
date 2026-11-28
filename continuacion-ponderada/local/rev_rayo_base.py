"""Detecta pendientes fraccionarias mediante la primera derivada del numerador de cajas."""
from collections import Counter
from fractions import Fraction
from itertools import combinations,product
from random import Random

def first_derivative(boxes):
    # Cada intervalo tiene ancho q_i t+r_i a t grande.
    # Calculamos el numerador por inclusión-exclusión y diferenciamos en V=1.
    cf=Counter()
    for k in range(1,len(boxes)+1):
        for chunk in combinations(boxes,k):
            mins=[min(col) for col in zip(*chunk)]
            sign=(-1)**(k+1)
            for subset in range(8):
                selected=[v for j,v in enumerate(mins) if subset>>j&1]
                power=sum(v[0] for v in selected)
                derivative=sum(v[1] for v in selected)
                cf[power]+=sign*(-1)**len(selected)*derivative
    return {a:b for a,b in cf.items() if b}

def main():
    rng=Random(619871)
    stat=Counter()
    for _ in range(550):
        alpha=[rng.randrange(1,5) for _ in range(3)];S=sum(alpha)
        boxes=[]
        positive=rng.randrange(1,4)
        for _ in range(positive):
            r1,r2=rng.randrange(-3,4),rng.randrange(-3,4)
            boxes.append(tuple(zip(alpha,(r1,r2,7-r1-r2))))
        fractional=False
        for _ in range(rng.randrange(2,6)):
            q=[Fraction(),Fraction(),Fraction()]
            axis=rng.randrange(3)
            if rng.randrange(5):
                a,b=[j for j in range(3) if j!=axis]
                den=rng.randrange(1,5)
                q[a]=Fraction(rng.randrange(1,S*den),den);q[b]=S-q[a]
            else:
                q[axis]=Fraction(S)
            fractional|=any(v.denominator!=1 for v in q)
            r=[rng.randrange(1,6) for _ in range(3)]
            j=next(k for k in range(3) if q[k])
            r[j]+=7-sum(r)
            boxes.append(tuple(zip(q,r)))
        cf=first_derivative(boxes)
        off={e:c for e,c in cf.items() if Fraction(e).denominator!=1}
        assert all(x>0 for x in off.values()) and bool(off)==fractional
        stat['familias']+=1;stat['fraccionarias_detectadas']+=fractional
        thin=first_derivative(boxes[positive:])
        off={e:c for e,c in thin.items() if Fraction(e).denominator!=1}
        assert all(x>0 for x in off.values()) and bool(off)==fractional
        stat['sin_caja_principal']+=1
    print(dict(stat))
if __name__=='__main__':main()
