"""Tablas de los .jsonl de medir.py. Uso: python3 analizar.py archivo.jsonl ..."""
import json
import sys
from collections import defaultdict


def fila(r):
    tot = defaultdict(int)
    con = defaultdict(int)
    pares = defaultdict(int)
    for kind, ident, puros, *rest in r["marcos"]:
        tot[kind] += 1
        if puros:
            con[kind] += 1
        pares[kind] += len(puros)
    return tot, con, pares


def reglas(r):
    """Para marcos de puntos: que rasgos tienen los marcos puros."""
    a = r["a"]
    big = [set(L) for L in r["big"]]
    out = defaultdict(lambda: [0, 0])  # rasgo -> [marcos con rasgo, de ellos con puro]
    amax = max(a)
    for kind, ident, puros, *rest in r["marcos"]:
        if kind != "P":
            continue
        T = ident
        rasgos = []
        if any(a[i] == amax for i in T):
            rasgos.append("contiene_mas_pesado")
        if any(len(L & set(T)) == 2 for L in big):
            rasgos.append("dos_en_recta_larga")
        if sorted(a[i] for i in T) == sorted(a, reverse=True)[:3][::-1]:
            rasgos.append("tres_mas_pesados")
        if not rasgos:
            rasgos.append("ninguno")
        for x in rasgos:
            out[x][0] += 1
            out[x][1] += bool(puros)
    return out


if __name__ == "__main__":
    print("| N | q | n | marcos P (puros/total) | marcos L | marcos R | pares puros | existe |")
    print("|---|---|---|---|---|---|---|---|")
    resumen = defaultdict(lambda: [0, 0])
    regl = defaultdict(lambda: [0, 0])
    for fn in sys.argv[1:]:
        for l in open(fn):
            r = json.loads(l)
            tot, con, pares = fila(r)
            ex = sum(con.values()) > 0
            w = "w1" if "w1" in r["nombre"] else "w3"
            resumen[(r["tipo"], w)][0] += 1
            resumen[(r["tipo"], w)][1] += ex
            print("| %s | %d | %d | %d/%d | %d/%d | %d/%d | %d | %s |" % (
                r["nombre"], r["q"], r["n"], con["P"], tot["P"], con["L"], tot["L"], con["R"], tot["R"],
                sum(pares.values()), "si" if ex else "**no**"))
            for k, v in reglas(r).items():
                regl[k][0] += v[0]
                regl[k][1] += v[1]
    print()
    print("| ideal | pesos | N medidas | N con algun par puro |")
    print("|---|---|---|---|")
    for k, v in sorted(resumen.items()):
        print("| %s | %s | %d | %d |" % (k[0], k[1], v[0], v[1]))
    print()
    print("| rasgo del marco de puntos | marcos | con par puro |")
    print("|---|---|---|")
    for k, v in sorted(regl.items()):
        print("| %s | %d | %d |" % (k, v[0], v[1]))
