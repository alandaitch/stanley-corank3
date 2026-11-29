# Control del Lema del nervio: Phi_A(Q) = sum_{S en C, S >= Q} (-1)^{|S-Q|}.
# C = clausura hacia abajo de los soportes de los vertices acotados.
# Tambien controla: todo par de rectas esta en C.
# Uso: python3 nervio.py [semilla] [casos]
import os, sys, random, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "arreglos"))
from arreglo import celdas, suma_formal, soporte

def nervio(cel):
    tops = set(soporte(t) for d, t in cel if d == 0)
    C = set()
    for T in tops:
        for k in range(1, len(T) + 1):
            for S in itertools.combinations(sorted(T), k):
                C.add(frozenset(S))
    return C

def phi_nervio(C):
    phi = {}
    for Q in C:
        v = sum((-1) ** (len(S) - len(Q)) for S in C if Q <= S)
        if v:
            phi[Q] = v
    return phi

sem = int(sys.argv[1]) if len(sys.argv) > 1 else 1
casos = int(sys.argv[2]) if len(sys.argv) > 2 else 300
rnd = random.Random(sem)
malos = 0
for c in range(casos):
    k = rnd.randint(2, 7)
    R = rnd.choice([2, 3, 4, 6])
    ap = [(rnd.randint(0, R), rnd.randint(0, R)) for _ in range(k)]
    cel = celdas(ap)
    phi, caras = suma_formal(cel)
    C = nervio(cel)
    pares = all(frozenset(p) in C for p in itertools.combinations(range(k), 2))
    if phi != phi_nervio(C) or not pares:
        malos += 1
        print("FALLA", ap, phi, phi_nervio(C), pares)
print("casos", casos, "fallas", malos)
