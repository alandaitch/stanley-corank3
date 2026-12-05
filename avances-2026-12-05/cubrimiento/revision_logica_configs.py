# Control propio del marco (seccion 1) y de la tabla de la seccion 5. No importa nada del autor.
# Para k = |R| de 1 a 5:
#  1. enumera todos los espacios lineales sobre k puntos etiquetados (rectas de 3 o mas puntos que se cortan en a lo sumo 1);
#  2. agrupa por isomorfismo: son los "tipos" de R;
#  3. para cada tipo, enumera las estructuras de anfitriones SIN tope de tamano: un anfitrion es un conjunto no vacio
#     de rectas de R disjuntas dos a dos; cada recta de R tiene a lo sumo un anfitrion; los anfitriones no tienen etiqueta;
#  4. cuenta orbitas por Aut(tipo) (configuraciones) y la suma de orbitas del estabilizador sobre los k! ordenes (camaras).
# Cada estructura de anfitriones, con relleno de puntos libres hasta 2 en L, es un espacio lineal N = L u R; y todo N
# con L una recta completa y sin puntos libres de mas da una. Eso es lo que se controla contra la tabla.
import itertools

def espacios_lineales(k):
    subs = [frozenset(c) for n in range(3, k + 1) for c in itertools.combinations(range(k), n)]
    out = []
    def rec(i, act):
        out.append(tuple(act))
        for j in range(i, len(subs)):
            if all(len(subs[j] & s) <= 1 for s in act):
                act.append(subs[j]); rec(j + 1, act); act.pop()
    rec(0, [])
    return out

def rectas(k, largas):
    cub = set(p for l in largas for p in itertools.combinations(sorted(l), 2))
    return [frozenset(l) for l in largas] + [frozenset(p) for p in itertools.combinations(range(k), 2) if p not in cub]

def img_set(S, pm): return frozenset(frozenset(pm[x] for x in s) for s in S)

def estructuras(rl):
    # conjuntos de anfitriones: particion parcial de rl en bloques de rectas disjuntas dos a dos
    out = []
    def rec(i, asign):
        if i == len(rl):
            bloques = {}
            for l, h in asign.items(): bloques.setdefault(h, set()).add(l)
            out.append(frozenset(frozenset(b) for b in bloques.values())); return
        l = rl[i]
        rec(i + 1, asign)                                   # sin anfitrion
        usados = set(asign.values())
        for h in usados:                                     # anfitrion ya usado, si es disjunta de sus rectas
            if all(not (l & m) for m, hh in asign.items() if hh == h):
                asign[l] = h; rec(i + 1, asign); del asign[l]
        nuevo = len(usados)
        while nuevo in usados: nuevo += 1
        asign[l] = nuevo; rec(i + 1, asign); del asign[l]
    rec(0, {})
    return set(out)

def img_estr(E, pm): return frozenset(frozenset(frozenset(pm[x] for x in l) for l in b) for b in E)

for k in range(1, 6):
    perms = list(itertools.permutations(range(k)))
    tipos = {}
    for E in espacios_lineales(k):
        S = frozenset(E); can = min(tuple(sorted(tuple(sorted(s)) for s in img_set(S, pm))) for pm in perms)
        tipos.setdefault(can, S)
    print("k = %d: %d tipos de R" % (k, len(tipos)))
    for can, S in sorted(tipos.items(), key=lambda x: (len(x[0]), x[0])):
        rl = rectas(k, S); setS = S
        aut = [pm for pm in perms if img_set(setS, pm) == setS]
        E = estructuras(rl)
        maxh = max((len(b) for e in E for b in e), default=0)
        vistos = set(); nconf = 0; ncam = 0
        for e in E:
            if e in vistos: continue
            orb = set(img_estr(e, pm) for pm in aut); vistos |= orb; nconf += 1
            stab = [pm for pm in aut if img_estr(e, pm) == e]
            ncam += len(perms) // len(stab)   # el estabilizador actua libremente sobre los ordenes de R
        print("   tipo %-28s |Aut| = %3d  estructuras etiquetadas = %6d  configuraciones = %4d  camaras = %6d  max rectas por anfitrion = %d"
              % (str([tuple(sorted(s)) for s in S]), len(aut), len(E), nconf, ncam, maxh))
