"""Item 4: reglas candidatas. Para cada N con algun par puro, ¿la regla lo encuentra?
Uso: python3 reglas.py archivos.jsonl"""
import json, sys
from collections import defaultdict
def flag_ok(r, T):
    big = [set(L) for L in r["big"]]
    return any(len(L & set(T)) == 2 for L in big)
reglas = {
    "algun marco de puntos": lambda r, k, T, o: k == "P",
    "marco de puntos, lex": lambda r, k, T, o: k == "P" and o[0] == "lex",
    "marco de puntos, degrevlex": lambda r, k, T, o: k == "P" and o[0] == "degrevlex",
    "marco de rectas": lambda r, k, T, o: k == "L",
    "marco al azar": lambda r, k, T, o: k == "R",
    "3 puntos mas pesados": lambda r, k, T, o: k == "P" and sorted(r["a"][i] for i in T) == sorted(r["a"])[-3:],
    "lex, variable mayor = punto mas pesado": lambda r, k, T, o: k == "P" and o[0] == "lex" and r["a"][T[o[1][0]]] == max(r["a"]),
    "lex, variable menor = punto mas pesado": lambda r, k, T, o: k == "P" and o[0] == "lex" and r["a"][T[o[1][2]]] == max(r["a"]),
    "marco con bandera (2 puntos en recta larga)": lambda r, k, T, o: k == "P" and flag_ok(r, T),
}
cnt = defaultdict(lambda: defaultdict(int))
for fn in sys.argv[1:]:
    for l in open(fn):
        r = json.loads(l)
        w = "w1" if "w1" in r["nombre"] else "w3"
        key = (r["tipo"], w)
        ex = any(m[2] for m in r["marcos"])
        cnt[key]["N"] += 1
        cnt[key]["N con puro"] += ex
        if not ex:
            continue
        for nom, f in reglas.items():
            if any(f(r, k, T, o) for k, T, puros, *rest in r["marcos"] for o in puros):
                cnt[key][nom] += 1
cols = ["N", "N con puro"] + list(reglas)
print("| regla | " + " | ".join("%s %s" % k for k in sorted(cnt)) + " |")
print("|---" * (len(cnt) + 1) + "|")
for c in cols:
    print("| %s | " % c + " | ".join(str(cnt[k][c]) for k in sorted(cnt)) + " |")
