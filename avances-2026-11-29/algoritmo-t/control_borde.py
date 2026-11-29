"""Control del Lema 28 cerca del umbral: demandas altas (e chico)."""
import random, sys, time
from math import comb, isqrt
from algT import algoritmo_T
from crit import primera_ronda, hipotesis_N
random.seed(int(sys.argv[1]))
t0=time.time(); borde=0; fallas=0; hip=0; fallasT=0
while time.time()-t0 < 150:
    k=random.randint(4,50); g=random.randint(1,8); h=random.randint(0,min(10,k-2))
    Z=sorted(random.sample(range(1,k),h)); J=random.randint(2,min(9,k-1))
    filas=sorted([k]*g+[x for x in range(k-1,0,-1) if x not in set(Z)],reverse=True)
    area=sum(filas)
    top=max(J+1,area//(J+1)+random.randint(0,area//(J+1)+1))
    E=sorted(random.sample(range(1,top+1),J),reverse=True)
    e=area-2*E[0]-sum(E[1:])
    if e<0 or hipotesis_N(k,g,Z,E,filas): continue
    hip+=1
    r=primera_ronda(k,g,Z,E); q1,W1=r['q1'],r['W1']
    resto=E[0]-1-(k if (q1>=1 and r['d1']==0) else 0)
    Bpp=min(k//2,isqrt(max(resto,0)))+comb(q1,2)+q1*(h+J-q1+1)+W1-1
    T = algoritmo_T(k,g,Z,E) is not None
    fallasT += not T
    if q1>=1 and 0<=e-Bpp<=3:
        borde+=1
        if not T: fallas+=1; print("FALLA",k,g,Z,E,e,Bpp)
print(f"datos con (N1)-(N3)={hip} fallas de T={fallasT} con (B'') a distancia <=3 del umbral={borde} fallas ahí={fallas}")
