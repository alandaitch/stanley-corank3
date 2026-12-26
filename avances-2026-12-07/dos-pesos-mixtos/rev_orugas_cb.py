"""Revisión independiente de ORUGAS_CB, Codex (OpenAI), IA.
Ningún humano revisó este texto. Control local, no prueba general.
"""
from collections import Counter
from itertools import product
from rev_orugas_bc import cortes

def prueba(n):
    grupos = {}
    conteo = Counter()
    def alta(grupo,j,p,reserva="",marcas="",patron=""):
        assert list(cortes(p))[-1]==(4*n+1,2*n)
        assert p.count("X")==j
        if reserva:
            assert p[0 if reserva[0]=="i" else -1]==reserva[1]
        for x in "BC":
            assert 0<=p.count(x)-marcas.count(x)<=1, (grupo,p,x)
        for m,b in cortes(p):
            if patron and m:
                assert any(2*b-m==z[m%4] for nombre,z in
                           [("f",[-2,-1,-2,-3]),("H",[-2,-1,0,-1]),("g",[0,-1,0,1])]
                           if nombre in patron), (grupo,p,m,b)
        grupos.setdefault(grupo,[]).append((j,p))
        conteo["inventarios"]+=1
    alta("E",2*n,"C"+"X"*(2*n),"iC","C","H")
    for j in range(2*n):
        w,t,u = "X"*j,"SL"*(n-1-j//2),"LS"*(n-1-j//2)
        impar = j%2
        q = "C"+t+"C"+w+"B"
        r = "S"+w+"C"+u+"BB"
        alta("raiz",j,"S"+w+("B"+t if impar else "C"+u+"L"),patron="f")
        if not impar or u:
            alta("BB",j,"S"+w+"BS"+u[2:]+"BB" if impar else r,"dB","BB","f")
        alta("BC",j,"C"+w+("C" if impar else "BS")+u+"B","dB","BC","H")
        alta("CB",j,q if impar else "CS"+u+"B"+w+"B","iC","CB","f")
        alta("CC",j,q if impar else "CC"+w+"C"+u+"L","iC","CC","f")
        alta("CCg",j,w+("B"+t if impar else "C"+u+"L")+"CC","dC","CC","g")
        if impar:
            alta("BI",j,"XS"+w[1:]+u+"B","dB","B","fH")
            alta("CI",j,q,"iC","C","f")
        else:
            alta("BP",j,r,"dB","B","f")
            alta("CPf",j,"CS"+w+u+"L","iC","C")
            alta("CPH",j,"CSL"+t+w,"iC","C","fH")
    def enlace(ori,dest,signo,categoria,crece=False):
        for a,b in product(ori.split(),dest.split()):
            for (j,s),(k,t) in product(grupos[a],grupos[b]):
                if crece and k<j: continue
                for m,d in cortes(s):
                    assert any(M-m in (0,signo) and D-d in (0,signo) for M,D in cortes(t,False)), (n,a,j,s,b,k,t,signo,m,d)
                conteo[categoria]+=1
    enlace("raiz BB CB","BI BP BB BC",1,"progenitor")
    enlace("BI","BI",-1,"hermanos",True)
    enlace("BI BP","BP BB",-1,"hermanos")
    enlace("BI BP","BC",1,"hermanos")
    enlace("raiz CC","CPf CI CC CB",-1,"progenitor")
    enlace("CPf","CPf",-1,"hermanos",True)
    enlace("CPf CI","CI E CC CB",1,"hermanos")
    enlace("E BC","CI CPH E CC CB",-1,"progenitor")
    enlace("CPH","CPH",1,"hermanos",True)
    enlace("CI","CPH",1,"hermanos")
    enlace("CI CPH","E",1,"hermanos")
    enlace("E CPH","CC CB",-1,"hermanos")
    enlace("E","E",-1,"hermanos")
    enlace("E","CCg",1,"raiz especial")
    enlace("CCg","E",-1,"raiz especial")
    extremos = "raiz E BI BP CI CPH"
    enlace(extremos,"raiz",-1,"componentes")
    enlace(extremos,"E",1,"componentes")
    enlace("CPf","raiz E",1,"componentes")
    for j in range(2*n):
        w,t,u = "X"*j,"SL"*(n-1-j//2),"LS"*(n-1-j//2)
        for destino,s in [("E",w+("" if j%2 else "CB")+"S"+u),
                          ("raiz","S"+w+("" if j%2 else "CB")+t)]:
            assert list(cortes(s))[-1]==(4*n,2*n-1)
            assert s.count("X")==j and s.count("B")==s.count("C")==1-j%2
            assert not j or j%2 or "XC" in s or "CX" in s
            grupos["entrada"] = [(j,s)]
            enlace("entrada",destino,1,"inferior")
    print("n =",n,dict(conteo))
    return conteo

if __name__=="__main__":
    print("Codex (OpenAI), IA. Ningún humano revisó este texto.")
    total = prueba(1)+prueba(2)
    print("Inventarios",total.pop("inventarios"),"Comparaciones",sum(total.values()))
