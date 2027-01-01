"""Revisión del Teorema RH7: casos (patrón de 7 puntos, primer punto) sin orden con (E1).
1) clasifica los casos fallidos por isomorfismo (S_7);
2) para cada clase y cada peso x del punto distinguido (los demás pesan w), busca (sigma, omega) con (F)
   con pesos (modelo de paquetes y capacidades, verificado contra (F) literal en revision_homogeneo_lemas.py).
Uso: python3 revision_homogeneo_pesos.py fallas7.txt [procesos]"""
import sys, itertools, time, multiprocessing as mp
import revision_homogeneo_lib as L

K = 7


def parse(line):
    v, rest = line.strip().split("|")
    blocks = [[(int(p[0]), int(p[1])) for p in b.split(",")] for b in rest.split(";")]
    return int(v), blocks


def canon(v, blocks):
    best = None
    for perm in itertools.permutations(range(K)):
        img = sorted(tuple(sorted(tuple(sorted((perm[a], perm[b]))) for (a, b) in bl)) for bl in blocks)
        key = (perm[v], tuple(img))
        if best is None or key < best:
            best = key
    return best


def weighted_omega(bp, sigma, a):
    k = len(sigma)
    pos = {p: i for i, p in enumerate(sigma)}
    m = len(bp)
    eff = []  # por lugar: lista de (s, t_peso)
    for bl in bp:
        eff.append([(min(pos[x], pos[y]) + 1, a[sigma[max(pos[x], pos[y])]]) for (x, y) in bl])
    cap = [0] + [a[sigma[s]] for s in range(1, k)]
    cont = [0] * (k + 1)
    full = (1 << m) - 1
    failed = set()
    order = []

    def dfs(mask):
        if mask == full:
            return True
        if mask in failed:
            return False
        for u in range(m):
            if (mask >> u) & 1:
                continue
            for (s, sz) in eff[u]:
                cont[s] += sz
                if s >= 2:
                    cont[s - 1] -= sz
            if all(0 <= cont[s] <= cap[s] for s in range(1, k)):
                order.append(u)
                if dfs(mask | (1 << u)):
                    return True
                order.pop()
            for (s, sz) in eff[u]:
                cont[s] -= sz
                if s >= 2:
                    cont[s - 1] += sz
        failed.add(mask)
        return False

    return list(order) if dfs(0) else None


def busca(args):
    bp, v, x, w, primero = args
    a = {p: w for p in range(K)}
    a[v] = x
    it = itertools.permutations(range(K))
    n = 0
    for sg in it:
        if primero and sg[0] != v:
            continue
        n += 1
        om = weighted_omega(bp, sg, a)
        if om is not None:
            return (x, True, list(sg), n)
    return (x, False, None, n)


def main():
    path = sys.argv[1]
    nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    cases = [parse(l) for l in open(path) if l.strip()]
    print(f"casos fallidos (patron, primer punto): {len(cases)}")
    classes = {}
    for v, bl in cases:
        classes.setdefault(canon(v, bl), (v, bl))
    print(f"clases de isomorfismo (patron, punto distinguido): {len(classes)}")
    w = 12
    xs = list(range(1, 37)) + [48, 60, 120, 600]
    for ci, (key, (v, bl)) in enumerate(sorted(classes.items())):
        nb = len(bl)
        fus = sum(1 for b in bl if len(b) >= 2)
        sizes = sorted(len(b) for b in bl)
        # primer punto obligado, solo para x=w: debe fallar
        r0 = busca((bl, v, w, w, True))
        print(f"clase {ci}: lugares={nb}, tamanos de bloque={sizes}, punto distinguido={v}; con x=w y primer punto obligado: orden={'si' if r0[1] else 'NO'}")
        with mp.Pool(nproc) as pool:
            res = pool.map(busca, [(bl, v, x, w, False) for x in xs])
        malos = [x for (x, ok, sg, n) in res if not ok]
        print(f"   pesos x del punto distinguido probados (w=12): {xs[0]}..{xs[-1]}, 48, 60, 120, 600; SIN (sigma,omega) con (F) para x en: {malos}")
        # donde sí hay solución, ¿con qué primer punto?
        prim = {}
        for (x, ok, sg, n) in res:
            if ok:
                prim.setdefault(sg[0] == v, 0)
                prim[sg[0] == v] += 1
        print(f"   x con solucion: {len(xs)-len(malos)} de {len(xs)}; solucion con el punto distinguido primero: {prim.get(True,0)}, no primero: {prim.get(False,0)}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
