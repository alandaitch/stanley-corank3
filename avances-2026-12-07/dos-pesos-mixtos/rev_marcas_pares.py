"""Codex (OpenAI), IA. Ningún humano revisó este texto.
Revisión independiente de las tablas de MARCAS_PARES, sin datos externos.
"""
from collections import Counter
from itertools import product

def exigir(cond,info):
    if not cond:
        raise ValueError(info)

def letras(w):
    return w.replace("L","BB").replace("S","CC").replace("X","BC")

def inventario(w,b,c,s,res=""):
    exigir((letras(w).count("B"),letras(w).count("C"),w.count("X"))==(b,c,s),(w,b,c,s))
    if res=="C": exigir(w[0]=="C",w)
    if res=="B": exigir(w[-1]=="B",w)
    exigir(w.count("L")==(b-s-(res=="B"))//2,w)
    exigir(w.count("S")==(c-s-(res=="C"))//2,w)

def contacto(w):
    return "C" not in w or "X" not in w or "CX" in w or "XC" in w

def lista(w,abierta):
    if abierta:
        w=w.replace("L","BB").replace("S","CC")
    return [(len(letras(w[:i])),letras(w[:i]).count("B")) for i in range(len(w)+1)]

npruebas=Counter()
def paso(v,w,signos="+-"):
    for s in signos:
        delta={0,1} if s=="+" else {0,-1}
        izq,der=lista(v,True),lista(w,False)
        test=[]
        for n,d in izq:
            for j,(m,e) in enumerate(der):
                if m-n in delta and e-d in delta:
                    test.append(j)
                    break
            else:
                raise ValueError((v,w,s,n,d))
        npruebas[seccion]+=1
        print(seccion,v,s,w,"".join(str(i) for i in test))

def entrada(v,w,b,c,k):
    inventario(v,b-1,c,k)
    exigir((letras(w).count("B"),letras(w).count("C"))==(b,c),w)
    exigir(contacto(v),v)
    paso(v,w,"+")

def familia(L,b,c,res,signo):
    for j,w in enumerate(L):
        inventario(w,b,c,j,res)
    for i,j in product(range(3),repeat=2):
        if i==j or max(i,j)<=1: signos="+-"
        elif i<j: signos=signo
        else: signos="-" if signo=="+" else "+"
        paso(L[i],L[j],signos)

print("Codex (OpenAI), IA. Ningún humano revisó este texto.")
print("Grupo, origen, signo, destino, índices testigos incluidos extremos.")
seccion="B_ext"
F=("SBLB","CXLB","XXBB")
G=("BSLB","XCLB","XXBB")
familia(F,4,2,"B","+")
familia(G,4,2,"B","-")
for v in ("SLL","XXL","CCLL","CXBL"):
    for i,w in enumerate(F):
        paso(v,w,"+" if i==2 else "+-")
for Z,w in product(("SL","XX"),F):
    paso("CXLCXL",Z+w,"-")
paso("CXLCX","XXXX","+")

seccion="C_ext"
A=("CCLS","CXBS","CCXX")
D=("CSCL","CSXB","CCXX")
Y,V="CXSB","CXSLCX"
familia(A,2,4,"C","-")
familia(D,2,4,"C","+")
inventario(Y,2,4,1,"C")
inventario(V,4,6,2,"C")
for i in (0,1):
    paso(A[i],Y,"-")
    paso(Y,D[i],"-")
    for Z in ("LS","XX"):
        paso(A[i]+Z,V,"-")
    for Z in ("SL","XX"):
        paso(V,D[i]+Z,"-")

seccion="C_ent"
for w,pal in {"CCLS":("SBS","SXC"),"CXBS":("SBS","XCS"),"CCXX":("SSB","SXC"),
              "CSCL":("SSB","SCX"),"CSXB":("SSB","SXC")}.items():
    for k,v in enumerate(pal):
        entrada(v,w,2,4,k)
inventario("SXX",2,4,2)
for w in A:
    paso("SXX",w,"+")
for w in ("LS","XX","SL"):
    for k,v in enumerate(("SB","CX") if w=="SL" else ("BS","XC")):
        entrada(v,w,2,2,k)
for w,Z in product(D,("XX","SL")):
    if w==D[0]:
        palabras=("SSXXB","SCXXX")
    else:
        palabras=("SXXSB","SXXXC" if Z=="XX" else "SXXCX")
    for j,v in enumerate(palabras,2):
        entrada(v,w+Z,4,6,j)

seccion="C_salida"
tabla=[("CSCL","+-","+"),("CSXB","+-","+-"),("CCXX","-","+-"),("CXSB","-","+-")]
for v,a,b in tabla:
    paso(v,"SSL",a)
    paso(v,"SXX",b)
    for F0 in ("SBB","CXB"):
        paso(v,"S"+F0,"-")
for z,u in product(("SL","XX"),("SL","XX","SBB","CXB")):
    paso(V,"S"+z+u,"-")
paso(V,"SXXXX","+")

seccion="ordinarios"
for v in ("SL","LS","XX","L","S"):
    paso(v,v)
for v in ("SL","LS"):
    paso(v,"XX","+" if v=="SL" else "-")
    paso("XX",v,"-" if v=="SL" else "+")

seccion="base_igual"
A0=("CLC","CBX")
D0=("CCL","CXB")
E=("SBB","CXB")
W="CXLCX"
for T in (A0,D0,E):
    for i,t in enumerate(T):
        inventario(t,2,2,i,"B" if T==E else "C")
    for u,v in product(T,T):
        paso(u,v)
inventario(W,4,4,2,"C")
for t in A0:
    paso(t,D0[1],"-")
    paso("XX",t,"+")
for t in D0:
    paso(D0[1],t,"-")
    paso(t,"SL")
    paso(t,"XX","+")
for t,z in product(A0,("LS","XX")):
    paso(t+z,W,"-")
for t,z in product(D0,("SL","XX")):
    paso(W,t+z,"-")
for t,z in product((*D0,"SL","XX"),E):
    paso(t,z)
for t,z in product(("SL","XX"),("SL","XX",*E)):
    paso(W,t+z,"-")
for t in ("SL","XX"):
    paso(W,t+"XX","+")
for t,k in product(D0,(0,1)):
    entrada("SB" if not k else ("CX" if t=="CCL" else "XC"),t,2,2,k)
for t,z in product(D0,("SL","XX")):
    if t=="CCL": opts=("SXXB","CXXX")
    else: opts=("XXSB","XXCX" if z=="SL" else "XXXC")
    for k,v in enumerate(opts,2): entrada(v,t+z,4,4,k)
print("Totales",sorted(npruebas.items()),"suma",sum(npruebas.values()))
