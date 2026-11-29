"""Construccion por C5 para Fano w=(2,2,2,1^4) sobre la recta {0,1,2}.
Borro e = 3 (peso 1). Clases de N/e: {0,4},{1,5},{2,6}, masas 3,3,3.
Busco arreglos A de N\\e y una recta L de peso 1 transversal con masas de cruce {3,3,3}."""
import json, os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import hvec, FANO, check_cert
from buscar import climb
from c5 import masses_on_L, transversal

HERE = os.path.dirname(os.path.abspath(__file__))
w = [2, 2, 2, 1, 1, 1, 1]
LINES = FANO[:-1] if len(sys.argv) > 2 and sys.argv[2] == "nofano" else FANO
h_obj = hvec(7, LINES, w)
# N \ e con e = 3: puntos 0,1,2,4,5,6
keep = [0, 1, 2, 4, 5, 6]
idx = {p: i for i, p in enumerate(keep)}
big = [tuple(idx[p] for p in L if p in idx) for L in LINES]
big = [b for b in big if len(b) >= 3]
h_del = hvec(6, big, [w[p] for p in keep])
seg = float(sys.argv[1]) if len(sys.argv) > 1 else 150
t0 = time.time()
s = 100
tried = 0
res = None
while time.time() - t0 < seg and res is None:
    s += 1
    A, ev = climb(h_del, 9, 5, seed=s, G=8)
    if not A:
        continue
    tried += 1
    xs = [x for x, _, _ in A]; ys = [y for _, y, _ in A]
    for X in range(min(xs) - 6, max(xs) + 7):
        for Y in range(min(ys) - 6, max(ys) + 7):
            L = (X, Y, 1)
            if not transversal(L, A):
                continue
            if sorted(masses_on_L(A, L)) == [3, 3, 3]:
                ok, info = check_cert(A + [L], h_obj)
                res = (A, L, ok)
                break
        if res:
            break
print(json.dumps({"h_obj": h_obj, "h_borrado": h_del, "arreglos_A_probados": tried, "resultado": res, "segundos": round(time.time() - t0)}))
