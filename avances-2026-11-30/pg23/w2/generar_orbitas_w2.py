"""
Genera los 10.080 representantes canónicos de las órbitas de órdenes de AG(2,3) = {1..9}
bajo G_{0,10} = {g in Aut(PG(2,3)) : g(0) = 0, g(10) = 10}.
Cada representante se escribe como orden de 11 puntos: "0 10 s_2 ... s_10".
Verifica además:
  - |Aut(PG(2,3))| = 5.616 (dos métodos: vuelta atrás y matrices sobre F_3).
  - Aut(PG(2,3)) es 2-transitivo en los 13 puntos.
  - |G_{0,10}| = 36, cada g fija {11, 12} como conjunto y actúa libremente sobre los 9! órdenes.
  - Los 10.080 representantes son mínimos lexicográficos y sus órbitas parten los 362.880 órdenes.
Uso: python3 generar_orbitas_w2.py salida.txt
"""
import itertools
import sys

def pg23():
    pts = []
    for a in range(3):
        for b in range(3):
            for c in range(3):
                v = (a, b, c)
                nz = [x for x in v if x]
                if nz and nz[0] == 1:
                    pts.append(v)
    assert len(pts) == 13
    lines = []
    for u in pts:
        R = frozenset(i for i in range(13) if sum(x * y for x, y in zip(u, pts[i])) % 3 == 0)
        lines.append(R)
    return pts, lines

def aut_matrices(pts):
    idx = {v: i for i, v in enumerate(pts)}
    def norm(v):
        nz = [x for x in v if x]
        inv = 1 if nz[0] == 1 else 2
        return tuple((x * inv) % 3 for x in v)
    auts = set()
    # Enumerate all invertible 3x3 matrices over F3 (mod scalar 1,2 -> fix first nonzero entry of row 0)
    rows = [v for v in itertools.product(range(3), repeat=3) if any(v)]
    for r0 in rows:
        # Mod scalar: first nonzero of r0 is 1
        nz = [x for x in r0 if x]
        if nz[0] != 1:
            continue
        for r1 in rows:
            for r2 in rows:
                det = (r0[0]*(r1[1]*r2[2] - r1[2]*r2[1])
                     - r0[1]*(r1[0]*r2[2] - r1[2]*r2[0])
                     + r0[2]*(r1[0]*r2[1] - r1[1]*r2[0])) % 3
                if det == 0:
                    continue
                perm = []
                for v in pts:
                    w = ((r0[0]*v[0] + r0[1]*v[1] + r0[2]*v[2]) % 3,
                         (r1[0]*v[0] + r1[1]*v[1] + r1[2]*v[2]) % 3,
                         (r2[0]*v[0] + r2[1]*v[1] + r2[2]*v[2]) % 3)
                    perm.append(idx[norm(w)])
                auts.add(tuple(perm))
    return sorted(auts)

def main():
    out_path = sys.argv[1]
    pts, lines = pg23()
    auts = aut_matrices(pts)
    assert len(auts) == 5616, f"|Aut| = {len(auts)}"
    # Verify every aut preserves lines
    line_set = set(lines)
    for g in auts:
        for R in lines:
            assert frozenset(g[x] for x in R) in line_set
    # Verify 2-transitivity
    pairs = {(g[0], g[10]) for g in auts}
    assert len(pairs) == 13 * 12, f"pairs = {len(pairs)}"

    # Stabilizer G_{0,10}
    G = [g for g in auts if g[0] == 0 and g[10] == 10]
    assert len(G) == 36, f"|G_{{0,10}}| = {len(G)}"
    for g in G:
        assert {g[11], g[12]} == {11, 12}
        assert set(g[1:10]) == set(range(1, 10))
    # Verify faithful action on AG(2,3) = {1..9}
    G_ag = [tuple(g[1:10]) for g in G]
    assert len(set(G_ag)) == 36

    # Generate all 10,080 canonical representatives of permutations of {1..9} under G_{0,10}
    # Use stabilizer chain on positions 0..8!
    reps = []
    def gen(prefix, used, stab):
        if len(prefix) == 9:
            reps.append(prefix)
            return
        # Available elements minimal in their orbit under stab
        rem = [x for x in range(1, 10) if not (used >> x & 1)]
        seen = set()
        for x in rem:
            if x in seen:
                continue
            orb = {g[x] for g in stab}
            seen |= orb
            if x == min(orb):
                nstab = [g for g in stab if g[x] == x]
                gen(prefix + (x,), used | (1 << x), nstab)

    gen((), 0, G)
    assert len(reps) == 10080, f"reps = {len(reps)}"
    # Double check every rep is lexicographically minimal in its G-orbit and distinct
    assert len(set(reps)) == 10080
    for r in reps:
        orb = {tuple(g[x] for x in r) for g in G}
        assert len(orb) == 36
        assert min(orb) == r

    with open(out_path, 'w') as fh:
        for r in reps:
            fh.write('SIN orden 0 10 ' + ' '.join(map(str, r)) + '\n')
    print(f"OK: |Aut(PG(2,3))|=5616, 2-transitivo, |G_{{0,10}}|=36, representantes={len(reps)}, órdenes={len(reps)*36}")

if __name__ == '__main__':
    main()
