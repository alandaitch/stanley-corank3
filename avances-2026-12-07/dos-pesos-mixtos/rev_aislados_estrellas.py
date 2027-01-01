"""Codex (OpenAI), IA. Ningún humano revisó este texto.
Verificación independiente de AISLADOS_ESTRELLAS, sin dependencias externas.
"""
from functools import cache
from itertools import product
from collections import Counter

@cache
def palabras(p, r, j, reserva=""):
    b = p-j-(reserva=="B")
    c = r-j-(reserva=="C")
    if min(b,c,j)<0:
        return ()
    piezas = "X"*j+"B"*(b%2)+"L"*(b//2)+"C"*(c%2)+"S"*(c//2)
    def repartir(resto, prefijo):
        if not resto:
            yield prefijo
        for n, a in enumerate(resto):
            if n==0 or resto[n-1]!=a:
                yield from repartir(resto[:n]+resto[n+1:],prefijo+a)
    return tuple(repartir(piezas,reserva))

@cache
def cortes(w, abiertos):
    n = d = 0
    puntos = [(n,d)]
    if abiertos:
        w=w.replace("L","BB").replace("S","CC")
    for a in w:
        n+=1+(a not in "BC")
        d+=2*(a=="L")+(a in "BX")
        puntos.append((n,d))
    return tuple(puntos)

@cache
def compatible(origen, destino, signo):
    p=set(cortes(destino,False))
    return all((n,d) in p or (n+signo,d) in p or (n,d+signo) in p or (n+signo,d+signo) in p
               for n,d in cortes(origen,True))

def contacto(w,marca=None):
    if "X" not in w or "C" not in w:
        return True
    i=w.index("C")
    return ((i!=marca and i>0 and w[i-1]=="X") or
            (i+1!=marca and i+1<len(w) and w[i+1]=="X"))

@cache
def entrada(p,r,w,larga):
    m=min(p,r)
    res=[]
    if not larga:
        for k in range(m+int(r==1<p)):
            opt=palabras(p-1,r,k)
            for v in opt:
                if contacto(v) and compatible(v,w,1):
                    res.append(v)
                    break
            else:
                excepciones={"CLC":"CBC","CLCL":"CBCL","CLCS":"CBCS"}
                if k==0 and w in excepciones and compatible(excepciones[w],w,1):
                    res.append(excepciones[w]+"!")
                else:
                    return ()
    else:
        for j,Z in product((m,m+1),("XX","LS")):
            def buscar():
                for v in palabras(p+1,r+2,j):
                    if not compatible(v,w+Z,1):
                        continue
                    for marca,(n,d) in enumerate(cortes(v,False)):
                        if d==p and n in (p+r,p+r-1) and contacto(v,marca):
                            return v[:marca]+"|"+v[marca:]
            t=buscar()
            if t is None:
                return ()
            res.append(t)
    return tuple(res)

def entre(u,v,i,j,direccion):
    if i==j:
        return compatible(u,v,1) and compatible(u,v,-1)
    if max(i,j)<2:
        return compatible(u,v,1) and compatible(u,v,-1)
    return compatible(u,v,direccion if i<j else -direccion)

@cache
def listas(p,r,marca,E,direccion):
    def recorrer(pref):
        j=len(pref)
        if j>E:
            yield pref
            return
        for v in palabras(p,r,j,marca):
            if not entre(v,v,j,j,direccion):
                continue
            if all(entre(u,v,i,j,direccion) and entre(v,u,j,i,direccion) for i,u in enumerate(pref)):
                yield from recorrer(pref+(v,))
    return tuple(recorrer(()))

@cache
def prefijos(p,r,indices,larga):
    abanicos=[]
    for j in indices:
        abanicos.append([w for w in palabras(p,r,j) if entrada(p,r,w,larga)])
    return tuple(words for words in product(*abanicos) if
                 all(compatible(w,v,-1) for i,w in enumerate(words) for v in words[i:]))

def verificar_prefijo():
    total=Counter()
    print("p r U e* rama i j signo_pedido signo_elegido Y A D entradas_de_Y")
    for p,r in product(range(1,6),repeat=2):
        m=min(p,r)
        if m>3 or abs(p-r)>2:
            continue
        for U in ("B","C"):
            cota=min(p-(U=="B"),r-(U=="C"))
            especial=U=="C" and r==2 and p>=2
            ind=tuple(range((p if U=="B" else r)%2,m+1,2))
            for e in range(cota+1):
                E=min(cota,max(1,e))
                D={}
                for v in listas(p,r,U,E,1):
                    D.setdefault(v[e],v)
                A=[v for v in listas(p,r,U,E,-1) if v[e] in D]
                assert A,(p,r,U,e)
                for larga in (False,True):
                    if larga and m<2:
                        continue
                    clase=("larga" if larga else "corta")+("_esp" if especial else "_gen")
                    for j in ind:
                        if especial and larga and j==0:
                            continue
                        ys=(0,) if especial and j==0 else ind
                        pre=prefijos(p,r,ys,larga)
                        assert pre,(p,r,U,e,larga,j)
                        for i in range(E+1):
                            if especial:
                                solicitados=(-1,1) if j==2 else (-1,)
                            elif max(i,j)<=1:
                                solicitados=(-1,1)
                            else:
                                solicitados=((j>i)-(j<i),)
                            for requer in solicitados:
                                for y,a,s in product(pre,A,(requer,) if requer else (-1,1)):
                                    if compatible(y[ys.index(j)],a[i],s):
                                        print(p,r,U,e,clase,i,j,requer,s,",".join(y),",".join(a),
                                              ",".join(D[a[e]]),";".join(",".join(entrada(p,r,v,larga)) for v in y))
                                        total[clase]+=1
                                        break
                                else:
                                    raise AssertionError((p,r,U,e,clase,i,j,requer))
    print("Prefijo",sorted(total.items()),"total",sum(total.values()))
    assert total=={"corta_gen":386,"corta_esp":36,"larga_gen":342,"larga_esp":24}

def verificar_sufijo():
    casos={
        2:(("CLC","CBX"),("CCL","CXB"),"SL","CXLCX",
           (("XXSB","CXXX"),("XXSB","XXXC"),("XXSB","XXCX"))),
        3:(("CLBC","CLX"),("CLCB","CLX"),"SBL","CLXXCB",
           (("XXLS","XXXCB"),("XXLS","XXXCB"),("XXSL","XXXCB"))),
        4:(("CLCL","CLXB"),("CCLL","CXLB"),"SLL","CXLLCX",
           (("XXLSB","CXLXX"),("XXLSB","XXLXC"),("XXLSB","XXXCL"))),
    }
    for p,(A,D,N,W,datos) in casos.items():
        for F in (A,D):
            for j,w in enumerate(F):
                assert w in palabras(p,2,j,"C")
            for x,y,s in product(F,F,(-1,1)):
                assert compatible(x,y,s),(p,x,y,s)
        assert N in palabras(p,2,0)
        assert W in palabras(p+2,4,2,"C")
        for x in A:
            t=entrada(p,2,x,True)
            assert t,(p,x)
            print("Entrada larga",p,x,*t)
        pruebas=([(x,N) for x in D]+[(x,D[1]) for x in A]+
                 [(D[1],x) for x in (*D,N)]+
                 [(x+z,W) for x,z in product(A,("LS","XX"))]+
                 [(W,y+z) for y,z in product((*D,N),("SL","XX"))])
        assert len(pruebas)==17
        for x,y in pruebas:
            assert compatible(x,y,-1),(p,x,y)
        for objetivo,par in zip((W,D[1]+"XX",D[1]+"SL"),datos):
            for j,v in enumerate(par,2):
                assert v in palabras(p+1,4,j) and contacto(v) and compatible(v,objetivo,1),(p,v,objetivo)
        print("Sufijo",p,"17 comparaciones, 6 entradas y familias internas válidas")
    for x,y in (("XX","XX"),("XX","SL"),("LS","XX"),("SL","SL")):
        assert compatible(x,y,-1)
    print("Control completo sin fallos.")

if __name__=="__main__":
    print("Codex (OpenAI), IA. Ningún humano revisó este texto.")
    verificar_prefijo()
    verificar_sufijo()
