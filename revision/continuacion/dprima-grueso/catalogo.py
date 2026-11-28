# Perfiles propios del catálogo de 4 a 9 puntos con pesos 1 y 2.
# Controla los conteos de las secciones 3, 4 y 7: 3.391 perfiles con b'<0, tres con H impar y sigma>K,
# ninguno con H par y sigma>2K, 1.108 con H par y sigma=0. sigma se calcula desde la geometría.
import pickle, json, itertools
from geo import Esp, datos, bprima_num, tau
cat = pickle.load(open("../../../catalog3_9.pkl", "rb"))
prof = {}
for m in range(4, 10):
    for gi, trip in enumerate(cat[m]):
        try: E0 = Esp(m, [list(b) for b in trip], [1] * m)
        except AssertionError: continue
        for bits in range(1 << m):
            w = [1 + ((bits >> p) & 1) for p in range(m)]
            E0.w = w; E0.n = sum(w)
            L0 = max(E0.lines, key=E0.wl)
            D = datos(E0, L0)
            key = (D["n"], D["K"], tuple(D["sec"]))
            bp = bprima_num(*key)
            assert bp == D["bp"], (key, bp, D["bp"])
            H = D["H"]; hh = H // 2
            sig_num = 2 * (sum(D["n"] - 2 * j for j in range(1, hh + 1)) - sum(tau(x) for x in D["sec"]))
            sig_num += (D["K"] if H % 2 else 0)
            assert sig_num == D["sigma"], (key, sig_num, D["sigma"])
            if key not in prof:
                prof[key] = {"n": key[0], "K": key[1], "sec": list(key[2]), "bp": bp, "sigma": D["sigma"],
                             "ej": [m, gi, bits]}
neg = [o for o in prof.values() if o["bp"] < 0]
c = {"perfiles": len(prof), "bp<0": len(neg),
     "H impar, sigma>K": sum(1 for o in neg if (o["n"] - o["K"]) % 2 and o["sigma"] > o["K"]),
     "H par, sigma>2K": sum(1 for o in neg if (o["n"] - o["K"]) % 2 == 0 and o["sigma"] > 2 * o["K"]),
     "H par, sigma=0": sum(1 for o in neg if (o["n"] - o["K"]) % 2 == 0 and o["sigma"] == 0),
     "H par, sigma>0": sum(1 for o in neg if (o["n"] - o["K"]) % 2 == 0 and o["sigma"] > 0),
     "H impar": sum(1 for o in neg if (o["n"] - o["K"]) % 2)}
print(json.dumps(c))
print(json.dumps([o for o in neg if (o["n"] - o["K"]) % 2 and o["sigma"] > o["K"]]))
json.dump(neg, open("perfiles_rev.json", "w"))
