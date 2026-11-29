# Contraejemplo a la Conjetura 10.9 (pérdida <= x-1): espacio lineal explícito de 24 puntos.
# Puntos: a (0); L0 = {a} + P, P = 1..9; L1 = {a} + Q, Q = 10..18; Z = 19..23.
# Rectas largas: L0, L1, ocho rectas {z,z',p,q} y diecinueve rectas {z,p,q}. El resto son pares.
# El programa construye las rectas, verifica que es un espacio lineal y mide la pérdida
# con el código del autor (dprime_chains, pisos_con_cola) y con el código propio (base.py).
import sys, os, itertools, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "pesos-uno-y-dos"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "dprima-grueso"))

def construir(J=8, z=5, n4=8, t=19, semilla=1, intentos=200):
    """Dos rectas de J+2 puntos que se cortan en a, z puntos más, n4 rectas de cuatro y t de tres.
    Devuelve None si no logra armar el espacio en la cantidad de intentos dada."""
    a = 0
    P = list(range(1, J + 2))                  # L0 menos a
    Q = list(range(J + 2, 2*J + 3))            # L1 menos a
    Z = list(range(2*J + 3, 2*J + 3 + z))
    m = 2*J + 3 + z
    rng = random.Random(semilla)
    for _intento in range(intentos):
        usados = set()                         # pares ya cubiertos por rectas largas
        largas = [frozenset([a] + P), frozenset([a] + Q)]
        for y in largas:
            usados |= {frozenset(c) for c in itertools.combinations(y, 2)}
        pares = list(itertools.combinations(Z, 2))
        rng.shuffle(pares)
        ok = True
        pedidos = [list(c) for c in pares[:n4]]
        zs = [rng.choice(Z) for _ in range(t)]
        pedidos += [[zz] for zz in zs]
        for base in pedidos:
            hecho = False
            for _ in range(200):
                y = frozenset(base + [rng.choice(P), rng.choice(Q)])
                ps = {frozenset(c) for c in itertools.combinations(y, 2)}
                if not (ps & usados):
                    usados |= ps
                    largas.append(y)
                    hecho = True
                    break
            if not hecho:
                ok = False
                break
        if ok:
            break
    else:
        return None
    L = list(largas)
    for c in itertools.combinations(range(m), 2):
        if frozenset(c) not in usados:
            L.append(frozenset(c))
    return m, L

def verificar_espacio(m, L):
    cuenta = {}
    for y in L:
        for c in itertools.combinations(sorted(y), 2):
            cuenta[c] = cuenta.get(c, 0) + 1
    assert len(cuenta) == m*(m - 1)//2 and all(v == 1 for v in cuenta.values()), "no es espacio lineal"
    assert all(len(y) < m for y in L)

def perdida_autor(m, L, L0):
    from dprima import dprime_chains      # código del autor
    from g0b import pisos_con_cola        # código del autor
    big = len(L0)
    x = m - big
    ch, why = dprime_chains(m, big, [len(y) for y in L if y != L0 and len(y) >= 3])
    assert ch is not None
    fl = pisos_con_cola(m, big, ch, orden=True)
    rs = [r for c, r in fl]
    Us = [c.count(1) for c, r in fl]
    Lp = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
    return Lp, x, ch, rs, Us, [c for c, r in fl]

def perdida_propia(m, L, L0):
    from base import dprima, pisos
    K = len(L0)
    ch = dprima(m, K, [len(y) for y in L if y != L0 and len(y) >= 3])
    out = {}
    for orden in (True, False):
        fl = pisos(m, K, ch, orden=orden)
        rs = [r for c, r, U in fl]
        Us = [U for c, r, U in fl]
        out[orden] = sum(U - min(r, rp) for U, r, rp in zip(Us, rs, [10**9] + rs[:-1]))
    return out

if __name__ == "__main__":
    args = [int(v) for v in sys.argv[1:]] or [8, 5, 8, 19]
    m, L = construir(*args)
    verificar_espacio(m, L)
    big = max(len(y) for y in L)
    print("puntos:", m, " recta máxima:", big, " rectas:", len(L))
    print("rectas de tres o más puntos:")
    for y in sorted((sorted(y) for y in L if len(y) >= 3), key=lambda y: (-len(y), y)):
        print("  ", y)
    for L0 in [y for y in L if len(y) == big]:
        Lp, x, ch, rs, Us, comps = perdida_autor(m, L, L0)
        print("L0 =", sorted(L0))
        print("  cadenas:", ch)
        print("  r_j:", rs)
        print("  U_j:", Us)
        print("  pérdida (código del autor, regla 10.3):", Lp, " x-1 =", x - 1, " ->", "CONTRAEJEMPLO" if Lp > x - 1 else "sin falla")
        print("  pérdida (código propio) con regla 10.3 y sin ella:", perdida_propia(m, L, L0))
        for j, c in enumerate(comps, start=1):
            print("   piso", j, c)
