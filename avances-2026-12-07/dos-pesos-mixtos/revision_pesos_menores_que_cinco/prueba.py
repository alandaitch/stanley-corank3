# Control independiente de PMQC1, Python 3.10 sin dependencias
from collections import defaultdict
from pathlib import Path
from itertools import combinations as combos, combinations_with_replacement as multis, product
from math import gcd
from fractions import Fraction

path=Path('piezas_pesos_menores_que_cinco.txt')
familias=defaultdict(list)
numero=area=cil=0
for ln in path.read_text().splitlines():
    t,g,c,*rest=ln.split()
    t,g=map(int,(t,g))
    altura=5 if g else t
    D=8 if g else t+3
    cilindro=c=='C'
    if cilindro:
        cil+=1
        periodo,*columnas=map(int,rest)
        H=5*periodo
        assert all(0<=n<2**periodo for n in columnas)
        assert len(columnas) in (6,11) and t==1 and g
        anchos=[1]+[5]*(len(columnas)//5)
        marcas={(x,y) for x,n in enumerate(reversed(columnas)) for y in range(H) if (n>>(y%periodo))&1}
    else:
        anchos=list(map(int,c))
        assert (sorted(anchos) in ([t,5],[t,5,5]) if g else anchos==[5,5])
        filas=[int(m,16) for m in rest]
        assert all(0<=n<2**sum(anchos) for n in filas)
        marcas={(x,y) for y,n in enumerate(filas) for x in range(sum(anchos)) if (n>>x)&1}
        H=len(filas)
    assert H and H%altura==0
    W=sum(anchos)
    numero+=1
    area+=W*H
    if cilindro:
        marcas|={(x,y+H*j) for x,y in marcas for j in range(1,1+(D+H-1)//H)}
    else:
        marcas|={(sum(anchos[:i+1])-1,H+altura-1) for i in range(len(anchos))}
    if g:
        marcas|={(W+g-1,y) for y in range(4,H+D+5,5)}
    q=[0]*(D+1)
    def distancia(x,y):
        return min(i+j-x-y for i,j in marcas if i>=x and j>=y)
    for x in range(W):
        for y in range(H):
            q[distancia(x,y)]+=1
    assert q[:t]==[q[0]*(i+1) for i in range(t)]
    if not cilindro:
        assert [distancia(x,0) for x in range(W)]==[altura-1+i for l in anchos for i in reversed(range(l))]
    for l in anchos:
        for i,j in product(range(altura),range(l)):
            q[i+j]-=H//altura
    assert sum(q)==0
    familias[t,g].append(q[:1]+q[t:D])
print(numero,'piezas,',cil,'cilíndricas,',area,'celdas')
assert numero==106 and area==28365 and len(familias)==15

def det(M):
    m=[list(map(Fraction,r)) for r in M]
    z=Fraction(1)
    for j in range(len(M)):
        p=next((i for i in range(j,len(M)) if m[i][j]),None)
        if p is None:return 0
        if j!=p:
            m[j],m[p]=m[p],m[j]
            z=-z
        z*=m[j][j]
        for k in range(j+1,len(M)):
            r=m[k][j]/m[j][j]
            m[k]=[a-r*b for a,b in zip(m[k],m[j])]
    assert z.denominator==1
    return z.numerator

for (t,g),r in sorted(familias.items()):
    d=len(r[0])
    c=gcd(*(det(M) for M in combos(r,d)))
    assert c>0 and (g or c==1)
    # Dependencias positivas por cofactores de subconjuntos
    rec=set()
    for size in range(d+1,1,-1):
        for idx in combos(range(len(r)),size):
            if rec.issuperset(idx):continue
            for cols in combos(range(d),size-1):
                coeffs=[(-1)**i*det([[r[p][j] for j in cols] for p in idx if p!=k]) for i,k in enumerate(idx)]
                if not all(z*coeffs[0]>0 for z in coeffs):continue
                if all(sum(z*r[p][j] for z,p in zip(coeffs,idx))==0 for j in range(d)):
                    rec.update(idx)
                    break
    assert len(rec)==len(r), (t,g,rec)
    print('Familia',t,g,'dimensión',d,'índice',c,'cambios con relación positiva',len(rec))
cnt=[0,0]
for b in multis(range(1,11),6):
    if b[0]>=5 or b[-3]<6 or sum(n%5!=0 for n in b)<3:continue
    a=any(sum(s)>=10 and sum(s)%5==0 and s[0]<5 for l in range(1,7) for s in combos(b,l))
    cnt[int(not a)]+=1
    if not a: assert sum(n%5==0 for n in b)>=2
assert cnt==[2478,116]
print('Listas',sum(cnt),'opciones',cnt)

def alturas(s,n):
    y=n%s
    x=(n-(s+1)*y)//s
    assert x>=0
    return [s]*x+[s+1]*y
def bloque(a,b):
    H=b+a
    if a==3:
        T=H+15
        W=11
        m={(3,3),(6,5),(11,3),(11,H)}
        y=5
        for h in alturas(3,H-y):
            y+=h
            m.add((4,y))
        for x,s in [(3,5),(6,5),(11,3)]:
            m.update((x,y) for y in range(H+s,T+1,s))
    else:
        T=H+36
        W=14
        m={(5,4),(9,5),(14,4),(14,H)}
        y=5
        for h in [4]+alturas(4,T-y-4):
            y+=h
            m.update([(4,y),(8,y)])
        for y in range(H,T,6):
            m.update([(12,y+4),(14,y+6)])
    return W,T,m

def control_alto(a,b):
    W,T,m=bloque(a,b)
    m|={(x,y+i*T) for x,y in m for i in [1,2]}
    q=[0]*(b+4)
    # Barrido horizontal, mínimo de sumas de coordenadas en cada ortante
    futura=[10**8]*(W+2)
    for y in range(3*T,0,-1):
        for x in range(W,0,-1):
            futura[x]=min(futura[x],futura[x+1],x+y if (x,y) in m else 10**8)
            q[futura[x]-x-y]+=1
    assert q[:a]==[q[0]*(i+1) for i in range(a)]
    for s,z in [(5,6),(a,-3)]:
        for i,j in product(range(s),range(b)):q[i+j]-=z
    assert not any(q[a+4:])
    return W*3*T
print('Celdas en piezas altas',sum(control_alto(a,b) for a,b in product([3,4],range(8,201))))
