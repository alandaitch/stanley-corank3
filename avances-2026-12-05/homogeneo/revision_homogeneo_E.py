"""Revisión E: entrelazado de multiconjuntos para R = plano afín de orden 3 y L = recta del infinito.
Búsqueda completa propia de (sigma, omega). Con controles positivos.
Uso: python3 revision_homogeneo_E.py"""
import itertools, random, time, sys
import revision_homogeneo_lib as L


def multiset_ok(k, sigma, lug, omega, return_bad=False):
    """(E1) con multiplicidades: para todo segmento inicial P de omega y todo s,
    0 <= m_s(P) - m_{s+1}(P) <= 1, con m_s(P) = #{t > s : lugar(sigma_s, sigma_t) in P}."""
    nbad = 0
    rank = {d: i for i, d in enumerate(omega)}
    for s in range(k - 1):
        cs = [0] * len(omega)
        cn = [0] * len(omega)
        for t in range(s + 1, k):
            cs[rank[lug(sigma[s], sigma[t])]] += 1
        for t in range(s + 2, k):
            cn[rank[lug(sigma[s + 1], sigma[t])]] += 1
        a = b = 0
        good = True
        for i in range(len(omega)):
            a += cs[i]
            b += cn[i]
            if not (0 <= a - b <= 1):
                good = False
                break
        if not good:
            nbad += 1
            if not return_bad:
                return False
    return (nbad == 0) if not return_bad else nbad


def buscar_AG33(first_fixed=True):
    pts = [(x, y) for x in range(3) for y in range(3)]
    dirs = {}

    def direction(p, q):
        dx, dy = (q[0] - p[0]) % 3, (q[1] - p[1]) % 3
        # normalizar módulo escalar (±1)
        cand = [(dx, dy), ((-dx) % 3, (-dy) % 3)]
        return min(cand)

    D = sorted({direction(p, q) for p in pts for q in pts if p != q})
    assert len(D) == 4
    lug = direction
    omegas = list(itertools.permutations(D))
    n_sigma = 0
    n_ok = 0
    best = 0
    best_count = 0
    firsts = [pts[0]] if first_fixed else pts
    for f in firsts:
        rest = [p for p in pts if p != f]
        for perm in itertools.permutations(rest):
            sigma = (f,) + perm
            n_sigma += 1
            for om in omegas:
                nb = multiset_ok(9, sigma, lug, om, return_bad=True)
                good = 8 - nb
                if good > best:
                    best, best_count = good, 0
                if good == best:
                    best_count += 1
                if nb == 0:
                    n_ok += 1
    return n_sigma, len(omegas), n_ok, best, best_count


def control_positivo():
    """El mismo verificador de multiconjuntos coincide con la búsqueda de la biblioteca en posición general."""
    rng = random.Random(7)
    total = 0
    disc = 0
    exist_pos = 0
    for k in (4, 5):
        pats = list(L.enum_patterns(k))
        for pat in pats:
            bp = L.to_pairs(pat, k)
            m = len(bp)
            if m > 7:
                continue
            owner = {}
            for u, bl in enumerate(bp):
                for (a, b) in bl:
                    owner[(a, b)] = u
            lug = lambda p, q: owner[(min(p, q), max(p, q))]
            sigmas = list(itertools.permutations(range(k)))
            rng.shuffle(sigmas)
            for sg in sigmas[:6]:
                total += 1
                lib = L.find_omega(L.stage_sets(bp, sg), k) is not None
                brute = any(multiset_ok(k, sg, lug, om) for om in itertools.permutations(range(m)))
                exist_pos += brute
                if lib != brute:
                    disc += 1
    return total, exist_pos, disc


if __name__ == "__main__":
    t0 = time.time()
    tot, pos, disc = control_positivo()
    print(f"[control] pares (patron, sigma) comparados con la biblioteca: {tot}; con orden: {pos}; discrepancias: {disc}")
    completo = len(sys.argv) > 1 and sys.argv[1] == "completo"
    ns, no, nok, best, bc = buscar_AG33(first_fixed=not completo)
    etiqueta = "los 9! ordenes sigma" if completo else "r_1 fijo (las traslaciones son transitivas)"
    print(f"[E] AG(2,3) con {etiqueta}: sigmas={ns}, omegas={no}, pares probados={ns*no}, pares con (E1) completo={nok}")
    print(f"    maximo de transiciones (de 8) que cumple algun par: {best}; pares que lo alcanzan: {bc}")
    print(f"tiempo {time.time()-t0:.1f} s")
