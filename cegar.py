"""Prueba exacta: para una matroide simple S de rango 3, toda asignacion de pesos admite pila.

Metodo CEGAR con z3:
  1. Mantener una lista de tipos de pila (secuencia de borrado + orden de clases).
  2. Pedir a z3 pesos enteros a >= 1 donde ningun tipo de la lista sea valido.
  3. Si z3 responde unsat, la lista cubre todos los pesos: queda demostrado.
  4. Si responde sat, buscar una pila para esos pesos y agregar su tipo.
La validez de un tipo es una formula lineal en los pesos.
"""
import subprocess
import sys
import time
from activity import CATALOG, line_table
from nested import search


def sum_expr(pts):
    pts = sorted(pts)
    if not pts:
        return "0"
    if len(pts) == 1:
        return "a%d" % pts[0]
    return "(+ " + " ".join("a%d" % p for p in pts) + ")"


def cuts_of(classes):
    """Devuelve los conjuntos inferiores L de cada corte propio."""
    out, low = [], []
    for c in classes[:-1]:
        low = low + list(c)
        out.append(tuple(low))
    return out


def invalid_formula(trace):
    """Formula SMT que dice: el tipo NO es valido para los pesos a."""
    alts = []
    for s in range(len(trace) - 1):
        cuts = cuts_of(trace[s][1])
        jn, cls_n = trace[s + 1]
        for Lp in cuts_of(cls_n):
            lp = sum_expr(Lp)
            conj = []
            for L in cuts:
                l = sum_expr(L)
                conj.append("(or (< %s %s) (> %s (+ %s a%d)))" % (l, lp, l, lp, jn))
            alts.append("(and " + " ".join(conj) + ")" if len(conj) > 1 else conj[0])
    if not alts:
        return "false"
    return "(or " + " ".join(alts) + ")" if len(alts) > 1 else alts[0]


class Z3:
    def __init__(self, m):
        self.p = subprocess.Popen(["z3", "-in"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        self.m = m
        self.send("(set-option :produce-models true)")
        self.send("(set-logic QF_LIA)")
        for i in range(m):
            self.send("(declare-const a%d Int)" % i)
            self.send("(assert (>= a%d 1))" % i)

    def send(self, s):
        self.p.stdin.write(s + "\n")

    def check(self):
        self.send("(check-sat)")
        self.p.stdin.flush()
        r = self.p.stdout.readline().strip()
        if r != "sat":
            return r, None
        self.send("(get-value (" + " ".join("a%d" % i for i in range(self.m)) + "))")
        self.p.stdin.flush()
        vals, depth, buf = [], 0, ""
        while True:
            line = self.p.stdout.readline()
            buf += line
            depth += line.count("(") - line.count(")")
            if depth == 0 and buf.strip():
                break
        import re
        for mm in re.finditer(r"\(a(\d+) (\d+)\)", buf):
            vals.append((int(mm.group(1)), int(mm.group(2))))
        vals.sort()
        return "sat", [v for _, v in vals]

    def close(self):
        self.send("(exit)")
        self.p.stdin.close()
        self.p.wait()


def prove(m, lines, max_iter=5000, verbose=False, limit=10**7):
    """Devuelve (estado, numero de tipos, contraejemplo)."""
    z = Z3(m)
    types = []
    for it in range(max_iter):
        r, a = z.check()
        if r == "unsat":
            z.close()
            return "PROBADO", len(types), None
        if r != "sat":
            z.close()
            return "Z3:" + r, len(types), None
        tr = search(m, lines, a, limit=limit)
        if tr is None:
            z.close()
            return "CONTRAEJEMPLO", len(types), a
        types.append(tr)
        z.send("(assert %s)" % invalid_formula(tr))
        if verbose and it % 50 == 0:
            print("   iter", it, "a =", a, flush=True)
    z.close()
    return "LIMITE", len(types), None


if __name__ == "__main__":
    for name in sys.argv[1:]:
        m, lines = CATALOG[name]
        t0 = time.time()
        st, k, cx = prove(m, lines)
        print(name, st, "tipos:", k, "seg:", round(time.time() - t0, 1), cx if cx else "", flush=True)
