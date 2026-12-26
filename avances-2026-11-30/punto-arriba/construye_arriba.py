"""Construccion completa de la variante 'punto pesado borrado arriba' y verificacion del multicomplejo.
p fuera de L_0. Pisos finos s=1..k' (puntos unitarios fuera de L_0), torre de p al final de cada piso,
cadenas de D original en el tablero B'' (filas llenas truncadas a k'-1), piso grueso final de p (K unos).
Verifica: ideal de orden, pureza y funcion de Hilbert = h(N(a)^*)."""
import os, sys, pickle, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, "..", "..", "avances-2026-11-29", "algoritmo-t")))
from control_teorema_od import run_original_D, nu_from_ms
from tablero_arriba import todas_las_rectas

def Tn(j): return (j + 1) * (j + 2) // 2 if j >= 0 else 0

def hvec(m, L, a):
    n = sum(a); d = [sum(1 for x in L if q in x) for q in range(m)]
    return [Tn(t) - sum(Tn(t - n + sum(a[q] for q in x)) for x in L)
            + sum((d[q] - 1) * Tn(t - n + a[q]) for q in range(m)) for t in range(n - 2)]

def datos(m, L, p, L0):
    K = len(L0); kp = m - K - 1
    ms_p = [len(x) - 1 for x in L if p in x]
    d = len(ms_p)
    hmax = max(ms_p)
    Z = [sum(max(0, mi - c) for mi in ms_p) for c in range(1, hmax)]
    # perfil de la torre: x_s no creciente, multiconjunto {0^(d-K)} U {x>=1 : #{m_i > x}}
    xs = []
    for x in range(hmax - 1, 0, -1):
        xs += [x] * sum(1 for mi in ms_p if mi > x)
    xs += [0] * (d - K)
    assert len(xs) == kp, (len(xs), kp)
    ms = [len(x) - 1 for x in L if p not in x and tuple(x) != tuple(L0)]
    nu = nu_from_ms(ms)
    # tablero B'': filas llenas truncadas a k'-1
    r_full = K - sum(1 for z in Z if z == kp)
    holes = [z for z in Z if z < kp]
    return K, kp, xs, Z, r_full, holes, nu

def cadenas_D(kp, r_full, holes, nu):
    if len(nu) <= 1 or max(nu) == 0:
        return True, []
    # filas de largo k'-1: r_full llenas + la parcial k'-1 si no es agujero
    kk = kp - 1
    if kk < 1:
        return (max(nu) == 0), []
    r2 = r_full + (0 if (kp - 1) in holes else 1)
    h2 = [z for z in holes if z < kk]
    ok, ch, razon, W = run_original_D(kk, r2, h2, nu)
    return ok, ch

def pisos(kp, xs, a_p, chains, n):
    """Composiciones pi_1..pi_k' segun la construccion de MT (items en orden fijo: cadenas, luego torre)."""
    def anchos(s):
        t = []
        for ch in chains:
            t.append(1 + sum(1 for v in ch if v >= s) if ch[0] >= s else 0)
        t.append(a_p + xs[s - 1])
        return t
    # piso 1
    t1 = anchos(1)
    W1 = n - 1
    sand = W1 - sum(t1)
    assert sand >= 0, 'capacidad piso 1'
    comp = []   # lista de (item, ancho) ; item=-1 arena
    for i, w in enumerate(t1):
        if w > 0: comp.append([i, w])
    # arena al final de las cadenas pero antes de la torre: la torre va ultima
    torre = comp.pop()
    comp += [[-1, 1] for _ in range(sand)] + [torre]
    res = [[w for _, w in comp]]
    for s in range(1, kp):
        ta, tb = anchos(s), anchos(s + 1)
        afect = [i for i in range(len(ta)) if ta[i] > tb[i]]
        nuevo = []
        ult = None
        for it, w in comp:
            if it >= 0 and it in afect:
                if tb[it] >= 1:
                    nuevo.append([it, w - 1]); nuevo.append([-2, 1]); ult = len(nuevo) - 1
                else:
                    nuevo.append([-1, 1]); nuevo.append([-2, 1]); ult = len(nuevo) - 1
            else:
                nuevo.append([it, w])
        if ult is not None:
            del nuevo[ult]
        else:
            for j in range(len(nuevo)):
                if nuevo[j][0] < 0:
                    del nuevo[j]; break
            else:
                raise ValueError('sin arena para borrar en piso %d' % (s + 1))
        comp = [[-1 if it == -2 else it, w] for it, w in nuevo]
        assert sum(w for _, w in comp) == n - (s + 1)
        res.append([w for _, w in comp])
    return res

def escalera(comp):
    W = sum(comp); cortes = []; acc = 0
    for w in comp[:-1]:
        acc += w; cortes.append(acc)
    return W, cortes

def multicomplejo(capas):
    """capas: lista de (composicion, grosor). Devuelve conjunto de (u,v,z)."""
    G = set(); z0 = 0
    for comp, tau in capas:
        W, cortes = escalera(comp)
        celdas = set()
        for l in cortes:
            for u in range(W - l):
                for v in range(l):
                    celdas.add((u, v))
        for z in range(z0, z0 + tau):
            for (u, v) in celdas:
                G.add((u, v, z))
        z0 += tau
    return G

def verifica(G, h, n):
    for (u, v, z) in G:
        for w in ((u - 1, v, z), (u, v - 1, z), (u, v, z - 1)):
            if min(w) >= 0 and w not in G: return 'no es ideal'
    cnt = [0] * (n - 2)
    for (u, v, z) in G:
        d = u + v + z
        if d >= n - 2: return 'grado alto'
        cnt[d] += 1
    if cnt != h: return 'Hilbert'
    for (u, v, z) in G:
        if u + v + z < n - 3 and not any(w in G for w in ((u + 1, v, z), (u, v + 1, z), (u, v, z + 1))):
            return 'no puro'
    return 'ok'

def prueba(m, L, p, L0, a_p):
    a = [1] * m; a[p] = a_p; n = sum(a)
    K, kp, xs, Z, r_full, holes, nu = datos(m, L, p, L0)
    ok, ch = cadenas_D(kp, r_full, holes, nu)
    if not ok: return 'D falla'
    try:
        P = pisos(kp, xs, a_p, ch, n)
    except (AssertionError, ValueError) as e:
        return 'pisos: ' + str(e)
    capas = [(c, 1) for c in P] + [([1] * K, a_p)]
    # anidamiento de la ultima transicion (ventana a_p) se verifica en el multicomplejo
    G = multicomplejo(capas)
    return verifica(G, hvec(m, L, a), n)

if __name__ == '__main__':
    BASE = os.path.normpath(os.path.join(AQUI, '..', '..'))
    c10 = pickle.load(open(os.path.join(BASE, 'catalog3_10.pkl'), 'rb'))
    from collections import Counter
    for m in range(5, 10):
        res = Counter()
        for big in c10[m]:
            L = todas_las_rectas(m, big)
            for p in range(m):
                cands = [x for x in L if p not in x and len(x) < m - 1]
                if not cands: continue
                K = max(len(x) for x in cands)
                L0 = [x for x in cands if len(x) == K][0]
                for a_p in (1, 2, 3, 5):
                    res[prueba(m, L, p, L0, a_p)] += 1
        print('m =', m, dict(res), flush=True)
