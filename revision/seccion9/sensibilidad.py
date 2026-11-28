"""Control de sensibilidad: activa los chequeos del Paso 1 y Paso 2 tambien SIN hipotesis.
Si los chequeos no son vacios, deben fallar en algunos datos sin (S2) o (S1*)."""
from collections import Counter
from math import comb
from motor import datos, S2, S1star, corrida, Falla

cnt = Counter()
for K in range(3, 101):
    for k in range(1, 101):
        area = k * K + comb(k, 2)
        if area > 100:
            break

        def rec(pref, mx, left):
            if pref:
                yield pref
            for s in range(mx, 2, -1):
                if comb(s, 2) <= left and s - 2 <= k - 1:
                    pref.append(s)
                    yield from rec(pref, s, left - comb(s, 2))
                    pref.pop()
        for big in rec([], K, area):
            J, b, beta, R = datos(K, k, big)
            h = S2(k, J, b) and S1star(K, k, J, beta, R)
            try:
                corrida(K, k, list(big), hip=True)
                cnt["sin falla de chequeo, hip=%s" % h] += 1
            except Falla as e:
                cnt["%s, hip=%s" % (e.args[0][0], h)] += 1
print(dict(cnt))
