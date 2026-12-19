"""Revisión independiente de DESFASE_C_MENOR.
Codex (OpenAI), IA. Ningún humano revisó este texto.
"""
from itertools import product
from collections import Counter

def require(x, info):
    if not x:
        raise ArithmeticError(info)


def cortes(w, abierta):
    if abierta:
        w = w.replace("L", "BB").replace("S", "CC")
    r = [(0, 0)]
    n = d = 0
    for c in w:
        require(c in "BCLSX", c)
        n += 1 + int(c in "LSX")
        d += 2 * (c == "L") + int(c in "BX")
        r.append((n, d))
    return r


def cuenta(w, b, c, j, reserva="", inferior=False):
    require(cortes(w, False)[-1] == (b+c, b) and w.count("X") == j,
            (w, b, c, j))
    if reserva == "C":
        require(w[0] == "C", w)
    if reserva == "B":
        require(w[-1] == "B", w)
    maximos = ((b-j-(reserva == "B"))//2, (c-j-(reserva == "C"))//2)
    require((w.count("L"), w.count("S")) == maximos, w)
    if inferior and j and "C" in w:
        require("CX" in w or "XC" in w, w)


Z, B, C, R = (0, 0), (1, 1), (1, 0), (-1, -1)
n = Counter()


def busca(x, y, signo, ini=Z, fin=Z):
    a, b = cortes(x, True), cortes(y, False)
    require(tuple(ini[k] + b[-1][k] - a[-1][k] for k in range(2)) == fin,
            (x, y, ini, fin))
    permitido = (0, 1 if signo == "+" else -1)
    testigos = []
    for u, v in a:
        for j, (e, f) in enumerate(b):
            if ini[0] + e - u in permitido and ini[1] + f - v in permitido:
                testigos.append(j)
                break
        else:
            return False
    print(seccion, x, signo, y, ini, fin, "".join(map(str, testigos)))
    n[seccion] += 1
    return True


def prueba(x, y, signos="+-", ini=Z, fin=Z):
    for signo in signos:
        require(busca(x, y, signo, ini, fin), (x, y, signo, ini, fin))


def lista(T, b, c, marca="", sube="+", alternan=False):
    for j, w in enumerate(T):
        cuenta(w, b, c, j, marca)
    for i, j in product(range(len(T)), repeat=2):
        if i == j or max(i, j) < 2 or (alternan and abs(i - j) == 1):
            signos = "+-"
        elif i < j:
            signos = sube
        else:
            signos = "-" if sube == "+" else "+"
        prueba(T[i], T[j], signos)


print("Codex (OpenAI), IA. Ningún humano revisó este texto.")
print("Sección, origen, signo, destino, ventaja inicial, final, índices testigos.")
seccion = "ordinarios"
for w in ("SL", "LS", "XX", "S"):
    prueba(w, w)
for x, y in (("SL", "XX"), ("XX", "LS")):
    prueba(x, y, "+")
    prueba(y, x, "-")

seccion = "primero"
A, D, Y = ("CLLS", "CLBXC", "CLXX"), ("CLSL", "CLCXB", "CLXX"), "CLXCB"
AA, DD, YY = ("CLS", "CBXC", "CXX"), ("CSL", "CCXB", "CXX"), "CXCB"
for b, x, y, fila in ((4, A, D, Y), (2, AA, DD, YY)):
    lista(x, b, 3, "C", "-", True)
    lista(y, b, 3, "C", "+", True)
    cuenta(fila, b, 3, 1, "C")
    for w in x:
        prueba(w, fila, "-")
    for w in y:
        prueba(fila, w, "-")

seccion = "segundo"
K, J = ("SBCL", "SXL", "XXCB", "XXX"), ("LSBC", "LSX", "XXCB", "XXX")
for lista2, sube in ((K, "+"), (J, "-")):
    lista(lista2, 3, 3, sube=sube)
    for j, w in enumerate(lista2):
        for der in ("SLB", "LSB", "XXB"):
            cuenta(w+der, 6, 5, j+der.count("X"), "B")
    prueba(lista2[2], lista2[3])
    prueba(lista2[3], lista2[2])
for w in ("SLB", "LSB", "XXB"):
    prueba(w, w)
for x, y in (("SLB", "XXB"), ("XXB", "LSB")):
    prueba(x, y, "+")
    prueba(y, x, "-")

seccion = "enlace_subida"
for x, y in product(D + (Y,), K[2:]):
    prueba(x, y, "-", fin=R)
for x, y in (("SL", "SL"), ("SL", "XX"), ("XX", "XX")):
    prueba(x, y, "-", R, R)
    prueba(x, y+"B", "-", R, Z)

seccion = "enlace_bajada"
for x, y in product(DD + (YY,), K):
    if x != DD[0] or y in K[:2]:
        prueba(x, y, "+", fin=B)
for x, y in (("SL", "SL"), ("XX", "SL"), ("XX", "XX")):
    prueba(x, y, "+", B, B)
    prueba(x+"L", y+"B", "+", B, Z)

seccion = "entrada_comun"
for w, ini in product(("LS", "XX"), (Z, C)):
    prueba("XX", w, "+", ini, ini)
for w in ("LS", "XX", "SL"):
    inv = w == "SL"
    for j, ini in [(0, Z), (1, C)]:
        z = ("B" if j == 0 else "X") + "S"
        z = z[::-1] if inv else z
        cuenta(z, 1, 2+j, j, inferior=True)
        prueba(z, w, "+", ini, B)
    prueba("SL" if inv else "LS", w, "+", B, B)
prueba("XX", "SL", "+", B, B)
prueba("L", "L", "+", B, B)

seccion = "entrada_bajada"
for w in AA + (YY,):
    for j, z in enumerate(("CBS" if w == "CLS" else "SBC", "XS")):
        cuenta(z, 1, 3, j, inferior=True)
        prueba(z, w, "+", fin=B)
    for z, ini in (("XXC", Z), ("XX", C)):
        cuenta(z, 2, 3 - ini[0], 2, inferior=True)
        prueba(z, w, "+", fin=ini)
for j, z in enumerate(("SCB", "SX", "SXBCX", "SXXX")):
    extra = int(j >= 2)
    cuenta(z, 1+2*extra, 3+2*extra, j, inferior=True)
    prueba(z, "CSL" + "SL"*extra, "+", fin=B)

seccion = "entrada_subida"
for palabras, fila in ((A[:2], ("CLBS", "XLS", "XBXC")),
                       ((A[2], Y), ("CLSB", "XLS", "XXCB")),
                       (D[:2], ("CLSB", "XSL", "XXCB")),
                       (("CXXL",), ("SLCB", "XSL", "XXCB"))):
    for w in palabras:
        for j, z in enumerate(fila):
            cuenta(z, 3, 3, j, inferior=True)
            prueba(z, w, "+", fin=B)
for w in A + (Y,):
    for z, ini in (("XLXC" if w in A[:2] else "XXCL", Z), ("XLX", C)):
        cuenta(z, 4, 3 - ini[0], 2, inferior=True)
        prueba(z, w, "+", fin=ini)
cuenta("XXX", 3, 3, 3, inferior=True)
prueba("XXX", D[0], "+", fin=B)

seccion = "k_alto"
M = ("BSCL", "XSL", "XXCB", "XXX")
N = ("BCLS", "XLS")
for izq, salida in ((M, D[:2]), (N, (D[2], Y))):
    lista(izq, 3, 3)
    for j, w in enumerate(izq):
        for der in ("SLB", "LSB", "XXB"):
            cuenta(w+der, 6, 5, j+der.count("X"), "B")
    for x, y in product(salida, izq[:2]):
        prueba(x, y, "-", fin=R)
prueba("B", "L", "+", fin=B)
prueba("LS", "LS", "+", B, B)

seccion = "c=1"
cuenta("CL", 2, 1, 0, "C")
prueba("CL", "CL")
for j, z in enumerate(("CB", "X")):
    cuenta(z, 1, 1, j, inferior=True)
    prueba(z, "CL", "+", fin=B)
lista(("CBB", "XB"), 2, 1, "B")
for w in ("CBB", "XB"):
    require(any(busca("CL", w, s) for s in "+-"), w)

seccion = "c=3"
lista(D[:2], 4, 3, "C")
lista(("CLSL", "CLCXB", "CXXL"), 4, 3, "C", "-")
lista(("CSLL", "CCXLB", "CXXL"), 4, 3, "C", "+")
F = ("CBSLB", "XSLB", "CBXXB", "XXXB")
G = ("CBLSB", "XLSB", "CBXXB", "XXXB")
lista(F, 4, 3, "B", "+")
lista(G, 4, 3, "B", "-")
for x, y in product(D[:2] + ("CXXL",), F):
    require(any(busca(x, y, s) for s in "+-"), (x, y))

print("Totales", sorted(n.items()), sum(n.values()))
