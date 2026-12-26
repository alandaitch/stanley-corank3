"""Control de prefijos de DESFASE_C_MENOR.md."""
from itertools import combinations
from control_marcas_pares import paso, contenido, signos
from control_desfase_b import entrada, G, O
from rev_estrellas import cubre


def lista(xs,p,r,u,s,modo="normal"):
    for i,x in enumerate(xs):
        contenido(x,p,r,i,u)
        paso(x,x)
        for j in range(i):
            dual = (i<=1 or (modo=="C" and j==1 and i==2)
                    or (modo=="B" and i==3 and j==2))
            paso(xs[j],x,0 if dual else s)
            paso(x,xs[j],0 if dual else -s)


def alguno(x,y):
    paso(x,y,1 if cubre(x,y) else -1)


def verificar():
    A=["CLLS","CLBXC","CLXX"]
    D=["CLSL","CLCXB","CLXX"]
    Y="CLXCB"
    a=["CLS","CBXC","CXX"]
    d=["CSL","CCXB","CXX"]
    y="CXCB"
    E=["SBCL","SXL","XXCB","XXX"]
    P=["LSBC","LSX","XXCB","XXX"]
    for p,v,h,x in [(4,A,D,Y),(2,a,d,y)]:
        lista(v,p,3,"C",-1,"C")
        lista(h,p,3,"C",1,"C")
        contenido(x,p,3,1,"C")
        for b in v:
            paso(b,x,-1)
        for b in h:
            paso(x,b,-1)
    lista(E,3,3,"",1,"B")
    lista(P,3,3,"",-1,"B")
    for x in D+[Y]:
        for z in E[2:]:
            paso(x,z,-1)
    for x in d+[y]:
        for z in E[:2] if x=="CSL" else E:
            paso(x,z,1)
    for x,z,s in [("SL","SLB",1),("SL","XXB",1),("XX","XXB",1),
                  ("SLL","SLB",-1),("XXL","SLB",-1),("XXL","XXB",-1)]:
        paso(x,z,s)
    for x in ("SCB","SX"):
        entrada(x,"CSL")
    for x in ("SXBCX","SXXX"):
        entrada(x,"CSLSL")
    tabla = {"CLLS":("CLBS","XLS","XBXC"),"CLBXC":("CLBS","XLS","XBXC"),
             "CLXX":("CLSB","XLS","XXCB"),"CLXCB":("CLSB","XLS","XXCB"),
             "CLSL":("CLSB","XSL","XXCB"),"CLCXB":("CLSB","XSL","XXCB"),
             "CXXL":("SLCB","XSL","XXCB")}
    for z,t in tabla.items():
        for j,x in enumerate(t):
            entrada(x,z)
            if x.count("X")!=j or ("C" in x and j and "CX" not in x and "XC" not in x):
                raise ValueError(("mixtas o contacto",x))
    for z in A+[Y]:
        entrada("XLXC" if z in A[:2] else "XXCL",z,O,O)
        entrada("XLX",z,O,G)
    entrada("XXX","CLSL")
    R=["BSCL","XSL","XXCB","XXX"]
    S=["BCLS","XLS"]
    lista(R,3,3,"",1,"B")
    lista(S,3,3,"",1)
    for x in D[:2]:
        for z in R[:2]:
            paso(x,z,-1)
    for x in [Y,D[2]]:
        for z in S:
            paso(x,z,-1)
    for x in a+[y]:
        entrada("XXC",x,O,O)
    entrada("B","L")
    for x in ["CB","X"]:
        entrada(x,"CL")
    lista(["CBB","XB"],2,1,"B",1)
    for z in ["CBB","XB"]:
        alguno("CL",z)
    lista(["CLSL","CLCXB","CXXL"],4,3,"C",-1)
    lista(["CSLL","CCXLB","CXXL"],4,3,"C",1)
    F=["CBSLB","XSLB","CBXXB","XXXB"]
    lista(F,4,3,"B",1)
    lista(["CBLSB","XLSB","CBXXB","XXXB"],4,3,"B",-1)
    for x in ["CLSL","CLCXB","CXXL"]:
        for z in F:
            alguno(x,z)
    print(signos[1],"comparaciones positivas y",signos[-1],"negativas verificadas")


if __name__=="__main__":
    verificar()
