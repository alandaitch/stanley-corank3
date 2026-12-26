"""Control de ORUGAS_PARES_B.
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

for h in range(1,3):
    m=2*h
    a=[]
    r=[]
    b=[]
    g=[]
    for j in range(m+1):
        t=h-1-j//2
        v=h-(j+1)//2
        x="X"*j
        if j < m:
            a.append("C"+x+("B" if j%2 else "CL")+"SL"*t+"L")
            r.append("SL"*t+("C" if j%2 else "SB")+x+"L")
            cuenta(a[j],m+2,m,j,"C")
            cuenta(r[j],m+1,m,j,inferior=True)
        if j%2==0:
            g.append(x+"SL"*v+"L")
            cuenta(g[-1],m+2,m,j)
        b.append(x+("C"+"LS"*v+"L" if j%2 else "B"+"SL"*v)+"B")
        cuenta(b[-1],m+2,m,j,"B")
    seccion="entrada"
    for x,y in product(r,g+a+b):
        prueba(x,y,"+",fin=B)
    seccion="aislados"
    for i,x in enumerate(g):
        for y in g[i:]:
            prueba(x,y,"+")
        for y in a:
            prueba(x,y,"-")
        for y in b:
            prueba(x,y,"+")
    seccion="marcas"
    for x,y in product(a,a):
        prueba(x,y)
    for x,y in product(b,b):
        prueba(x,y)
    for x,y in product(a,b):
        prueba(x,y,"+")
        prueba(y,x,"-")

print("Totales", sorted(n.items()), sum(n.values()))
