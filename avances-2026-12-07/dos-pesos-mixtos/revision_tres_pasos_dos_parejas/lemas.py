# Uso:
#   python3 -B lemas.py hh [m]            Lemas H y H′, exhaustivo hasta m letras viejas (por omisión 4)
#   python3 -B lemas.py azar [n] [semilla] Lemas H y H′ y corolario, n muestras al azar por tamaño
#   python3 -B lemas.py r [cmax]          Proposición R, todos los casos con letra genérica hasta cmax
#   ./cadenas T1 T2 K1 K2 3 12 irr L cadenas | python3 -B lemas.py reduccion T1 T2 K1 K2 [cex] [n] [semilla]
#                                         Método del §3: caso irreducible, cadena, reinserción por hilos.
#                                         Lee de la entrada las cadenas de los casos irreducibles.
#                                         Recorre todos los casos con c <= cex y n al azar por cada c hasta 16.
# Programa propio del revisor. Arma las construcciones desde el texto de la nota.
# Cada resultado se revisa con la definición literal de transición (módulo definiciones).
# Solo usa la biblioteca estándar.

import sys
import random
from collections import Counter

from definiciones import (emparejamientos, disposiciones, bloques, prefijos, sirve, transicion,
                          transicion_r, servidores, continuaciones, es_disposicion,
                          lista_universal, genericas, cubiertas)


# ---------- operaciones del texto ----------

def subir(disp, z):
    """Sube un rótulo las letras mayores o iguales que z."""
    return [tuple(x + 1 if x >= z else x for x in b) for b in disp]


def subir_conj(S, z):
    return frozenset(x + 1 if x >= z else x for x in S)


def bajar(disp, z):
    """Quita el bloque z y baja un rótulo las letras mayores."""
    assert (z,) in [tuple(b) for b in disp]
    return [tuple(x - 1 if x > z else x for x in b) for b in disp if tuple(b) != (z,)]


def insertar(disp, Q, z):
    """Pone el bloque z justo después del prefijo Q."""
    Q = frozenset(Q)
    out = []
    acc = set()
    puesto = False
    if not Q:
        out.append((z,))
        puesto = True
    for b in disp:
        out.append(tuple(b))
        acc |= set(b)
        if not puesto and frozenset(acc) == Q:
            out.append((z,))
            puesto = True
    assert puesto, "Q no es un prefijo"
    return out


def prefijo_anterior(disp, z):
    acc = set()
    for b in disp:
        if tuple(b) == (z,):
            return frozenset(acc)
        acc |= set(b)
    raise AssertionError("z no es un bloque suelto")


def quitar_de_palabra(parejas, z):
    return tuple(tuple(x - 1 if x > z else x for x in p) for p in parejas)


# ---------- parte hh: equivalencia exhaustiva ----------

def parte_hh(mmax):
    print("== Lemas H y H′, exhaustivo ==")
    print("Para cada par de disposiciones (D, E), cada hilo (Q, Q') con Q' servidor de Q")
    print("y cada rango de z: D -> E equivale a D+ -> E+. El «si» es el Lema H; el «solo si», el H′.")
    for m in range(1, mmax + 1):
        pares = 0
        trans = 0
        inst_h = 0
        inst_hp = 0
        pesada = 0
        sin_hilo_ins = 0       # D -> E, sin hilo, y D+ no llega a E+
        sin_hilo_ins_ok = 0
        sin_hilo_bor = 0       # D+ -> E+, sin hilo, y D no llega a E
        sin_hilo_bor_ok = 0
        con_parejas = 0
        lit = transicion if m <= 3 else transicion_r
        for mu in emparejamientos(m):
            for nu in emparejamientos(m + 1):
                Ds = disposiciones(m, mu)
                Es = disposiciones(m + 1, nu)
                for D in Ds:
                    pD = prefijos(D)
                    for E in Es:
                        pE = prefijos(E)
                        t = lit(D, E, m)
                        pares += 1
                        trans += t
                        for Q in pD:
                            for Q2 in pE:
                                s = sirve(Q2, Q, m)
                                if not s and m > 3:
                                    continue
                                for r in range(0, m + 2):
                                    # r <= m: z más liviana que g. r = m+1: z más pesada que g.
                                    if r <= m:
                                        Dp = insertar(subir(D, r), subir_conj(Q, r), r)
                                        Ep = insertar(subir(E, r), subir_conj(Q2, r), r)
                                        tp = lit(Dp, Ep, m + 1)
                                    else:
                                        Dp = insertar(D, Q, m + 1)
                                        Ep = insertar(E, Q2, m + 1)
                                        tp = lit(Dp, Ep, m)      # la letra nueva sigue siendo g = m
                                    if s:
                                        assert t == tp, ("falla la equivalencia", D, E, Q, Q2, r)
                                        if r <= m:
                                            inst_h += t
                                            inst_hp += tp
                                            if (mu or nu) and t:
                                                con_parejas += 1
                                        else:
                                            pesada += 1
                                    elif r <= m:
                                        if t:
                                            if tp:
                                                sin_hilo_ins_ok += 1
                                            else:
                                                sin_hilo_ins += 1
                                        if tp:
                                            if t:
                                                sin_hilo_bor_ok += 1
                                            else:
                                                sin_hilo_bor += 1
        print("m=%d letras viejas: %d pares (D, E), %d transiciones" % (m, pares, trans))
        print("   Lema H: %d inserciones por hilo, todas dan transición (%d con alguna pareja)" % (inst_h, con_parejas))
        print("   Lema H′: %d borrados por hilo, todos dan transición" % inst_hp)
        print("   z más pesada que g (fuera de la hipótesis; letra nueva designada g): %d equivalencias, sin fallas" % pesada)
        if m <= 3:
            print("   sin hilo (Q' no sirve a Q): insertar conserva %d y rompe %d; borrar conserva %d y rompe %d"
                  % (sin_hilo_ins_ok, sin_hilo_ins, sin_hilo_bor_ok, sin_hilo_bor))


# ---------- parte azar ----------

def disposicion_al_azar(rnd, m, mu):
    b = bloques(m, mu)
    rnd.shuffle(b)
    return b


def continuacion_al_azar(rnd, D, n, nu):
    """Una continuación de D en la palabra (n, nu), o None. Toma una al azar entre las primeras."""
    todas = continuaciones(D, n, nu, una=False) if n <= 7 else None
    if todas is not None:
        return rnd.choice(todas) if todas else None
    return continuaciones(D, n, nu)


def emp_al_azar(rnd, n, kmax):
    letras = list(range(n))
    rnd.shuffle(letras)
    k = rnd.randint(0, min(kmax, n // 2))
    return tuple(sorted(tuple(sorted(letras[2 * i:2 * i + 2])) for i in range(k)))


def parte_azar(n, semilla):
    rnd = random.Random(semilla)
    print("== Lemas H y H′ y corolario, muestras al azar (semilla %d) ==" % semilla)
    for m in range(4, 11):
        h = 0
        hp_con = 0
        hp_sin_ok = 0
        hp_sin_mal = 0
        cor = 0
        intentos = 0
        while h < n and intentos < 50 * n:
            intentos += 1
            mu = emp_al_azar(rnd, m, 4)
            nu = emp_al_azar(rnd, m + 1, 4)
            D = disposicion_al_azar(rnd, m, mu)
            E = continuacion_al_azar(rnd, D, m + 1, nu)
            if E is None:
                continue
            assert transicion(D, E, m)
            # Lema H: hilo y rango al azar
            Q = rnd.choice(prefijos(D))
            Q2 = rnd.choice(servidores(Q, E, m))
            r = rnd.randint(0, m)
            Dp = insertar(subir(D, r), subir_conj(Q, r), r)
            Ep = insertar(subir(E, r), subir_conj(Q2, r), r)
            assert transicion(Dp, Ep, m + 1), ("falla el Lema H", D, E, Q, Q2, r)
            h += 1
            # Lema H′ sobre la transición D -> E: cada letra suelta común
            sueltas_D = set(b[0] for b in D if len(b) == 1)
            sueltas_E = set(b[0] for b in E if len(b) == 1)
            for z in sorted(sueltas_D & sueltas_E):
                A = prefijo_anterior(D, z)
                A2 = prefijo_anterior(E, z)
                D0 = bajar(D, z)
                E0 = bajar(E, z)
                t0 = transicion(D0, E0, m - 1)
                if sirve(A2, A, m):
                    assert t0, ("falla el Lema H′", D, E, z)
                    hp_con += 1
                elif t0:
                    hp_sin_ok += 1
                else:
                    hp_sin_mal += 1
            # Corolario: ventana de tres disposiciones
            xi = emp_al_azar(rnd, m + 2, 4)
            F = continuacion_al_azar(rnd, E, m + 2, xi)
            if F is not None:
                assert transicion(E, F, m + 1)
                Q0 = rnd.choice(prefijos(D))
                Q1 = rnd.choice(servidores(Q0, E, m))
                Q2b = rnd.choice(servidores(Q1, F, m + 1))
                r = rnd.randint(0, m)
                Dp = insertar(subir(D, r), subir_conj(Q0, r), r)
                Ep = insertar(subir(E, r), subir_conj(Q1, r), r)
                Fp = insertar(subir(F, r), subir_conj(Q2b, r), r)
                assert transicion(Dp, Ep, m + 1) and transicion(Ep, Fp, m + 2), ("falla el corolario", D, E, F)
                cor += 1
        print("m=%2d: Lema H %d; Lema H′ con hilo %d; borrados sin hilo: %d conservan y %d rompen; corolario (dos transiciones) %d"
              % (m, h, hp_con, hp_sin_ok, hp_sin_mal, cor))
    print("sin fallas")


# ---------- parte r: Proposición R ----------

def cadenas_python(c, p1, p2, j, tope=3):
    """Hasta «tope» cadenas U_j -> B -> E del caso, por búsqueda propia en Python."""
    U = lista_universal(c, j)
    out = []
    for B in continuaciones(U, c - 1, p1, una=False):
        E = continuaciones(B, c, p2)
        if E is not None:
            out.append((B, E))
            if len(out) >= tope:
                break
    return out


def reinsertar(c, z, j, B1, E1, elegir):
    """Proposición R. (B1, E1) es una cadena desde U_j del caso sin z, con sus rótulos.
    Devuelve (j', lista, B, E) como dice la prueba. «elegir» toma un servidor de una lista."""
    lista = subir(lista_universal(c - 1, j), z)
    Bs = subir(B1, z)
    Es = subir(E1, z)
    Q0 = set(range(z))
    if j <= z:
        Q0.add(c - 3)
    Q0 = frozenset(Q0)
    assert Q0 in prefijos(lista), "Q_0 no es prefijo de la lista"
    lista2 = insertar(lista, Q0, z)
    j2 = j if j <= z else j + 1
    Q1 = elegir(servidores(Q0, Bs, c - 2))
    Q2 = elegir(servidores(Q1, Es, c - 1))
    return j2, lista2, insertar(Bs, Q1, z), insertar(Es, Q2, z)


def parte_r(cmax):
    print("== Proposición R ==")
    print("Para cada caso con letra genérica z y cada cadena del caso sin z: arma la cadena de la prueba.")
    print("Revisa que la lista sea U_{j'} del caso, que B y E sean disposiciones y las dos transiciones.")
    for c in range(4, cmax + 1):
        casos = 0
        construidas = 0
        hilos = 0
        j_iguales = 0
        j_mas_uno = 0
        for p1 in emparejamientos(c - 1, 0, 2):
            for p2 in emparejamientos(c, 0, 3):
                gen = genericas(c, p1, p2)
                if not gen:
                    continue
                casos += 1
                for z in gen:
                    q1 = quitar_de_palabra(p1, z)
                    q2 = quitar_de_palabra(p2, z)
                    for j in range(0, c - 3):          # listas del caso sin z: 0..(c-1)-3
                        for (B1, E1) in cadenas_python(c - 1, q1, q2, j, tope=2):
                            # todos los hilos posibles
                            lista = subir(lista_universal(c - 1, j), z)
                            Bs = subir(B1, z)
                            Es = subir(E1, z)
                            Q0 = set(range(z))
                            if j <= z:
                                Q0.add(c - 3)
                            Q0 = frozenset(Q0)
                            assert Q0 in prefijos(lista)
                            j2 = j if j <= z else j + 1
                            assert insertar(lista, Q0, z) == lista_universal(c, j2), "la lista no es U_{j'}"
                            if j2 == j:
                                j_iguales += 1
                            else:
                                j_mas_uno += 1
                            for Q1 in servidores(Q0, Bs, c - 2):
                                for Q2 in servidores(Q1, Es, c - 1):
                                    B = insertar(Bs, Q1, z)
                                    E = insertar(Es, Q2, z)
                                    assert es_disposicion(B, c - 1, p1) and es_disposicion(E, c, p2)
                                    assert transicion(lista_universal(c, j2), B, c - 2)
                                    assert transicion(B, E, c - 1)
                                    hilos += 1
                            construidas += 1
        print("c=%d: %d casos con letra genérica; %d cadenas reinsertadas (%d con j'=j, %d con j'=j+1); %d hilos; sin fallas"
              % (c, casos, construidas, j_iguales, j_mas_uno, hilos))


# ---------- parte reduccion: el método entero ----------

def leer_emp(s):
    if not s:
        return ()
    return tuple(tuple(int(x) for x in p.split("-")) for p in s.split(","))


def leer_disp(s):
    if not s:
        return []
    return [tuple(int(x) for x in b.split("-")) for b in s.split(" ")]


def reducir(c, p1, p2):
    """Quita letras genéricas hasta llegar a un caso irreducible. Devuelve el caso y las letras quitadas."""
    quitadas = []
    while True:
        gen = genericas(c, p1, p2)
        if not gen:
            return c, p1, p2, quitadas
        z = gen[-1]
        quitadas.append((c, z))
        p1 = quitar_de_palabra(p1, z)
        p2 = quitar_de_palabra(p2, z)
        c -= 1


def parte_reduccion(t1, t2, k1, k2, cex, n, semilla):
    rnd = random.Random(semilla)
    base = {}
    for linea in sys.stdin:
        linea = linea.rstrip("\n")
        if not linea or linea.startswith("#"):
            continue
        campos = linea.split(";")
        j = int(campos[6])
        assert j >= 0, "caso irreducible sin cadena en la entrada"
        base[(int(campos[0]), leer_emp(campos[1]), leer_emp(campos[2]))] = (j, leer_disp(campos[7]), leer_disp(campos[8]))
    print("== Método del §3: reducción y reinserción ==")
    print("familia: t en [%d,%d], k en [%d,%d]; base leída: %d casos irreducibles" % (t1, t2, k1, k2, len(base)))

    def probar(c, p1, p2, primero):
        c0, q1, q2, quitadas = reducir(c, p1, p2)
        assert (c0, q1, q2) in base, "el caso irreducible no está en la base: %r" % ((c0, q1, q2),)
        j, B, E = base[(c0, q1, q2)]
        cc = c0
        for (cz, z) in reversed(quitadas):
            assert cz == cc + 1
            elegir = (lambda l: l[0]) if primero else (lambda l: rnd.choice(l))
            j, lista, B, E = reinsertar(cz, z, j, B, E, elegir)
            assert lista == lista_universal(cz, j), "la lista no es universal"
            cc = cz
        assert cc == c
        assert es_disposicion(B, c - 1, p1) and es_disposicion(E, c, p2)
        U = lista_universal(c, j)
        tr = transicion if c <= 12 else transicion_r
        assert tr(U, B, c - 2), "falla U_j -> B tras reinsertar"
        assert tr(B, E, c - 1), "falla B -> E tras reinsertar"
        return j, len(quitadas)

    for c in range(3, cex + 1):
        cuenta = 0
        js = Counter()
        maxq = 0
        for p1 in emparejamientos(c - 1, t1, t2):
            for p2 in emparejamientos(c, k1, k2):
                j, q = probar(c, p1, p2, primero=(cuenta % 2 == 0))
                js[j] += 1
                maxq = max(maxq, q)
                cuenta += 1
        if cuenta:
            print("c=%2d: todos los casos: %d; cadena reconstruida y revisada en todos; hasta %d letras reinsertadas; listas usadas %s"
                  % (c, cuenta, maxq, dict(sorted(js.items()))))
    for c in range(cex + 1, 17):
        cuenta = 0
        js = Counter()
        maxq = 0
        for _ in range(n):
            # emparejamientos al azar con la cantidad de parejas pedida
            def al_azar(nl, a, b):
                while True:
                    k = rnd.randint(a, b)
                    if 2 * k <= nl:
                        letras = rnd.sample(range(nl), 2 * k)
                        return tuple(sorted(tuple(sorted(letras[2 * i:2 * i + 2])) for i in range(k)))
            p1 = al_azar(c - 1, t1, t2)
            p2 = al_azar(c, k1, k2)
            j, q = probar(c, p1, p2, primero=False)
            js[j] += 1
            maxq = max(maxq, q)
            cuenta += 1
        print("c=%2d: %d casos al azar; cadena reconstruida y revisada en todos; hasta %d letras reinsertadas; listas usadas %s"
              % (c, cuenta, maxq, dict(sorted(js.items()))))
    print("sin fallas")


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__ or "ver el comentario inicial")
        return
    if a[0] == "hh":
        parte_hh(int(a[1]) if len(a) > 1 else 4)
    elif a[0] == "azar":
        parte_azar(int(a[1]) if len(a) > 1 else 300, int(a[2]) if len(a) > 2 else 20261221)
    elif a[0] == "r":
        parte_r(int(a[1]) if len(a) > 1 else 7)
    elif a[0] == "reduccion":
        t1, t2, k1, k2 = (int(x) for x in a[1:5])
        cex = int(a[5]) if len(a) > 5 else 8
        n = int(a[6]) if len(a) > 6 else 1500
        semilla = int(a[7]) if len(a) > 7 else 20261221
        parte_reduccion(t1, t2, k1, k2, cex, n, semilla)


if __name__ == "__main__":
    main()
