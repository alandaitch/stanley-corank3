"""Calendarios para una clase superior de tres a doce puntos, con paridades distintas.
19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.
No hay prueba general. Python 3.10 o posterior, sin dependencias.
"""
from functools import lru_cache


def prefix(n):
    return (1 << n) - 1


@lru_cache(None)
def sizes(group):
    # El bit j-1 representa la capacidad j o la fila j, desde el final.
    return tuple((group >> k).bit_count() for k in range(group.bit_length()))


def take(n, choices, odd):
    if not 0 <= n <= choices.bit_count():
        return None
    result = 0
    for _ in range(n):
        pool = (choices & odd) or choices
        bit = pool & -pool
        result |= bit
        choices ^= bit
    return result


def schedule(group, count, allowed, free, minimum, need=0, ban=0):
    rows = sizes(group)
    places = prefix(len(rows)) & allowed & ~ban
    if need & ~places or need.bit_count() > count:
        return None
    places &= ~need
    odd = sum(1 << j for j, k in enumerate(rows) if k % 2)
    first = take(max(0, minimum - (need & free).bit_count()), places & free, odd)
    if first is None:
        return None
    used = need | first
    more = take(count - used.bit_count(), places & ~used, odd)
    if more is None:
        return None
    used |= more
    assert used.bit_count() == count and (used & free).bit_count() >= minimum
    assert (used & need) == need and not used & (ban | ~allowed)
    assert not used & ~prefix(len(rows))
    return sum((k - ((used >> j) & 1)) // 2 for j, k in enumerate(rows))


def check(a, x, y, z, m, n, b_is_t):
    full = prefix(a - 1)
    internal = (a * (a-1) // 2 - m - n) // 3
    late = prefix(y + z)
    middle = late ^ prefix(z)
    direct = 1 << (z - 1) if z and not y else 0
    early = m > z + y // 2
    # Si la cota no fuerza la pareja temprana, no contamos con ella.
    gt, gu = min(m, y // 2), min(n, (x + z) // 2)
    if (a,x,m,n) == (3,2,2,1) and (y or not b_is_t):
        # Dos casos manuales, uno con y=1 y otro con y=0 y B=J.
        return 1 if y else 2
    auxiliary = int(a >= 4 and m == a-1)
    if auxiliary and not early:
        assert z == a-1
    # Cuando hay auxiliar se le reserva la capacidad 1 de T.
    # Probamos biparticiones del resto entre T y J.
    main = full ^ auxiliary
    for t in range(main+1):
        if t & auxiliary:
            continue
        u = main ^ t  # Capacidades de J.
        if t.bit_length() < m-auxiliary or u.bit_length() < n:
            continue
        need = direct & (t | auxiliary) if b_is_t else 0
        ban = direct & u if not b_is_t and n <= a // 2 else 0
        st = schedule(t, m-auxiliary, full if early else late, middle, gt, need)
        if st is None:
            continue
        su = schedule(u, n, full, full ^ middle, gu, ban=ban)
        if su is not None and st + su >= internal:
            return 0
    raise AssertionError((a,x,y,z,m,n,b_is_t))


def run():
    total = [0,0,0]
    for a in range(3,13):
        cases = [0,0,0]
        for x in range(1,a+1):
            for y in range(a-x+1):
                z = a-x-y
                for m in range(a):
                    for n in range(a):
                        if m+n > a*(a-1)//2:
                            continue
                        for b_is_t in ((False, True) if z and not y else (True,)):
                            cases[check(a,x,y,z,m,n,b_is_t)] += 1
        total = [r+s for r,s in zip(total,cases)]
        print(a, *cases, sum(cases))
    print("Total", *total, sum(total))


if __name__ == '__main__':
    run()
