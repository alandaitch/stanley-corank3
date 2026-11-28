"""Control 4: búsqueda dirigida de geometrías difíciles con 1, 2 o 3 dobles.

Familias que bajan el presupuesto e (pocas rectas sin dobles):
  F1  AG(2,q) más algunos puntos del infinito; dobles en el infinito o mezclados.
  F2  subredes a x b de AG(2,q) más puntos del infinito como dobles.
  F3  espacios abstractos: tres particiones de los unitarios en lápices de los dobles,
      completadas con rectas puras al azar (no necesariamente representables).
Para cada D' fallido se clasifica como en barrido_geometrias.py.
Uso: python3 busqueda_adversaria.py SEMILLA CANTIDAD salida.jsonl
"""
import sys, os, json, random, time
from itertools import combinations
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nucleo import *
from barrido_geometrias import clasificar


def ag_con_infinito(q, rng):
    npts, L = pg2(q)
    inf = [M for M in L if 0 not in M]  # una recta que evita el punto 0
    inf = rng.choice(L)
    infpts = sorted(inf)
    afines = [p for p in range(npts) if p not in inf]
    return npts, L, infpts, afines


def familia_F1(rng):
    q = rng.choice([3, 5, 7, 7, 11])
    npts, L, infpts, af = ag_con_infinito(q, rng)
    ninf = rng.randint(1, min(len(infpts), 6))
    I = rng.sample(infpts, ninf)
    quitar = rng.randint(0, q)
    S = rng.sample(af, len(af) - quitar) + I
    return 'F1_q%d' % q, S, restringir(L, S), I


def familia_F2(rng):
    q = rng.choice([5, 7, 11])
    npts, L, infpts, af = ag_con_infinito(q, rng)
    # dos direcciones del infinito definen una grilla; tomamos a x b celdas
    d1, d2 = rng.sample(infpts, 2)
    filas = [M for M in L if d1 in M and M != set(infpts)]
    cols = [M for M in L if d2 in M and M != set(infpts)]
    a = rng.randint(3, q); b = rng.randint(3, q)
    F = rng.sample(filas, a); C = rng.sample(cols, b)
    celdas = set()
    for f in F:
        for c in C:
            celdas |= (f & c)
    celdas -= set(infpts)
    I = [d1, d2] + rng.sample([p for p in infpts if p not in (d1, d2)], rng.randint(0, 3))
    S = sorted(celdas) + I
    return 'F2_q%d' % q, S, restringir(L, S), I


def familia_F3(rng):
    V = rng.randint(8, 40)
    U = list(range(3, 3 + V))
    x, y, z = 0, 1, 2
    usados = set()
    bloques = []
    colineales = rng.random() < 0.4
    if colineales:
        bloques.append((0, 1, 2)); usados |= {(0, 1), (0, 2), (1, 2)}
    for c in (x, y, z):
        tope = rng.randint(2, max(2, V // 2))
        orden = U[:]; rng.shuffle(orden)
        for u in orden:
            if (min(c, u), max(c, u)) in usados:
                continue
            # intentar unir u a un bloque existente de c
            hecho = False
            mios = [i for i, B in enumerate(bloques) if c in B and len(B) - 1 < tope]
            rng.shuffle(mios)
            for i in mios:
                B = bloques[i]
                ps = {(min(u, v), max(u, v)) for v in B}
                if not ps & usados:
                    bloques[i] = tuple(sorted(B + (u,)))
                    usados |= ps
                    hecho = True
                    break
            if not hecho and rng.random() < 0.9:
                bloques.append(tuple(sorted((c, u))))
                usados.add((min(c, u), max(c, u)))
    # rectas puras largas al azar
    for _ in range(rng.randint(0, 3 * V)):
        t = rng.randint(3, min(8, V))
        B = tuple(sorted(rng.sample(U, t)))
        ps = set(combinations(B, 2))
        if not ps & usados:
            bloques.append(B); usados |= ps
    lines = completar(3 + V, [B for B in bloques if len(B) >= 2])
    return 'F3', list(range(3 + V)), lines, [x, y, z]


def main():
    semilla = int(sys.argv[1]); cant = int(sys.argv[2]); salida = sys.argv[3]
    rng = random.Random(semilla)
    est = {}
    fallas = []
    nideal = 0
    t0 = time.time()
    fo = open(salida, 'w')
    fams = [familia_F1, familia_F2, familia_F3]
    for it in range(cant):
        nombre, pts, lines, prefer = fams[it % 3](rng)
        if len(pts) < 5 or not rango3(pts, lines):
            continue
        assert es_espacio_lineal(pts, lines), nombre
        for t in (1, 2, 3):
            opciones = set()
            if len(prefer) >= t:
                for _ in range(4):
                    opciones.add(frozenset(rng.sample(prefer, t)))
            for _ in range(3):
                k0 = rng.randint(0, min(t, len(prefer)))
                D = rng.sample(prefer, k0) + rng.sample([p for p in pts if p not in prefer], t - k0)
                opciones.add(frozenset(D))
            for D in opciones:
                w = {p: (2 if p in D else 1) for p in pts}
                P = parametros(pts, lines, w)
                ok, cad, mot = dprima(P['K'], P['k'], P['R'])
                clave = 't%d_' % t
                if ok:
                    est[clave + 'cobra'] = est.get(clave + 'cobra', 0) + 1
                    assert chequear_cadenas(P['K'], P['k'], P['R'], cad) == 'ok'
                    if P['n'] <= 60 and rng.random() < 0.15:
                        I = ideal_desde_cadenas(P['n'], P['k'], cad)
                        r = verificar_ideal(I, h_por_conteo(pts, lines, w))
                        nideal += 1
                        if r != 'ok':
                            fallas.append(('ideal', nombre, r))
                else:
                    cl, info = clasificar(pts, lines, w, D, P)
                    est[clave + 'falla_' + cl] = est.get(clave + 'falla_' + cl, 0) + 1
                    fo.write(json.dumps(dict(nombre=nombre, clase=cl,
                                             info={a: (list(b) if isinstance(b, tuple) else b) for a, b in info.items()},
                                             pts=sorted(pts), D=sorted(D),
                                             lines=[sorted(L) for L in lines if len(L) >= 3])) + '\n')
                    if cl.startswith('FALLA'):
                        fallas.append((cl, nombre, info, sorted(D)))
    print('semilla', semilla, 'instancias', cant, 'ideales verificados', nideal, 'segundos', round(time.time() - t0))
    for a in sorted(est):
        print(' ', a, est[a])
    print('FALLAS REALES:', len(fallas))
    for f in fallas[:30]:
        print('  ', f)


if __name__ == '__main__':
    main()
