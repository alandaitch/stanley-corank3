"""Comparaciones de DESFASE_C_MAYOR.md."""
from control_marcas_pares import paso, contenido, familia, signos
from control_desfase_b import entrada, G, O, B


def verificar():
    a = ["CLS","CBXC","CXX"]
    d = ["CSL","CCXB","CXX"]
    y = "CXCB"
    for grupo,s in [(a,-1),(d,1)]:
        familia(grupo,2,3,"C",s)
        paso(grupo[1],grupo[2])
        paso(grupo[2],grupo[1])
    contenido(y,2,3,1,"C")
    for x in a:
        paso(x,y,-1)
    for x in d:
        paso(y,x,-1)
    for x in a+[y]:
        entrada("CBS" if x=="CLS" else "SBC",x)
        entrada("XS",x)
        entrada("XXC",x,O,O)
        entrada("XX",x,O,G)
    for z in ["LS","SL","XX"]:
        entrada("SB" if z=="SL" else "BS",z)
        entrada("SX" if z=="SL" else "XS",z,G)
        entrada("SL" if z=="SL" else "LS",z,B)
    for z in ["LS","XX"]:
        for v in [G,O]:
            entrada("XX",z,v,v)
    entrada("XX","SL",B,B)
    familia(["CBSB","XSB"],2,3,"B",1)
    for x in d+[y,a[0]]:
        for z in ["CBSB","XSB"]:
            paso(x,z,-1 if x==a[0] else 1)
    for t in ["BSC","XS"]:
        paso(a[0],t,-1)
    for x in d+[y]:
        for t in ["SBC","SX"]:
            paso(x,t,-1)
        for t in ["SBCL","SXL"]:
            paso(x,t,1)
    for t in (["BSC","XS"],["SBC","SX"]):
        familia(t,1,3,"",1)
    for i,v in enumerate(["SLB","LSB","XXB"]):
        contenido(v,3,2,2 if i==2 else 0,"B")
    for x,v,s in [("SLB","XXB",1),("LSB","XXB",-1)]:
        paso(x,v,s)
        paso(v,x,-s)
    paso("SL","SLB",1)
    paso("SL","XXB",1)
    paso("XX","XXB",1)
    contenido("XXX",3,3,3)
    for v,s in [(["SBCL","SXL","XXCB"],1),(["LSBC","LSX","XXCB"],-1)]:
        familia(v,3,3,"",s)
        for x in v:
            paso(x,"XXX",s)
            paso("XXX",x,-s)
    contenido("SB",1,2,0,"B")
    paso("SL","SB",-1)
    paso("XX","SB",-1)
    print(signos[1],"comparaciones positivas y",signos[-1],"negativas verificadas")


if __name__=="__main__":
    verificar()
