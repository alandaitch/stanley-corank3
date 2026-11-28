"""Control 2: geometrías auténticas con 1, 2 o 3 puntos dobles.

Para cada geometría y cada elección de dobles:
  - calcula K, k, J, R por masas y corre D' firmado propio;
  - si D' cobra, construye el ideal (sección 4) y lo verifica contra h por conteo;
  - si D' falla, clasifica el caso según las exclusiones declaradas por el material
    y, para tres dobles, comprueba si la quíntupla (J,k,K,e,H) figura en las tablas residuales.
Uso: python3 barrido_geometrias.py SEMILLA CANTIDAD [salida.jsonl]
"""
import sys, os, json, random, time
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nucleo import *

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.join(AQUI, '..', '..', '..', 'continuacion-ponderada', 'raiz')


def tabla(nombre):
    s = set()
    for ln in open(os.path.join(RAIZ, nombre)):
        if ln.startswith('r '):
            s.add(tuple(map(int, ln.split()[1:6])))
    return s


T_ALL = tabla('rondas_con_grados.log')
T8 = tabla('acoplamiento_seguro_8.log')
T9 = tabla('acoplamiento_seguro_9.log')
T10 = tabla('acoplamiento_seguro_10.log')


def lapiz(c, lines, w, D, otro=None):
    """Partes unitarias del lápiz de c (rectas por c distintas de la recta c-otro)."""
    partes = []
    for L in lines:
        if c in L and (otro is None or otro not in L):
            partes.append(sum(1 for p in L if w[p] == 1))
    return partes


def clasificar(pts, lines, w, D, P):
    t = len(D)
    A = P['A']
    J, k, K = P['J'], P['k'], P['K']
    fuera = [p for p in pts if p not in A]
    e = sum(1 for L in lines if not (L & D))
    puras = [len(L) for L in lines if not (L & D)]
    H = max(puras) if puras else 0
    V = sum(1 for p in pts if w[p] == 1)
    info = dict(t=t, J=J, k=k, K=K, e=e, H=H, V=V, fuera=len(fuera))
    if J == 0:
        return 'J=0', info
    if J >= k:
        return 'J>=k', info
    if len(fuera) <= 4:
        return 'cuatro_exteriores', info
    if t == 1:
        return 'FALLA_UNA_DOBLE', info
    if t == 2:
        x, y = sorted(D)
        for c, o in ((x, y), (y, x)):
            gr = sum(1 for g in lapiz(c, lines, w, D, o) if g >= 3)
            if gr <= 1:
                return 'lema1_dos_dobles', info
        return 'FALLA_DOS_DOBLES', info
    # t == 3
    if J <= 3:
        return 'J<=3_incidencia', info
    if e <= 1:
        return 'e<=1', info
    if J == 4 and K <= 7:
        return 'J=4,K<=7', info
    q5 = (J, k, K, e, H)
    info['q5'] = q5
    if J >= 11:
        return 'FALLA_TRES_J>=11', info
    if V >= 91:
        return 'FALLA_TRES_V>=91', info
    if q5 not in T_ALL:
        return 'FALLA_TRES_FUERA_DE_TABLA', info
    if J == 8 and q5 not in T8:
        return 'FALLA_TRES_FUERA_T8', info
    if J == 9 and q5 not in T9:
        return 'FALLA_TRES_FUERA_T9', info
    if J == 10 and q5 not in T10:
        return 'FALLA_TRES_FUERA_T10', info
    return 'residual_en_tabla_J%d' % J, info


def geometrias(rng, cant):
    """Generador de (nombre, pts, lines)."""
    planos = {q: pg2(q) for q in (2, 3, 5, 7)}
    for it in range(cant):
        tipo = it % 7
        if tipo in (0, 1, 2):
            q = rng.choice([3, 5, 5, 7, 7])
            npts, L = planos[q]
            if tipo == 0:   # subconjunto al azar, densidad variable
                S = rng.sample(range(npts), rng.randint(6, npts))
            elif tipo == 1:  # plano casi completo
                S = rng.sample(range(npts), npts - rng.randint(0, q + 2))
            else:           # unión de pocas rectas por un punto y algunos libres
                c = rng.randrange(npts)
                por = [M for M in L if c in M]
                elegidas = rng.sample(por, rng.randint(2, min(4, len(por))))
                S = set().union(*elegidas)
                S |= set(rng.sample(range(npts), rng.randint(0, q + 3)))
                S = sorted(S)
            lines = restringir(L, S)
            yield 'PG%d_%d' % (q, tipo), list(S), lines
        elif tipo in (3, 4):  # espacios lineales al azar (ralos o con bloques largos)
            m = rng.randint(8, 45)
            if tipo == 3:
                lines = espacio_aleatorio(m, rng, 3 * m, 3, 6)
            else:
                lines = espacio_aleatorio(m, rng, m, 4, max(5, m // 3))
            yield 'aleat_%d' % tipo, list(range(m)), lines
        elif tipo == 5:  # dos o tres rectas largas más puntos sueltos en PG(2,7)
            npts, L = planos[7]
            el = rng.sample(L, rng.randint(2, 3))
            S = set()
            for M in el:
                S |= set(rng.sample(sorted(M), rng.randint(4, 8)))
            S |= set(rng.sample(range(npts), rng.randint(1, 10)))
            yield 'rectas_largas', sorted(S), restringir(L, S)
        else:  # plano afín AG(2,q) o perforado
            q = rng.choice([3, 5, 7])
            npts, L = planos[q]
            inf = rng.choice(L)
            S = [p for p in range(npts) if p not in inf]
            S = rng.sample(S, len(S) - rng.randint(0, q))
            yield 'afin%d' % q, S, restringir(L, S)


def elecciones(rng, pts, lines, t, tope):
    """Posiciones de dobles: todas si son pocas, si no estructuradas + al azar."""
    if comb(len(pts), t) <= tope:
        return [frozenset(c) for c in combinations(pts, t)]
    out = set()
    largas = sorted(lines, key=len, reverse=True)
    for L in largas[:3]:
        if len(L) >= t:
            out.add(frozenset(rng.sample(sorted(L), t)))
    # en intersecciones de rectas largas
    if len(largas) >= 2 and t >= 1:
        inter = largas[0] & largas[1]
        if inter:
            resto = rng.sample([p for p in pts if p not in inter], t - 1)
            out.add(frozenset(list(inter) + resto))
    while len(out) < tope:
        out.add(frozenset(rng.sample(pts, t)))
    return list(out)


def main():
    semilla = int(sys.argv[1]); cant = int(sys.argv[2])
    salida = sys.argv[3] if len(sys.argv) > 3 else None
    rng = random.Random(semilla)
    est = {}
    fallas = []
    nideal = 0
    t0 = time.time()
    fo = open(salida, 'w') if salida else None
    for nombre, pts, lines in geometrias(rng, cant):
        if not rango3(pts, lines) or len(pts) < 5:
            continue
        assert es_espacio_lineal(pts, lines)
        for t in (1, 2, 3):
            for D in elecciones(rng, pts, lines, t, 40 if len(pts) <= 20 else 12):
                w = {p: (2 if p in D else 1) for p in pts}
                P = parametros(pts, lines, w)
                ok, cad, mot = dprima(P['K'], P['k'], P['R'])
                clave = 't%d_' % t
                if ok:
                    est[clave + 'cobra'] = est.get(clave + 'cobra', 0) + 1
                    c = chequear_cadenas(P['K'], P['k'], P['R'], cad)
                    if c != 'ok':
                        est[clave + 'cadena_mala'] = est.get(clave + 'cadena_mala', 0) + 1
                        continue
                    if P['n'] <= 70:
                        I = ideal_desde_cadenas(P['n'], P['k'], cad)
                        r = verificar_ideal(I, h_por_conteo(pts, lines, w))
                        nideal += 1
                        if r != 'ok':
                            est[clave + 'IDEAL_' + r] = est.get(clave + 'IDEAL_' + r, 0) + 1
                            fallas.append(('ideal', nombre, r, sorted(D)))
                else:
                    cl, info = clasificar(pts, lines, w, D, P)
                    est[clave + 'falla_' + cl] = est.get(clave + 'falla_' + cl, 0) + 1
                    if fo:
                        fo.write(json.dumps(dict(nombre=nombre, clase=cl, info={a: (list(b) if isinstance(b, tuple) else b) for a, b in info.items()},
                                                 pts=sorted(pts), D=sorted(D),
                                                 lines=[sorted(L) for L in lines if len(L) >= 3])) + '\n')
                    if cl.startswith('FALLA'):
                        fallas.append((cl, nombre, info, sorted(D)))
    print('semilla', semilla, 'geometrías', cant, 'ideales verificados', nideal, 'segundos', round(time.time() - t0))
    for a in sorted(est):
        print(' ', a, est[a])
    print('FALLAS REALES:', len(fallas))
    for f in fallas[:30]:
        print('  ', f)


if __name__ == '__main__':
    main()
