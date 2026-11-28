"""Pregunta: para cada orden de los pesos, existe UN tipo de pila valido en todo el cono?

Cono del orden sigma: a[sigma0] >= a[sigma1] >= ... >= 1.
Metodo: CEGAR dentro del cono, pero exigiendo un solo tipo:
  para cada tipo candidato T, z3 busca a en el cono con T invalido.
Los candidatos salen de pilas halladas para varios pesos de muestra del cono.
"""
import itertools
import random
import subprocess
import sys
from activity import CATALOG
from cegar import invalid_formula
from nested import search
from nested_all import all_sequences


def z3_unsat(m, sigma, formula):
    lines = ["(set-logic QF_LIA)"]
    for i in range(m):
        lines.append("(declare-const a%d Int)" % i)
    for k in range(m - 1):
        lines.append("(assert (>= a%d a%d))" % (sigma[k], sigma[k + 1]))
    lines.append("(assert (>= a%d 1))" % sigma[-1])
    lines.append("(assert %s)" % formula)
    lines.append("(check-sat)")
    r = subprocess.run(["z3", "-in"], input="\n".join(lines), capture_output=True, text=True)
    return r.stdout.strip() == "unsat"


def all_types(m, lines, a, cap=400):
    """Enumera tipos de pila validos para los pesos a (hasta cap)."""
    from activity import line_table
    from nested import classes_through, collinear, orders_ok
    tab = line_table(m, lines)
    out = []

    def rec(Q, prev, trace):
        if len(out) >= cap:
            return
        for j in sorted(Q):
            cls = classes_through(Q, j, tab)
            if len(cls) < 2:
                continue
            ws = [sum(a[p] for p in c) for c in cls]
            allowed = None
            if prev is not None:
                allowed = set()
                for l in prev:
                    allowed.update(range(l - a[j], l + 1))
            for od in orders_ok(ws, allowed):
                sums, t = [], 0
                for i in od[:-1]:
                    t += ws[i]
                    sums.append(t)
                step = (j, [tuple(cls[i]) for i in od])
                Q2 = Q - {j}
                if collinear(Q2, tab):
                    out.append(trace + [step])
                else:
                    rec(Q2, set(sums), trace + [step])
                if len(out) >= cap:
                    return

    rec(frozenset(range(m)), None, [])
    return out


if __name__ == "__main__":
    name = sys.argv[1]
    nsig = int(sys.argv[2])
    m, lines = CATALOG[name]
    rng = random.Random(5)
    sigmas = list(itertools.permutations(range(m)))
    rng.shuffle(sigmas)
    sigmas = sigmas[:nsig]
    single = 0
    for sigma in sigmas:
        # pesos de muestra del cono: iguales, super-crecientes, escalonados
        samples = []
        samples.append([1] * m)
        a = [0] * m
        for k, p in enumerate(sigma):
            a[p] = 2 ** (m - 1 - k)
        samples.append(a)
        a = [0] * m
        for k, p in enumerate(sigma):
            a[p] = m - k
        samples.append(a)
        a = [0] * m
        for k, p in enumerate(sigma):
            a[p] = 100 + (m - k)
        samples.append(a)
        # candidatos: tipos validos para el peso super-creciente que tambien valen en las otras muestras
        cands = all_types(m, lines, samples[1], cap=3000)
        ok = False
        for T in cands:
            if z3_unsat(m, sigma, invalid_formula(T)):
                ok = True
                break
        single += ok
    print(name, "ordenes probados:", len(sigmas), "con un solo tipo para todo el cono:", single)
