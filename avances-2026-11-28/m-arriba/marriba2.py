# M↑ numérico, versión 2: pisos finos de arena más bloques grandes.
# Una recta puede dar su paso fino arriba: aporta la parte fina w-1 y sigue con masa w-1 (cambia de color).
# El bloque fino w-1 queda bajo el primer ladrillo grueso de su color nuevo.
# Con H impar: a lo sumo una recta impar y una recta par dan el paso arriba.
# Con H par y sigma > 0: a lo sumo una recta por color da DOS pasos finos (uno en cada piso fino) y conserva su color.
import sys, json, itertools
sys.path.insert(0, "../pesos-uno-y-dos"); sys.path.insert(0, "../dprima-grueso")
from nucleo import check_ideal, stack_ideal, target_from_hist
from marriba import sigma
from haz import anidan
from arena import pila_arena
from bicolor import sistema_bicolor


def tam1(ch, impar):
    j = sum(1 for l in ch if l >= 1)
    return 2 * j + (1 if impar else 2)


def sacar(chicos, suma):
    """Quita de la lista partes chicas con esa suma exacta. Devuelve las partes o None."""
    tomadas = []
    for c in sorted(chicos, reverse=True):
        if c <= suma: tomadas.append(c); suma -= c
    if suma: return None
    for c in tomadas: chicos.remove(c)
    return tomadas


def armar(n_grueso, K, x, co, ce, bO, bE, bloques, chicos):
    """bloques: lista de (tamaño del bloque fino, color). Los bloques >= 4 necesitan encima una parte gruesa
    que contenga (a, a+c-2]. Sirve cualquier ladrillo o un dos fijo (cadena [0]). Devuelve (piso fino, pisos gruesos)."""
    cadenas = co + ce
    marca = [[1] * (x + 2) for _ in co] + [[0] * (x + 2) for _ in ce]
    vivas = [t for t in range(len(co)) if tam1(co[t], True) >= 3]
    vivas += [len(co) + t for t in range(len(ce)) if ce[t] != [0] and tam1(ce[t], False) >= 4]
    dummies = [len(co) + t for t in range(len(ce)) if ce[t] == [0]]
    T1 = lambda t: 2 if t in dummies else tam1(cadenas[t], t < len(co))
    arena = (n_grueso - 2) - sum(T1(t) for t in vivas + dummies)
    if arena < 0: return None, "capacidad piso 1"
    orden = []; bols = [0]; fino = []; usados = set(); pf = 0; pg = 0
    chicos = sorted(list(chicos) + [c for c, col in bloques if c < 4])
    for c in sorted((c for c, col in bloques if c >= 4), reverse=True):
        while pg > pf:                                   # el grueso va adelantado: partes finas chicas debajo
            if not chicos: return None, "sin partes chicas"
            q = chicos.pop(0); fino.append(q); pf += q
        libres = sorted((t for t in vivas + dummies if t not in usados), key=T1)
        def elegir(need):
            for t in libres:
                if T1(t) >= need: return t
            return None
        t = elegir(pf + c - 2 - pg)
        if t is None or (pf > pg and arena >= pf - pg and elegir(c - 2) is not None and T1(elegir(c - 2)) < T1(t)):
            s = min(arena, pf - pg)                      # arena para acercar el grueso al comienzo del bloque
            bols[-1] += s; arena -= s; pg += s
            t = elegir(pf + c - 2 - pg)
        if t is None: return None, "sin parte gruesa para el bloque"
        orden.append(t); usados.add(t); bols.append(0); pg += T1(t)
        fino.append(c); pf += c
    for t in vivas + dummies:
        if t not in usados: orden.append(t); bols.append(0)
    bols[-1] += arena
    fino += chicos
    gruesos, why = pila_arena(n_grueso, K, x, cadenas, marca, bO, bE, (orden, bols))
    if gruesos is None: return None, why
    return fino, gruesos


def opciones_fino(total, impares, imp, par, usadas=0):
    """Opciones para un piso fino con bloques. total: suma del piso. impares: partes impares pedidas.
    imp, par: valores m de las rectas impares y pares. usadas: rectas impares ya gastadas por doses de otro piso fino.
    Devuelve tuplas (bloques, chicos, ms_imp, ms_par, bO, bE, x4)."""
    imp = sorted(imp, reverse=True); par = sorted(par, reverse=True)
    out = []
    for m1 in [None] + sorted(set(m for m in imp if m >= 2), reverse=True):
        for m2 in [None] + sorted(set(m for m in par if m >= 2), reverse=True):
            imp2 = list(imp); par2 = list(par); bloques = []; tot = total; odd = impares
            if m1 is not None:                       # recta impar 2m1+1 da el paso: parte fina 2m1; queda par con m1-1 partes
                imp2.remove(m1); par2.append(m1 - 1); bloques.append((2 * m1, "E")); tot -= 2 * m1
            if m2 is not None:                       # recta par 2m2+2 da el paso: parte fina 2m2+1; queda impar con m2 partes
                par2.remove(m2); imp2.append(m2); bloques.append((2 * m2 + 1, "O")); tot -= 2 * m2 + 1; odd -= 1
            if tot < 0 or odd < 0: continue
            par2 = [m for m in par2 if m >= 1]
            max5 = min(sum(1 for m in par2 if m == 2), odd)
            for x5 in range(0, max5 + 1):                # rectas pares de masa 6 con paso fino arriba: parte fina 5
                imp3 = list(imp2) + [2] * x5; par3 = list(par2)
                for _ in range(x5): par3.remove(2)
                tot5 = tot - 5 * x5; odd5 = odd - x5
                if tot5 < 0: break
                bO = len(imp3) - usadas; bE = len(par3)
                if bO < 0: continue
                max4 = sum(1 for m in imp2 if m >= 2)
                for x4 in range(max4, -1, -1):
                    resto = tot5 - 4 * x4
                    if resto < 0 or (resto - odd5) % 2: continue
                    tau = (resto - odd5) // 2
                    bO4 = bO - x4; bE4 = bE + x4
                    if bO4 < 0: continue
                    for x3 in range(min(bE4, odd5, tau), -1, -1):
                        x2 = tau - x3; x1 = odd5 - x3
                        if x2 < 0 or x2 > bO4 + x3 or x1 < 0: continue
                        out.append((bloques + [(5, "O")] * x5 + [(4, "E")] * x4, [3] * x3 + [2] * x2 + [1] * x1,
                                    imp3, par3, bO4 - x2 + x3, bE4 - x3, x4))
                        break
    return out


def opciones_impar(n, K, sec):
    """H impar: un piso fino de total n-1 con sigma partes impares."""
    imp = [(w - 1) // 2 for w in sec if w % 2 == 1]
    par = [w // 2 - 1 for w in sec if w % 2 == 0]
    return opciones_fino(n - 1, sigma(n, K, sec), imp, par)


def pila_marriba2_par(n, K, sec, estrategias=("OE", "alt", "niveles", "EO", "mayor"), verificar=True, tope=400):
    """H par y sigma > 0: piso fino A de arena (unos y doses) y piso fino B con bloques. Patrón M↑ literal."""
    H = n - K; sg = sigma(n, K, sec)
    if H % 2 or sg <= 0: return None, "no aplica"
    x = (H - 2) // 2
    if x < 1: return None, "sin pisos gruesos"
    imp = [(w - 1) // 2 for w in sec if w % 2 == 1]
    par = [w // 2 - 1 for w in sec if w % 2 == 0]
    h = target_from_hist(n, list(sec) + [K]) if verificar else None
    motivos = []; pruebas = 0
    for xA2 in range(min(len(imp), (n - 1) // 2), -1, -1):
        x1A = n - 1 - 2 * xA2
        if x1A > sg + 1: break
        A = [2] * xA2 + [1] * x1A
        for bloques, chicos, imp2, par2, bO, bE, x4 in opciones_fino(n - 2, sg + 1 - x1A, imp, par, usadas=xA2):
            for e in estrategias:
                pruebas += 1
                if pruebas > tope: return None, motivos
                sis, why = sistema_bicolor(x, K, imp2, par2, e, x4)
                if sis is None: motivos.append(why); continue
                fino, gruesos = armar(n - 2, K, x, sis[0], sis[1] + [[0]] * x4, bO, bE, bloques, chicos)
                if fino is None: motivos.append(gruesos); continue
                pisos = [(1, A), (1, fino)] + gruesos
                if not all(anidan(a[1], b[1], b[0]) for a, b in zip(pisos, pisos[1:])): motivos.append("no anida"); continue
                if any(len(c) < 2 for _, c in pisos): motivos.append("piso de una parte"); continue
                if verificar and not check_ideal(stack_ideal(pisos), h)[0]: motivos.append("verificador"); continue
                return pisos, (bloques, e)
    return None, motivos


def pila_marriba2(n, K, sec, estrategias=("OE", "alt", "niveles", "EO", "mayor"), verificar=True):
    H = n - K
    if H % 2 == 0: return None, "sólo H impar en esta versión"
    x = (H - 1) // 2
    if x < 1: return None, "sin pisos gruesos"
    h = target_from_hist(n, list(sec) + [K]) if verificar else None
    motivos = []
    for bloques, chicos, imp2, par2, bO, bE, x4 in opciones_impar(n, K, sec):
        for e in estrategias:
            sis, why = sistema_bicolor(x, K, imp2, par2, e, x4)
            if sis is None: motivos.append(why); continue
            fino, gruesos = armar(n - 1, K, x, sis[0], sis[1] + [[0]] * x4, bO, bE, bloques, chicos)
            if fino is None: motivos.append(gruesos); continue
            pisos = [(1, fino)] + gruesos
            if not all(anidan(a[1], b[1], b[0]) for a, b in zip(pisos, pisos[1:])): motivos.append("no anida"); continue
            if any(len(c) < 2 for _, c in pisos): motivos.append("piso de una parte"); continue
            if verificar and not check_ideal(stack_ideal(pisos), h)[0]: motivos.append("verificador"); continue
            return pisos, (bloques, e)
    return None, motivos

if __name__ == "__main__":
    from collections import Counter
    from marriba import pila_marriba
    P = [o for o in json.load(open("../dprima-grueso/perfiles_9.json")) if o["bp"] < 0 and (o["n"] - o["K"]) % 2 == 1]
    st = Counter(); pend = []
    for o in P:
        n, K, sec = o["n"], o["K"], o["sec"]; st["perfiles con H impar"] += 1
        pisos, info = pila_marriba(n, K, sec)
        if pisos is not None: st["ok con arena"] += 1; continue
        pisos, info = pila_marriba2(n, K, sec)
        if pisos is not None: st["ok con bloques"] += 1
        else:
            c = Counter(x[:26] for x in info) if isinstance(info, list) else Counter([info])
            st["falla"] += 1; pend.append((n, K, sec, dict(c)))
    print(json.dumps(st))
    for p in pend[:12]: print("pendiente", p)
    open("marriba2_impar.log", "w").write(json.dumps(st) + "\n" + "\n".join("pendiente " + json.dumps(p) for p in pend) + "\n")
