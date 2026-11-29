"""Ascenso de colinas sobre los pesos contra A_L y A.

Uso: python3 adv.py <zona> <semilla> <minutos o HH:MM UTC> [modo] [prof]
modo: L (A_L) o A. prof: largo de los prefijos de la holgura fina (1 o 2).
Objetivo: clave lexicografica de fracciones con prefijos de largo 0..prof (funcion evaluar).
Se acepta un paso si la clave no sube.
Un plazo agotado cuenta como prefijo sin pila. Asi la holgura es una cota inferior.
Toda holgura 0 se reexamina con busqueda completa sin plazo corto (funcion examinar).
Zonas:
  c10k3, c10k4: catalogo completo de 10 puntos, pesos en {1..3} o {1..4}.
  e11k3, e11k4: espacios lineales al azar de 11 puntos, pesos en {1..3} o {1..4}.
  planos: PG(2,3), AG(2,4), restricciones de PG(2,4) y PG(2,5); pesados y casi iguales.
  escalas: tres escalas de pesos sobre catalogo 10, espacios de 11 a 13 y restricciones.
  super: pesos superconvexos B^k (B = m + 2) en orden al azar; los pasos permutan.
  familias: falla de R1, RESTO_FANO, PALOMAR y fallas de reglas de estrategia.
"""
import glob
import json
import os
import random
import sys
import time

from nucleo import (AQUI, BASE, cat, espacio_azar, existe, holgura_pref, pesos_pesados_casi,
                    pesos_tres_escalas, pg_q, restriccion_azar, comprobar)
import geometrias as GM

sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", "estrategia"))
from palomar import palomar  # noqa: E402

FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
R1_CUATRO = (10, [(1, 2, 8, 9), (3, 6, 7, 9), (4, 5, 7, 8)], [18, 15, 11, 12, 16, 17, 14, 13, 10, 19])


def casos_familias():
    out = [("r1_cuatro",) + R1_CUATRO]
    for U in (2, 3, 5, 11):
        out.append(("resto_fano_U%d" % U, 7, FANO, [U, 2 * U, 4 * U, 1, 2, 3, 4]))
    for mm in (2, 3, 4):
        m, big, a, _ = palomar(mm)
        out.append(("palomar%d" % mm, m, big, a))
    m3, big3, _, _ = palomar(3)
    out.append(("contraejemplo_P", m3, big3, [3, 1, 1, 1, 2, 4, 6]))
    for f in sorted(glob.glob(os.path.join(BASE, "avances-2026-11-28", "estrategia", "registros", "adv_*.json"))):
        for line in open(f):
            if line.startswith("{"):
                d = json.loads(line)
                for i, x in enumerate(d.get("fallas", [])):
                    out.append(("%s#%d" % (os.path.basename(f), i), x["m"], x["big"], x["a"]))
    return out


class Zona:
    """Genera un arranque (m, R, a) y mueve pesos segun el modelo de la zona."""

    def __init__(self, nombre, rng):
        self.n = nombre
        self.rng = rng
        if nombre.startswith("c10"):
            self.geos = cat(10)
        if nombre in ("planos", "escalas", "super"):
            self.planos = {q: pg_q(q) for q in (3, 4, 5)}
            self.ag24 = GM.ag24()
        if nombre in ("escalas", "super"):
            self.geos = cat(10)
        if nombre == "familias":
            self.fam = casos_familias()

    def arranque(self):
        r = self.rng
        n = self.n
        if n.startswith("c10") or n.startswith("e11"):
            K = int(n[-1])
            self.K = K
            m, R = r.choice(self.geos) if n.startswith("c10") else espacio_azar(11, r)
            return "azar", m, R, [r.randint(1, K) for _ in range(m)]
        if n == "planos":
            t = r.choice(["pg3", "ag24", "pg4", "pg5"])
            if t == "pg3":
                m, R = self.planos[3]
            elif t == "ag24":
                m, R = self.ag24
            else:
                q = int(t[-1])
                m0, R0 = self.planos[q]
                m, R = restriccion_azar(m0, R0, r.randint(10, 15), r)
            self.gen = lambda mm: pesos_pesados_casi(mm, r)
            return t, m, R, self.gen(m)
        if n == "escalas":
            t = r.choice(["cat10", "e11", "e12", "e13", "pg4", "pg5"])
            if t == "cat10":
                m, R = r.choice(self.geos)
            elif t.startswith("e"):
                m, R = espacio_azar(int(t[1:]), r)
            else:
                q = int(t[-1])
                m0, R0 = self.planos[q]
                m, R = restriccion_azar(m0, R0, r.randint(10, 14), r)
            self.gen = lambda mm: pesos_tres_escalas(mm, r)
            return t, m, R, self.gen(m)
        if n == "super":
            t = r.choice(["cat10", "e11", "e12", "pg4", "pg5", "pg3"])
            if t == "cat10":
                m, R = r.choice(self.geos)
            elif t == "pg3":
                m, R = self.planos[3]
            elif t.startswith("e"):
                m, R = espacio_azar(int(t[1:]), r)
            else:
                q = int(t[-1])
                m0, R0 = self.planos[q]
                m, R = restriccion_azar(m0, R0, r.randint(10, 13), r)
            B = m + 2
            orden = list(range(m))
            r.shuffle(orden)
            return t, m, R, [B ** k for k in orden]
        if n == "familias":
            nom, m, R, a = r.choice(self.fam)
            a = list(a)
            if r.random() < 0.5:  # perturbacion inicial
                a = [max(1, x + r.randint(-max(1, x // 5), max(1, x // 5))) for x in a]
            return nom, m, [tuple(L) for L in R], a
        raise ValueError(n)

    def mover(self, a):
        r = self.rng
        a = list(a)
        m = len(a)
        t = r.random()
        if self.n.startswith("c10") or self.n.startswith("e11"):
            if t < 0.7:
                a[r.randrange(m)] = r.randint(1, self.K)
            else:
                i, j = r.sample(range(m), 2)
                a[i], a[j] = a[j], a[i]
            return a
        if self.n == "super":
            i, j = r.sample(range(m), 2)
            a[i], a[j] = a[j], a[i]
            return a
        if t < 0.3 and self.n in ("planos", "escalas"):
            i = r.randrange(m)
            a[i] = self.gen(m)[i]
        elif t < 0.55:
            i, j = r.sample(range(m), 2)
            a[i], a[j] = a[j], a[i]
        elif t < 0.85:
            i = r.randrange(m)
            a[i] = max(1, a[i] + r.choice([-1, 1]))
        else:
            i = r.randrange(m)
            d = max(1, a[i] // 4)
            a[i] = max(1, a[i] + r.randint(-d, d))
        return a


def examinar(m, R, a, modo):
    """Reexamen de un candidato: busqueda completa con plazo largo, en los dos modos."""
    out = {}
    for md in ("L", "A"):
        e, p, completa = existe(m, R, a, md, seg=600)
        out[md] = {"estado": e, "completa": completa,
                   "verificacion": comprobar(m, R, a, p, md) if p else None}
    return out


def hora_fin(x):
    """x en minutos, o una hora UTC HH:MM de hoy como plazo absoluto."""
    if ":" in x:
        import datetime as dt
        hh, mm = map(int, x.split(":"))
        ahora = dt.datetime.now(dt.timezone.utc)
        f = ahora.replace(hour=hh, minute=mm, second=0, microsecond=0)
        return f.timestamp()
    return time.time() + 60 * float(x)


LEX_MAX = int(os.environ.get("LEX_MAX", "1"))  # desde las 05:00 la clave usa largos 0 y 1


def evaluar(m, R, a, modo, p, seg):
    """Clave lexicográfica: fracciones de holgura con prefijos de largo 0, 1, ..., p.

    Largo 0 cuenta rectas finales con pila (modo L). Devuelve (clave, h, max, plazos, a).
    h, max y plazos son los del largo p. Si ninguna recta sirve, la clave empieza en 0.
    """
    clave = []
    p = min(p, LEX_MAX)
    for k in range(p + 1):
        h, mx, lim = holgura_pref(m, R, a, modo, k, seg if k else max(seg, 2.0))
        clave.append(h / mx)
        if h == 0:
            break
    return tuple(clave), h, mx, lim, a


def main():
    zona, sem, minutos = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    modo = sys.argv[4] if len(sys.argv) > 4 else "L"
    prof = int(sys.argv[5]) if len(sys.argv) > 5 else 2
    seg = float(os.environ.get("SEG", "0.2"))
    pasos_sin_mejora = 60
    rng = random.Random(sem)
    Z = Zona(zona, rng)
    fin = hora_fin(minutos)
    nombre = os.path.join(AQUI, "registros", "adv_%s_%s%d_%d.jsonl" % (zona, modo, prof, sem))
    fo = open(nombre, "w")
    mejor_global = None
    evals = arranques = 0
    while time.time() < fin:
        tipo, m, R, a = Z.arranque()
        if m >= 12 and prof == 2:
            p = 1
        else:
            p = prof
        cur = evaluar(m, R, a, modo, p, seg)
        evals += 1
        arranques += 1
        best = cur
        sin = 0
        while sin < pasos_sin_mejora and time.time() < fin and cur[1] > 0:
            a2 = Z.mover(cur[4])
            if a2 == cur[4]:
                continue
            nuevo = evaluar(m, R, a2, modo, p, seg)
            evals += 1
            if nuevo[0] <= cur[0]:
                cur = nuevo
            if nuevo[0] < best[0]:
                best = nuevo
                sin = 0
            else:
                sin += 1
        reg = {"tipo": tipo, "m": m, "R": R, "a": best[4], "frac": round(best[1] / best[2], 4),
               "lex": [round(x, 4) for x in best[0]],
               "h": best[1], "max": best[2], "plazos": best[3], "prof": p, "modo": modo}
        if best[1] == 0:
            reg["examen"] = examinar(m, R, best[4], modo)
            print("CERO", json.dumps(reg), flush=True)
        fo.write(json.dumps(reg) + "\n")
        fo.flush()
        if mejor_global is None or reg["frac"] < mejor_global["frac"]:
            mejor_global = reg
    res = {"resumen": True, "zona": zona, "modo": modo, "prof": prof, "semilla": sem,
           "arranques": arranques, "evaluaciones": evals, "minimo": mejor_global}
    fo.write(json.dumps(res) + "\n")
    print(json.dumps(res), flush=True)


if __name__ == "__main__":
    main()
