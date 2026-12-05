# Experimento 3: cuádrupla Q = {0,1,2,3} (rectas 01 y 23 en A) más privados.
# ¿Hay fila insertable con r_1 privado y Q en cualquier orden decreciente?
import itertools
from disjuntas_ag_lib import config, check_sym
from disjuntas_ag_search import search

for k in (1, 2):
    pts, pos = config(1, k)
    res = {}
    for first in [4]:
        rest = [x for x in pts if x != first]
        for perm in itertools.permutations(rest):
            sig = [first] + list(perm)
            om = search(sig, pos)
            if om is not None:
                assert check_sym(sig, om, pos) is None
            res[tuple(perm)] = om is not None
    bad = [p for p, v in res.items() if not v]
    print('k', k, 'ordenes', len(res), 'sin fila', len(bad), bad[:12])
