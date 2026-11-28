"""Genera una instancia SMT-LIB (z3) para: existe un ideal de orden puro en k
variables con funcion de Hilbert h? Variables booleanas por monomio."""
import sys, itertools, subprocess


def monos(d, k):
    if k == 1:
        yield (d,)
        return
    for v in range(d + 1):
        for rest in monos(d - v, k - 1):
            yield (v,) + rest


def name(u):
    return "m_" + "_".join(str(x) for x in u)


def make_smt(k, h, symbreak=True):
    r = len(h) - 1
    lines = ["(set-logic QF_FD)"]
    allm = {d: list(monos(d, k)) for d in range(r + 1)}
    for d in range(r + 1):
        for u in allm[d]:
            lines.append("(declare-const %s Bool)" % name(u))
    for d in range(r):
        for u in allm[d]:
            ups = []
            for i in range(k):
                v = list(u); v[i] += 1
                ups.append(name(tuple(v)))
            lines.append("(assert (= %s (or %s)))" % (name(u), " ".join(ups)))
    for d in range(r + 1):
        vs = [name(u) for u in allm[d]]
        if h[d] == len(vs):
            for v in vs:
                lines.append("(assert %s)" % v)
        else:
            lines.append("(assert ((_ pbeq %d %s) %s))" % (h[d], " ".join(["1"] * len(vs)), " ".join(vs)))
    lines.append("(check-sat)")
    lines.append("(get-model)")
    return "\n".join(lines) + "\n"


def run_z3(k, h, timeout=600):
    smt = make_smt(k, h)
    fn = "inst_%d_%s.smt2" % (k, "_".join(str(x) for x in h))
    open(fn, "w").write(smt)
    try:
        out = subprocess.run(["z3", "-T:%d" % timeout, fn], capture_output=True, text=True, timeout=timeout + 30).stdout
    except subprocess.TimeoutExpired:
        return "timeout", None
    first = out.strip().split("\n")[0] if out.strip() else "?"
    gens = None
    if first == "sat":
        r = len(h) - 1
        gens = []
        toks = out.replace("(", " ( ").replace(")", " ) ").split()
        # buscar define-fun m_... () Bool true
        for i, tk in enumerate(toks):
            if tk == "define-fun" and toks[i + 1].startswith("m_"):
                nm = toks[i + 1]
                val = toks[i + 5]
                u = tuple(int(x) for x in nm.split("_")[1:])
                if sum(u) == r and val == "true":
                    gens.append(u)
    return first, gens


if __name__ == "__main__":
    k = int(sys.argv[1])
    h = [int(x) for x in sys.argv[2:]]
    res, gens = run_z3(k, h)
    print(res, gens)
