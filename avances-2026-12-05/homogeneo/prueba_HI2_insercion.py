# Construccion por el Lema D, de atras hacia adelante, con una regla fija para ubicar los lugares nuevos en su hueco.
# Cuenta cuantas veces falla el criterio del Lema D (dos lugares viejos de A+ en un mismo hueco).
# Uso: python3 prueba_HI2_insercion.py K G CANT NSIGMA SEMILLA REGLA   (REGLA: izq | der | medio)
import sys, random, time
from prueba_HI2_lib import *

def construir(k, bloques, sigma, regla):
    color = {}
    for i, b in enumerate(bloques):
        for x, y in b: color[frozenset((x, y))] = i
    omega = []  # lista de lugares (indices) que alojan pares del sufijo
    for i in range(k - 2, -1, -1):
        v, x = sigma[i], sigma[i + 1]; suf = sigma[i + 1:]
        enOmega = set(omega)
        Tv = {color[frozenset((v, t))] for t in suf}
        Tx = {color[frozenset((x, t))] for t in sigma[i + 2:]}
        Aplus = Tv - Tx; Bminus = Tx - Tv
        viejos = [c for c in Aplus if c in enOmega]; nuevos = [c for c in Aplus if c not in enOmega]
        # huecos: indice del hueco de cada posicion de omega
        hueco = []; g = 0
        for c in omega:
            if c in Bminus: g += 1
            hueco.append(g)
        ng = len(Bminus) + 1
        ocupado = {}
        for p, c in enumerate(omega):
            if c in Aplus: ocupado.setdefault(hueco[p], []).append(c)
        if any(len(v_) > 1 for v_ in ocupado.values()): return None, i
        libres = [h for h in range(ng) if h not in ocupado]
        assert len(libres) == len(nuevos)
        # insertar cada nuevo en su hueco segun la regla
        nuevo_omega = []; cola = list(nuevos); libres_set = set(libres)
        # posiciones de inicio y fin de cada hueco
        pos_por_hueco = {}
        for p in range(len(omega)): pos_por_hueco.setdefault(hueco[p], []).append(p)
        insertar = {}  # posicion -> lista de colores a insertar antes de esa posicion (len(omega) = al final)
        for h, c in zip(libres, cola):
            ps = pos_por_hueco.get(h, [])
            # el hueco h va despues del separador h-1 y antes del separador h
            if h == 0: ini = 0
            else:
                sep = [p for p in range(len(omega)) if omega[p] in Bminus][h - 1]; ini = sep + 1
            if h == ng - 1: fin = len(omega)
            else:
                fin = [p for p in range(len(omega)) if omega[p] in Bminus][h]
            if regla == "izq": q = ini
            elif regla == "der": q = fin
            else: q = (ini + fin) // 2
            insertar.setdefault(q, []).append(c)
        for p in range(len(omega) + 1):
            nuevo_omega.extend(insertar.get(p, []))
            if p < len(omega): nuevo_omega.append(omega[p])
        omega = nuevo_omega
    return omega, None

if __name__ == "__main__":
    k, G, cant, ns, sem = map(int, sys.argv[1:6]); regla = sys.argv[6]; rng = random.Random(sem); t0 = time.time()
    casos = fallas = 0; donde = {}
    for _ in range(cant):
        bl = patron_grado(k, G, rng)
        for _ in range(ns):
            sigma = rng.sample(range(k), k); casos += 1
            om, i = construir(k, bl, sigma, regla)
            if om is None:
                fallas += 1; donde[i] = donde.get(i, 0) + 1
                if fallas <= 2: print("FALLA", bl, sigma, "paso", i)
            else:
                assert sorted(om) == list(range(len(bl))) and control_F(k, bl, sigma, om)
    print("k=%d G=%d regla %s: casos %d fallas %d por paso %s (%.0f s)" % (k, G, regla, casos, fallas, donde, time.time() - t0))
