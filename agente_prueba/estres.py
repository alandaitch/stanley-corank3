"""Estres: datos admisibles grandes al azar. Corre D con todos los chequeos de lemas (teoremaA.corrida)."""
import sys, random
from teoremaA import corrida
from familias import azar
from algoD import STANLEY
sys.path.insert(0, STANLEY)
from virtual_labels import check_labels
from algoD import algoD

rng = random.Random(int(sys.argv[1])); N = int(sys.argv[2]); Kmax = int(sys.argv[3]); kmax = int(sys.argv[4])
cub = 0; maxn = 0
for _ in range(N):
    n, K, big = azar(rng, Kmax, kmax)
    ch, info = algoD(K, n - K, big)
    assert ch is not None, ("FALLA D", n, K, big, info)
    check_labels(n, K, big, ch)
    r = corrida(K, n - K, big)
    cub += r["beta"] or r["alfa"]; maxn = max(maxn, n)
print("estres: %d casos admisibles al azar (K <= %d, k <= %d, n maximo %d) | D termina bien en todos | cubiertos por A o A': %d" % (N, Kmax, kmax, maxn, cub))
