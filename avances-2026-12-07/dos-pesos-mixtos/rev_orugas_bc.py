"""Revisión independiente de ORUGAS_BC, Codex (OpenAI), IA.
Ningún humano revisó este texto. Control local, no prueba general.
"""
from collections import Counter
from itertools import product

def cortes(palabra, abrir=True):
    if abrir:
        palabra = palabra.replace("L", "BB").replace("S", "CC")
    m, b = 0, 0
    yield m,b
    for letra in palabra:
        m += 1 + (letra in "LSX")
        b += (letra in "BLX") + (letra == "L")
        yield m,b

def probar(n):
    grupos = {}
    conteo = Counter()
    def alta(grupo, j, palabra, reserva="", liberadas="", patron=""):
        m,b = list(cortes(palabra))[-1]
        assert (m,b,palabra.count("X")) == (4*n+1,2*n+1,j), (grupo,j,palabra)
        if reserva:
            assert palabra[0 if reserva[0]=="i" else -1] == reserva[1]
        for color in "BC":
            if j==2*n and liberadas=="BB" and color=="B":
                assert palabra.count(color)==1
            else:
                assert 0<=palabra.count(color)-liberadas.count(color)<=1, (grupo,j,palabra)
        for m,b in cortes(palabra):
            if patron:
                assert any(2*b-m == (1 if m==4*n+1 else t[m%4]) for p,t in
                           [("f",[0,-1,-2,-1]),("g",[0,1,0,-1])] if p in patron), (grupo,j,palabra,m,b)
        grupos.setdefault(grupo,[]).append((j,palabra))
        conteo["inventarios"]+=1

    E = "X"*(2*n)+"B"
    alta("E",2*n,E,patron="g")
    alta("BB",2*n,E,"dB","BB","g")
    for j in range(2*n):
        h = n-1-j//2
        w,t,u = "X"*j,"SL"*h,"LS"*h
        impar = j%2
        alta("raiz",j,t+("C" if impar else "SB")+w+"L",patron="f")
        p = "C"+w+("B" if impar else "CL")+t+"B"
        alta("CB",j,p,"iC","CB","f")
        alta("BCf",j,p,"dB","BC","f")
        alta("BCg",j,"B"+p[:-1],"iB","BC","g")
        if not impar or h:
            alta("CC",j,"CCL"+t[2:]+"C"+w+"L" if impar else p,"iC","CC","f")
        alta("BB",j,w+("C"+u if impar else "B"+t+"S")+"BB","dB","BB","g")
        if impar:
            alta("Cif",j,"C"+w+t+"L","iC","C")
            alta("Cig",j,"C"+w+u+"L","iC","C","fg")
            alta("Bif",j,p,"dB","B","f")
            alta("Big",j,w+"C"+u+"BB","dB","B","g")
            alta("Biz",j,"B"+t+"C"+w+"B","iB","B","g")
        else:
            alta("Cp",j,p,"iC","C","f")
            alta("Bpf",j,w+"SL"+t+"B","dB","B","fg")
            alta("Bpg",j,w+"LS"+u+"B","dB","B")
            alta("Bpz",j,"B"+t+"S"+w+"L","iB","B","fg")
    for grupo in ["Bpf","Bpg"]:
        alta(grupo,2*n,E,"dB","B","g")

    def enlace(ori, dest, signo, categoria, crece=False):
        for a,b in product(ori.split(),dest.split()):
            for (j,s),(k,t) in product(grupos[a],grupos[b]):
                if crece and k<j: continue
                for m,d in cortes(s):
                    assert any(M-m in (0,signo) and D-d in (0,signo) for M,D in cortes(t,False)), (n,a,j,s,b,k,t,signo,m,d)
                conteo[categoria]+=1

    f,g = "raiz CC CB BCf","BB BCg E"
    for padres, impares, sig in [(f,"Cif",1),(g,"Cig",-1)]:
        enlace(padres,impares+" Cp CB CC",-1,"progenitor")
        enlace(impares,impares,sig,"hermanos",True)
        enlace(impares,"Cp CB CC",sig,"hermanos")
    enlace("Cp","Cp CB CC",-1,"hermanos")
    enlace(f,"Bif Bpf BCf BB",1,"progenitor")
    enlace("Bif","Bif Bpf BCf BB",1,"hermanos")
    enlace("Bpf","Bpf",1,"hermanos",True)
    enlace("Bpf","BB",1,"hermanos")
    enlace("Bpf","BCf",-1,"hermanos")
    enlace(g,"Big Bpg BB",1,"progenitor")
    enlace("Big","Big Bpg BB",1,"hermanos")
    enlace("Bpg","Bpg",-1,"hermanos",True)
    enlace("Bpg","BB",-1,"hermanos")
    enlace("E","BCf",-1,"hermanos")
    enlace(g,"Biz Bpz BCg",-1,"progenitor")
    enlace("Biz","Biz Bpz",-1,"hermanos")
    enlace("Bpz","Bpz",-1,"hermanos",True)
    enlace("Biz Bpz","BCg",1,"hermanos")
    ordinarios = "E raiz Bif Bpf Biz Bpz Cp Cig"
    enlace(ordinarios,"E",1,"componentes")
    enlace(ordinarios,"raiz",-1,"componentes")
    enlace("Cif","raiz",1,"componentes")
    grupos["maximo"] = [grupos["Cif"][-1]]
    enlace("maximo","E",1,"componentes")
    for k in range(2*n):
        w,t = "X"*k,"SL"*(n-1-k//2)
        for nueva,r in [("E",w+("CB" if k%2 else "SL")+t),
                        ("raiz",t+("C"+w+"B" if k%2 else "S"+w+"L"))]:
            assert list(cortes(r))[-1]==(4*n,2*n)
            assert r.count("X")==k and r.count("B")==r.count("C")==k%2
            assert not k%2 or "XC" in r or "CX" in r
            grupos["entrada"] = [(k,r)]
            enlace("entrada",nueva,1,"inferior")
    print("n =",n, dict(conteo))
    return conteo
if __name__=="__main__":
    print("Codex (OpenAI), IA. Ningún humano revisó este texto.")
    total = probar(1)+probar(2)
    print("Inventarios", total.pop("inventarios"), "Comparaciones", sum(total.values()))
