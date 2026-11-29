"""Busca datos numéricos con (N1)-(N3) donde T falla con e = (B'') - 1: el Lema 28 es justo en el modelo numérico."""
import random
from math import comb, isqrt
from algT import algoritmo_T
from crit import primera_ronda, hipotesis_N
random.seed(7)
ej = []
for it in range(150000):
    k=random.randint(4,60); g=random.randint(1,10); h=random.randint(0,min(10,k-2))
    Z=sorted(random.sample(range(1,k),h)); J=random.randint(1,min(9,k-1))
    filas=sorted([k]*g+[x for x in range(k-1,0,-1) if x not in set(Z)],reverse=True)
    area=sum(filas)
    E=sorted(random.sample(range(1,max(J+1,area//(J+1))+1),J),reverse=True)
    e=area-2*E[0]-sum(E[1:])
    if e<0 or hipotesis_N(k,g,Z,E,filas): continue
    if algoritmo_T(k,g,Z,E) is None:
        r=primera_ronda(k,g,Z,E); q1,W1=r['q1'],r['W1']
        resto=E[0]-1-(k if (q1>=1 and r['d1']==0) else 0)
        Bpp=min(k//2,isqrt(max(resto,0)))+comb(q1,2)+q1*(h+J-q1+1)+W1-1
        if Bpp-e<=1: ej.append((k,g,Z,E,e,Bpp,q1,W1))
print(len(ej), "fallas con e = B''-1; las primeras:")
for x in sorted(ej, key=lambda x:x[0])[:3]: print("  k=%d g=%d Z=%s E=%s e=%d B''=%d q1=%d W1=%d" % x)
