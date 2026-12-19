"""Control local de Emparejamientos de centros. Solo biblioteca estándar."""
from itertools import permutations
from pathlib import Path

MASA = {"L":(2,0), "S":(0,2), "X":(1,1), "B":(1,0), "C":(0,1)}

def cortes(palabra):
    i=j=0
    yield (i,j)
    for letra in palabra:
        b,c=MASA[letra]
        i+=b
        j+=c
        yield (i,j)

def inventario(palabra):
    return list(cortes(palabra))[-1]

def ventana(vieja,nueva,signo=1):
    vieja=vieja.replace("L","BB").replace("S","CC")
    for b,c in cortes(vieja):
        if not any(signo*(i-b) in (0,1) and signo*(i+j-b-c) in (0,1)
                   for i,j in cortes(nueva)):
            return False
    return True

def inferiores(b,c,k):
    u=b-k
    v=c-k
    piezas='X'*k+'L'*(u//2)+'B'*(u%2)+'S'*(v//2)+'C'*(v%2)
    for fila in sorted(set(permutations(piezas))):
        palabra=''.join(fila)
        if k and v%2 and "CX" not in palabra and "XC" not in palabra:
            continue
        yield palabra

def verificar():
    texto=Path(__file__).with_name("MATCHING_EXTERIORES.md").read_text()
    datos={}
    for linea in texto.splitlines():
        if not (linea.startswith("| ") and linea[2:4].isdigit()):
            continue
        clave,lado,ce,be,ne=[x.strip() for x in linea.strip("|").split("|")]
        assert clave not in datos and lado in ("I","D")
        datos[clave]=lado,{"C":ce.split(","),"B":be.split(",") if be!="-" else [],"N":ne.split(",")}
    principales={str(m+max(0,r))+str(m+max(0,-r))
                 for m in (1,2,3) for r in (-2,-1,0,1,2)}
    assert {k for k in datos if len(k)==2}==principales
    alternativas={k[:2] for k in datos if k.endswith("a")}
    assert alternativas=={"21","22","23","42","24","43"}
    entradas=estados=pasos=0
    for clave,(lado,lista) in datos.items():
        b,c=map(int,clave[:2])
        m=min(b,c)
        assert lado=="D" or clave in ("22","23","23a","42","24")
        for z,filas in lista.items():
            if clave.endswith("a") and z=="B":
                assert not filas
                continue
            assert len(filas)==min(b-int(z=="B"),c-int(z=="C"))+1
            for q,P in enumerate(filas):
                estados+=1
                assert inventario(P)==(b,c) and P.count("X")==q
                if z!="N":
                    assert P[0 if lado=="I" else -1]==z
                assert P.count("L")==(b-q-int(z=="B"))//2
                assert P.count("S")==(c-q-int(z=="C"))//2
                if z=="N":
                    continue
                for k in range(2 if c==1 and b>1 else m):
                    entradas+=1
                    if lado=="I" and c%2==0 and z=="C" and q==k==0:
                        R="CBC"+("L" if b==4 else "S" if c==4 else "")
                        assert inventario(R)==(b-1,c) and ventana(R,P)
                    else:
                        assert any(ventana(R,P) for R in inferiores(b-1,c,k)),(clave,P,k)
                if lado=="I":
                    entradas+=1
                    assert any(ventana(R,P) for R in inferiores(b,c,2))
                    if c==3:
                        entradas+=1
                        assert ventana("XX",P)
        grupos=["C","N"] if clave.endswith("a") else ["C","B","N"]
        for x in grupos:
            for y in grupos:
                if grupos.index(x)>grupos.index(y):
                    continue
                if x=="C" and y=="N" and clave in alternativas:
                    continue
                for r,R in enumerate(lista[x]):
                    for q,P in enumerate(lista[y]):
                        pasos+=1
                        if max(r,q)<=1:
                            assert ventana(R,P,1) and ventana(R,P,-1)
                        elif min(r,q)<=1:
                            assert ventana(R,P,-1 if r<q else 1)
                        elif x==y:
                            assert any(ventana(R,P,d) and ventana(P,R,-d) for d in (1,-1))
                        else:
                            assert ventana(R,P,1) or ventana(R,P,-1)
    print(len(datos),"filas de tabla,",estados,"palabras,",pasos,"pasos,",entradas,"entradas.")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Ejecutar con las aserciones activadas")
    verificar()
