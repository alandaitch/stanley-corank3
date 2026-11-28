"""Verificación por polinomios booleanos de fila, con tres contadores de distancias."""
from itertools import product


def partes(k):
    for d in range(k//4+1):
        for c in range((k-4*d)//3+1):
            for b in range((k-4*d-3*c)//2+1):
                yield k-4*d-3*c-2*b,b,c,d


def subsumas(cant):
    restos={0}
    for j,c in enumerate(cant,1):
        restos={a+b*j for a in restos for b in range(c+1)}
    return restos


def paso(superior, bits):
    fila=[]
    for x in range(len(superior)):
        anterior=fila[-1] if fila else 10
        marca=bits&(1<<x)
        fila.append(0 if marca else 1+min(superior[x],anterior))
    return tuple(fila)


def auditar(columnas,alturas):
    base=1+columnas*max(alturas)
    def codigo(x,y,z):return x+base*y+base*base*z
    capa={(0,)*columnas:1}
    perfiles=0;transiciones=0
    for altura in range(1,max(alturas)+1):
        if altura in alturas:
            alcanzables=0
            for permisos in capa.values():alcanzables |= permisos
            metas={0}
            for _ in range(columnas):
                metas={p+codigo(b+c+d,c+d,d) for p in metas for a,b,c,d in partes(altura)}
            for meta in metas:assert (alcanzables>>meta)&1
            perfiles+=len(metas)
        if altura==max(alturas):break
        siguiente={}
        for superior,pol in capa.items():
            for mascara in range(1<<columnas):
                nueva=paso(superior,mascara)
                if max(nueva)>3:continue
                monomio=codigo(*(nueva.count(k) for k in (1,2,3)))
                siguiente[nueva]=siguiente.get(nueva,0)|(pol<<monomio)
                transiciones+=1
        capa=siguiente
    return perfiles,transiciones


if __name__=='__main__':
    irreducibles=[]
    for k in range(1,39):
        comunes=set(range(1,k))
        for bloque in partes(k):comunes.intersection_update(subsumas(bloque))
        if not comunes:irreducibles.append(k)
    print('Alturas mínimas',irreducibles)
    for r in (2,3,4,5):
        print('Columnas',r,'perfiles y transiciones',auditar(r,irreducibles))
