"""Control de prefijos para MARCAS_PARES.md. Solo Python 3."""
from collections import Counter

signos = Counter()
fichas = dict(B="B", C="C", L="BB", S="CC", X="BC")


def leer(x):
    pref = [""]
    for a in x:
        pref.append(pref[-1]+fichas[a])
    return [(len(p),p.count("B")) for p in pref]


def paso(x,y,s=0):
    for v in ([s] if s else [-1,1]):
        for n,d in leer(x.replace("L","BB").replace("S","CC")):
            if not any(i-n in (0,v) and j-d in (0,v) for i,j in leer(y)):
                raise ValueError((x,y,v,n,d))
        signos[v] += 1


def contenido(x,b,c,j,u=""):
    if u=="B" and x.endswith("B"):
        x,b = x[:-1],b-1
    elif u=="C" and x.startswith("C"):
        x,c = x[1:],c-1
    elif u:
        raise ValueError(("reserva",x,u))
    b -= j
    c -= j
    objetivo = "X"*j + "L"*(b//2) + "S"*(c//2) + "B"*(b%2)+"C"*(c%2)
    if min(b,c,j)<0 or Counter(x)!=Counter(objetivo):
        raise ValueError(("inventario",x,objetivo))


def familia(palabras,b,c,u,s):
    for i,x in enumerate(palabras):
        contenido(x,b,c,i,u)
        paso(x,x)
        for y in palabras[:i]:
            paso(y,x,s if i==2 else 0)
            paso(x,y,-s if i==2 else 0)


def entrada(x,y,j):
    total,b = leer(y)[-1]
    contenido(x,b-1,total-b,j)
    if j and "C" in x and "XC" not in x and "CX" not in x:
        raise ValueError(("contacto",x))
    paso(x,y,1)


def mas_b():
    f = ["SBLB","CXLB","XXBB"]
    familia(f,4,2,"B",1)
    familia(["BSLB","XCLB","XXBB"],4,2,"B",-1)
    for i,t in enumerate(f):
        for x in ["SL","XX","CCL","CXB"]:
            paso(x+"L",t,1 if i==2 else 0)
        for z in ["SL","XX"]:
            paso("CXLCXL",z+t,-1)


def mas_c():
    a = ["CCLS","CXBS","CCXX"]
    d = ["CSCL","CSXB","CCXX"]
    familia(a,2,4,"C",-1)
    familia(d,2,4,"C",1)
    y,v = "CXSB","CXSLCX"
    contenido(y,2,4,1,"C")
    contenido(v,4,6,2,"C")
    for i in [0,1]:
        paso(a[i],y,-1)
        paso(y,d[i],-1)
        for z in ["LS","XX"]:
            paso(a[i]+z,v,-1)
        for z in ["SL","XX"]:
            paso(v,d[i]+z,-1)
    cortas = [("SBS","SXC"),("SBS","XCS"),("SSB","SXC"),("SSB","SCX"),("SSB","SXC")]
    for z,p in zip(a+d[:2],cortas):
        for j,x in enumerate(p):
            entrada(x,z,j)
    for z in a:
        paso("SXX",z,1)
    for i,t in enumerate(d):
        for z in ["XX","SL"]:
            if i==0:
                p = ["SSXXB","SCXXX"]
            else:
                p = ["SXXSB","SXXXC" if z=="XX" else "SXXCX"]
            for j,x in enumerate(p,2):
                entrada(x,t+z,j)
    for i,x in enumerate(d+[y]):
        paso(x,"SSL",0 if i<2 else -1)
        paso(x,"SXX",1 if i==0 else 0)
        for f in ["SBB","CXB"]:
            paso(x,"S"+f,-1)
    for z in ["SL","XX"]:
        for w in ["SL","XX","SBB","CXB"]:
            paso(v,"S"+z+w,-1)
    paso(v,"SXXXX",1)


if __name__=="__main__":
    mas_b()
    mas_c()
    print(signos[1],"comparaciones positivas y",signos[-1],"negativas verificadas")
