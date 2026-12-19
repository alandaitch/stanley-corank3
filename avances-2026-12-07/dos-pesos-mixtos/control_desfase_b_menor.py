"""Comparaciones del enlace en DESFASE_B_MENOR.md."""
from control_marcas_pares import familia, paso, signos

P = ("CCB","CX")
Z = ("SL","XX")
A = ("SLB","CXBB","XXB")
B = ("SLSB","CXBSB","XXSB")


def verificar():
    familia(P,1,2,"C",-1)
    familia(A,3,2,"B",1)
    familia(("LSB","BXCB","XXB"),3,2,"B",-1)
    familia(B,3,4,"B",1)
    familia(("LSSB","BXCSB","XXSB"),3,4,"B",-1)
    for p in P:
        paso(p,"SB")
        for z in Z:
            paso(p+"SL","S"+z,-1)
            paso(p,z,1)
            for f in B:
                paso(p+z,f,1)
        paso(p+"XX","SXX",-1)
    for f in A:
        paso("SL",f,1)
    for z in Z:
        for w in Z:
            for f in B[:2]:
                paso(z+w,f,-1)
    paso("XXXX",B[2],-1)
    print(signos[1],"comparaciones positivas y",signos[-1],"negativas verificadas")


if __name__=="__main__":
    verificar()
