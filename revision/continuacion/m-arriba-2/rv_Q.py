# Control adversarial del Teorema Q: pisos finos de arena + sistema bicolor grueso.
# Uso: python3 rv_Q.py modo semilla cantidad   (modo: catalogo | pg)
import sys, os, random, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv_nucleo import *
from rv_geo import *
from rv_P2 import familias, geos_catalogo, geos_pg

def pesos_libres(pts, rect, rng):
    L0 = rng.choice(rect)
    pr = rng.choice([0.2, 0.5, 0.8])
    peso = {p: (1 if rng.random() < pr else 2) for p in pts}
    return L0, peso

def main():
    modo, semilla, cant = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla)
    t0 = time.time()
    log = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rv_Q_%s_%d.log' % (modo, semilla)), 'w')
    geos = geos_catalogo(rng, cant) if modo == 'catalogo' else geos_pg(rng, cant)
    st = dict(perfiles=0, intentos=0, validos=0, fallas=0, f1=0, f2=0)
    for pts, rect in geos:
        if time.time() - t0 > 150:
            break
        L0, peso = pesos_libres(pts, rect, rng)
        G = Geo(pts, rect, peso)
        L0i = frozenset(G.idx[p] for p in L0)
        K = G.masa(L0i)
        n = G.n
        H = n - K
        if K < 3 or H < 3:
            continue
        for f in ((1,) if H % 2 else (2,)):
            x = (H - f) // 2
            sec = [G.masa(L) for L in G.rectas if L != L0i]
            # perfil con n-f para los pisos gruesos (las R no dependen de n)
            P = perfil(n - f, K, sec)
            Pr = perfil(n - f, K, sec)
            T = P['T']
            AT = sum(n - f - 2 * s for s in range(1, x + 1))
            D = T - AT
            bO, bE = P['bO'], P['bE']
            if D < 0:
                continue
            h = None
            st['perfiles'] += 1
            FO = list(familias(P['RO'], x, 300))
            FE = list(familias(P['RE'], x, 300))
            for _ in range(60):
                if not FO or not FE:
                    break
                # x2 = D - x3 ; pedir x2 <= bO + x3
                cands = [t for t in range(0, min(bE, D) + 1) if D - t <= bO + t]
                if not cands:
                    break
                x3 = rng.choice(cands)
                x2 = D - x3
                tot_fino = (n - 1) + ((n - 2) if f == 2 else 0)
                x1 = tot_fino - 2 * x2 - 3 * x3
                if x1 < 0:
                    continue
                bOp, bEp = bO - x2 + x3, bE - x3
                odd, even = rng.choice(FO), rng.choice(FE)
                Pq = dict(P)
                Pq['bO'], Pq['bE'] = bOp, bEp
                st['intentos'] += 1
                ok, m = chequear_B(Pq, odd, even)
                if not ok:
                    continue
                # pisos finos
                partes = [1] * x1 + [2] * x2 + [3] * x3
                if f == 1:
                    rng.shuffle(partes)
                    finos = [(1, partes)]
                else:
                    # el de abajo (n-1) sin treses; el de arriba (n-2) con todos los treses
                    tres = [3] * x3
                    resto_arriba = (n - 2) - 3 * x3
                    if resto_arriba < 0:
                        continue
                    # repartir unos y doses
                    unos, doses = x1, x2
                    arriba = list(tres)
                    need = resto_arriba
                    while need >= 2 and doses > 0 and rng.random() < 0.5:
                        arriba.append(2); doses -= 1; need -= 2
                    while need > 0 and unos > 0:
                        arriba.append(1); unos -= 1; need -= 1
                    while need >= 2 and doses > 0:
                        arriba.append(2); doses -= 1; need -= 2
                    if need:
                        continue
                    abajo = [1] * unos + [2] * doses
                    if sum(abajo) != n - 1:
                        continue
                    rng.shuffle(arriba); rng.shuffle(abajo)
                    finos = [(1, abajo), (1, arriba)]
                try:
                    gruesos = construir(Pq, odd, even, rng=rng, orden='azar', tope_bO=bOp)
                except ValueError as e:
                    st['fallas'] += 1
                    log.write(json.dumps(dict(n=n, K=K, f=f, odd=odd, even=even, error=str(e))) + "\n")
                    continue
                pisos = finos + gruesos
                if h is None:
                    h = G.h()
                st['validos'] += 1
                st['f%d' % f] += 1
                v = ventanas_ok(pisos)
                r = verificar_pila(pisos, h) if v else (False, 'ventanas')
                if not r[0]:
                    st['fallas'] += 1
                    log.write(json.dumps(dict(n=n, K=K, f=f, odd=odd, even=even, x123=(x1, x2, x3), error=r[1], pisos=pisos)) + "\n")
    st['seg'] = round(time.time() - t0)
    log.write(json.dumps(st) + "\n")
    print(st)

if __name__ == '__main__':
    main()
