"""Revisión independiente de DESFASE_C_MAYOR.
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
A, D, Y = ("CLS", "CBXC", "CXX"), ("CSL", "CCXB", "CXX"), "CXCB"
lista(A, 2, 3, "C", "-", True)
lista(D, 2, 3, "C", "+", True)
cuenta(Y, 2, 3, 1, "C")
for w in A:
    prueba(w, Y, "-")
for w in D:
    prueba(Y, w, "-")

seccion = "entrada"
for w in A + (Y,):
    for j, z in enumerate(("CBS" if w == "CLS" else "SBC", "XS")):
        cuenta(z, 1, 3, j, inferior=True)
        prueba(z, w, "+", fin=B)
    for z, ini in (("XXC", Z), ("XX", C)):
        cuenta(z, 2, 3 - ini[0], 2, inferior=True)
        prueba(z, w, "+", fin=ini)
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

seccion = "n=1"
F = ("CBSB", "XSB")
lista(F, 2, 3, "B")
for x, y in product(D + (A[0], Y), F):
    require(any(busca(x, y, signo) for signo in "+-"), (x, y))

seccion = "subida"
I, J = ("BSC", "XS"), ("SBC", "SX")
for izq in (I, J):
    lista(izq, 1, 3)
    for j, w in enumerate(izq):
        for der in ("SLB", "LSB", "XXB"):
            cuenta(w + der, 4, 5, j + 2 * (der == "XXB"), "B")
for w in ("SLB", "LSB", "XXB"):
    prueba(w, w)
for x, y in (("SLB", "XXB"), ("XXB", "LSB")):
    prueba(x, y, "+")
    prueba(y, x, "-")
for w in I:
    prueba(A[0], w, "-", fin=R)
for x, y in product(D + (Y,), J):
    prueba(x, y, "-", fin=R)
for x, y in (("SL", "SL"), ("SL", "XX"), ("XX", "XX")):
    prueba(x, y, "-", R, R)
    prueba(x, y+"B", "-", R, Z)

seccion = "bajada"
K, L = ("SBCL", "SXL", "XXCB", "XXX"), ("LSBC", "LSX", "XXCB", "XXX")
lista(K, 3, 3, sube="+")
lista(L, 3, 3, sube="-")
prueba("SB", "SB")
for izq in (K, L):
    for j, w in enumerate(izq):
        cuenta(w + "SB", 4, 5, j, "B")
for x, y in product(D + (Y,), K[:2]):
    prueba(x, y, "+", fin=B)
for x, y in (("SL", "SL"), ("XX", "SL"), ("XX", "XX")):
    prueba(x, y, "+", B, B)
for x in ("SL", "XX"):
    prueba(x, "SB", "+", B, Z)

print("Totales", sorted(n.items()), sum(n.values()))
