# Describe las geometrías con órbitas aplazadas (fallas de la Conjetura B).
# Para cada geometría: automorfismos, rectas largas, órbitas aplazadas y órdenes cubiertos por ellas.
# Opcional: compara con la lista FALLA del buscador de la revisión (buscar.cpp con -DIDX32).
# Uso: python3 analizar_fallas.py catalogo_10.txt fase1_aplazados.txt [fallas_revision.txt ...]
import collections, sys

esp = []
for linea in open(sys.argv[1]):
    t = list(map(int, linea.split()))
    if t[1] == 1 and t[2] == 1023:
        continue
    esp.append((t[0], t[2:]))

apl = collections.defaultdict(set)
for linea in open(sys.argv[2]):
    t = linea.split()
    if t and t[0] == 'APLAZADO':
        apl[int(t[2])].add(tuple(map(int, t[4:14])))

tot_orb = tot_ord = 0
for i in sorted(apl):
    aut, larg = esp[i]
    tam = collections.Counter(bin(H).count('1') for H in larg)
    rectas = ' '.join(''.join(str(p) for p in range(10) if H >> p & 1) for H in larg)
    n = len(apl[i])
    tot_orb += n
    tot_ord += n * aut
    print('espacio %d aut %d rectas_de_4 %d rectas_de_3 %d aplazadas %d ordenes %d rectas: %s'
          % (i, aut, tam[4], tam[3], n, n * aut, rectas))
print('geometrias %d orbitas_aplazadas %d ordenes %d' % (len(apl), tot_orb, tot_ord))

if len(sys.argv) > 3:
    rev = collections.defaultdict(set)
    for fn in sys.argv[3:]:
        for linea in open(fn):
            t = linea.split()
            if t and t[0] == 'FALLA':
                rev[int(t[2])].add(tuple(map(int, t[4:14])))
    iguales = all(rev[i] == apl[i] for i in set(rev) | set(apl))
    print('revision: geometrias %d orbitas %d; listas iguales a las aplazadas: %s'
          % (len(rev), sum(len(v) for v in rev.values()), 'si' if iguales else 'NO'))
