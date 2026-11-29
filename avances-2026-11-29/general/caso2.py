"""Sigue el tipo de intervalos a lo largo de una palabra y revisa si cada paso es tropical."""
import itertools
import sys
import geom_local  # noqa: F401
import geom
from pelar import clausura
from tropical import hilb

def caras_intervalos(pi, pesos):
    """Lista de (monomio, coloreo) para las caras (prefijo|medio|sufijo) del orden pi."""
    pts = [p for p in pi if pesos[p] > 0]
    out = []
    for i in range(1, len(pts) - 1):
        for k in range(i + 1, len(pts)):
            col = {}
            for p in pts[:i]:
                col[p] = 0
            for p in pts[i:k]:
                col[p] = 2
            for p in pts[k:]:
                col[p] = 1
            t = [0, 0, 0]
            for p in pts:
                t[col[p]] += pesos[p]
            out.append((tuple(x - 1 for x in t), col))
    return out

def paso_tropical(viejas, nuevas_caras, p, nuevo_punto):
    """Revisa monotonia de la firma y la regla de caras nuevas."""
    firma = []
    for t, col in viejas:
        firma.append((t, col_p(col, p, nuevas_caras, t)))
    return firma

def revisar(m, pi, w):
    pesos = [0] * m
    for p in w[:3]:
        pesos[p] += 1
    for idx in range(3, len(w)):
        p = w[idx]
        antes = caras_intervalos(pi, pesos)
        nuevo = pesos[p] == 0
        pesos[p] += 1
        despues = caras_intervalos(pi, pesos)
        # cada cara vieja corresponde a una o mas caras nuevas con el mismo coloreo restringido
        firma = []
        usadas = set()
        for t, col in antes:
            opciones = [(t2, c2) for (t2, c2) in despues if all(c2[q] == col[q] for q in col)]
            dirs = set(c2[p] for (t2, c2) in opciones)
            ok_dirs = [i for i in dirs if tuple(t[j] + (1 if j == i else 0) for j in range(3)) in [o[0] for o in opciones]]
            if not ok_dirs:
                return "paso %d: cara sin imagen" % idx
            firma.append((t, ok_dirs))
        # monotonia: existe eleccion de direcciones monotona? (casi siempre hay una sola opcion)
        elec = [(t, ds[0]) for t, ds in firma]
        for t, i in elec:
            for t2, i2 in elec:
                if t2 != t and t2[i] >= t[i] and all(t2[j] <= t[j] for j in range(3) if j != i) and i2 != i:
                    return "paso %d (punto %d, %s): firma no monotona entre %s y %s" % (idx, p, "nuevo" if nuevo else "repetido", t, t2)
        if nuevo:
            movidas = set(tuple(t[j] + (1 if j == i else 0) for j in range(3)) for t, i in elec)
            for t2, c2 in despues:
                if t2 in movidas:
                    continue
                for t, i in elec:
                    if t2[i] - 1 >= t[i] and all(t2[j] <= t[j] for j in range(3) if j != i):
                        return "paso %d: cara nueva %s fuera de la recta" % (idx, t2)
    return "ok"

if __name__ == "__main__":
    m = 6
    w = [1, 4, 3, 1, 5, 2, 5, 4, 0, 3, 0, 3, 0, 0, 4, 2, 1, 3, 1]
    res = {}
    buenas = []
    for pi in itertools.permutations(range(m)):
        r = revisar(m, pi, w)
        clave = r.split(":")[0] if r != "ok" else "ok"
        res[clave] = res.get(clave, 0) + 1
        if r == "ok":
            buenas.append(pi)
    print("ordenes pi con todos los pasos tropicales:", len(buenas), buenas[:3])
    print(sorted(res.items())[:12])
