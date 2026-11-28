"""Contrasta el puente de doce mediante filas de distancias y exponentes empaquetados."""
from functools import cache
from itertools import product

BASE = 49
ANCHURA_MAXIMA = 4


def empaqueta(a,b,c):
    return a+BASE*b+BASE**2*c


@cache
def posibilidades(w,izquierda,derecha):
    dp={(0,)*w:1}
    for fila in range(1,12):
        der=fila%derecha if derecha else 6
        izq=fila%izquierda if izquierda else 0
        nxt={}
        for estado,pol in dp.items():
            actuales=[((der,),0)]
            for superior in estado:
                extension=[]
                for prefijo,mono in actuales:
                    extension.append((prefijo+(0,),mono))
                    valor=1+min(superior,prefijo[-1])
                    if valor<=3:extension.append((prefijo+(valor,),mono+BASE**(valor-1)))
                actuales=extension
            for perfil,mono in actuales:
                if izq>1+perfil[-1]:continue
                clave=perfil[1:]
                nxt[clave]=nxt.get(clave,0) | (pol<<mono)
        dp=nxt
    casos=0
    for p in dp.values():casos|=p
    return casos


def resolver(n,necesita):
    total=sum(j*c for j,c in enumerate(n,1))
    assert total%12==0
    for w in range(1+min(total//12,ANCHURA_MAXIMA)):
        for izquierdo,derecho in product((0,3,4), repeat=2):
            if izquierdo and izquierdo==derecho:continue
            if not necesita<={izquierdo,derecho}:continue
            faltan=total//12-w
            for u in range(faltan+1):
                v=faltan-u
                if bool(u)!=bool(izquierdo) or bool(v)!=bool(derecho):continue
                libres=list(n)
                for j,c in ((izquierdo,u),(derecho,v)):
                    if c:libres[j-1]-=12*c//j
                if min(libres)<0:continue
                a,b,c,d=libres; h=empaqueta(b+c+d,c+d,d)
                if (posibilidades(w,izquierdo,derecho)>>h)&1:return True
    return False


if __name__=='__main__':
    tot=0
    for dato in product(range(12),range(6),range(12),range(9)):
        if sum(j*c for j,c in enumerate(dato,1))%12:continue
        necesita={j for j in (3,4) if dato[j-1]*j>=24}
        assert resolver(dato,necesita),dato
        tot+=1
    print('Perfiles de doce',tot,'autómatas',posibilidades.cache_info().currsize)
