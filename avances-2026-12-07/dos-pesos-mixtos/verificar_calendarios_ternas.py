"""Calendarios abstractos de tres a doce. Codex, 19 de diciembre de 2026.
Ningún humano revisó este texto.
"""
from functools import lru_cache
from itertools import product


@lru_cache(None)
def rows(side):
    """Máscaras de filas presentes, impares y cuenta bruta de parejas."""
    width = side.bit_length()
    sizes = [(side >> j).bit_count() for j in range(width)]
    return ((1 << width) - 1,
            sum((size % 2) << j for j, size in enumerate(sizes)),
            sum(size // 2 for size in sizes))


def best(side, allowed, free, count, quota, must=0):
    active, odd, pairs = rows(side)
    choices = allowed & active
    if must:
        if not (choices & must) or count == 0:
            return -1000
        choices ^= must
        count -= 1
        quota = max(0, quota - int(bool(must & free)))
        pairs -= int(not (must & odd))
    if count > choices.bit_count() or quota > min(count, (choices & free).bit_count()):
        return -1000
    # Cada pago en fila de tamaño par resta uno. Las dos exigencias
    # se satisfacen con la mayor de las dos deficiencias de filas impares.
    return pairs - max(0, count - (choices & odd).bit_count(),
                       quota - (choices & odd & free).bit_count())


def ordinary(a, x, y, z, m, n, b):
    allrows = (1 << (a - 1)) - 1
    last = (1 << z) - 1
    middle = ((1 << (y + z)) - 1) ^ last
    aux = int(a >= 4 and m == a - 1)
    direct = (1 << (z - 1)) if z > 0 and y == 0 else 0
    t_allowed = allrows if m > z + y // 2 else middle | last
    g_t, g_j = min(m, y // 2), min(n, (x + z) // 2)
    f = (a * (a - 1) // 2 - m - n) // 3
    if aux and m <= z + y // 2:
        assert (x, y, z) == (1, 0, a - 1)
    for t in range(0, allrows + 1, 1 + aux):
        j = allrows ^ t ^ aux
        required = direct & (t | aux) if b == "T" else 0
        forbidden = direct & j if b == "J" and 2 * n <= a else 0
        tval = best(t, t_allowed, middle, m - aux, g_t, required)
        if tval < 0:
            continue
        jval = best(j, allrows ^ forbidden, allrows ^ middle, n, g_j)
        if jval >= 0 and tval + jval >= f:
            return True
    return False


def main():
    failures = []
    total = 0
    print("a, parámetros, cubiertos, pendientes")
    for a in range(3, 13):
        params = success = 0
        for y, z in product(range(a), repeat=2):
            x = a - y - z
            if x < 1:
                continue
            labels = ["T", "J"] if y == 0 and z else ["-"]
            for m, n, b in product(range(a), range(a), labels):
                if m + n > a * (a - 1) // 2:
                    continue
                params += 1
                if ordinary(a, x, y, z, m, n, b):
                    success += 1
                else:
                    failures.append((a, x, y, z, m, n, b))
        print(a, params, success, params - success)
        total += success
    print("Total cubierto", total)
    print("Pendientes a x y z m n B")
    for f in failures:
        print(*f)
    assert total == 38804
    assert set(failures) == {(3, 2, 1, 0, 2, 1, "-"), (3, 2, 0, 1, 2, 1, "J")}


if __name__ == "__main__":
    main()
