"""Control independiente de Tres sobre dos, solo perfiles abstractos.

19 de diciembre de 2026. Codex (OpenAI), IA.
Ningún humano revisó este texto.
"""
from collections import Counter
from functools import lru_cache
from itertools import product, groupby

# n, m, e se codifican en tres campos. Para los cálculos directos
# de sufijos, marcas y del resultado se usan las tres coordenadas.
vec = dict(B=(1, 1, 0), C=(1, 0, 0), L=(2, 2, 0), S=(2, 0, 0),
           X=(2, 1, 0), A=(1, 1, 1), Y=(2, 2, 1), Z=(2, 1, 1), E=(2, 2, 2))
unit = tuple(product((0, 1), repeat=3))
types = tuple((q, r+s) for q, r, s in product("AYZ", repeat=3)) + (("A", "E"),)
ranks = tuple(j for j in product(range(4), repeat=4)
              if set(j) == set(range(max(j) + 1)))
inside = {"1010": 1, "1011": 1, "0101": 2 | 8, "1101": 2, "1001": 4}


def add(v, w):
    return tuple(a + b for a, b in zip(v, w))


def delta(v, w):
    return tuple(a - b for a, b in zip(v, w))


def opened(word):
    return word.replace("L", "BB").replace("S", "CC")


@lru_cache(None)
def cuts(word):
    out = [(0, 0, 0)]
    for ch in word:
        out.append(add(out[-1], vec[ch]))
    return tuple(out)


def index(v):
    n, m, e = v
    assert 0 <= n < 31 and 0 <= m < 15 and 0 <= e <= 2
    return 64*n+4*m+e


@lru_cache(None)
def cover(word):
    out = 0
    for n, m, e in cuts(word):
        for a, b, c in unit:
            if a <= n and b <= m and c <= e:
                out |= 1 << index((n-a, m-b, e-c))
    return out


@lru_cache(None)
def need(word):
    return sum(1 << index(v) for v in cuts(opened(word)))


@lru_cache(None)
def words(bag):
    if not bag:
        return ("",)
    return tuple(ch + rest for ch in dict.fromkeys(bag)
                 for rest in words(bag.replace(ch, "", 1)))


def valid_r(word):
    if "C" not in word:
        return True
    if "X" not in word:
        return word.startswith("C")
    return "CX" in word or "XC" in word


def firstmarks(word, req):
    if "C" not in word:
        return range(len(word) + 1)
    if "X" not in word:
        return (1,)
    if not (req & 8):
        return range(len(word) + 1)
    return [j for j in range(len(word)+1)
            if valid_r(word[:j]+"|"+word[j:])]


def reserves(q, r):
    # Primera coordenada = cantidad adicional de B. En R se cuenta la que falta.
    uses = ("", q+(r[0] if r != "E" else ""),
            q+(r[1] if r != "E" else ""), r)
    return tuple((u.count("Y") + int(pos == 0), u.count("Z"))
                 for pos, u in enumerate(uses))


def mins(cons, x):
    return tuple(max(h + r[k] for h, r in zip(x, cons)) for k in range(2))


def rowbags(q, r, x, b, c):
    bags = []
    used = reserves(q, r)
    for j, (cross, sup) in enumerate(zip(x, ("", "", q, r))):
        nb, nc = used[j]
        l, br = divmod(b - cross - nb, 2)
        s, cr = divmod(c - cross - nc, 2)
        assert min(l, s) >= 0
        br += nb - sup.count("Y") - int(j == 0)
        cr += nc - sup.count("Z")
        bags.append("X"*cross + "S"*s + "L"*l + "C"*cr + "B"*br + sup)
    return tuple(bags)


@lru_cache(None)
def successors(bag, previous):
    target = need(previous)
    return tuple(w for w in words(bag) if not target & ~cover(w))


@lru_cache(None)
def compatible_marks(oldmark, word):
    return tuple((j, d[0], d[1]) for j, p in enumerate(cuts(word))
                 if (d := delta(p, oldmark)) in unit)


@lru_cache(None)
def search(bags, req):
    # Los estados malos se memorizan por el corte marcado, la palabra
    # anterior y las diferencias de m que aún se compararán.
    @lru_cache(None)
    def dfs(i, word, mark, ds):
        for w in successors(bags[i], word):
            for j, n, d in compatible_marks(cuts(word)[mark], w):
                if i == 2 and ((req & 1 and ds[0] == d) or
                               (req & 4 and n != d)):
                    continue
                if i == 3:
                    if req & 2 and ds[1] == d or req & 4 and ds[0] == d:
                        continue
                    return ((w, j),)
                rest = dfs(i+1, w, j, ds+(d,))
                if rest:
                    return ((w, j),) + rest
        return None

    for w in words(bags[0]):
        if valid_r(w):
            for j in firstmarks(w, req):
                ans = dfs(1, w, j, ())
                if ans:
                    dfs.cache_clear()
                    return ((w, j),) + ans
    dfs.cache_clear()
    return None


def between(old, new, offset=(0, 0, 0)):
    target = [add(p, offset) for p in cuts(new)]
    return all(any(delta(q, p) in unit for q in target) for p in cuts(opened(old)))


@lru_cache(None)
def check(q, r, x, b, c, req, chain):
    # Verificación directa de todos los prefijos sin codificación binaria.
    previous = None
    ds = []
    for i, (w, j) in enumerate(chain):
        assert 0 <= j <= len(w)
        assert w.count("X") == x[i]
        assert w.count("L")*2 + w.count("B") + w.count("Y") + x[i] == b - int(i == 0)
        assert w.count("S")*2 + w.count("C") + w.count("Z") + x[i] == c
        sup = ("", "", q, r)[i]
        assert Counter(t for t in w if t in "AYZE") == Counter(sup)
        reserve = ("", q+r[:1], r[1:], "")[i]
        assert 0 <= w.count("B") - reserve.count("Y") <= 1
        assert 0 <= w.count("C") - reserve.count("Z") <= 1
        if previous is None:
            if "C" in w:
                if x[0]:
                    assert "XC" in w or "CX" in w
                    if req & 8:
                        assert any("XC" in z or "CX" in z for z in (w[:j], w[j:]))
                else:
                    assert j == 1 and w[0] == "C"
        else:
            assert between(previous, w)
            n, d, e = delta(cuts(w)[j], prevmark)
            assert (n, d, e) in unit
            if req & 4 and i == 2:
                assert n == d
            ds.append(d)
        previous = w
        prevmark = cuts(w)[j]
    if req & 1:
        assert ds[0] != ds[1]
    if req & 2:
        assert ds[1] != ds[2]
    if req & 4:
        assert ds[0] != ds[2]


def extensions():
    # Las reposiciones se prueban con todas las posibles diferencias de marca.
    for v in map("".join, product("01", repeat=4)):
        if v in ("0000", "1111"):
            continue
        if v not in inside:
            prefix = v[0] == "1"
            parts = ["XX" if ch == "1" else ("LS" if prefix or i < v.index("1") else "SL")
                     for i, ch in enumerate(v)]
            for i in range(3):
                d = int(not prefix)
                assert between(parts[i], parts[i+1], (d, d, int(i>0 and d)))
            continue
        for offsets in product(unit, repeat=3):
            a, b, c = (p[1] for p in offsets)
            mask = inside[v]
            if mask & 1 and a == b or mask & 2 and b == c:
                continue
            if mask & 4 and (a == c or b != offsets[1][0]):
                continue
            variants = product(*[("XX",) if bit == "1" else ("LS", "SL")
                                 for bit in v])
            assert any(all(between(ws[i], ws[i+1], offsets[i]) for i in range(3))
                       for ws in variants)
    for n,d,e in unit:
        off = (n, d, e)
        for old, new, allowed in (
            ("XX", "XX", True), ("XX", "LS", d == 0),
            ("XX", "SL", d == 1), ("LS", "XX", d == 1),
            ("SL", "XX", d == 0), ("SL", "SL", d == n),
            ("LS", "LS", d == n)):
            if allowed:
                assert between(old, new, off)
    print("Reposiciones binarias verificadas")


@lru_cache(None)
def lists(x):
    for_j = []
    for j in ranks:
        if min(v + h for v, h in zip(x, j)) or any(
                v > 1 and h < max(j) for v, h in zip(x, j)):
            continue
        vs = tuple("".join(str(int(h>=t)) for h in j)
                   for t in range(1, max(j)+1))
        req = 0
        for v in vs:
            req |= inside.get(v, 0)
        a, d, f = (x[i]+2*j[i] for i in (1, 2, 3))
        extremum = not (min(a, d) < f < max(a, d))
        for_j.append((j, vs, req, extremum))
    return tuple(for_j)


def exterior_tables():
    # Transcripción de las dos tablas matemáticas de Exteriores, §§3 y 4.
    special = ("BC X", "BS XC", "LC BX", "LS BXC XX", "LBS LXC BXX",
               "LSC BXS XXC")
    for states in special:
        for i, w in enumerate(states.split()):
            for j, z in enumerate(states.split()):
                if max(i, j) <= 1 or i >= j:
                    assert between(w, z)
                if max(i, j) <= 1 or i <= j:
                    assert between(w, z, (1, 1, 0))
    basis = (
        (1,1,0,"C BC X"), (1,2,0,"CC BS XC"), (2,1,0,"BC LC BX"),
        (2,1,1,"X LC BX"), (2,2,0,"BCC LS BXC XX"),
        (2,2,1,"XC LS BXC XX"), (2,3,0,"BCCC LSC BXS XXC"),
        (2,3,1,"XCC LSC BXS XXC"), (3,1,1,"BX LBC LX"),
        (3,2,0,"BBCC LBS LXC BXX"), (3,2,1,"BCX LBS LXC BXX"),
        (3,2,2,"XX LBS LXC BXX"), (3,3,1,"BCCX LSBC LSX XXBC XXX"),
        (3,3,2,"XCX LSBC LSX XXBC XXX"),
        (3,4,1,"BCCCX LSBS LSXC XXBS XXXC"),
        (4,2,2,"BXX LSL BXCL XXL"), (4,3,2,"BCXX LSLC LSBX XXLC XXBX"),
        (4,5,2,"BCXXCC LSLSC LSBXS XXLSC XXBXS XXXXC"))
    for b, c, k, rows in basis:
        r, *upper = rows.split()
        assert len(upper) == min(b,c)+1
        assert r.count("X") == k and r.count("B")+k == b-1 and r.count("C")+k == c
        for letter in ("B", "C"):
            groups = []
            for block, seq in groupby(r):
                groups.append((block, len(tuple(seq))))
            odd = [i for i, (a, size) in enumerate(groups)
                   if a == letter and size % 2]
            assert len(odd) <= 1
            if letter == "C" and odd and k:
                assert any(0 <= j < len(groups) and groups[j][0] == "X"
                           for j in (odd[0]-1, odd[0]+1))
        for i, w in enumerate(upper):
            assert w.count("X") == i
            assert w.count("B") == (b-i)%2 and w.count("C") == (c-i)%2
            assert cuts(w)[-1] == (b+c,b,0)
            assert between(r,w)
            for j, z in enumerate(upper):
                if i >= j:
                    assert between(w,z)
                if i <= j:
                    assert between(w,z,(1,1,0))
    print("Tablas de Exteriores verificadas", len(special), len(basis))


def main():
    print("Control de Tres sobre dos. 19 de diciembre de 2026. Codex (OpenAI), IA.")
    print("Ningún humano revisó este texto.")
    exterior_tables()
    extensions()
    counts = Counter()
    print("q, r, acumulado de listas")
    for q, r in types:
        uses = reserves(q, r)
        for x in product(range(5), repeat=4):
            if min(x):
                continue
            b0, c0 = mins(uses, x)
            reduced = tuple(v-2 if v>=2 else v for v in x)
            bx, cx = mins(uses, reduced)
            for b, c in product((b0, b0+1), (c0, c0+1)):
                if reduced != x and bx<=b-2 and cx<=c-2:
                    continue
                counts["núcleos"] += 1
                bags = rowbags(q, r, x, b, c)
                for j, vs, req, extreme in lists(x):
                    counts["listas"] += 1
                    if r == "E" and extreme:
                        counts["excepción colineal"] += 1
                        continue
                    chain = search(bags, req)
                    if chain:
                        check(q, r, x, b, c, req, chain)
                        counts["éxito directo"] += 1
                    else:
                        for v in vs:
                            xx = tuple(i + 2*int(bit) for i, bit in zip(x, v))
                            chain = search(rowbags(q, r, xx, b+2, c+2), req)
                            if chain:
                                check(q, r, xx, b+2, c+2, req, chain)
                                counts["una copia repuesta"] += 1
                                break
                        else:
                            raise AssertionError((q, r, x, b, c, j, req))
        print(q, r, counts["listas"], flush=True)
    print("Datos superiores", len(types))
    print("Listas de rangos previas al filtro", len(ranks))
    for name, number in counts.items():
        print(name, number)
    print("Testigos distintos comprobados", check.cache_info().currsize)
    print("No hubo fallos")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Se requieren las aserciones de Python.")
    main()
