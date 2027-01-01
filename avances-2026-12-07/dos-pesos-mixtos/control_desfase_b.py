"""Ventanas e inventarios de DESFASE_B.md. Python 3."""
from control_marcas_pares import familia, paso, leer, contenido, signos

A = ("CLBC","CLX")
D = ("CBCL","CXL")
L = ("CCB","CX")
Y = "CLX"
W = "CXBLCX"
F = ("SLB","CXBB","XXB")
Z = ("SL","XX")
G = (1,0)
B = (1,1)
O = (0,0)


def entrada(x,y,antes=O,despues=B):
    n,d = leer(y)[-1]
    b = d+antes[1]-despues[1]
    c = n+antes[0]-despues[0]-b
    contenido(x,b,c,x.count("X"))
    for u,v in leer(x.replace("L","BB").replace("S","CC")):
        if not any(i+antes[0]-u in (0,1) and j+antes[1]-v in (0,1)
                   for i,j in leer(y)):
            raise ValueError((x,y,antes,despues,u,v))
    signos[1] += 1


def comprobar():
    familia(F,3,2,"B",1)
    familia(("LSB","BXCB","XXB"),3,2,"B",-1)
    familia(A,3,2,"C",-1)
    familia(D,3,2,"C",1)
    familia(L,1,2,"C",1)
    contenido(W,5,4,2,"C")
    for i in range(2):
        paso(A[i],Y,-1)
        paso(Y,D[i],-1)
        for z in ("LS","XX"):
            paso(A[i]+z,W,-1)
        for z in Z:
            paso(W,D[i]+z,-1)
            paso(D[i],z,-1)
            paso(L[i],z,1)
        entrada("SL",D[i])
        entrada("XCB",D[i])
        entrada("XX",D[i])
        entrada("XXB",D[i],O,O)
        entrada("XL",A[i],O,G)
        entrada("S",L[i])
        entrada("XC",L[i],O,O)
        entrada("X",L[i],O,G)
    paso(Y,"XX",-1)
    paso(W,"XXXX",-1)
    for j,f in enumerate(F):
        paso("SL",f,1)
        paso("XXL",f,-1)
        if j<2:
            paso("SLL",f,-1)
        for x in L:
            paso(x+"L",f,1)
    for z in ["LS","XX","SL"]:
        entrada("SX" if z=="SL" else "XS",z,G)
        entrada("CX" if z=="SL" else "XC",z)
        entrada("SB" if z=="SL" else "BS",z)
        entrada("SL" if z=="SL" else "LS",z,B)
    for z in ("LS","XX"):
        for d in (O,G):
            entrada("XX",z,d,d)
    for z in Z:
        entrada("XX",z,B,B)
    entrada("B","L")
    print(signos[1],"comparaciones positivas y",signos[-1],"negativas verificadas")


if __name__=="__main__":
    comprobar()
