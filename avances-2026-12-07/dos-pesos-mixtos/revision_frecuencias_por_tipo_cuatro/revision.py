"""Control independiente de FPTX4, con aserciones. Python 3.10 o posterior."""

from itertools import combinations, product
from math import comb


def sizes(a, u):
    t = u << a
    r = (1 << t)-1
    ans = []
    for i in range(a):
        k = u << i
        m = 1 << k
        blocks = int(("0"*k+"1"*k)*(t//(2*k)), 2)
        assert blocks*(m+1) == r
        ans.append(blocks << (k-a+i))
    ans.append(1+r-sum(ans))
    assert min(ans) >= 2 and sum(ans) == 1+r
    deg = [0]*len(ans)
    count = 0
    for i in range(len(ans)):
        for j in range(i, len(ans)):
            needed = comb(ans[i], 2) if i == j else ans[i]*ans[j]
            num, rem = divmod(needed, r)
            assert rem == 0
            count += num
            deg[i] += num
            deg[j] += num
    assert count == (1 << (t-1)) and deg == ans
    return ans


def steps():
    tests = 0
    for a in range(1, 11):
        for u in range(max(2, a), max(2, a)+10):
            sizes(a, u)
            tests += 1
    assert sizes(2, 2) == [51, 120, 85]
    print("ensayos aritméticos", tests, "ejemplo", sizes(2, 2))
    total = 3
    for t in range(2, 4096):
        j = t+1
        total += max([2]+[a+1 for a in range(2, t.bit_length())
                            if t % (1 << a) == 0 and (t >> a) >= a])
        formula = 2*j-1+sum(max(0, ((j-1) >> a)-a+1)
                            for a in range(2, j.bit_length()+1))
        assert formula == total
        assert 0 <= 5*j-2*total <= 12+2*j.bit_length()**2
    print("recuentos de j=3 a 4096", j-2, "último", total)


def binary_three_classes(t):
    n = 1 << t
    tested = 0
    for labels in product(range(3), repeat=n):
        if len(set(labels)) != 3:
            continue
        tested += 1
        split = [sum((1 if x % 2 == 0 else -1) for x in range(n)
                     if labels[x] == i) for i in range(3)]
        nonconstant = False
        for i, j in combinations(range(3), 2):
            counts = [sum(labels[x] == i and labels[x ^ h] == j for x in range(n))
                      for h in range(1, n)]
            signed = sum((1 if h % 2 == 0 else -1)*counts[h-1]
                         for h in range(1, n))
            assert signed == split[i]*split[j]
            if len(set(counts)) == 1:
                assert signed < 0
            else:
                nonconstant = True
        assert nonconstant
    print("exterior binario de tamaño", n, "coloraciones sobreyectivas", tested,
          "con frecuencias iguales", 0)


if __name__ == "__main__":
    steps()
    for t in (2, 3):
        binary_three_classes(t)
