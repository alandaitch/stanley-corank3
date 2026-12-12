"""Órbitas de patrones bajo S_k (propio) y control del argumento de extensiones.
Uso: python3 revision_homogeneo_orbitas.py K     (K = 5 o 6)
 - cuenta órbitas con unión de componentes por dos generadores (transposición y ciclo);
 - controla que todo patrón de K puntos es isomorfo a una extensión de un representante de K-1 puntos;
 - escribe revision_tmp/reps{K}.txt con los representantes (para el programa en C++ de k=7)."""
import sys, itertools, os
import revision_homogeneo_lib as L


def key_of(pattern):
    return tuple(sorted(tuple(sorted(b)) for b in pattern))


def edge_action(k, perm):
    E = L.edge_list(k)
    idx = {e: i for i, e in enumerate(E)}
    out = []
    for (a, b) in E:
        x, y = perm[a], perm[b]
        out.append(idx[(min(x, y), max(x, y))])
    return out


def orbits(k):
    pats = list(L.enum_patterns(k))
    keys = [key_of(p) for p in pats]
    index = {key: i for i, key in enumerate(keys)}
    assert len(index) == len(pats)
    gens = []
    t = list(range(k)); t[0], t[1] = 1, 0
    gens.append(edge_action(k, t))
    gens.append(edge_action(k, [(i + 1) % k for i in range(k)]))
    comp = [-1] * len(pats)
    reps = []
    sizes = []
    for i in range(len(pats)):
        if comp[i] != -1:
            continue
        c = len(reps)
        reps.append(i)
        comp[i] = c
        stack = [i]
        n = 1
        while stack:
            j = stack.pop()
            for g in gens:
                img = key_of([[g[e] for e in b] for b in pats[j]])
                q = index[img]
                if comp[q] == -1:
                    comp[q] = c
                    stack.append(q)
                    n += 1
        sizes.append(n)
    return pats, keys, index, comp, reps, sizes


def extensions(pattern_idx, k):
    """Extensiones de un patrón de k puntos a k+1 puntos: cada par (i, k) va a un bloque
    existente que no toca a i, con bloques distintos, o abre un bloque nuevo."""
    E = L.edge_list(k)
    blocks = [list(b) for b in pattern_idx]
    vm = []
    for b in blocks:
        m = 0
        for e in b:
            m |= (1 << E[e][0]) | (1 << E[e][1])
        vm.append(m)
    E2 = L.edge_list(k + 1)
    idx2 = {e: i for i, e in enumerate(E2)}
    # reindexar los pares viejos en la numeración de k+1 puntos
    old = [[idx2[E[e]] for e in b] for b in blocks]
    nb = len(blocks)

    def rec(i, used, assign):
        if i == k:
            res = [list(b) for b in old]
            extra = []
            for ii, a in enumerate(assign):
                e = idx2[(ii, k)]
                if a == -1:
                    extra.append([e])
                else:
                    res[a] = res[a] + [e]
            yield res + extra
            return
        yield from rec(i + 1, used, assign + [-1])
        for j in range(nb):
            if not (used >> j) & 1 and not (vm[j] >> i) & 1:
                yield from rec(i + 1, used | (1 << j), assign + [j])

    yield from rec(0, 0, [])


def main():
    k = int(sys.argv[1])
    pats, keys, index, comp, reps, sizes = orbits(k)
    print(f"k={k}: patrones={len(pats)} orbitas={len(reps)} suma de tamanos={sum(sizes)} "
          f"tamano min/max={min(sizes)}/{max(sizes)} divisores de {len(list(range(1,k+1)))}!: "
          f"{all((__import__('math').factorial(k)) % s == 0 for s in sizes)}")
    if k >= 5:
        # control del argumento de extensiones: k-1 puntos -> k puntos
        pats0, keys0, index0, comp0, reps0, sizes0 = orbits(k - 1)
        hit = set()
        total_ext = 0
        for r in reps0:
            for ext in extensions(pats0[r], k - 1):
                total_ext += 1
                kk = key_of(ext)
                hit.add(comp[index[kk]])
        print(f"  extensiones de los {len(reps0)} representantes de {k-1} puntos: {total_ext}; "
              f"orbitas de {k} puntos alcanzadas: {len(hit)} de {len(reps)}")
    out = os.path.join("revision_tmp", f"reps{k}.txt")
    E = L.edge_list(k)
    with open(out, "w") as f:
        for r in reps:
            f.write(";".join(",".join(f"{E[e][0]}{E[e][1]}" for e in b) for b in pats[r]) + "\n")
    print(f"  representantes escritos: {len(reps)}")


if __name__ == "__main__":
    main()
