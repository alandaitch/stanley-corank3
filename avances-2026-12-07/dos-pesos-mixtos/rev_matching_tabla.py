"""Control de lectura independiente de MATCHING_EXTERIORES.md. Python 3."""
from collections import Counter
from itertools import permutations
from pathlib import Path

# Las tres coordenadas son los coeficientes de beta-gamma, gamma y w-beta.
V = {"B": (1, 1, 0), "C": (0, 1, 0), "A": (1, 1, 1)}
Z = (0, 0, 0)
letras = dict(L="BB", S="CC", X="BC", B="B", C="C", A="A")
cuenta = Counter()


def comprobar(cond, *datos):
    if not cond:
        raise ValueError(datos)


def abrir(x):
    return x.replace("L", "BB").replace("S", "CC")


def cortes(x, inicio=Z):
    out = [inicio]
    for bloque in x:
        for ch in bloque:
            for u in letras[ch]:
                inicio = tuple(a + b for a, b in zip(inicio, V[u]))
        out.append(inicio)
    return out


def sirve(x, y, signo=1, inicio=Z, ancho=V["B"]):
    # Nunca depende de una razón específica entre pesos.
    cs = cortes(y, inicio)
    for i in cortes(abrir(x)):
        if not any(all(0 <= signo * (b-a) <= w
                       for a,b,w in zip(i,j,ancho)) for j in cs):
            return False
    return True


def parejas(x, b, c, j, color="N", extremo="D"):
    a = b - j - (color == "B")
    u = c - j - (color == "C")
    if min(a, u, j) < 0:
        return False
    if color != "N":
        if extremo == "D" and x.endswith(color):
            x = x[:-1]
        elif extremo == "I" and x.startswith(color):
            x = x[1:]
        else:
            return False
    return Counter(x) == Counter("X"*j+"L"*(a//2)+"S"*(u//2)
                                 +"B"*(a%2)+"C"*(u%2))


def buscar(b, c, j, y):
    # Permutamos directamente los bloques que DEBE contener la fila inferior.
    low = "X"*j + "L"*((b-j)//2) + "S"*((c-j)//2)
    low += "B"*((b-j)%2) + "C"*((c-j)%2)
    for x in sorted(set(permutations(low))):
        x = "".join(x)
        if j and "C" in x and not ("CX" in x or "XC" in x):
            continue
        if parejas(x, b, c, j) and sirve(x, y):
            return x
    raise ValueError(("entrada", b, c, j, y))


def tabla():
    t = {}
    for fila in Path(__file__).with_name("MATCHING_EXTERIORES.md").read_text().splitlines():
        if not fila.startswith("| ") or not fila[2:4].isdigit():
            continue
        k, e, *columnas = map(str.strip, fila.strip("|").split("|"))
        comprobar(k not in t and e in ("I", "D") and len(columnas)==3, fila)
        t[k] = e, {c: x.split(",") for c,x in zip("CBN", columnas) if x!="-"}
    necesarios = {str(m+i)+str(m+j) for m in (1,2,3)
                  for i,j in [(0,0),(1,0),(0,1),(0,2),(2,0)]}
    comprobar(necesarios == {k[:2] for k in t}, t.keys())
    return t


def revisar(k, e, col, con_variante):
    p, r = int(k[0]), int(k[1])
    m = min(p,r)
    comprobar(e!="I" or m==2, k)
    comprobar(e!="D" or m!=2 or r%2==0, k)
    comprobar("".join(col) == ("CN" if k.endswith("a") else "CBN"), k)
    ids = {}
    for c, words in col.items():
        comprobar(len(words)==1+min(p-(c=="B"),r-(c=="C")), k,c)
        for j,x in enumerate(words):
            comprobar(parejas(x,p,r,j,c,e),k,c,j,x)
            ids[c,j] = x
            cuenta["terminales"] += 1
            if c == "N":
                continue
            for z in range(max(m,2 if r==1<p else 1)):
                if e=="I" and z==0 and c=="C" and j==0 and r%2==0:
                    y = {"CLC":"CBC", "CLCL":"CBCL", "CLCS":"CBCS"}[x]
                    comprobar(sirve(y,x) and parejas("S"+y[3:],p-2,r,0), k,y,x)
                    comprobar(cortes(y)[-1] == (p-1,p+r-1,0),k,y)
                    cuenta["entradas con pérdida"] += 1
                else:
                    buscar(p-1,r,z,x)
                    cuenta["entradas normales"] += 1
            if e=="I":
                buscar(p,r,2,x)
                cuenta["entradas I sin desfase"] += 1
                if r==3:
                    comprobar(p==2 and sirve("XX",x),k,x)
                    cuenta["entradas I con desfase gamma"] += 1

    for (c,j),x in ids.items():
        for (d,l),y in ids.items():
            if "CBN".index(c) > "CBN".index(d) or (con_variante and (c,d)==("C","N")):
                continue
            signos = {s for s in (1,-1) if sirve(x,y,s)}
            if max(j,l)<=1:
                vale = signos == {1,-1}
            elif min(j,l)<=1:
                vale = (1 if j>l else -1) in signos
            elif c==d:
                vale = any(sirve(y,x,-s) for s in signos)
            else:
                vale = bool(signos)
            comprobar(vale, "paso", k,c,j,x,d,l,y,signos)
            cuenta["pasos de columnas"] += 1
            if c==d and c!="N" and (1 if e=="D" else -1) in signos:
                cerrado = ["A"+y[0], *y[1:]] if e=="I" else [*y[:-1], y[-1]+"A"]
                comprobar(sirve(x,cerrado,ancho=V["A"]),k,c,x,y,cerrado)
                cuenta["cierres de arista"] += 1


def ordinarios():
    for y in ["LS","XX"]:
        for s in (1,-1):
            comprobar(sirve(y,y,s), y,s)
        for x in ["XX", "BS", "XC", "LS" if y=="LS" else "SL"]:
            comprobar(sirve(x,y),x,y)
        for x in ["XX","XS"]:
            comprobar(sirve(x,y,inicio=V["C"]),x,y)
        comprobar(sirve("LS",y,inicio=V["B"]),y)
    comprobar(sirve("LS","XX",-1),"ordinario")
    for x in ["L","S"]:
        for d in [Z,V["B"]]:
            comprobar(sirve(x,x,inicio=d),x,d)



def ensamblar(t):
    # Control suplementario del empalme de la última B hasta doce letras
    # inferiores. No se generan sistemas de ternas.
    for b in range(1,12):
        for c in range(1,13-b):
            m0 = min(b,c)
            h = max(0,(m0-2)//2)
            f = max(0,(abs(b-c)-1)//2)
            fijo = ("L" if b>c else "S") * f
            p = b-2*h-2*f*(b>c)
            r = c-2*h-2*f*(c>b)
            cod = str(p)+str(r)
            for nombre in [cod,cod+"a"]:
                if nombre not in t:
                    continue
                e,col = t[nombre]
                for color in "BC":
                    if color not in col:
                        continue
                    for s in range(1+min(b-(color=="B"), c-(color=="C"))):
                        u = min(h,s//2)
                        q = s-2*u
                        palabra = col[color][q]
                        yy = ["XX"]*u+["LS"]*(h-u)
                        y = (fijo+"".join(yy)+palabra if e=="D" else
                             palabra+"".join(yy)+fijo)
                        comprobar(parejas(y,b,c,s,color,e),nombre,y,b,c,s)
                        for k in range(min(b-1,c-(c>1))+1):
                            perdida = e=="I" and color=="C" and q==k==0 and r%2==0
                            if e=="D":
                                j = k if min(p,r)==1 else (1 if k%2 else
                                    2 if k>0 and min(p,r)==3 else 0)
                                abajo = buscar(p-1,r,j,palabra)
                                xx = ["XX" if i<(k-j)//2 else
                                      "SL" if z=="XX" else "LS"
                                      for i,z in enumerate(yy)]
                                x = fijo+"".join(xx)+abajo
                            elif k<=1:
                                if perdida:
                                    abajo = "CBC"+palabra[3:]
                                else:
                                    abajo = buscar(p-1,r,k,palabra)
                                x = abajo+"LS"*h+fijo
                            elif r==3 and k%2:
                                x = "XX"*((k-1)//2)+"XS"+"LS"*(h-(k-1)//2)+fijo
                            else:
                                abajo = buscar(p,r,2,palabra)
                                x = abajo+"XX"*((k-2)//2)+("XC" if k%2 else "BS")
                                x += "LS"*(h-k//2)+fijo
                            if perdida:
                                ok = x.startswith("CBC") and parejas("S"+x[3:],b-2,c,k)
                            else:
                                ok = parejas(x,b-1,c,k)
                            contacto = not k or "C" not in x or "CX" in x or "XC" in x
                            comprobar(ok and contacto and sirve(x,y),b,c,s,k,nombre,x,y)
                            cuenta["empalmes completos hasta doce letras"] += 1

if __name__=="__main__":
    t = tabla()
    ordinarios()
    ensamblar(t)
    for k,(e,col) in t.items():
        revisar(k,e,col,k+"a" in t)
    print(f"{len(t)} filas, ordinarios y fijos verificados")
    for nombre,n in sorted(cuenta.items()):
        print(n,nombre)
