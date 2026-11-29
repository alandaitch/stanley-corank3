"""Imprime el arbol completo de la busqueda FC para AG(2,3), pesos y p dados."""
import itertools, sys, brute_fc as b
L=b.ag23_lines(); a=[int(x) for x in sys.argv[1].split(',')]; p=int(sys.argv[2])
def rec(Q, S, cad, d):
    if b.colineal(Q, L):
        print('  '*d, 'TERMINA', cad); return True
    for q in sorted(Q):
        cl=b.clases(q,Q,L)
        nuevos=set()
        for o in itertools.permutations(cl):
            ms=tuple(sum(a[x] for x in B) for B in o)
            if any(b.zonas_ok(i,ms,a[q]) for i in S): nuevos.add(ms)
        if nuevos:
            print('  '*d, 'cadena', cad+[q], 'bloques', [sorted(c) for c in cl], 'sostenidos', len(nuevos), 'de', len(set(itertools.permutations([sum(a[x] for x in B) for B in cl]))), sorted(nuevos))
            rec(Q-{q}, nuevos, cad+[q], d+1)
Q=frozenset(range(9)); cl=b.clases(p,Q,L)
S={tuple(sum(a[x] for x in B) for B in o) for o in itertools.permutations(cl)}
rec(Q-{p}, S, [p], 0)
