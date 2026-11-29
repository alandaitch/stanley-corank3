# Control 4 (coordinador): formula de borrado y restriccion para arreglos.
# Afirmacion: si A' = A + L, con L de peso a, entonces
#   H_{A'}(y) = y^a H_A(y) + [a]_y H2(m_1, ..., m_t),
# donde m_i son las masas (en A) de los vertices de A' sobre L (incluye cruces simples: masa = peso de la recta),
# y H2 es la funcion de Hilbert de la matroide de rango 2 con clases de tamanos m_i:
#   (1-y)^2 H2 = 1 - sum_i y^(n-m_i) + (t-1) y^n,  n = sum m_i.
import random, itertools, sys
exec(open('control_coordinador.py').read().split("random.seed")[0])
_t = open('control_coordinador2.py').read()
exec(_t[_t.index("def general_check"):_t.index("random.seed(int")])

def polymul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r

def h2(masses):
    n = sum(masses); t = len(masses)
    num = [0]*(n+1); num[0] += 1
    for m in masses: num[n-m] -= 1
    num[n] += t-1
    # dividir por (1-y)^2: multiplicar por serie 1/(1-y)^2 = sum (k+1) y^k y truncar
    out = [sum(num[i]*(k-i+1) for i in range(k+1)) for k in range(n+1)]
    while out and out[-1] == 0: out.pop()
    return out

def on_line(q, c):
    f = [q[j]-c[j] for j in range(3)]; m = max(f)
    return sum(1 for j in range(3) if f[j] == m) >= 2

random.seed(int(sys.argv[1]))
tot = ok = 0
for trial in range(400):
    m = random.randint(3, 6)
    apex = [(random.randint(-9, 9), random.randint(-9, 9), 0) for _ in range(m)]   # grilla chica: sin PG a menudo
    w = [random.randint(1, 2) for _ in range(m)]
    if sum(w) > 9: continue
    r0 = general_check(apex, w)
    if r0 is None: continue
    cL = (random.randint(-12, 12), random.randint(-12, 12), 0); aL = random.randint(1, 2)
    if any(norm(cL) == norm(c) for c in apex): continue
    if not all(gp(cL, c) for c in apex): continue          # L transversal a cada recta vieja
    r1 = general_check(apex + [cL], w + [aL])
    if r1 is None: continue
    # masas de los vertices sobre L: agrupar las rectas viejas por su punto de cruce con L
    groups = {}
    for c, a in zip(apex, w):
        groups.setdefault(inter(cL, c), 0); groups[inter(cL, c)] += a
    masses = list(groups.values())
    H0, H1 = r0[0], r1[0]
    pred = [0]*(max(len(H0)+aL, sum(masses)+aL) + 2)
    for i, x in enumerate(H0): pred[i+aL] += x
    R = polymul([1]*aL, h2(masses))
    for i, x in enumerate(R): pred[i] += x
    while pred and pred[-1] == 0: pred.pop()
    tot += 1
    if pred == H1: ok += 1
    elif tot - ok <= 3: print("DIFERENCIA", apex, w, cL, aL, masses, H0, H1, pred)
print("casos:", tot, "| formula correcta:", ok)
