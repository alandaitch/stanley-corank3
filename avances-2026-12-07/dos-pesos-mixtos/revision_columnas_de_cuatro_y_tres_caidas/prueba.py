"""Control independiente de Columnas de cuatro y tres caídas."""
from functools import lru_cache
from itertools import product
from pathlib import Path
from sys import argv

def hist(filas):
    return tuple(sum(f.count(str(i)) for f in filas) for i in range(4))

# Retener las marcas y calcular las distancias por inspección de
# todas las posibles marcas a distancia menor o igual que tres.
def validar(filas,exacto=True):
    assert all(filas[i-1] and len(filas[i-1])<=len(filas[i]) for i in range(1,len(filas)))
    halladas=[]
    for i,f in enumerate(filas):
        nueva=''
        for j,z in enumerate(f):
            edad=next(d for d in range(4) if any(a<=i and j+d-a<len(filas[i-a])
                         and filas[i-a][j+d-a]=='0' for a in range(d+1)))
            assert edad<=int(z)
            nueva+=str(edad)
        if exacto:assert f==nueva
        halladas.append(nueva)
    return hist(halladas)

archivo=Path(argv[1]) if len(argv)>1 else Path(__file__).resolve().parents[1]/'COLUMNAS_DE_CUATRO_Y_TRES_CAIDAS.md'
patrones={}
for renglon in archivo.read_text(encoding='utf-8').splitlines():
    if len(renglon)<2 or renglon[:1] not in 'abcdefghi' or renglon[1:3]!=' (':continue
    nombre,variacion,*filas=renglon.split()
    assert len(filas)==24 and all(len(f)==6 for f in filas)
    assert nombre not in patrones
    patrones[nombre]=filas
    v=validar(filas)
    assert tuple(c-36 for c in v[1:])==tuple(map(int,variacion[1:-1].split(',')))
    assert max(filas[0])<='1'
    assert all(int(f[0])>=i%4-1 and int(f[-1])<=i%4+1 for i,f in enumerate(filas))
    print(nombre,*v)
assert len(patrones)==9
siete="1010210 2121101 1021012 2110110 1021101 2121012 1010110 2121101 1010212 2121210 1010101 2121212".split()
assert validar(siete)==(21,42,21,0)
assert '0' not in siete[-1] and all(z[0]!='0' for z in siete)

@lru_cache(None)
def banda(w,p):
    assert w>=7*len(p)-1
    filas=[str(i%4).join(patrones[c][i] for c in p).ljust(w,str(i%4)) for i in range(24)]
    return validar(filas)

monedas=[('bgghdd','gfhadd'),('eeefaddi','eeecfadi'),('begghdd','cfhhdddd')]
for j,dupla in enumerate(monedas):
    for signo,p in enumerate(dupla):
        assert len(p)<=8
        w=7*len(p)-1
        assert banda(w,p)[1:]==tuple(6*w+(1-2*signo)*(i==j) for i in range(3))

for a,b in product(patrones, repeat=2):
    ed=banda(13,a+b)
    assert ed==tuple(i+j+6 for i,j in zip(banda(6,a),banda(6,b)))
    validar(patrones[a]+patrones[b])
print("Contactos dobles",2*len(patrones)**2)

# Recuentos exactos por compresión de bandas consecutivas iguales.
def familia(K,q):
    # Recta de q cuádruples, K unitarios libres.
    n=4*q+K
    r=n-3
    W=n-5
    B=4*q-5
    def h(d):
        def z(e):return (e+2)*(e+1)//2 if e>=0 else 0
        return z(d)-z(d-K)-q*K*z(d-n+5)-K*(K-1)//2*z(d-n+2)+q*K*z(d-n+4)
    obj=[h(r-i)-(h(r-i+1) if i else 0) for i in range(4)]
    H=h(r-3)
    assert H-h(r-4)==K and H==W*K-K*(K-1)//2
    assert obj[1:]==[q*K-K]*3
    assert q*K>=10**6*K
    # Zona irregular. El resto del tablero consiste en N bandas de ancho K.
    N,resto=divmod(B,24)
    a=[resto+K-x for x in range(K)]
    filas=[['0']*sum(t>y for t in a) for y in range(a[0])]
    x=K*(K-2)
    for j in reversed(range(a[0]//24)):
        w=len(filas[24*j+23])
        if w<6:continue
        if x>=48*w:
            x-=48*w
        else:
            for y in range(24*j,24*j+24):
                filas[y][:w]=[str(3-y%4)]*w
    m=x//(48*K)
    area_arriba=validar([''.join(f) for f in filas[::-1]],False)
    # Las m bandas siguientes son marcas. Quedan N-m para el fondo.
    fondo=6*K*(N-m)
    previo=[c+fondo+(i==0)*24*K*m for i,c in enumerate(area_arriba)]
    assert sum(previo)==H
    corr=''
    for i in range(1,4):
        t=obj[i]-previo[i]
        assert abs(t)<=428*K
        corr+=monedas[i-1][int(t<0)]*abs(t)
    largo=(K-3)//7 if K>=10 else 1
    assert 16*largo>=K
    usadas=(len(corr)+largo-1)//largo
    assert usadas<=N-m
    final=previo[:]
    for j in range(0,len(corr),largo):
        p=corr[j:j+largo]
        for i,c in enumerate(banda(K,p)):final[i]+=c-6*K
    assert final==obj
    return H,usadas,len(corr)
total=[0,0,0]
for K in range(6,121):
    v=familia(K,10**6+K%6)
    for i,t in enumerate(v):total[i]+=t
    if K in (6,7,8,9,10,45,120):print("K",K,*v)
print("Totales 115 geometrías",*total)
