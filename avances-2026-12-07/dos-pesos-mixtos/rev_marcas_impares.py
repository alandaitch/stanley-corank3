"""Revisión independiente de MARCAS_IMPARES y ORUGAS_IMPARES.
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
for b,c in product(range(1,8,2), repeat=2):
    if abs(b-c)>2 or b+c>12:
        continue
    h = min(b,c)//2
    X = lambda j: "X"*j
    P = lambda j: X(j) + ("BS" if j%2 else "C") + "LS"*(h-(j+1)//2)
    Q = lambda j: "LS"*(h-(j+1)//2) + ("LC" if j%2 else "B") + X(j)
    U = lambda j: X(j) + ("C" if j%2 else "BS") + "LS"*(h-j//2)
    V = lambda j: X(j) + ("B" if j%2 else "CL") + "SL"*(h-j//2)
    N = lambda j: X(j) + "LS"*(h-j//2)
    S0 = "S" if b<c else ""
    L0 = "L" if b>c else ""
    base = {j: S0 + P(j) + L0 for j in range(2*h+1)}
    if b>c==1:
        base[1] = "XB"
    uno = {j: "C"+(Q(j)+L0 if b>=c else U(j))
           for j in range(min(b,c-1)+1)}
    dos = {j: S0+N(j)+L0 for j in range(1,2*h+2,2)}
    tres = {j:(S0+P(j) if b<=c else V(j))+"B"
            for j in range(min(b-1,c)+1)}
    alt = uno if b>=c else {j: "CS"+Q(j) if j<=2*h else "CC"+X(j)
                            for j in range(2*h+2)}
    f = lambda m: 2 if b>c and m==4*h+4 else (0,-1,0,1)[m%4]
    F = lambda m: (-2,-1,0,-1)[m%4] if m else 0
    G = lambda m: (-2,-1,-2,-3)[m%4] if m else 0
    for g,r,abajo in ((base, "", True), (uno, "C",False),(dos,"",False),
                      (tres,"B",False),(alt,"C",False)):
        for j,w in g.items():
            cuenta(w,b-abajo,c,j,r,abajo)
            if g is not dos:
                fn = f if b>=c else F if g is uno else G
                for m,d in cortes(w, True):
                    require(2*d-m==fn(m), (b,c,w,m,d))
            if g is alt:
                require(w[-1] in "BLX", (b,c,w))
    seccion = "marcas"
    for x,y in product(base.values(), uno.values()):
        prueba(x,y,"+",fin=B)
    for g in (uno,tres):
        for x,y in product(g.values(), repeat=2):
            prueba(x,y)
    for x,y in product(uno.values(),tres.values()):
        prueba(x,y,"+-" if b>=c else "-")
    for x,y in product(uno.values(),dos.values()):
        prueba(x,y,"+" if b>=c else "-")
    for i,j in product(dos,repeat=2):
        if i<=j:
            prueba(dos[i],dos[j],"-")
    for x,y in product(dos.values(),tres.values()):
        prueba(x,y,"-")
    seccion = "orugas"
    R0 = list(alt.values()) + list(tres.values())
    for x,y in product(base.values(), R0 + list(dos.values())):
        prueba(x,y,"+",fin=B)
    for x,y in product(dos.values(), R0):
        prueba(x,y,"-")
    for x,y in product(R0,repeat=2):
        prueba(x,y)

print("Totales", sorted(n.items()), sum(n.values()))
