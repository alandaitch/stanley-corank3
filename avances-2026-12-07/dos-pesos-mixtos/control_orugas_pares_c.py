"""Control de ORUGAS_PARES_C.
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

for h in range(1, 3):
    m = 2*h
    r = []
    p = []
    b = []
    a = []
    z = []
    e = []
    t = []
    g = []
    for j in range(m+1):
        k = h-1-j//2
        x = "X"*j
        r.append("SL"*(h-(j+1)//2)+("SB" if j%2 else "C")+x+"C")
        a.append("C"+x+("BS" if j%2 else "C")+"LS"*(h-(j+1)//2))
        if j%2 == 0:
            g.append(x+"SL"*(h-j//2)+"S")
            cuenta(g[-1], m, m+2, j)
        if j == m:
            z.append("CC"+x)
            cuenta(z[-1], m, m+2, m, "C")
        else:
            p.append("SL"*k+("C" if j%2 else "SB")+x+"S")
            b.append(p[-1]+"B")
            if j%2:
                t.append("C"+x+"SL"*k+"SB")
            else:
                t.append("C"+x+"C"+"LS"*k+"BSB")
            e.append(a[j][:-2]+"SL" if j<m-1 else "C"+x+"SB")
            cuenta(p[j], m-1, m+2, j, inferior=True)
            cuenta(b[j], m, m+2, j, "B")
            cuenta(e[j], m, m+2, j, "C")
            if j%2:
                cuenta(t[j], m, m+2, j, "C")
            else:
                cuenta(t[j][:-3]+"L"+"S", m, m+2, j, "C")
                require(t[j][-3:]=="BSB", t[j])
            require(e[j][-1] in "BL" and t[j][-1] == "B", (e[j], t[j]))
        cuenta(a[j], m, m+2, j, "C")
        cuenta(r[j][::-1], m, m+2, j, "C")
    seccion = "entrada"
    for x,y in product(p, b+r+g):
        prueba(x, y, "+", fin=B)
    for i,x in enumerate(g):
        for y in g[i:]:
            prueba(x, y, "+")
        for y in b+r:
            prueba(x,y,"-")
    seccion = "general"
    for x,y in product(b+r, r):
        prueba(x,y,"+")
    for x,y in product(r,b):
        prueba(x,y,"-")
    for x,y in product(b+e+t,b):
        prueba(x,y,"+")
    seccion = "normal"
    for x,y in product(r+a,a+t):
        prueba(x,y,"-")
    seccion = "saturada"
    for x,y in product(b,z):
        prueba(x,y,"-")
    for x,y in product(z,a+t):
        prueba(x,y,"+")
    seccion = "especial"
    for x,y in product(b,e):
        prueba(x,y,"-")
    for x,y in product(e,e):
        prueba(x,y,"+" if y==e[-1] else "-")

print("Totales", sorted(n.items()), sum(n.values()))
