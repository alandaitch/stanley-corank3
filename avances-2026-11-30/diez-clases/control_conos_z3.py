# Control semántico de la fase 2 con z3, sin árbol ni testigos.
# Para cada certificado toma solo los tipos de sus hojas.
# Pregunta a z3 por un vector real de pesos del cono del orden (d >= 0, d_9 >= 1)
# donde todos esos tipos fallen. Un tipo falla si algún corte nuevo no tiene corte anterior
# con a(L) - a(L') >= 0 y a(U) - a(U') >= 0 (Lema 4). Esperado: unsat en cada certificado.
# Uso: python3 control_conos_z3.py certificados.jsonl
import json, sys
import z3

N = 10


def hojas(n):
    if 'tipo' in n:
        yield n
    else:
        yield from hojas(n['mayor'])
        yield from hojas(n['menor'])


def main():
    tot = unsat = 0
    for linea in open(sys.argv[1]):
        if not linea.strip():
            continue
        c = json.loads(linea)
        orden = c['orden']
        d = [z3.Real('d%d' % k) for k in range(N)]
        a = {}
        acc = z3.RealVal(0)
        for i in range(N - 1, -1, -1):
            acc = acc + d[i]
            a[orden[i]] = acc
        peso = lambda X: z3.Sum([a[p] for p in range(N) if X >> p & 1] + [z3.RealVal(0)])
        s = z3.Solver()
        for k in range(N):
            s.add(d[k] >= 0)
        s.add(d[N - 1] >= 1)
        for h in hojas(c['arbol']):
            etapas = []
            Q = (1 << N) - 1
            for centro, clases in h['tipo']:
                R = Q & ~(1 << centro)
                cortes, L = [], 0
                for cl in clases[:-1]:
                    L |= cl
                    cortes.append((L, R & ~L))
                etapas.append(cortes)
                Q = R
            falla = []
            for t in range(1, len(etapas)):
                for (L2, U2) in etapas[t]:
                    sin = z3.And([z3.Or(peso(L) - peso(L2) < 0, peso(U) - peso(U2) < 0) for (L, U) in etapas[t - 1]])
                    falla.append(sin)
            s.add(z3.Or(falla))
        r = s.check()
        tot += 1
        if r == z3.unsat:
            unsat += 1
        else:
            print('NO CUBRE espacio %d orden %s: %s' % (c['espacio'], orden, r))
    print('certificados %d unsat %d otros %d' % (tot, unsat, tot - unsat))


if __name__ == '__main__':
    main()
