"""Muestra las continuaciones vivas de un orden dado."""
import json
import sys

from pisos import Pisos


def mostrar(m, R, a, p, orden, prof=2):
    P = Pisos(m, R, a)
    Q = (1 << m) - 1

    def rec(Qn, o, sangria, prof):
        c = P.cortes([P.masa(b) for b in o])
        for q in P.puntos(Qn):
            Q2 = Qn & ~(1 << q)
            fin = P.g.collinear(Q2)
            for o2 in P.ordenes_anidados(Qn, q, c):
                c2 = P.cortes([P.masa(b) for b in o2])
                v = fin or P.vivo(Q2, c2)
                pts = P.puntos(Q2)
                amax = max(a[x] for x in pts)
                marca = [("*" if any(a[x] == amax for x in P.puntos(b)) else "") + str([(x, a[x]) for x in P.puntos(b)]) for b in o2]
                print(sangria, "q=%d(%d)" % (q, a[q]), " ".join(marca), "VIVO" if v else "muerto", "fin" if fin else "")
                if v and not fin and prof > 1:
                    rec(Q2, o2, sangria + "    ", prof - 1)

    Qn = Q & ~(1 << p)
    o = [sum(1 << x for x in b) for b in orden]
    print("a", a, "p", p, "orden", [[(x, a[x]) for x in b] for b in orden])
    rec(Qn, o, "  ", prof)


if __name__ == "__main__":
    d = json.load(open(sys.argv[1]))
    k = int(sys.argv[2])
    e = d["ejemplos"][k]
    mostrar(e["m"], [tuple(L) for L in e["rectas"]], e["a"], e["p"], e["orden"], int(sys.argv[3]) if len(sys.argv) > 3 else 1)
