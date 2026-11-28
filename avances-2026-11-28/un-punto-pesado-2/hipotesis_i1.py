"""Variantes restringidas de I1 en el catalogo (hasta MMAX puntos).

H_fin: masa final igual a la recta maxima de Q.
H_dec: rayos en orden decreciente.
H_inc: rayos en orden creciente.
H_enc: piso 1 de Q = encogimiento de pi_p (cada rayo v -> (v-1, 1), el ultimo v -> v-1).
H_2: masa final 2.
"""
import json
import sys

import nucleo as K


def encoger(comp):
    """Rayos >= 3: v -> (v-1, 1), el ultimo v -> v-1. Rayos de 2: (1, 1)."""
    out = []
    idx = [i for i, v in enumerate(comp) if v >= 3]
    if not idx:
        return None
    last = idx[-1]
    for i, v in enumerate(comp):
        if v >= 3 and i != last:
            out += [v - 1, 1]
        elif i == last:
            out.append(v - 1)
        elif v == 2:
            out += [1, 1]
        else:
            out.append(v)
    return tuple(out)


def encoger_viejo(comp):
    out = []
    idx = [i for i, v in enumerate(comp) if v >= 2]
    if not idx:
        return None
    last = idx[-1]
    for i, v in enumerate(comp):
        if v >= 2 and i != last:
            out += [v - 1, 1]
        elif i == last:
            out.append(v - 1)
        else:
            out.append(v)
    return tuple(out)


def prueba(rayos, ext, ordenes, fin=None, encoge=False):
    W = sum(rayos)
    sizes = K.lineas_Q(rayos, ext)
    obj = K.objetivo_fino_unitario(sizes)
    cota = K.cota_fina_unitaria(sizes, W)
    fp = None if fin is None else (lambda x: x == fin)
    for o in ordenes:
        if encoge:
            c1 = encoger(o)
            if c1 is None:
                # sin rayos de 3 o mas puntos la pared no restringe: busqueda comun
                r = K.buscar_fina(W - 1, K.cortes(o), obj, cota, fin_permitido=fp)
                if r is not None:
                    return True
                continue
            # piso 1 fijo: comprobar presupuesto y seguir
            used = {}
            for w in c1:
                if w >= 2:
                    used[w] = used.get(w, 0) + 1
            if any(used[w] > cota.get(w, 0) for w in used):
                continue
            cota2 = {mu: cota.get(mu, 0) - used.get(mu, 0) for mu in cota}

            def obj2(Wk, o_=obj, u_=used):
                d = o_(Wk)
                return {mu: d[mu] - u_.get(mu, 0) for mu in d}
            # piso 1 de Q es c1 (masa W-1): continuar desde masa W-2 con pared c1
            if fp is None or fp(W - 1):
                if all(v == 0 for mu, v in obj2(W - 1).items()):
                    return True
            r = K.buscar_fina(W - 2, K.cortes(c1), obj2, cota2, fin_permitido=fp)
        else:
            r = K.buscar_fina(W - 1, K.cortes(o), obj, cota, fin_permitido=fp)
        if r is not None:
            return True
    return False


def main():
    mmax = int(sys.argv[1])
    vistos = set()
    cuenta = {"perfiles": 0}
    fallas = {}
    for m in range(4, mmax + 1):
        for big in K.catalogo(m):
            R = K.rectas_completas(m, big)
            for p in range(m):
                pf = K.perfil(m, R, p)
                if pf in vistos:
                    continue
                vistos.add(pf)
                rayos, ext = pf
                if all(g == 1 for g in rayos) and sum(rayos) in ext:
                    continue
                cuenta["perfiles"] += 1
                sizes = K.lineas_Q(rayos, ext)
                kq = max(sizes) if sizes else 2
                todos = K.ordenes(rayos)
                dec = [tuple(sorted(rayos, reverse=True))]
                inc = [tuple(sorted(rayos))]
                casos = {
                    "H_fin": (todos, kq, False),
                    "H_2": (todos, 2, False),
                    "H_dec": (dec, None, False),
                    "H_inc": (inc, None, False),
                    "H_enc": (todos, None, True),
                    "H_enc_dec": (dec, None, True),
                }
                for nom, (ords, fin, enc) in casos.items():
                    if not prueba(rayos, ext, ords, fin, enc):
                        fallas.setdefault(nom, []).append({"m": m, "big": big, "p": p,
                                                           "rayos": rayos, "ext": ext})
        print(m, cuenta, {k: len(v) for k, v in fallas.items()}, flush=True)
    for k, v in fallas.items():
        v.sort(key=lambda d: (d["m"], sum(d["ext"])))
        print(k, "minimo:", v[0])
    json.dump({"cuenta": cuenta, "fallas": fallas}, open("registros/hipotesis_i1_m%d.json" % mmax, "w"),
              indent=1, default=str)


if __name__ == "__main__":
    main()
