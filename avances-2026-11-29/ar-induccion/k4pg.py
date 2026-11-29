# K4 fiel en PG (paso con dos ejes) y busqueda de la transversal de Fano por los tres cruces diagonales.
import random, itertools, time
from base import *
from induccion import ok_new, axes_at, tropical_line_through

T0 = time.time(); rnd = random.Random(3)
built = fano = 0; tries = 0; ej = None
while time.time() - T0 < 60 and built < 300:
    tries += 1
    apex = []
    while len(apex) < 3:
        c = (rnd.randint(-50, 50), rnd.randint(-50, 50), 0)
        if ok_new(apex, c, []): apex.append(c)
    okb = True
    for (p, q) in [(0, 1), (0, 2)]:
        x = inter(apex[p], apex[q]); beta = 3 - axes_at(x, apex[p]) - axes_at(x, apex[q])
        good = None
        for _ in range(20):
            c = list(x); c[beta] += rnd.randint(20, 4000); c = norm(c)
            if ok_new(apex, c, [(p, q)]): good = c; break
        if good is None: okb = False; break
        apex.append(good)
    if not okb: continue
    x = inter(apex[1], apex[2]); y = inter(apex[3], apex[4])
    good = None
    for c in tropical_line_through(x, y):
        if ok_new(apex, c, [(1, 2), (3, 4)]): good = c; break
    if good is None: continue
    apex.append(good); built += 1
    assert H_A(apex, [1]*6) == [1, 3, 6, 6]
    # diagonales: {0,5}, {1,4}, {2,3}
    P = [inter(apex[0], apex[5]), inter(apex[1], apex[4]), inter(apex[2], apex[3])]
    for a, b in itertools.combinations(range(3), 2):
        for c in tropical_line_through(P[a], P[b]):
            if all(gp(c, d) for d in apex) and tuple(crossing_masses(apex, [1]*6, c)) == (2, 2, 2):
                fano += 1; ej = ej or (apex, c, H_A(apex + [c], [1]*7)); break
        else: continue
        break
print("intentos:", tries, "| K4 fieles en PG construidos:", built, "| con transversal (2,2,2) por dos diagonales:", fano)
print("ejemplo:", ej)
