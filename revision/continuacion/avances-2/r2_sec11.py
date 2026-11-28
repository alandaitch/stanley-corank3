# Segunda pasada: lema 10.0', teorema 10.1' y condición (estrella). Código propio.
# Repite el muestreo de r2_sec10_cota.py (misma semilla, mismo consumo del generador)
# y evalúa (estrella) en cada caso, con búsqueda sobre todos los órdenes de los grupos.
import random, sys, itertools
from collections import Counter
from r2_nucleo import *
from r2_insercion import insertar
from r2_sec10 import ag, q1_de
from r2_sec10_cota import intento

def phi_de(Gs):
    n, K, L0, mL = perfil(Gs); k = n - K
    J = max(mL) - 1 if mL else 0
    R = [sum(max(m - i, 0) for m in mL) for i in range(1, J + 1)]
    return (lambda s: 1 + sum(1 for r in R if min(r, k) >= s)), k

def estrella(orden, phi, kp):
    cs = list(itertools.accumulate(orden))
    cr = cs[-1]
    for Z in range(0, min(kp, cr)):
        nxt = min(c for c in cs if c >= Z + 1)
        if nxt > Z + 1 + phi(Z + 1):
            return False
    return True

def orden_estrella(sizes, phi, kp):
    for perm in set(itertools.permutations(sizes)):
        if estrella(perm, phi, kp):
            return perm
    return None

def construir(pts, lines, x, a, b, orden):
    Sp = [p for p in pts if p != x]
    Gs = Geo(Sp, lines, {p: 1 for p in Sp})
    Gm = gamma_simple(Gs)
    sec = {(m[0], m[2]) for m in Gm if m[1] == 0}
    Gf = Geo(pts, lines, {p: 1 for p in pts})
    g = max(len(L) - 1 for L in Gf.thru(x))
    E = escalera(list(orden) + [g])
    if not sec <= E:
        return False, "sección fuera de E"
    # pegado (15) con pesos: dilatar Gamma y la escalera, apilar en y
    I0 = dilatar(Gm, b)
    Eb = escalera([b * c for c in orden] + [b * g])
    I = {(xx, yy + a, zz) for (xx, yy, zz) in I0} | {(xx, yy, zz) for (xx, zz) in Eb for yy in range(a)}
    w = {p: b for p in Sp}; w[x] = a
    return verificar(I, hvec(Geo(pts, lines, w)))

def datos_x(pts, lines, x):
    Sp = [p for p in pts if p != x]
    Gs = Geo(Sp, lines, {p: 1 for p in Sp})
    phi, kp = phi_de(Gs)
    Gf = Geo(pts, lines, {p: 1 for p in pts})
    sizes = sorted((len(L) - 1 for L in Gf.thru(x)), reverse=True)
    return Gs, phi, kp, sizes[1:]

def lema100p(Gs):
    n, K, L0, mL = perfil(Gs)
    comps = dprima_pisos(n, K, mL)
    phi, k = phi_de(Gs)
    return all(c[0] >= phi(s) for s, c in enumerate(comps, 1))

def main(N=1500):
    rng = random.Random(11)
    st = Counter(); ej = []
    for it in range(N):
        q = rng.choice((5, 7)); P, Ls = pg(q) if rng.random() < .6 else ag(q)
        x = rng.choice(P)
        Lx = [L for L in Ls if x in L]
        rng.shuffle(Lx)
        sub = {x}
        nlarg = rng.randint(2, 4)
        for L in Lx[:nlarg]:
            sub |= set(rng.sample(sorted(L - {x}), rng.randint(2, len(L) - 1)))
        resto = [p for p in P if p not in sub]
        sub |= set(rng.sample(resto, rng.randint(1, 6)))
        sub = sorted(sub)
        a = rng.choice([1, 2, 3]); b = rng.choice([1, 2])
        r = intento(sub, Ls, x, a, b, rng)
        if r is None: continue
        exceso, algun, q1, tam = r
        Gs, phi, kp, otros = datos_x(sub, Ls, x)
        st["lema 10.0' cumplido"] += lema100p(Gs)
        st["casos"] += 1
        o = orden_estrella(otros, phi, kp)
        clase = "dentro de 10.1" if exceso <= 0 else ("exceso %d, receta al azar %s" % (min(exceso, 3), "funciona" if algun else "falla"))
        st[(clase, "estrella" if o else "sin estrella")] += 1
        if o is not None:
            ok, why = construir(sub, Ls, x, a, b, o)
            st[(clase, "estrella", "ideal " + ("ok" if ok else "FALLA " + why))] += 1
            if not ok: ej.append((sorted(sub), x, a, b, o, why))
    for k in sorted(st, key=str): print(k, st[k])
    for e in ej[:5]: print("EJ", e)

if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1500)
