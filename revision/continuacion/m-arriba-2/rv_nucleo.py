# Núcleo propio del revisor. No importa código del autor.
# Geometrías ponderadas de rango 3, vector h por conteo, verificador de ideales,
# perfil numérico y construcción literal de la prueba del Teorema P''.
import itertools, random
from math import comb

# ------------------------------------------------------------ geometría
def completar_rectas(npts, rectas3):
    """Agrega las rectas de dos puntos a una lista de rectas de >=3 puntos."""
    rectas = [frozenset(L) for L in rectas3]
    cub = set()
    for L in rectas:
        for a, b in itertools.combinations(sorted(L), 2):
            cub.add((a, b))
    for a, b in itertools.combinations(range(npts), 2):
        if (a, b) not in cub:
            rectas.append(frozenset((a, b)))
    return rectas

def h_conteo(npts, rectas, peso):
    """Vector h de M = N* por conteo de conjuntos generadores de N."""
    n = sum(peso)
    r = n - 3
    def no_gen(k):
        if k == 0:
            return 1
        t = sum(comb(a, k) for a in peso)
        for L in rectas:
            w = sum(peso[p] for p in L)
            t += comb(w, k) - sum(comb(peso[p], k) for p in L)
        return t
    f = [comb(n, n - j) - no_gen(n - j) for j in range(r + 1)]  # independientes de M
    h = [0] * (r + 1)
    for j in range(r + 1):
        # f_j t^j (1-t)^(r-j)
        for i in range(r - j + 1):
            h[j + i] += f[j] * comb(r - j, i) * (-1) ** i
    return h

def h_formula(n, masas_todas):
    """Coeficientes de grado <= n-3 de (1 - sum_{w>=3} y^(n-w))/(1-y)^3."""
    num = [0] * (n + 1)
    num[0] = 1
    for w in masas_todas:
        if w >= 3:
            num[n - w] -= 1
    out = []
    for i in range(n - 2):
        out.append(sum(num[j] * comb(i - j + 2, 2) for j in range(i + 1)))
    return out

# ------------------------------------------------------------ ideal
def escalera(comp):
    W = sum(comp)
    E = set()
    l = 0
    for w in comp[:-1]:
        l += w
        for u in range(W - l):
            for v in range(l):
                E.add((u, v))
    return E

def verificar_pila(pisos, h):
    """pisos: lista de (tau, comp). Devuelve (ok, motivo)."""
    G = set()
    c = 0
    for tau, comp in pisos:
        if len(comp) < 2 or min(comp) < 1:
            return False, "composicion"
        E = escalera(comp)
        for z in range(c, c + tau):
            for (u, v) in E:
                G.add((u, v, z))
        c += tau
    for (u, v, z) in G:
        for d in ((u - 1, v, z), (u, v - 1, z), (u, v, z - 1)):
            if min(d) >= 0 and d not in G:
                return False, "no ideal"
    d = len(h) - 1
    for (u, v, z) in G:
        if u + v + z != d:
            if (u + 1, v, z) not in G and (u, v + 1, z) not in G and (u, v, z + 1) not in G:
                return False, "no puro"
    cnt = [0] * (d + 1)
    for (u, v, z) in G:
        if u + v + z > d:
            return False, "grado"
        cnt[u + v + z] += 1
    if cnt != list(h):
        return False, "hilbert"
    return True, "ok"

def cortes(comp):
    out, l = [], 0
    for w in comp[:-1]:
        l += w
        out.append(l)
    return out

def ventanas_ok(pisos):
    for (t0, c0), (t1, c1) in zip(pisos, pisos[1:]):
        if sum(c1) != sum(c0) - t1:
            return False
        C0 = set(cortes(c0))
        for lp in cortes(c1):
            if not any(l in C0 for l in range(lp, lp + t1 + 1)):
                return False
    return True

# ------------------------------------------------------------ perfil
def perfil(n, K, masas_sec):
    """masas_sec: masas de rectas secundarias (todas). Devuelve dict."""
    x2 = n - K
    assert x2 % 2 == 0
    x = x2 // 2
    odd = [(w - 1) // 2 for w in masas_sec if w >= 3 and w % 2 == 1]
    even = [(w - 2) // 2 for w in masas_sec if w >= 4 and w % 2 == 0]
    J = max(odd + even + [1])
    RO = [sum(max(m - c, 0) for m in odd) for c in range(1, J + 2)]
    RE = [sum(max(m - c, 0) for m in even) for c in range(1, J + 2)]
    while RO and RO[-1] == 0:
        RO.pop()
    while RE and RE[-1] == 0:
        RE.pop()
    area = sum(n - 2 * s for s in range(1, x + 1))
    T = sum(m * m for m in odd) + sum(m * (m + 1) for m in even)
    return dict(n=n, K=K, x=x, RO=RO, RE=RE, bO=len(odd), bE=len(even),
                area=area, T=T, A_ok=(area == T), masas=list(masas_sec))

def chequear_B(P, odd_ch, even_ch):
    """Devuelve (ok, motivo) para (B1)-(B4)."""
    x, n, K = P['x'], P['n'], P['K']
    def suma_niveles(chs):
        L = max([len(c) for c in chs] + [0])
        return [sum(c[i] for c in chs if len(c) > i) for i in range(L)]
    for chs in (odd_ch, even_ch):
        for c in chs:
            if not c or c[0] > x or c[-1] < 1:
                return False, "cadena"
            for a, b in zip(c, c[1:]):
                if b > a or (a == b and a != x):
                    return False, "cadena"
    if suma_niveles(odd_ch) != P['RO'] or suma_niveles(even_ch) != P['RE']:
        return False, "B1"
    A = []
    for s in range(1, x + 1):
        br = ladrillos(odd_ch, even_ch, s)
        a = n - 2 * s - sum(br)
        if a < 0:
            return False, "B2"
        A.append(a)
        if a == 0 and len(br) == 1:
            return False, "B4"
    eps = A[0] % 2
    DO = sum(x - c[0] for c in odd_ch)
    nE = sum(1 for c in even_ch if c[0] < x)
    if eps * x + DO > P['bO'] or nE > P['bE']:
        return False, "B3"
    if K < 3:
        return False, "B4"
    return True, "ok"

def ladrillos(odd_ch, even_ch, s):
    br = []
    for c in odd_ch:
        j = sum(1 for l in c if l >= s)
        if j:
            br.append(2 * j + 1)
    for c in even_ch:
        j = sum(1 for l in c if l >= s)
        if j:
            br.append(2 * j + 2)
    return br

# ------------------------------------------------------------ construcción de P''
RASGOS = {}
def _r(k):
    RASGOS[k] = RASGOS.get(k, 0) + 1

def construir(P, odd_ch, even_ch, rng=None, orden=None, unos_azar=True, tope_bO=None):
    """Construcción literal de la prueba (regla 'derecha').
    Devuelve lista de pisos (2, comp) o lanza ValueError con el paso que falla."""
    rng = rng or random.Random(0)
    x, n = P['x'], P['n']
    chains = [('O', tuple(c)) for c in odd_ch] + [('E', tuple(c)) for c in even_ch]
    def tam(i, s):
        col, c = chains[i]
        j = sum(1 for l in c if l >= s)
        if j == 0:
            return 0
        return 2 * j + (1 if col == 'O' else 2)
    vivos = [i for i in range(len(chains)) if tam(i, 1) > 0]
    if orden == 'azar':
        rng.shuffle(vivos)
    # estado: pockets[0..k], items[1..k] ; item = ('b', i) o ('r',)
    items = [('b', i) for i in vivos]
    pockets = [0] * (len(items) + 1)
    pockets[-1] = n - 2 - sum(tam(i, 1) for i in vivos)
    if pockets[-1] < 0:
        raise ValueError("B2 piso 1")
    estados = [(list(items), list(pockets))]
    for s in range(1, x):
        new_items, new_pockets = [], [pockets[0]]
        for k, it in enumerate(items):
            after = pockets[k + 1]
            if it[0] == 'r':
                new_pockets[-1] += 2 + after  # resto pasa a arena
                continue
            i = it[1]
            col, c = chains[i]
            if s in c:  # afectado
                t = tam(i, s)
                if col == 'O' and t == 3:
                    new_pockets[-1] += 3 + after
                    continue
                if col == 'E' and t == 4:
                    new_items.append(('r',))
                else:
                    new_items.append(('b', i))
                new_pockets.append(after + 2)
            else:
                new_items.append(it)
                new_pockets.append(after)
        # quitar 2 desde la derecha
        q = 2
        for k in range(len(new_pockets) - 1, -1, -1):
            t = min(q, new_pockets[k])
            new_pockets[k] -= t
            q -= t
            if q == 0:
                break
        if q:
            raise ValueError("arena insuficiente en piso %d" % (s + 1))
        if new_pockets[-1] == 0 and k < len(new_pockets) - 1:
            _r('quita cruza items (D_t>0)')
        if any(it[0] == 'r' for it in new_items):
            _r('piso con resto')
        items, pockets = new_items, new_pockets
        estados.append((list(items), list(pockets)))
    # unos por piso
    pis = [sum(p % 2 for p in pk) for _, pk in estados]
    _r('sistemas'); 
    if pis[0] % 2: _r('epsilon=1')
    if P['K'] == 3: _r('K=3')
    if sum(pis) == (P['bO'] if tope_bO is None else tope_bO): _r('sum pi = bO (borde de B3)')
    if any(len(its) == 1 and sum(pk) == 0 for its, pk in estados): _r('piso de un item sin arena')
    cap = [sum(pk) for _, pk in estados]
    bO = P['bO'] if tope_bO is None else tope_bO
    o = list(pis)
    resto = bO - sum(o)
    if resto < 0:
        raise ValueError("paso 4: sum pi_s = %d > bO = %d" % (sum(o), bO))
    if resto % 2:
        raise ValueError("paridad")
    idx = list(range(x))
    if unos_azar:
        rng.shuffle(idx)
    for s in idx:
        while resto and o[s] + 2 <= cap[s]:
            o[s] += 2
            resto -= 2
    if resto:
        raise ValueError("paso 4: faltan unos")
    pisos = []
    for s, (its, pk) in enumerate(estados):
        # repartir o[s] unos entre bolsillos
        unos = [p % 2 for p in pk]
        extra = o[s] - sum(unos)
        orden_b = list(range(len(pk)))
        if unos_azar:
            rng.shuffle(orden_b)
        for k in orden_b:
            while extra and unos[k] + 2 <= pk[k]:
                unos[k] += 2
                extra -= 2
        assert extra == 0
        comp = []
        def bolsillo(k):
            partes = [1] * unos[k] + [2] * ((pk[k] - unos[k]) // 2)
            if unos_azar:
                rng.shuffle(partes)
            return partes
        comp += bolsillo(0)
        for k, it in enumerate(its):
            comp.append(2 if it[0] == 'r' else tam(it[1], s + 1))
            comp += bolsillo(k + 1)
        pisos.append((2, comp))
    return pisos

# ------------------------------------------------------------ cadenas al azar
def familia_azar(R, x, rng, intentos=200):
    """Familia de cadenas con sumas por nivel R (lista). None si falla."""
    for _ in range(intentos):
        rem = list(R)
        fam = []
        ok = True
        guard = 0
        while any(rem):
            guard += 1
            if guard > 500:
                ok = False
                break
            # prefijo positivo
            r = 0
            while r < len(rem) and rem[r] > 0:
                r += 1
            if r == 0:
                ok = False
                break
            # elegir largo: a veces el máximo, a veces menor
            L = rng.randint(1, r)
            if any(rem[L:]) and rng.random() < 0.6:
                L = r
            c = [0] * L
            hi = min(x, rem[0])
            good = True
            for t in range(L):
                ub = min(x, rem[t]) if t == 0 else min(rem[t], c[t - 1] if c[t - 1] == x else c[t - 1] - 1)
                lb = 1
                # que queden niveles inferiores factibles
                if ub < lb:
                    good = False
                    break
                # sesgo a etiquetas grandes o pequeñas
                u = rng.random()
                if u < 0.4:
                    c[t] = ub
                elif u < 0.6:
                    c[t] = lb
                else:
                    c[t] = rng.randint(lb, ub)
            if not good:
                continue
            for t in range(L):
                rem[t] -= c[t]
            fam.append(c)
        if ok and not any(rem):
            return fam
    return None
