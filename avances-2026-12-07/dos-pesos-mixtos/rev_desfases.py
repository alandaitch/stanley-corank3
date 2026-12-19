"""Revisión de DESFASE_B y DESFASE_B_MENOR, sin datos externos.
Codex (OpenAI), IA. Ningún humano revisó este texto.
"""
from itertools import product
from collections import Counter

def req(x,info):
    if not x:raise ArithmeticError(info)

def points(w,open_old):
    w=w.replace("L","BB").replace("S","CC") if open_old else w
    n=d=0
    r=[(0,0)]
    for c in w:
        req(c in "BCLSX",c)
        n+=1+int(c in "LSX")
        d+=2*(c=="L")+int(c in "BX")
        r.append((n,d))
    return r

def check(w,b,c,j,res="",lower=False):
    req(points(w,False)[-1]==(b+c,b) and w.count("X")==j,(w,b,c,j))
    if res=="C":req(w[0]=="C",w)
    if res=="B":req(w[-1]=="B",w)
    req((w.count("L"),w.count("S"))==((b-j-(res=="B"))//2,(c-j-(res=="C"))//2),w)
    if lower and j and "C" in w:req("CX" in w or "XC" in w,w)

Z=(0,0)
B=(1,1)
C=(1,0)
n=Counter()
def test(x,y,signs="+-",ini=Z,end=Z):
    for sign in signs:
        allow=[0,1 if sign=="+" else -1]
        a=points(x,True); b=points(y,False)
        req(tuple(ini[k]+b[-1][k]-a[-1][k] for k in range(2))==end,(x,y,ini,end))
        witness=[]
        for u,v in a:
            for j,(e,f) in enumerate(b):
                if ini[0]+e-u in allow and ini[1]+f-v in allow:
                    witness.append(j)
                    break
            else:raise ArithmeticError((x,y,ini,sign,u,v))
        print(section,x,sign,y,ini,end,"".join(str(t) for t in witness))
        n[section]+=1

def family(T,rb,rc,mark,up):
    for j,w in enumerate(T): check(w,rb,rc,j,mark)
    for i,j in product(range(len(T)),repeat=2):
        if i==j or max(i,j)<2:s="+-"
        elif i<j:s=up
        else:s="-" if up=="+" else "+"
        test(T[i],T[j],s)

print("Codex (OpenAI), IA. Ningún humano revisó este texto.")
print("Sección, origen, signo, destino, ventaja inicial, ventaja final, índices testigos.")
section="base"
for a in ("L","S","LS","SL","XX"):
    test(a,a)
test("LS","XX","-")
test("XX","LS","+")
test("SL","XX","+")
test("XX","SL","-")
F=("SLB","CXBB","XXB")
F2=("LSB","BXCB","XXB")
P=("CCB","CX")
family(F,3,2,"B","+")
family(F2,3,2,"B","-")
family(P,1,2,"C","-")

section="mayor_subida"
A=("CLBC","CLX")
D=("CBCL","CXL")
Y,W="CLX","CXBLCX"
family(A,3,2,"C","-")
family(D,3,2,"C","+")
check(Y,3,2,1,"C")
check(W,5,4,2,"C")
for t in A:
    test(t,Y,"-")
    for v in ("LS","XX"):test(t+v,W,"-")
for t in D:
    test(Y,t,"-")
    for v in ("SL","XX"):test(W,t+v,"-")
for t,v in product(D,("SL","XX")):
    test(t,v,"-",end=(-1,-1))
test(Y,"XX","-",end=(-1,-1))
test(W,"XXXX","-",end=(-1,-1))
for t in F:
    test("SL",t,"-",ini=(-1,-1))

section="mayor_entrada"
for j,v in enumerate(("SL","XCB","XX")):
    check(v,2,2,j,lower=True)
    for t in D:test(v,t,"+",end=B)
check("XL",3,1,1,lower=True)
for t in A:test("XL",t,"+",end=C)
check("XXB",3,2,2,lower=True)
for t in D:test("XXB",t,"+")

section="comun"
for j,v,ini in [(0,"S",B),(1,"X",C),(1,"XC",Z)]:
    b=1-ini[1];c=2-ini[0]+ini[1]
    check(v,b,c,j,lower=True)
    for t in P:test(v,t,"+",end=ini)
for v in ("LS","XX"):
    for start in (Z,C):test("XX",v,"+",ini=start,end=start)
for t in ("LS","XX","SL"):
    ah=t=="SL"
    for v,ini in [("SX" if ah else "XS",C),("CX" if ah else "XC",Z),("SB" if ah else "BS",Z)]:
        check(v,1,3 if ini==C else 2,v.count("X"),lower=True)
        test(v,t,"+",ini=ini,end=B)
    test("SL" if ah else "LS",t,"+",ini=B,end=B)
for t in ("XX","SL"):test("XX",t,"+",ini=B,end=B)

section="mayor_bajada"
for p in P:
    for t in F:test(p+"L",t,"+")
    for z in ("SL","XX"):test(p,z,"+",end=B)
for t in F:test("XXL",t,"+",ini=B)
for t in F[:2]:test("SLL",t,"+",ini=B)
test("B","L","+",end=B)

section="menor"
check("SB",1,2,0,"B")
for w in P:test(w,"SB")
test("SB","SB")
G=("SLSB","CXBSB","XXSB")
G2=("LSSB","BXCSB","XXSB")
family(G,3,4,"B","+")
family(G2,3,4,"B","-")
for p in P:
    for z in ("SL","XX"):test(p+"SL","S"+z,"-",end=(-1,-1))
    test(p+"XX","SXX","-",end=(-1,-1))
    for z,t in product(("SL","XX"),G):
        test(p+z,t,"+")
for x,y,t in product(("SL","XX"),("SL","XX"),G[:2]):
    test(x+y,t,"+",ini=B)
test("XXXX",G[2],"+",ini=B)

print("Totales",sorted(n.items()),sum(n.values()))
