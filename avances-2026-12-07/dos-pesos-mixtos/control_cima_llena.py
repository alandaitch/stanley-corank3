"""Control de la forma del primer prefijo malo en la inserción por peso.

Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este código.

Usa las funciones de control_ultimo_punto_libre.py. Sortea sistemas de ternas de 7 a 12 puntos con pesos enteros.
Cuando el orden completo no tiene pila, busca el primer prefijo malo y comprueba dos hechos en esa muestra:
  1. el punto más pesado del prefijo es colineal con todos los demás puntos del prefijo;
  2. el segundo y el tercer punto más pesados del prefijo son colineales.
Después comprueba tres núcleos malos de 11 puntos, hallados en una exploración a mayor escala.
Al final enumera las disposiciones alcanzables en sistemas de 6 a 9 puntos. Mide la propiedad local:
¿cada disposición alcanzable de la palabra anterior a la cima admite una disposición compatible de la cima?
Otra parte usa el orden de inserción libre con 9 puntos. Comprueba dos testigos:
la disposición decreciente y el valle canónico pueden no ser cimas alcanzables.
Después comprueba una excepción de 10 puntos: un primer prefijo malo cuya cima tiene una letra suelta.
Al final comprueba el Lema F en una muestra: una cima con a lo sumo una pareja siempre tiene continuación.
Comprueba ejemplos. No prueba ningún enunciado general.
Uso: python3 -B control_cima_llena.py [--escala N]
"""
import os
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
_fuente = open(os.path.join(AQUI, "control_ultimo_punto_libre.py")).read()
_corte = "# ------------------------------------------------- Parte 1: último punto libre\n"
assert _fuente.count(_corte) == 1
exec(_fuente.split(_corte)[0])
# Clase Espacio, compatible, formas y en_valle del control principal (orden de inserción libre).
exec(_fuente[_fuente.index("class Espacio:"):_fuente.index('print("Parte 5.')])
exec(_fuente[_fuente.index("def en_valle(masas):"):_fuente.index("# Una disposición sin predecesor")])

T0 = time.time()
rng = random.Random(2026121409)
N = 120000 * ESCALA
cuenta = Counter()
tipos = Counter()
for _ in range(N):
    r = rng.random()
    m = rng.choice((7, 8, 9, 10, 11, 12))
    if r < 0.35:
        tr = sistema_grande(m, rng)
    elif r < 0.8:
        tr = sistema_al_azar(m, rng, rng.choice((0.7, 0.85, 1.0)))
    elif r < 0.9:
        # STS(9), entero o sin una, dos o tres ternas.
        m = 9
        q = list(range(9))
        rng.shuffle(q)
        tr = rotula(S9, dict(enumerate(q)))
        for _ in range(rng.randint(0, 3)):
            tr.remove(rng.choice(tr))
    else:
        # Plano de Fano, entero o sin una recta.
        m = 7
        q = list(range(7))
        rng.shuffle(q)
        tr = rotula(T2, dict(enumerate(q)))
        if rng.random() < 0.5:
            tr.remove(rng.choice(tr))
    a = pesos_al_azar(m, rng)
    if pila_real(m, tr, a, list(range(m))):
        continue
    k = primer_prefijo_malo(m, tr, a)
    trk = restringe(tr, k)
    f, g, g1 = k - 1, k - 2, k - 3
    grado = sum(1 for T in trk if f in T)
    # 1. La cima del prefijo es colineal con todos los demás puntos.
    assert 2 * grado == k - 1, (trk, a[:k])
    # 2. El segundo y el tercer punto más pesados son colineales.
    x1 = tercero(trk, g, g1)
    assert x1 is not None, (trk, a[:k])
    cuenta["primeros prefijos malos"] += 1
    cuenta["prefijo propio"] += k < m
    tipos[(k, len(trk))] += 1
print("Sistemas sorteados:", N)
for clave, valor in cuenta.items():
    print("  ", clave + ":", valor)
print("   Por (puntos, ternas):", sorted(tipos.items()))
print("   En todos, la cima es colineal con todos los demás puntos del prefijo.")
print("   En todos, el segundo y el tercer punto más pesados son colineales.")

# ------------------------------------------------- Tres núcleos malos de 11 puntos
ONCE = [
    ([(0, 1, 8), (0, 2, 3), (0, 4, 7), (0, 5, 6), (0, 9, 10), (1, 2, 9), (1, 3, 5), (1, 4, 10), (1, 6, 7),
      (2, 4, 5), (2, 8, 10), (3, 4, 8), (3, 6, 10), (3, 7, 9), (4, 6, 9), (5, 7, 10), (5, 8, 9)],
     [1000036, 1000170, 1000241, 1000508, 1000580, 1000628, 1000631, 1000635, 1000660, 1000756, 1000893]),
    ([(0, 1, 2), (0, 3, 7), (0, 5, 8), (0, 9, 10), (1, 3, 8), (1, 4, 9), (1, 5, 6), (1, 7, 10), (2, 3, 4),
      (2, 5, 7), (2, 6, 9), (2, 8, 10), (3, 5, 9), (3, 6, 10), (4, 5, 10), (4, 6, 7), (7, 8, 9)],
     [1000000, 1000003, 1000003, 1000004, 1000006, 1000006, 1000008, 1000010, 1000010, 1000011, 1000011]),
    ([(0, 1, 4), (0, 2, 6), (0, 3, 7), (0, 5, 9), (0, 8, 10), (1, 2, 8), (1, 3, 5), (1, 9, 10), (2, 3, 9),
      (2, 7, 10), (3, 4, 8), (3, 6, 10), (4, 5, 10), (4, 6, 9), (5, 6, 7), (7, 8, 9)],
     [1000039, 1000150, 1000191, 1000216, 1000247, 1000412, 1000469, 1000473, 1000502, 1000526, 1000722]),
]
print("Tres núcleos malos de 11 puntos.")
for tr, a in ONCE:
    tr = [list(T) for T in tr]
    # Dos ternas comparten a lo sumo un punto y los pesos no decrecen.
    assert all(len(set(S) & set(T)) <= 1 for S, T in itertools.combinations(tr, 2))
    assert a == sorted(a) and len(a) == 11
    # El orden por peso no tiene pila y ningún prefijo propio es malo.
    assert not pila_real(11, tr, a, list(range(11)))
    assert primer_prefijo_malo(11, tr, a) == 11
    # La cima es colineal con los otros diez puntos.
    assert sum(1 for T in tr if 10 in T) == 5
    # El segundo y el tercer punto más pesados son colineales.
    assert tercero(tr, 9, 8) is not None
    # La regla estrella elige un último punto válido.
    f, k = regla_estrella(11, tr, a)
    validos = buenos(11, tr, a)
    assert k == 11 and f == tercero(tr, 10, 9) and f in validos
    print("   ternas:", len(tr), " último punto de la regla estrella:", f, " últimos puntos válidos:", validos)
print("   En los tres, el orden por peso no tiene pila y ningún prefijo propio es malo.")
print("   En los tres, la cima es colineal con todos los demás puntos.")
print("   En los tres, la regla estrella elige un último punto válido.")

# ------------------------------------------------- Propiedad local con disposiciones alcanzables
def bloques_de(tr, centro, n):
    """Bloques de la palabra del centro con letras 0..n-1: parejas alineadas con él y letras sueltas."""
    usados, bl = set(), []
    for T in tr:
        if centro in T:
            b = tuple(x for x in T if x != centro and x < n)
            if b:
                bl.append(b)
                usados.update(b)
    return bl + [(x,) for x in range(n) if x not in usados]


def disposiciones_de(bl, a):
    """Disposiciones distintas como pares (cortes interiores, masas de los bloques en orden)."""
    masas = [sum(a[x] for x in b) for b in bl]
    out = set()
    for perm in itertools.permutations(masas):
        out.add((tuple(itertools.accumulate(perm[:-1])), perm))
    return out


def sin_corte_en_zona(cortes_viejos, masas_nuevas, ventana):
    """Lema Z: ningún corte de la disposición vieja cae en una zona (u, v - ventana) de la nueva."""
    u = 0
    for mu in masas_nuevas:
        if any(u < c < u + mu - ventana for c in cortes_viejos):
            return False
        u += mu
    return True


def alcanzables_por_peso(k, tr, a):
    """Disposiciones alcanzables de W_{k-1} en el orden por peso 0, 1, ..., k-1. None si hay más de 6 bloques."""
    R = {((), (a[0],))}
    for c in range(2, k):
        bl = bloques_de(tr, c, c)
        if len(bl) > 6:
            return None
        R = {D for D in disposiciones_de(bl, a) if any(sin_corte_en_zona(B[0], D[1], a[c - 1]) for B in R)}
    return R


rng3 = random.Random(2026121410)
N3 = 20000 * ESCALA
local = Counter()
for _ in range(N3):
    k = rng3.choice((6, 7, 8, 8, 9, 9))
    tr = sistema_grande(k, rng3) if rng3.random() < 0.6 else sistema_al_azar(k, rng3, rng3.choice((0.85, 1.0)))
    a = pesos_al_azar(k, rng3)
    g, f = k - 2, k - 1
    bl_f = bloques_de(tr, f, k - 1)
    R = alcanzables_por_peso(k - 1, tr, a)
    if R is None or len(bl_f) > 6:
        local["omitidos por tener más de 6 bloques"] += 1
        continue
    # La enumeración coincide con la búsqueda de pilas del control principal.
    assert bool(R) == pila_real(k - 1, restringe(tr, k - 1), a[:k - 1], list(range(k - 1)))
    if not R:
        local["con prefijo anterior malo"] += 1
        continue
    D_f = disposiciones_de(bl_f, a)
    sin_A = sum(1 for B in R if not any(sin_corte_en_zona(B[0], D[1], a[g]) for D in D_f))
    assert (sin_A < len(R)) == pila_real(k, tr, a, list(range(k)))
    clase = "cima con letra suelta" if any(len(b) == 1 for b in bl_f) else "cima llena"
    local[clase + ": sistemas"] += 1
    local[clase + ": con alguna disposición alcanzable sin continuación"] += sin_A > 0
    local[clase + ": sin ninguna continuación"] += sin_A == len(R)
# Con letra suelta en la cima siempre hubo continuación.
assert local["cima con letra suelta: sin ninguna continuación"] == 0
# La propiedad local falla en la muestra.
assert local["cima con letra suelta: con alguna disposición alcanzable sin continuación"] > 0
print("Propiedad local, sistemas de 6 a 9 puntos:", N3)
for clave in sorted(local):
    print("  ", clave + ":", local[clave])
print("   La propiedad local falla: hay disposiciones alcanzables sin continuación, aun con letra suelta en la cima.")
print("   Con letra suelta en la cima, alguna disposición alcanzable tuvo continuación en todos los sistemas.")

# ------------------------------------------------- Orden libre con 9 puntos: formas canónicas
print("Orden de inserción libre con 9 puntos. Formas canónicas de la cima.")
TODO9 = (1 << 9) - 1
# Testigo 1: la disposición decreciente no es alcanzable. Plano afín de orden 3.
AG = [(0, 1, 2), (3, 5, 6), (4, 7, 8), (0, 3, 4), (2, 6, 7), (1, 5, 8), (0, 6, 8), (2, 4, 5), (1, 3, 7), (0, 5, 7),
      (2, 3, 8), (1, 4, 6)]
assert all(len(set(S) & set(T)) <= 1 for S, T in itertools.combinations(AG, 2))
a = [7, 7, 1, 7, 1, 7, 2, 30, 2]
E = Espacio(9, AG, a)
F = formas(E.bloques(TODO9, 7))
assert F["decreciente"] == (14, 14, 3, 3) and F["valle"] == (14, 3, 3, 14)
assert not E.alcanzable(TODO9, 7, (14, 14, 3, 3)) and not E.alcanzable(TODO9, 7, (3, 3, 14, 14))
# Ningún centro anterior tiene una disposición compatible con la decreciente ni con la creciente.
resto = TODO9 & ~(1 << 7)
for A in ((14, 14, 3, 3), (3, 3, 14, 14)):
    assert not any(compatible(B, A, a[g]) for g in range(9) if g != 7
                   for B in set(itertools.permutations([b[0] for b in E.bloques(resto, g)])))
assert [A for A in sorted(set(itertools.permutations((14, 14, 3, 3)))) if E.alcanzable(TODO9, 7, A)] == [
    (3, 14, 3, 14), (14, 3, 3, 14), (14, 3, 14, 3)]
print("   Testigo 1: plano afín de orden 3, pesos 7,7,1,7,1,7,2,30,2, último punto 7.")
print("      La disposición decreciente (14,14,3,3) no es alcanzable. Ningún centro anterior es compatible con ella.")
print("      Son alcanzables (3,14,3,14), (14,3,3,14) y (14,3,14,3).")
# Testigo 2: el valle canónico no es alcanzable.
S2 = [(0, 1, 8), (0, 2, 5), (0, 3, 7), (0, 4, 6), (1, 2, 6), (1, 3, 5), (1, 4, 7), (2, 3, 4), (2, 7, 8), (3, 6, 8),
      (4, 5, 8), (5, 6, 7)]
assert all(len(set(S) & set(T)) <= 1 for S, T in itertools.combinations(S2, 2))
a = [1, 2, 11, 13, 18, 22, 22, 24, 38]
E = Espacio(9, S2, a)
F = formas(E.bloques(TODO9, 8))
assert F["valle"] == (40, 35, 3, 35)
assert not E.alcanzable(TODO9, 8, (40, 35, 3, 35))
assert E.alcanzable(TODO9, 8, (40, 3, 35, 35)) and E.alcanzable(TODO9, 8, (35, 35, 3, 40))
print("   Testigo 2: sistema de Steiner de 9 puntos, pesos 1,2,11,13,18,22,22,24,38, último punto 8.")
print("      El valle canónico (40,35,3,35) no es alcanzable. Los valles amplios (40,3,35,35) y (35,35,3,40) sí.")
# Muestra con 9 puntos.
rng4 = random.Random(2026121415)
N4 = 4000 * ESCALA
libre = Counter()
for _ in range(N4):
    r = rng4.random()
    if r < 0.4:
        q = list(range(9))
        rng4.shuffle(q)
        tr = rotula(S9, dict(enumerate(q)))
    elif r < 0.8:
        tr = sistema_grande(9, rng4)
    else:
        tr = sistema_al_azar(9, rng4, rng4.choice((0.7, 1.0)))
    a = pesos_al_azar(9, rng4)
    if rng4.random() < 0.3:
        a = sorted(rng4.choice((1, 2, 7, 7, 30)) for _ in range(9))
    if rng4.random() < 0.5:
        rng4.shuffle(a)
    E = Espacio(9, tr, a)
    for f in range(9):
        bl = E.bloques(TODO9, f)
        F = formas(bl)
        masas = [b[0] for b in bl]
        libre["pares (sistema, último punto)"] += 1
        dec = E.alcanzable(TODO9, f, F["decreciente"])
        val = E.alcanzable(TODO9, f, F["valle"])
        libre["decreciente alcanzable"] += dec
        libre["valle canónico alcanzable"] += val
        amplio = val or any(E.alcanzable(TODO9, f, A) for A in en_valle(masas))
        libre["algún valle amplio alcanzable"] += amplio
        libre["alguna disposición alcanzable"] += amplio or any(
            E.alcanzable(TODO9, f, A) for A in set(itertools.permutations(masas)))
print("   Muestra de", N4, "sistemas de 9 puntos:")
for clave in ("pares (sistema, último punto)", "decreciente alcanzable", "valle canónico alcanzable",
              "algún valle amplio alcanzable", "alguna disposición alcanzable"):
    print("     ", clave + ":", libre[clave])

# ------------------------------------------------- Excepción de 10 puntos: cima con letra suelta
print("Primer prefijo malo de 10 puntos cuya cima tiene una letra suelta.")
TR10 = [[1, 2, 7], [2, 5, 8], [6, 7, 8], [3, 4, 8], [0, 5, 7], [2, 6, 9], [3, 7, 9], [1, 8, 9], [4, 5, 9]]
assert all(len(set(S) & set(T)) <= 1 for S, T in itertools.combinations(TR10, 2))
for a in ([1, 6, 8, 9, 10, 10, 12, 12, 13, 13], [10, 61, 82, 93, 106, 107, 128, 129, 140, 141]):
    assert a == sorted(a)
    # El prefijo de 9 puntos tiene pila. El de 10 no. Ningún prefijo menor es malo.
    assert pila_real(9, restringe(TR10, 9), a[:9], list(range(9)))
    assert not pila_real(10, TR10, a, list(range(10)))
    assert primer_prefijo_malo(10, TR10, a) == 10
    # La cima tiene cuatro parejas y la letra suelta 0.
    bl = bloques_de(TR10, 9, 9)
    assert sorted(bl) == [(0,), (1, 8), (2, 6), (3, 7), (4, 5)]
    # Segunda comprobación, por enumeración: ninguna disposición alcanzable de W_8 tiene continuación.
    R = alcanzables_por_peso(9, TR10, a)
    D9 = disposiciones_de(bl, a)
    assert R and not any(sin_corte_en_zona(B[0], D[1], a[8]) for B in R for D in D9)
    # Los dos puntos más pesados son colineales. La regla estrella elige un último punto válido.
    f, k = regla_estrella(10, TR10, a)
    validos = buenos(10, TR10, a)
    assert (f, k) == (1, 10) and f == tercero(TR10, 9, 8) and f in validos
    print("   pesos:", a)
    print("      disposiciones alcanzables de W_8:", len(R), " con continuación: 0")
    print("      último punto de la regla estrella:", f, " últimos puntos válidos:", validos)
print("   En los dos vectores de pesos, el prefijo de 9 puntos tiene pila y el de 10 no.")

# ------------------------------------------------- Lema F: cima con a lo sumo una pareja
rng5 = random.Random(2026121416)
N5 = 2000 * ESCALA
lema_f = Counter()
for _ in range(N5):
    k = rng5.choice((5, 6, 7))
    tr = sistema_al_azar(k, rng5, rng5.choice((0.5, 0.8, 1.0)))
    a = pesos_al_azar(k, rng5)
    g, f = k - 2, k - 1
    por_f = [T for T in tr if f in T]
    # Deja a lo sumo una terna por la cima.
    tr = [T for T in tr if f not in T] + por_f[:rng5.randint(0, 1)]
    bl_f = bloques_de(tr, f, k - 1)
    assert sum(1 for b in bl_f if len(b) == 2) <= 1
    D_f = disposiciones_de(bl_f, a)
    for B in disposiciones_de(bloques_de(tr, g, k - 2), a):
        lema_f["disposiciones de la palabra anterior"] += 1
        # Toda disposición de la palabra anterior, alcanzable o no, tiene continuación.
        assert any(sin_corte_en_zona(B[0], D[1], a[g]) for D in D_f)
    lema_f["sistemas"] += 1
    lema_f["sistemas con una pareja en la cima"] += any(len(b) == 2 for b in bl_f)
    lema_f["sistemas con una pareja que contiene al centro anterior"] += any(len(b) == 2 and g in b for b in bl_f)
print("Lema F, sistemas de 5 a 7 puntos con a lo sumo una terna por la cima.")
for clave in ("sistemas", "sistemas con una pareja en la cima", "sistemas con una pareja que contiene al centro anterior",
              "disposiciones de la palabra anterior"):
    print("  ", clave + ":", lema_f[clave])
print("   Todas las disposiciones de la palabra anterior tuvieron continuación.")
print("Fin. Segundos:", round(time.time() - T0, 1))
