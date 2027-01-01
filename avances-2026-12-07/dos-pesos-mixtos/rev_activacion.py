"""Control independiente de los cortes en el orden invertido de la derecha."""
from itertools import product
from collections import Counter
nU=("XU","BCU","YC","ZB")
nV=("XV","BCV","yC","zB")
antes=("X","BC")
A="CCYB"
D="CCYy"
P0=("XYC","BCYC")
P1=("XYCV","BCYCV","BCYz")
masas={"X":"BC","Y":"UB","Z":"UC","y":"VB","z":"VC","L":"BB","S":"CC"}
def cortes(p):
    r=[""]
    for b in p:r.append(r[-1]+masas.get(b,b))
    return r
def ok(p,q,w):
    ord='CBUVW'
    if not len(q): return False
    delta = [q.count(v)-p.count(v) for v in ord]
    return all(0<=sum(delta[j:])<=int(ord.index(w)>=j) for j in range(5))
cantidad=Counter()
def verificar(nombre,origen,destino,w,nueva=''):
    for p,q in product(origen,destino):
        vie=cortes(p)
        nue=cortes(q)
        assert Counter(vie[-1]+nueva)==Counter(nue[-1])
        for l in vie:
            assert any(ok(l,l2,w) or not(l or l2) for l2 in nue),(nombre,p,q,w,l)
        cantidad[nombre]+=1
def concat(o,d): return tuple(a+b for a,b in product(o,d))
verificar("Entrada",("SL","CCL","SBB","CCBB"),(A,),"U","U")
verificar("Doble",(A,),(D,),"V","V")
verificar("Doble",(D,),(D,),"W")
for pred,v in ((A,False),(D,True)):
    if not v:
        verificar("Sin segundo",(pred,),concat(nU[:2]+nU[3:],antes)+P0,"W")
    libres=concat(nU[:2]+nU[3:],nV[:2]+nV[3:]+("Cy",))
    verificar("Ambos",(pred,),libres+P1,"W" if v else "V","" if v else "V")
verificar("Normalizar",P0,concat(nU,antes),"W")
verificar("Normalizar",P0,concat(nU,nV),"V","V")
verificar("Normalizar",P1,concat(nU,nV),"W")
verificar("Despues de Cy",concat(nU,("Cy",)),concat(nU,nV[:2]+nV[3:]+("Cy",)),"W")
print(cantidad,sum(cantidad.values()))
