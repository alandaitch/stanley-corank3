"""Revisión C y D: control de punta a punta a partir de la geometría, y control negativo.
No usa código del autor. Arma la matroide N = L u R como espacio lineal (rectas),
la pila de recta fija (clases = rectas por el punto borrado, ordenadas por omega),
controla el Lema 4 entre etapas seguidas y, en masas chicas, el multicomplejo completo.
Uso: python3 revision_homogeneo_C.py N_LEMA4 N_GAMMA SEMILLA"""
import sys, random, itertools, time
import revision_homogeneo_lib as L


# ---------- geometría ----------
class Inst:
    pass


def gen_pattern(rng, k, pfuse):
    E = L.edge_list(k)
    rng.shuffle(E)
    blocks = []  # [vmask, [pares]]
    for (a, b) in E:
        vm = (1 << a) | (1 << b)
        cand = [bl for bl in blocks if not bl[0] & vm]
        if cand and rng.random() < pfuse:
            bl = rng.choice(cand)
            bl[0] |= vm
            bl[1].append((a, b))
        else:
            blocks.append([vm, [(a, b)]])
    return [bl[1] for bl in blocks]


def build_geometry(k, blocks, has_point, nfree, rng):
    """Puntos: R = 0..k-1; L = k..k+nL-1. Devuelve (Lids, lines_fn, lugar_block, lines_all)."""
    ids = []
    nxt = k
    block_pt = []
    for hp in has_point:
        if hp:
            block_pt.append(nxt)
            ids.append(nxt)
            nxt += 1
        else:
            block_pt.append(None)
    free = []
    for _ in range(nfree):
        free.append(nxt)
        ids.append(nxt)
        nxt += 1
    return ids, block_pt, free


def make_lines(k, Lids, blocks, block_pt):
    Lset = frozenset(Lids)
    declared = {}
    for p, q in itertools.combinations(sorted(Lids), 2):
        declared[(p, q)] = Lset
    for bl, u in zip(blocks, block_pt):
        if u is None:
            continue
        for (a, b) in bl:
            line = frozenset({a, b, u})
            for p, q in itertools.combinations(sorted(line), 2):
                assert (p, q) not in declared, "dos rectas por el mismo par"
                declared[(p, q)] = line
    return Lset, declared


def line_of(declared, p, q):
    key = (min(p, q), max(p, q))
    return declared.get(key, frozenset({p, q}))


def all_lines(points, declared):
    ls = set()
    for p, q in itertools.combinations(sorted(points), 2):
        ls.add(line_of(declared, p, q))
    return list(ls)


def lugar_of(line, Lset):
    inter = line & Lset
    assert len(inter) <= 1
    if len(inter) == 1:
        return ("P", next(iter(inter)))
    return ("G", line)


def compositions(k, sigma, Lids, Lset, declared, a, omega_keys):
    """Una composición por etapa s = 0..k-1: pesos de las clases en el orden omega."""
    rank = {key: i for i, key in enumerate(omega_keys)}
    comps = []
    for s in range(k):
        j = sigma[s]
        Q = list(Lids) + [sigma[t] for t in range(s, k)]
        cls = {}
        for q in Q:
            if q == j:
                continue
            ln = line_of(declared, j, q)
            key = lugar_of(ln, Lset)
            cls[key] = cls.get(key, 0) + a[q]
        items = sorted(cls.items(), key=lambda kv: rank[kv[0]])
        comps.append([w for _, w in items])
    return comps


def cuts(comp):
    out, acc = [], 0
    for w in comp[:-1]:
        acc += w
        out.append(acc)
    return out


def lema4(comp, comp2, delta):
    """Todo corte l' de comp2 tiene un corte l de comp con l' <= l <= l' + delta."""
    c1 = cuts(comp)
    for lp in cuts(comp2):
        if not any(lp <= l <= lp + delta for l in c1):
            return False
    return True


def pila_ok(comps, sigma, a):
    k = len(sigma)
    for s in range(k - 1):
        if len(comps[s]) < 2:
            return False
        if sum(comps[s]) - sum(comps[s + 1]) != a[sigma[s + 1]]:
            raise AssertionError("masas no cuadran")
        if not lema4(comps[s], comps[s + 1], a[sigma[s + 1]]):
            return False
    return len(comps[k - 1]) >= 2


# ---------- multicomplejo y h ----------
def escalera(comp):
    W = sum(comp)
    S = set()
    for l in cuts(comp):
        for u in range(W - l):
            for v in range(l):
                S.add((u, v))
    return S


def gamma(comps, sigma, a):
    G = set()
    c = 0
    Es = []
    for s, comp in enumerate(comps):
        E = escalera(comp)
        Es.append(E)
        c0, c = c, c + a[sigma[s]]
        for (u, v) in E:
            for z in range(c0, c):
                G.add((u, v, z))
    return G, Es


def poly_mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x:
            for j, y in enumerate(q):
                r[i + j] += x * y
    return r


def h_vector(points, a, lines):
    """h por el polinomio de Tutte: T(1,x) = (x-1)^-3 * suma sobre conjuntos S de puntos que generan
    de producto (x^a_p - 1). h_i = coeficiente de x^(n-3-i)."""
    pts = sorted(points)
    n = sum(a[p] for p in pts)
    idx = {p: i for i, p in enumerate(pts)}
    lmask = []
    for ln in lines:
        m = 0
        for p in ln:
            m |= 1 << idx[p]
        lmask.append(m)
    tot = [0] * (n + 1)
    m = len(pts)
    for S in range(1, 1 << m):
        if any(S & ~lm == 0 for lm in lmask):
            continue
        pol = [1]
        for i in range(m):
            if (S >> i) & 1:
                f = [0] * (a[pts[i]] + 1)
                f[0] = -1
                f[a[pts[i]]] = 1
                pol = poly_mul(pol, f)
        for i, x in enumerate(pol):
            tot[i] += x
    for _ in range(3):  # dividir por (x-1) tres veces
        q = [0] * (len(tot) - 1)
        carry = 0
        for i in range(len(tot) - 1, 0, -1):
            carry = tot[i] + carry
            q[i - 1] = carry
        rem = tot[0] + carry
        assert rem == 0, "no divisible por (x-1)"
        tot = q
    t = tot + [0] * (n - 2 - len(tot))
    assert all(x == 0 for x in t[n - 2:]), "grado de T demasiado alto"
    return [t[n - 3 - i] for i in range(n - 2)]


def n_bases(points, a, lines):
    tot = 0
    for p, q, r in itertools.combinations(sorted(points), 3):
        if any(p in ln and q in ln and r in ln for ln in lines):
            continue
        tot += a[p] * a[q] * a[r]
    return tot


def gamma_check(comps, sigma, a, points, lines):
    """Devuelve dict de resultados booleanos."""
    G, Es = gamma(comps, sigma, a)
    n = sum(a[p] for p in points)
    res = {}
    res["anidada"] = all(Es[s + 1] <= Es[s] for s in range(len(Es) - 1))
    ideal = True
    for (u, v, z) in G:
        if (u > 0 and (u - 1, v, z) not in G) or (v > 0 and (u, v - 1, z) not in G) or (z > 0 and (u, v, z - 1) not in G):
            ideal = False
            break
    res["ideal"] = ideal
    maxdeg = True
    for (u, v, z) in G:
        if (u + 1, v, z) not in G and (u, v + 1, z) not in G and (u, v, z + 1) not in G:
            if u + v + z != n - 3:
                maxdeg = False
                break
    res["maximales_n-3"] = maxdeg
    h = h_vector(points, a, lines)
    cnt = [0] * (n)
    for (u, v, z) in G:
        cnt[u + v + z] += 1
    while cnt and cnt[-1] == 0:
        cnt.pop()
    hh = list(h)
    while hh and hh[-1] == 0:
        hh.pop()
    res["conteo=h"] = (cnt == hh)
    res["h(1)=bases"] = (sum(h) == n_bases(points, a, lines))
    return res


# ---------- instancias ----------
def gen_L_weights(rng, nL, aR, w, mode):
    if mode == 0:
        return [rng.randint(1, 9) for _ in range(nL)]
    if mode == 1:
        return [rng.randint(1, 60) for _ in range(nL)]
    if mode == 2:
        return [rng.choice([1, 10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6]) * rng.randint(1, 9) for _ in range(nL)]
    if mode == 3:  # separados: cada uno mayor que la suma de los anteriores más a(R)
        ws, acc = [], aR
        for _ in range(nL):
            x = acc + rng.randint(1, 5)
            ws.append(x)
            acc += x
        rng.shuffle(ws)
        return ws
    if mode == 4:  # empates
        c = rng.choice([1, w, 2 * w, 3 * w, 7])
        return [c] * nL
    return [rng.choice([1, w, w + 1, 2 * w, 5 * w, 17 * w]) for _ in range(nL)]


def make_instance(rng, small=False):
    I = Inst()
    while True:
        k = rng.choice([4, 5, 6, 7]) if not small else rng.choice([4, 5, 6, 7])
        pf = rng.choice([0.0, 0.3, 0.6, 0.9, 1.0])
        blocks = gen_pattern(rng, k, pf)
        v = rng.randrange(k)
        sg, om, t = L.find_sigma(blocks, k, first=v)
        if sg is None:
            raise RuntimeError("sin orden: " + str(blocks))
        break
    has_point = [(len(bl) >= 2) or (rng.random() < 0.5) for bl in blocks]
    nfree = rng.choice([0, 0, 1, 2, 3])
    nblk = sum(has_point)
    if nblk + nfree < 2:
        nfree = 2 - nblk
    Lids, block_pt, free = build_geometry(k, blocks, has_point, nfree, rng)
    Lset, declared = make_lines(k, Lids, blocks, block_pt)
    # omega con las claves de lugar
    keys = []
    for u in om:
        if block_pt[u] is not None:
            keys.append(("P", block_pt[u]))
        else:
            (pr,) = blocks[u]
            keys.append(("G", frozenset({pr[0], pr[1]})))
    for f in free:
        keys.insert(rng.randrange(len(keys) + 1), ("P", f))
    I.k, I.blocks, I.sigma, I.Lids, I.Lset, I.declared, I.omega_keys = k, blocks, sg, Lids, Lset, declared, keys
    I.nfus = sum(1 for bl in blocks if len(bl) >= 2)
    I.nghost = sum(1 for p in block_pt if p is None)
    I.nfree = len(free)
    I.pfuse = pf
    return I


def weights_for(rng, I, small):
    k = I.k
    if small:
        w = rng.choice([1, 1, 1, 2])
        first = rng.choice([w, 1, 2, 3])
        Lw = [rng.randint(1, 3) for _ in I.Lids]
    else:
        w = rng.choice([1, 2, 3, 5, 12, 50])
        first = rng.choice([w, 1, 7, 3 * w, 9 * w])
        mode = rng.randrange(6)
        aR = first + w * (k - 1)
        Lw = gen_L_weights(rng, len(I.Lids), aR, w, mode)
    a = {}
    for i, p in enumerate(I.sigma):
        a[p] = first if i == 0 else w
    for p, x in zip(I.Lids, Lw):
        a[p] = x
    return a, w


def main():
    n_l4 = int(sys.argv[1])
    n_g = int(sys.argv[2])
    seed = int(sys.argv[3])
    rng = random.Random(seed)
    t0 = time.time()
    st = dict(inst=0, ok=0, cortes=0, fus=0, fus3=0, ghost=0, free=0, huge=0, k={4: 0, 5: 0, 6: 0, 7: 0})
    neg = dict(n=0, omega_rand_fail=0, peso_fail=0, omega_rand_n=0, peso_n=0)
    for it in range(n_l4):
        I = make_instance(rng)
        a, w = weights_for(rng, I, False)
        comps = compositions(I.k, I.sigma, I.Lids, I.Lset, I.declared, a, I.omega_keys)
        ok = pila_ok(comps, I.sigma, a)
        st["inst"] += 1
        st["ok"] += ok
        st["k"][I.k] += 1
        st["cortes"] += sum(len(c) - 1 for c in comps[1:])
        st["fus"] += I.nfus >= 1
        st["fus3"] += I.nfus >= 3
        st["ghost"] += I.nghost >= 1
        st["free"] += I.nfree >= 1
        st["huge"] += max(a[p] for p in I.Lids) >= 10 ** 4
        if not ok:
            print("FALLA positiva", I.k, I.blocks, I.sigma, I.omega_keys, a)
        if it < 1500:
            # negativo 1: omega al azar
            keys2 = list(I.omega_keys)
            rng.shuffle(keys2)
            if keys2 != I.omega_keys:
                c2 = compositions(I.k, I.sigma, I.Lids, I.Lset, I.declared, a, keys2)
                neg["omega_rand_n"] += 1
                neg["omega_rand_fail"] += (not pila_ok(c2, I.sigma, a))
            # negativo 2: cambiar el peso de un punto de R (no el primero)
            a2 = dict(a)
            p = rng.choice(I.sigma[1:])
            a2[p] = a2[p] + rng.choice([1, w]) if rng.random() < 0.5 else a2[p] * 2
            c3 = compositions(I.k, I.sigma, I.Lids, I.Lset, I.declared, a2, I.omega_keys)
            neg["peso_n"] += 1
            neg["peso_fail"] += (not pila_ok(c3, I.sigma, a2))
    print(f"[C-Lema4] instancias={st['inst']} con Lema 4 correcto en todas las etapas={st['ok']} fallas={st['inst']-st['ok']}")
    print(f"  por |R|: {st['k']}; cortes controlados={st['cortes']}; con >=1 fusion={st['fus']}; con >=3 fusiones={st['fus3']}; con fantasmas={st['ghost']}; con puntos libres={st['free']}; con peso de L >= 10^4: {st['huge']}")
    print(f"[D-negativo, Lema 4] omega al azar: {neg['omega_rand_fail']} de {neg['omega_rand_n']} fallan; un peso de R cambiado: {neg['peso_fail']} de {neg['peso_n']} fallan")
    # Γ en masas chicas
    gs = dict(n=0, ok=0, bad=[], nmax=0, size=0)
    gneg = dict(n=0, det=0, n2=0, det2=0)
    cnt = 0
    while cnt < n_g:
        I = make_instance(rng, small=True)
        a, w = weights_for(rng, I, True)
        points = list(I.sigma) + list(I.Lids)
        if sum(a.values()) > 17:
            continue
        cnt += 1
        comps = compositions(I.k, I.sigma, I.Lids, I.Lset, I.declared, a, I.omega_keys)
        lines = all_lines(points, I.declared)
        l4 = pila_ok(comps, I.sigma, a)
        r = gamma_check(comps, I.sigma, a, points, lines)
        gs["n"] += 1
        gs["nmax"] = max(gs["nmax"], sum(a.values()))
        good = l4 and all(r.values())
        gs["ok"] += good
        if not good:
            gs["bad"].append((I.blocks, I.sigma, a, r, l4))
        # Lema 4 vs anidamiento directo
        if l4 != r["anidada"]:
            print("DISCREPANCIA Lema 4 vs anidamiento directo", l4, r["anidada"])
        # negativos sobre Γ: omega al azar y peso cambiado
        keys2 = list(I.omega_keys)
        rng.shuffle(keys2)
        if keys2 != I.omega_keys:
            c2 = compositions(I.k, I.sigma, I.Lids, I.Lset, I.declared, a, keys2)
            r2 = gamma_check(c2, I.sigma, a, points, lines)
            gneg["n"] += 1
            gneg["det"] += (not all(r2.values()))
            if (not pila_ok(c2, I.sigma, a)) != (not r2["anidada"]):
                print("DISCREPANCIA negativa Lema 4 vs anidamiento")
        a2 = dict(a)
        p = rng.choice(I.sigma[1:])
        a2[p] += 1
        c3 = compositions(I.k, I.sigma, I.Lids, I.Lset, I.declared, a2, I.omega_keys)
        r3 = gamma_check(c3, I.sigma, a2, points, lines)
        gneg["n2"] += 1
        gneg["det2"] += (not all(r3.values()))
    print(f"[C-Gamma] instancias de masa total <= {gs['nmax']}: {gs['n']}; con pila anidada, ideal de orden, maximales de grado n-3, conteo = h y h(1) = #bases: {gs['ok']}; fallas={gs['n']-gs['ok']}")
    for b in gs["bad"][:5]:
        print("  FALLA", b)
    print(f"[D-negativo, Gamma] omega al azar: {gneg['det']} de {gneg['n']} detectadas por alguna de las 5 pruebas; peso de R +1: {gneg['det2']} de {gneg['n2']}")
    print(f"tiempo {time.time()-t0:.1f} s")


if __name__ == "__main__":
    main()
