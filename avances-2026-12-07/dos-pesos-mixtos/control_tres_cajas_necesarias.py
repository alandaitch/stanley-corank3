"""Barrera de tres cajas. Ejecutar con las aserciones activas."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import comb, prod

A = (
    ((0,0,0), (11,7,8)),
    ((11,0,0), (14,3,9)), ((11,3,0), (13,7,6)),
    ((0,7,0), (12,11,3)), ((0,7,3), (8,10,8)),
    ((0,0,8), (5,9,12)), ((5,0,8), (11,5,10)))
B = (A[0], ((0,0,8), (6,7,13)), ((6,0,8), (11,3,12)),
     A[1], A[2], A[3], ((0,7,3), (5,9,12)))
W = (9,5,4,3,3,2)
LONG = ({1,3,5}, {0,3,4}, {2,4,5})
R = sum(W)-3
ZERO = (0,0,0)
T = 4096


def matroid():
    """Subconjuntos generadores de N agrupados por clases no vacías."""
    counts = Counter()
    for j in range(3,7):
        for u in combinations(range(6),j):
            if set(u) in LONG:
                continue
            pol = [1]
            for i in u:
                new = [0]*(len(pol)+W[i])
                for a,v in enumerate(pol):
                    for k in range(1,W[i]+1):
                        new[a+k] += v*comb(W[i],k)
                pol = new
            counts.update({a:v for a,v in enumerate(pol) if v})
    h = [0]*(R+1)
    for a,v in counts.items():
        for j in range(a-2):
            h[sum(W)-a+j] += v*comb(a-3,j)*(-1)**j
    return h


def vectors(d):
    for i in range(d+1):
        for j in range(d+1-i):
            yield i,j,d-i-j


V = [v for d in range(R+1) for v in vectors(d)]
BIT = {v:1<<i for i,v in enumerate(V)}


def cells(b,p):
    return sum(BIT[v] for v in product(*(range(i,j) for i,j in zip(b,p))))


def union(sets):
    ans = 0
    for f in sets:
        ans |= f
    return ans


def verify(C,h,prefix=False):
    U = D = 0
    for b,p in C:
        assert sum(p)==R+3 and all(0<=x<y for x,y in zip(b,p))
        box = cells(b,p)
        assert not U&box
        U |= box
        D |= cells(ZERO,p)
        if prefix:
            assert U==D
    assert U==D
    cnt = Counter(sum(v) for v in V if U&BIT[v])
    assert [cnt[j] for j in range(R+1)]==h


def partitions():
    """Todas las M-particiones del ideal inicial por cubrimiento exacto."""
    P = [p for b,p in A]
    full = [cells(ZERO,p) for p in P]
    D = union(full)
    opts = []
    for i,p in enumerate(P):
        private = D & ~union(full[:i]+full[i+1:])
        choices = [{0}|{q[j] for q in P if q[j]<p[j]} for j in range(3)]
        vals = []
        for b in product(*choices):
            f = cells(b,p)
            if not private&~f:
                vals.append((b,f))
        opts.append(vals)
    print('Orígenes candidatos por sitio',*(len(L) for L in opts))

    def rec(i,U,seq):
        if i==len(P):
            if U==D:
                yield tuple(seq)
            return
        for b,f in opts[i]:
            if not U&f:
                yield from rec(i+1,U|f,seq+[(b,P[i])])

    assert list(rec(0,0,[]))==[A]
    print('M-particiones del primer ideal',1)


def profile(b,p):
    return prod((T**(y-x)-1)//(T-1) for x,y in zip(b,p))


NAMES = []
IDS = {}
GROUP = defaultdict(list)
PHI = []
CELLS = []
FULL = []
PRE = []
for x,y,z in vectors(R):
    p = (x+1,y+1,z+1)
    full = cells(ZERO,p)
    for b in product(*(range(j) for j in p)):
        f = profile(b,p)
        i = len(NAMES)
        NAMES.append((b,p))
        IDS[b,p] = i
        PHI.append(f)
        GROUP[f].append(i)
        CELLS.append(cells(b,p))
        FULL.append(full)
        PRE.append(union(BIT[tuple(t-int(a==j) for j,t in enumerate(b))]
                         for a in range(3) if b[a]))
PROFILES = sorted(GROUP)
FIRST = tuple(sorted(IDS[z] for z in A))


@lru_cache(None)
def sums(k,v):
    """Listas no decrecientes de k perfiles con suma v."""
    if k==1:
        return [(v,)] if v in GROUP else []
    out = []
    for w in PROFILES:
        if k*w>v:
            break
        for p in sums(k-1,v-w):
            if p[0]>=w:
                out.append((w,)+p)
    return out


def fit(opts,U,D,new):
    need = D & ~U
    if not opts:
        if not need:
            yield new
        return
    goal = 1<<(need.bit_length()-1) if need else 0
    for j,group in enumerate(opts):
        if j and group==opts[j-1]:
            continue  # perfiles repetidos
        for i in group:
            if U&CELLS[i]:
                continue
            if goal:
                if not goal&CELLS[i]:
                    continue
            elif PRE[i]&~U:
                continue
            yield from fit(opts[:j]+opts[j+1:],U|CELLS[i],D|FULL[i],new+[i])


def moves(k):
    for old in combinations(FIRST,k):
        keep = [i for i in FIRST if i not in old]
        U = union(CELLS[i] for i in keep)
        D = union(FULL[i] for i in keep)
        for pp in sums(k,sum(PHI[i] for i in old)):
            opts = [[a for a in GROUP[w] if a not in old and not CELLS[a]&U]
                    for w in pp]
            if all(opts):
                for new in fit(opts,U,D,[]):
                    yield tuple(sorted(keep+new))


def order(S):
    """Una ordenación válida de las cajas dadas, si existe."""
    U = 0
    rest = list(S)
    ans = []
    while rest:
        for i in rest:
            if not FULL[i]&~CELLS[i]&~U:
                U |= CELLS[i]
                rest.remove(i)
                ans.append(NAMES[i])
                break
        else:
            return None
    return tuple(ans)


if __name__=='__main__':
    h = matroid()
    print('h',*h)
    verify(A,h)
    verify(B,h,True)
    partitions()
    assert order(FIRST) is None
    assert len(NAMES)==98280 and len(GROUP)==514
    print('Cajas posibles',len(NAMES),'perfiles',len(GROUP))
    for k,total in [(1,0),(2,0),(3,6)]:
        found = set(moves(k))
        assert len(found)==total
        print('Cambios de',k,'cajas',len(found))
        for S in sorted(found):
            ordered = order(S)
            assert ordered and set(A)-set(ordered)==set(A[4:])
            verify(ordered,h,True)
            print('Nuevas en orden de prefijos',*(z for z in ordered if z not in A))
    assert tuple(sorted(IDS[z] for z in B)) in found
