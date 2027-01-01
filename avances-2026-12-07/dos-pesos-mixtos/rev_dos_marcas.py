from itertools import product
from collections import Counter
def cortes(word,abre=False):
    if abre:word=word.replace("S","CC").replace("L","BB")
    z=[(0,0)]
    for ch in word:
        i,j=z[-1]
        z.append((i+int(ch in "LSX")+1,j+"CSBXL".index(ch)//2))
    return z
def ok(w,v,s,clase):
    pre=cortes(w,True)
    post=cortes(v,False)
    for x,y in pre:
        if not any((a-x) in (0,s) and (b-y) in (0,s) for a,b in post):
            print("Fallo",clase,w,v,s,x,y)
            break
    cuentas[clase]+=1
cuentas=Counter()
D=("CCL","CXB")
F=("SBB","CXB")
A=("CLC","CBX")
Z=("SL","XX")
U=("LS","XX")
W="CXLCX"
ambos=(1,-1)
for T in (A,D,F):
    for w,v,s in product(T,T,ambos):ok(w,v,s,"Internas")
for a,u,d,z in product(A,U,D,Z):
    pass
for a in A:ok(a,D[1],-1,"Cambio")
for a,u in product(A,U):ok(a+u,W,-1,"Cambio")
for d,z in product(D,Z):ok(W,d+z,-1,"Cambio")
for z,z2,s in product(Z,Z,ambos):
    if z==z2 or (z=="SL" and s==1) or (z=="XX" and s==-1):
        ok(z,z2,s,"Ordinarios")
        ok(z[::-1],z2[::-1],-s,"Ordinarios")
for w,v,s in product(Z+D,F,ambos): ok(w,v,s,"Enlaces")
for d in D:
    for s in ambos:ok(d,"SL",s,"Enlaces")
    ok(d,"XX",1,"Enlaces")
for z in Z:
    for z2 in Z:ok(W,z+z2,-1,"Enlaces")
    ok(W,z+"XX",1,"Enlaces")
    for f in F:ok(W,z+f,-1,"Enlaces")
for arriba,abajos in zip(D,(("SB","CX"),("SB","XC"))):
    for abajo in abajos:ok(abajo,arriba,1,"Entrada corta")
for arriba,abajos in zip((D[0]+"XX",D[0]+"SL",D[1]+"XX",D[1]+"SL"),(("SXXB","CXXX"),("SXXB","CXXX"),("XXSB","XXXC"),("XXSB","XXCX"))):
    for abajo in abajos:ok(abajo,arriba,1,"Entrada posterior")
for a in A:ok("XX",a,1,"Entrada A")
for x in U:
    for ab in ("BS","XC"):ok(ab,x,1,"Entrada A")
for ab in ("SB","CX"):ok(ab,"SL",1,"Entrada A")
print(cuentas,cuentas.total())
