"""Filtra los ordenes que sirven para todo vector de clases a (poda progresiva)."""
import itertools
import random
import sys
from activity import CATALOG, boxes, check


def survivors(name, amax, sample=None, seed=1):
    m, lines = CATALOG[name]
    alive = list(itertools.permutations(range(m)))
    avecs = list(itertools.product(range(1, amax + 1), repeat=m))
    random.Random(seed).shuffle(avecs)
    if sample:
        avecs = avecs[:sample]
    for a in avecs:
        n = sum(a)
        alive = [od for od in alive if check(boxes(m, lines, a, od), n)[0]]
        if not alive:
            return [], a
    return alive, None


if __name__ == "__main__":
    name = sys.argv[1]
    amax = int(sys.argv[2])
    sample = int(sys.argv[3]) if len(sys.argv) > 3 else None
    alive, bad = survivors(name, amax, sample)
    print(name, "sobreviven", len(alive), "ultimo a:", bad)
    for od in alive[:40]:
        print("  ", od)
