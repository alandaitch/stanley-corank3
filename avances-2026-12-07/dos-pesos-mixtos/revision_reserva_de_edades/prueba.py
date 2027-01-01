"""Control independiente de Reserva de edades. Python 3.9+, sin paquetes."""
from itertools import product
from math import isqrt

dd = [
"210210 101101 211012 210110 101101 212212 210210 101101 212212 210210 101101 212212",
"210210 101101 211012 210110 101101 211012 210110 101101 212212 210210 101101 212212",
"210210 101101 211012 210110 101101 211012 210110 101101 211012 210110 101101 212212",
"210210 101101 211012 210110 101101 211012 210110 101221 211032 210110 101101 212212",
"210210 101101 211012 210110 101101 211012 210110 321101 432212 210210 101101 212212",
"210210 101101 211012 210110 101101 211012 210110 101210 211021 210110 101101 212212",
]
d7 = "1010210 2121101 1021012 2110110 1021101 2121012 1010110 2121101 1010212 2121210 1010101 2121212"
mu = "101010101010 212121212121 323232323210 103210210321 212101321210 323212210321 321023321210 102121032321 213232110210 322103221321 210212102210 321323213321"
tc = "10101010 21212121 32210210 21021021 10110110 21221221 10101010 21212121"
td = "0000000000 0011100000 0022210000 1121021000 2221002100 2102100210 2100211210 0210022210 0021121000 0002221000"

def rect(s):
    return tuple(s.split()[::-1])

def tr(a):
    return tuple(map(''.join,zip(*a)))

def hcat(*args):
    assert len(set(map(len,args))) == 1
    return tuple(map(''.join,zip(*args)))

def verify(a):
    # Comparación con el mínimo de distancias a todos los ceros accesibles.
    m = [(x,y) for y,row in enumerate(a) for x,v in enumerate(row) if v == '0']
    for y,row in enumerate(a):
        assert len(row) == len(a[0])
        for x,val in enumerate(row):
            assert int(val)==min(u+v-x-y for u,v in m if u>=x and v>=y)
    vals=''.join(a)
    return tuple(vals.count(str(i)) for i in range(5))

def protected(a):
    for b in (a,tr(a)):
        assert '0' not in b[0] and max(b[-1])<='2'

for s,goal in zip(["10 21","210 321","210 101 212"],[(1,2,1,0,0),(1,2,2,1,0),(2,4,3,0,0)]):
    assert verify(rect(s))==goal
    protected(rect(s))

opts = [hcat(rect(s),rect(dd[1])) for s in dd]+[rect(mu)]
for a,goal in zip(opts,[(0,0,0,-4),(0,0,0,0),(0,0,0,4),(0,1,0,2),
                        (1,2,0,0),(0,0,1,4),(0,26,0,0)]):
    t,j,c,k,g=verify(a)
    assert (g,k,2*t-j,4*t-144+2*k)==goal
    protected(a)
for s,goal in zip((tc,td,"10 21","10","0"),
                  [(1,19,10),(0,24,-1),(0,1,1),(0,0,1),(0,0,0)]):
    p=rect(s)
    a=tuple(r.ljust(12,'0') for r in p)+('0'*12,)*(12-len(p))
    t,j,c,k,g=verify(a)
    assert (k,c,j-c)==goal and not g
    assert max(p[-1])<='1' and max(tr(p)[-1])<='1'
print("Piezas pequeñas 3, reserva A 7, reserva B 5")

def build(n,typ):
    if typ<=3: return tuple(str(typ-1-y%typ)*n for y in range(12))
    if n==1 or typ==4 and n in (3,5): return None
    pair=rect("10 21")*6 if typ==4 else tr(rect("210 321"))*4
    lead=rect(d7 if typ==4 else "210 321")
    if typ==5: lead*=6
    return hcat(*([lead]*(n%2)+[pair]*((n-len(lead[0])*(n%2))//2)))

blocks=[]
for w in range(1,18):
    for typ in range(1,6):
        a=build(w,typ)
        if a is None: continue
        t,j,c,k,g=verify(a)
        u,b,d,e,f=[(1,0,0,0,1),(1,1,0,0,2),(1,1,1,0,3),(1,2,1,0,4),(1,2,2,1,6)][typ-1]
        assert (t*f,j*f,c*f,k*f,g)==(12*w*u,12*w*b,12*w*d,12*w*e,0)
        if typ>=4: protected(a)
        if w<=12: blocks.append((typ,"V",a))
        if w>=6: blocks.append((typ,"H",tr(a)))
print("Bloques",len(blocks))

# Bordes contiguos. Se admiten todos los desplazamientos compatibles.
# H = barra horizontal en resto, V = barra vertical en banda.
count=0
for (t,o,a),(s,p,b) in product(blocks,repeat=2):
    if s<t: continue
    for dr in ("H","V"):
        u,v=(a,b) if dr=="V" else (tr(a),tr(b))
        for off in range(1-len(v[0]),len(u[0])):
            if t==s==3 and p==o and o!=dr and off%12: continue
            for i,val in enumerate(u[-1]):
                j=i-off
                if 0<=j<len(v[0]):
                    assert int(val)<=1+int(v[0][j])
                    count+=1
print("Comparaciones en bordes de bloques",count)
# Para la reserva A el marco sale hacia cualquier edad. La B también.
for typ,o,a in blocks:
    assert max(a[-1])<='2' and max(tr(a)[-1])<='2'
    if typ<=4:
        assert max(''.join(a))<='2'
# Revisión de los dos parámetros de A en una rejilla aritmética.
count=0
for delta,G,X,L,V,s,k,D,tau in product(range(7),range(6),range(-1,6),range(3),
                                        range(3),range(3),range(1,3),range(3),range(3)):
    F=X+L+s
    C=2*k+s+V+delta
    J=C+L+V+D-tau
    if F<0 or (F+J)%2: continue
    T=(F+J)//2
    H=T+J+C+k
    e=int(delta+G==1)
    q=(delta+G-e)%2
    p=(delta+G-e-3*q)//2
    A=H+G+p+3*q
    kp=k+p+2*q
    xi=4*T-A+2*kp
    assert 2*A==12*kp+X+4*L+6*s+8*V+3*(D-tau-G-q)+5*e
    assert 2*xi==3*X+4*L+2*s+D-tau-G-q-e
    count+=1
print("Verificaciones de (2)", count)
# La raíz y los extremos de la reserva se calculan con enteros.
count=0
for D in [10**5+i for i in range(2000)]+[10**a+d for a in range(6,90) for d in (-1,0,1)]:
    n=isqrt(10000*D-1)+1
    for j in range(6):
        M=(n-1)*(n+j-1)
        area=144*n*(n+j)
        assert 9000*D<=M<=20000*D and 0<=area-144*M<=100*D
        assert 52*(D+1000+25)+2*(24*M+50*D)+13*(10*D+4050)<=52*M
        assert 10000*D<=area//144<=20000*D and area<=3000000*D
        r=(area//144-D)//8
        assert r>=1200*D and -3*r+144*D<=-3000*D and 1224+6*D<=r
        count+=1
print("Pruebas de márgenes",count)
