# verificar.py
# Revisión de TRES_PASOS_UNA_PAREJA.md. Programa propio del revisor.
#
# Segunda revisión de las cadenas que escribe base.cpp con volcar=1.
# Hace tres cosas, sin usar nada del programa en C++:
#   1. Enumera por su cuenta la familia de casos y sus listas ordenadas.
#   2. Revisa cada línea: L es la lista ordenada del caso, B y E son
#      disposiciones de sus palabras, y valen L -> B y B -> E.
#   3. Compara: cada lista de la familia tiene exactamente una línea.
#
# Uso: ./base c volcar=1 [opciones] | python3 -B verificar.py c [opciones]
#      python3 -B verificar.py 0     (autoprueba)
#   modo=irr|todo   casos irreducibles (por defecto) o todos
#   excl=0|1|2      0: con el punto 3; 1: solo excluidos; 2: todos
#   k1=2 k2=2       máximo de parejas en W_{c-1} y en W_c
#   cada=50         cada cuántas cadenas repite la revisión con conjuntos
#
# La revisión de cada línea usa el perfil de un conjunto: la lista de sus
# cantidades de letras sobre cada umbral. X <= Y si el perfil de X no pasa
# al de Y en ningún umbral. El perfil se calcula contando letra por letra.
# Una de cada `cada` cadenas se revisa además con definiciones.transicion.

import sys
from definiciones import transicion, emparejamientos, lista_ordenada


def opcion(clave, defecto):
    for a in sys.argv[2:]:
        if a.startswith(clave + "="):
            return a[len(clave) + 1:]
    return defecto


CAMPO = 6          # bits por umbral: cantidades de 0 a 31 y un bit de guarda
_perfil = {}
_guarda = {}


def perfil(X, n):
    """Entero con la cantidad de letras de X sobre cada umbral 0..n."""
    k = (X, n)
    v = _perfil.get(k)
    if v is None:
        v = 0
        for t in range(n + 1):
            cant = 0
            for x in range(n + 1):
                if (X >> x) & 1 and x >= t:
                    cant += 1
            v |= cant << (CAMPO * t)
        _perfil[k] = v
    return v


def guarda(n):
    v = _guarda.get(n)
    if v is None:
        v = 0
        for t in range(n + 1):
            v |= 32 << (CAMPO * t)
        _guarda[n] = v
    return v


def gale_p(X, Y, n):
    """X <= Y, por perfiles. En cada campo queda 32 + y - x. El bit de
    guarda sigue puesto si y solo si y >= x."""
    G = guarda(n)
    return ((perfil(Y, n) + G - perfil(X, n)) & G) == G


def masc(b):
    m = 0
    for x in b:
        m |= 1 << x
    return m


def transicion_p(D, E, g):
    """D -> E con prefijos como máscaras. g es la letra nueva."""
    por_tam = {}
    cur = 0
    por_tam[0] = 0
    for b in E:
        cur |= masc(b)
        por_tam[bin(cur).count("1")] = cur
    cur = 0
    pref = [0]
    for b in D:
        cur |= masc(b)
        pref.append(cur)
    gb = 1 << g
    for P in pref:
        t = bin(P).count("1")
        V = por_tam.get(t)
        if V is not None and gale_p(P, V, g):
            continue
        V = por_tam.get(t + 1)
        if V is not None and gale_p(V, P | gb, g):
            continue
        return False
    return True


def leer_bloques(s):
    return [tuple(int(x) for x in b.split(".")) for b in s.split()]


def leer_parejas(s):
    if s == "-":
        return ()
    return tuple(tuple(int(x) for x in b.split(".")) for b in s.split())


def bloques_ok(D, n, parejas):
    """D es una disposición de la palabra de n letras con esas parejas."""
    vistas = set()
    par = set(parejas)
    en_pareja = set()
    for a, b in parejas:
        en_pareja.add(a)
        en_pareja.add(b)
    usadas = 0
    for b in D:
        if len(b) == 1:
            if b[0] in en_pareja:
                return False
        elif len(b) == 2:
            if (min(b), max(b)) not in par:
                return False
            usadas += 1
        else:
            return False
        for x in b:
            if x in vistas or not (0 <= x < n):
                return False
            vistas.add(x)
    return len(vistas) == n and usadas == len(parejas)


def clave(c, p, q, S, w1, w2):
    return hash((c, p, q, S, w1, w2)) & 0xFFFFFFFFFFFFFFFF


def enumerar(c, irr, excl, k1, k2):
    """Familia de casos. Devuelve cuentas por p y la suma de claves."""
    E1 = emparejamientos(c - 1, 0, k1)
    E2 = emparejamientos(c, 0, k2)
    cub1 = [sum(1 << x for pr in w for x in pr) for w in E1]
    por_cub = {}
    for w in E2:
        por_cub.setdefault(sum(1 << x for pr in w for x in pr), []).append(w)
    grupos = sorted(por_cub.items())
    casos = [0] * c
    listas = [0] * c
    suma = 0
    for p in range(0, c - 3):
        for q in range(p + 1, c - 2):
            need = 0
            for x in range(0, c - 3):
                if x != p and x != q:
                    need |= 1 << x
            for i1, w1 in enumerate(E1):
                falta = need & ~cub1[i1]
                if irr and bin(falta).count("1") > 2 * k2:
                    continue
                for cub, grupo in grupos:
                    if irr and (falta & ~cub):
                        continue
                    for w2 in grupo:
                        exc = (p, q) in w2
                        if excl == 0 and exc:
                            continue
                        if excl == 1 and not exc:
                            continue
                        casos[p] += 1
                        listas[p] += 1 << p
                        for S in range(1 << p):
                            suma += clave(c, p, q, S, w1, w2)
    return casos, listas, suma & 0xFFFFFFFFFFFFFFFF


def autoprueba():
    """Compara gale_p y transicion_p con la definición literal."""
    import random
    from definiciones import gale, disposiciones
    rnd = random.Random(20261222)
    n = 0
    for _ in range(20000):
        g = rnd.randint(1, 13)
        X = rnd.getrandbits(g + 1)
        Y = rnd.getrandbits(g + 1)
        cx = [x for x in range(g + 1) if X >> x & 1]
        cy = [y for y in range(g + 1) if Y >> y & 1]
        assert gale_p(X, Y, g) == gale(cx, cy)
        n += 1
    m = 0
    for par in emparejamientos(4):
        for D in disposiciones(4, par):
            for par2 in emparejamientos(5):
                for E in disposiciones(5, par2):
                    assert transicion_p(D, E, 4) == transicion(D, E, 4)
                    m += 1
    return n, m


def main():
    c = int(sys.argv[1])
    if c == 0:
        print("verificar.py: autoprueba bien: %d comparaciones de Gale, "
              "%d transiciones" % autoprueba())
        return
    irr = opcion("modo", "irr") == "irr"
    excl = int(opcion("excl", "0"))
    k1 = int(opcion("k1", "2"))
    k2 = int(opcion("k2", "2"))
    cada = int(opcion("cada", "50"))

    casos, listas, suma = enumerar(c, irr, excl, k1, k2)

    vistas = [0] * c
    sin = 0
    suma2 = 0
    literales = 0
    n = 0
    for linea in sys.stdin:
        tipo = linea[0]
        partes = linea[2:].rstrip("\n").split(";")
        cab = partes[0].split()
        cc, p, q = int(cab[0]), int(cab[1]), int(cab[2])
        assert cc == c
        L = [tuple(int(x) for x in b.split(".")) for b in cab[3:]]
        w1 = leer_parejas(partes[1])
        w2 = leer_parejas(partes[2])
        # S: las letras anteriores al bloque [p q]
        S = []
        for b in L:
            if len(b) == 2:
                break
            S.append(b[0])
        Sm = sum(1 << s for s in S)
        # la lista es la lista ordenada del caso
        assert L == lista_ordenada(c, p, q, S), linea
        assert len(w1) <= k1 and len(w2) <= k2
        n += 1
        vistas[p] += 1
        suma2 = (suma2 + clave(c, p, q, Sm, w1, w2)) & 0xFFFFFFFFFFFFFFFF
        if tipo == "N":
            sin += 1
            continue
        assert tipo == "S"
        B = leer_bloques(partes[3])
        E = leer_bloques(partes[4])
        assert bloques_ok(B, c - 1, w1), linea
        assert bloques_ok(E, c, w2), linea
        assert transicion_p(L, B, c - 2), linea
        assert transicion_p(B, E, c - 1), linea
        if n % cada == 0:
            assert transicion(L, B, c - 2), linea
            assert transicion(B, E, c - 1), linea
            literales += 1

    print("c=%d modo=%s excl=%d k1=%d k2=%d" %
          (c, "irr" if irr else "todo", excl, k1, k2))
    for p in range(0, c - 3):
        print("  p=%d casos=%d listas=%d lineas=%d" %
              (p, casos[p], listas[p], vistas[p]))
    print("  total casos=%d listas=%d lineas=%d sin_cadena=%d" %
          (sum(casos), sum(listas), n, sin))
    print("  cadenas revisadas=%d; con conjuntos=%d" % (n - sin, literales))
    print("  suma de claves: familia=%016x lineas=%016x" % (suma, suma2))
    bien = (sum(listas) == n and suma == suma2 and
            all(listas[p] == vistas[p] for p in range(c)))
    print("  cobertura: %s" % ("bien" if bien else "MAL"))
    if not bien:
        sys.exit(1)


if __name__ == "__main__":
    main()
