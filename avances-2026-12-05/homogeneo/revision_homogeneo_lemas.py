"""Controles propios de los lemas: Proposición P (y PQ), Lema I, Lema D, Corolario D1, Observación 4.4.
Uso: python3 revision_homogeneo_lemas.py SEMILLA"""
import sys, random, itertools, time
import revision_homogeneo_lib as L


def rand_pattern(rng, k, pf):
    E = L.edge_list(k); rng.shuffle(E)
    blocks = []
    for (a, b) in E:
        vm = (1 << a) | (1 << b)
        cand = [bl for bl in blocks if not bl[0] & vm]
        if cand and rng.random() < pf:
            bl = rng.choice(cand); bl[0] |= vm; bl[1].append((a, b))
        else:
            blocks.append([vm, [(a, b)]])
    return [bl[1] for bl in blocks]


def e1_def(bp, sigma, omega):
    return L.check_E1_def(bp, sigma, omega)


def F_def(bp, sigma, omega, a):
    """(F) literal con pesos: D_s(P) = suma de a(r_t) de la etapa s en P menos la de la etapa s+1 en P."""
    k = len(sigma)
    pos = {p: i for i, p in enumerate(sigma)}
    # ficha (s,t): lugar del par (sigma_s, sigma_t)
    owner = {}
    for u, bl in enumerate(bp):
        for (x, y) in bl:
            owner[(x, y)] = u
    def lug(p, q): return owner[(min(p, q), max(p, q))]
    for j in range(len(omega) + 1):
        P = set(omega[:j])
        for s in range(k - 1):  # etapa s+1 en 1-based
            d = sum(a[sigma[t]] for t in range(s + 1, k) if lug(sigma[s], sigma[t]) in P)
            d -= sum(a[sigma[t]] for t in range(s + 2, k) if lug(sigma[s + 1], sigma[t]) in P)
            if d < 0 or d > a[sigma[s + 1]]:
                return False
    return True


def tramos(S):
    S = sorted(S); out = []
    for s in S:
        if out and out[-1][1] == s - 1:
            out[-1][1] = s
        else:
            out.append([s, s])
    return out


def particulas_ok(bp, sigma, omega):
    """Proceso de la nota §3.1 con partículas (pesos iguales)."""
    k = len(sigma)
    S = L.stage_sets(bp, sigma)
    occ = [0] * (k + 1)  # sitios 1..k-1
    for u in omega:
        trs = tramos(S[u])
        for (p, q) in trs:
            if p >= 2:
                if occ[p - 1] != 1: return False
        for (p, q) in trs:
            if p >= 2: occ[p - 1] = 0
        for (p, q) in trs:
            if occ[q] != 0: return False
            occ[q] = 1
    return all(occ[s] == 1 for s in range(1, k))


def paquetes_ok(bp, sigma, omega, a):
    """Observación PQ: sitio s con capacidad a(r_{s+1}); el par (r_s,r_t) es un paquete de tamaño a(r_t)
    que pasa del sitio s-1 al s. Se controla el estado después de cada disparo completo."""
    k = len(sigma)
    pos = {p: i for i, p in enumerate(sigma)}
    cont = [0] * (k + 1)
    for u in omega:
        for (x, y) in bp[u]:
            s = min(pos[x], pos[y]) + 1
            t = max(pos[x], pos[y])
            size = a[sigma[t]]
            if s >= 2: cont[s - 1] -= size
            cont[s] += size
        for s in range(1, k):
            if cont[s] < 0 or cont[s] > a[sigma[s]]:
                return False
    return all(cont[s] == a[sigma[s]] for s in range(1, k))


def rand_valid_omega(S, k, rng):
    m = len(S); full = (1 << m) - 1; failed = set(); cnt = [0] * (k + 2); order = []
    def dfs(mask):
        if mask == full: return True
        if mask in failed: return False
        us = [u for u in range(m) if not (mask >> u) & 1]
        rng.shuffle(us)
        for u in us:
            for s in S[u]: cnt[s] += 1
            if all(0 <= cnt[s] - cnt[s + 1] <= 1 for s in range(1, k)):
                order.append(u)
                if dfs(mask | (1 << u)): return True
                order.pop()
            for s in S[u]: cnt[s] -= 1
        failed.add(mask); return False
    return list(order) if dfs(0) else None


def test_P_PQ(rng, n):
    r = dict(n=0, pos=0, disc_P=0, disc_PQ=0, nPQ=0, posPQ=0, disc_sym=0)
    for _ in range(n):
        k = rng.choice([4, 5, 6])
        bp = rand_pattern(rng, k, rng.choice([0.2, 0.6, 1.0]))
        sigma = list(range(k)); rng.shuffle(sigma)
        S = L.stage_sets(bp, sigma)
        base = rand_valid_omega(S, k, rng)
        omegas = [rng.sample(range(len(bp)), len(bp))]
        if base is not None:
            omegas.append(base)
            o = list(base); i = rng.randrange(len(o) - 1) if len(o) > 1 else 0
            if len(o) > 1: o[i], o[i + 1] = o[i + 1], o[i]
            omegas.append(o)
            o = list(base); rng.shuffle(o); omegas.append(o)
        for om in omegas:
            r["n"] += 1
            e = e1_def(bp, sigma, om)
            p = particulas_ok(bp, sigma, om)
            r["pos"] += e
            if e != p: r["disc_P"] += 1
            # simetría: omega invertido
            if e != e1_def(bp, sigma, om[::-1]): r["disc_sym"] += 1
            # pesos cualesquiera: (F) literal contra paquetes
            a = {pnt: rng.choice([1, 1, 2, 3, 5]) for pnt in range(k)}
            if rng.random() < 0.5:  # pesos iguales salvo el primero
                w = rng.choice([1, 2, 3]); a = {pnt: w for pnt in range(k)}; a[sigma[0]] = rng.randint(1, 6)
            f = F_def(bp, sigma, om, a)
            q = paquetes_ok(bp, sigma, om, a)
            r["nPQ"] += 1; r["posPQ"] += f
            if f != q: r["disc_PQ"] += 1
            # con pesos iguales salvo el primero, (F) == (E1)
            if len(set(a[x] for x in sigma[1:])) == 1 and f != e: r["disc_P"] += 1000000
    return r


def test_lemaI(rng, n):
    r = dict(n=0, stuck=0)
    tried = 0
    while r["n"] < n:
        k = rng.choice([5, 6, 7])
        bp = rand_pattern(rng, k, rng.choice([0.0, 0.3, 0.6]))
        sigma = list(range(k)); rng.shuffle(sigma)
        S = L.stage_sets(bp, sigma)
        if not all(s == list(range(s[0], s[-1] + 1)) for s in S):
            continue
        r["n"] += 1
        # regla: disparar un lugar con salto al menor sitio vacío, sitio = e_s por restas de cardinales
        m = len(bp); fired = set(); cnt = [0] * (k + 2)
        while len(fired) < m:
            e = [cnt[s] - cnt[s + 1] for s in range(k + 1)]
            q = next((s for s in range(1, k) if e[s] == 0), None)
            if q is None:
                r["stuck"] += 1; break
            cand = [u for u in range(m) if u not in fired and q in S[u] and q + 1 not in S[u]]
            ok = False
            for u in cand:
                for s in S[u]: cnt[s] += 1
                if all(0 <= cnt[s] - cnt[s + 1] <= 1 for s in range(1, k)):
                    fired.add(u); ok = True; break
                for s in S[u]: cnt[s] -= 1
            if not ok:
                r["stuck"] += 1; break
    return r


def constrained_omega_exists(S, k, old_order, is_old):
    m = len(S); full = (1 << m) - 1; failed = set(); cnt = [0] * (k + 2)
    old_pos = {u: i for i, u in enumerate(old_order)}
    def dfs(mask, nold):
        if mask == full: return True
        if mask in failed: return False
        for u in range(m):
            if (mask >> u) & 1: continue
            if is_old[u] and old_pos[u] != nold: continue
            for s in S[u]: cnt[s] += 1
            if all(0 <= cnt[s] - cnt[s + 1] <= 1 for s in range(1, k)):
                if dfs(mask | (1 << u), nold + (1 if is_old[u] else 0)): return True
            for s in S[u]: cnt[s] -= 1
        failed.add(mask); return False
    return dfs(0, 0)


def test_lemaD(rng, n):
    r = dict(n=0, crit_true=0, crit_false=0, disc=0, k={})
    while r["n"] < n:
        k = rng.choice([4, 5, 6])
        bp = rand_pattern(rng, k, rng.choice([0.3, 0.6, 1.0]))
        v = rng.randrange(k)
        rest = [x for x in range(k) if x != v]; rng.shuffle(rest)
        sigp = rest  # sigma'
        # patrón restringido a R'
        old_places = []  # índices de bloques que alojan algún par de R'
        for u, bl in enumerate(bp):
            if any(v not in pr for pr in bl): old_places.append(u)
        # S' de los lugares viejos con el sigma' (solo pares de R')
        pos = {p: i for i, p in enumerate(sigp)}
        Sp = []
        for u in old_places:
            Sp.append(sorted(min(pos[a], pos[b]) + 1 for (a, b) in bp[u] if v not in (a, b)))
        omp_idx = rand_valid_omega(Sp, k - 1, rng)
        if omp_idx is None:
            continue
        omp = [old_places[i] for i in omp_idx]  # ω' en índices de bloque completos
        x = sigp[0]
        def lugares_de(p):
            return {u for u, bl in enumerate(bp) if any(p in pr for pr in bl)}
        # pares (v,t) y (x,t')
        Lv = {u for u, bl in enumerate(bp) if any(v in pr for pr in bl)}
        Lx = {u for u, bl in enumerate(bp) if any(x in pr and v not in pr for pr in bl)}
        Aplus = Lv - Lx
        Bminus = Lx - Lv
        gap_of = {}
        g = 0; cnts = [0] * (len(Bminus) + 1)
        for u in omp:
            if u in Bminus: g += 1
            elif u in Aplus: cnts[g] += 1
        crit = max(cnts) <= 1
        full_sigma = [v] + sigp
        S = L.stage_sets(bp, full_sigma)
        is_old = [u in old_places for u in range(len(bp))]
        exists = constrained_omega_exists(S, k, omp, is_old)
        r["n"] += 1; r["k"][k] = r["k"].get(k, 0) + 1
        r["crit_true"] += crit; r["crit_false"] += (not crit)
        if crit != exists: r["disc"] += 1
    return r


def fused_points_ok(bp):
    seen = set()
    for bl in bp:
        if len(bl) >= 2:
            for (a, b) in bl:
                if a in seen or b in seen: return False
                seen.add(a); seen.add(b)
    return True


def test_D1(rng, n):
    r = dict(n=0, sigmas=0, sin_orden=0, con_fusion=0)
    while r["n"] < n:
        k = rng.choice([5, 6, 7])
        bp = rand_pattern(rng, k, rng.choice([0.3, 0.6, 1.0]))
        if not fused_points_ok(bp): continue
        r["n"] += 1
        r["con_fusion"] += any(len(b) >= 2 for b in bp)
        perms = list(itertools.permutations(range(k)))
        if k == 7: perms = rng.sample(perms, 60)
        for sg in perms:
            r["sigmas"] += 1
            if L.find_omega(L.stage_sets(bp, sg), k) is None:
                r["sin_orden"] += 1
    return r


def test_44(rng, n):
    r = dict(n=0, primero_mal=0, ultimo_mal=0)
    for _ in range(n):
        k = rng.choice([4, 5, 6, 7])
        bp = rand_pattern(rng, k, rng.choice([0.3, 0.7, 1.0]))
        sg, om, _t = L.find_sigma(bp, k, perms=[tuple(rng.sample(range(k), k)) for _ in range(300)])
        if sg is None: continue
        S = L.stage_sets(bp, sg)
        for _ in range(3):
            om = rand_valid_omega(S, k, rng)
            r["n"] += 1
            f, l = S[om[0]], S[om[-1]]
            if f != list(range(1, f[-1] + 1)): r["primero_mal"] += 1
            if l != list(range(1, l[-1] + 1)): r["ultimo_mal"] += 1
    return r


if __name__ == "__main__":
    seed = int(sys.argv[1]); rng = random.Random(seed); t0 = time.time()
    print("[P/PQ/simetria]", test_P_PQ(rng, 3000))
    print("[Lema I]", test_lemaI(rng, 1500))
    print("[Lema D]", test_lemaD(rng, 3000))
    print("[D1]", test_D1(rng, 150))
    print("[4.4]", test_44(rng, 1500))
    print(f"tiempo {time.time()-t0:.1f} s")
