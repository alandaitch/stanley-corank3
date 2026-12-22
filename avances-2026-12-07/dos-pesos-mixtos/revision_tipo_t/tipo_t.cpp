// tipo_t.cpp -- revisor independiente de TIPO_T.md. Escrito desde el texto de la nota.
//
// Modos:
//   ./tipo_t final c k [gen|filtro] [mod res]   casos finales del Teorema de los rasgos (tabla 1 del §2)
//   ./tipo_t rec c k [mod res] [a|n]            la reciproca en los casos finales (tabla 2 del §2)
//        a = solo ventanas apretadas (r = c-3); n = solo no apretadas
//   ./tipo_t nofinal c minPar maxPar [banderas] [mod res]
//        ventanas de tipo T no finales: toda W_{c-2} con minPar..maxPar parejas.
//        banderas: rpar  = solo W_{c-2} con r emparejada (hipotesis quitada)
//                  sink2 = la pareja {p,h} sin letra mas pesada que y (sin (K2))
//                  cont  = recorre toda continuacion: rigidez, Lema de los rasgos, datos del Lema de cuentas
//   ./tipo_t esq c                              esqueletos con (K1) y (K2): control del nucleo contra CRITERIO §3
//   ./tipo_t debil c minPar maxPar              rasgos debilitados: cuenta las disposiciones con el rasgo debil y sin cadena
//   ./tipo_t azar c muestras semilla            ventanas de tipo T al azar con c grande: los tres puntos del teorema
#include "nucleo.h"
#include "cuentas.h"
#include <random>

struct Vent {
    int c, L;                 // L = c-2 letras en W_{c-2}
    int u, v, x, y, p, h, r;
    u32 esp, pesadas;
    Palabra WC, WB, WE;
    int npar; int pa[8], pb[8];
};

// ---------- regimen y rasgos, directo desde las definiciones del §1 ----------
static inline bool enRegimen(const Vent& w, const int* pos) {
    int a = pos[w.p], b = pos[w.h];
    if (a == b) return false;
    int lo = min(a, b), hi = max(a, b);
    if (!(lo < pos[w.r] && pos[w.r] < hi)) return false;
    for (u32 m = w.pesadas; m; m &= m - 1) { int l = __builtin_ctz(m); if (!(lo < pos[l] && pos[l] < hi)) return false; }
    return true;
}

// Rasgos del lado alfa. pos[l] = lugar del bloque de la letra l en C. Devuelve bits F1..F5 (1,2,4,8,16).
// cubrir: pide una eleccion de marcas que contenga toda letra de X.
static u32 rasgosAlfa(const Vent& w, const int* pos, bool cubrir, u32 X) {
    int e1 = pos[w.p] < pos[w.h] ? w.p : w.h;
    int e = (e1 == w.p) ? w.h : w.p;
    int pr = pos[w.r], pe1 = pos[e1];
    u32 res = 0;
    for (int q = 0; q < w.npar; q++) {
        int pq = pos[w.pa[q]];
        if (pq == pr) continue;                   // la pareja de r no es anterior ni posterior a r
        bool normal = pq < pr;
        u32 z1s = 0;                              // letras pesadas en Q o posteriores a Q
        if (!normal) {
            for (u32 m = w.pesadas; m; m &= m - 1) { int l = __builtin_ctz(m); if (pos[l] >= pq) z1s |= 1u << l; }
            if (!z1s) continue;                   // posterior a r y sin letra pesada: no es apta
        }
        // F1: pareja anterior a r, en el bloque de e' o antes.
        if (normal && pq <= pe1) { if (!cubrir || X == 0) res |= 1; }
        // F2: Q apta, posterior a e'. Letra w en Q o posterior, w > e', w != r, w != e. Con salto: dos.
        if (pq > pe1) {
            u32 oms = 0;
            for (int l = 0; l < w.L; l++) if (pos[l] >= pq && l > e1 && l != w.r && l != e) oms |= 1u << l;
            if (normal) {
                if (!cubrir || X == 0) { if (oms) res |= 2; }
                else if ((X & (X - 1)) == 0 && (oms & X)) res |= 2;
            } else {
                for (u32 m = z1s; m; m &= m - 1) {
                    u32 bz = m & (~m + 1); u32 otras = oms & ~bz;
                    u32 Xr = cubrir ? (X & ~bz) : 0;
                    if (Xr == 0) { if (otras) res |= 2; }
                    else if ((Xr & (Xr - 1)) == 0 && (otras & Xr)) res |= 2;
                }
            }
        }
        // F3: Q apta, y z entre e' y Q, con z < e.
        for (int z = 0; z < e; z++) if (pos[z] > pe1 && pos[z] < pq) {
            u32 bz = 1u << z;
            if (normal) { if (!cubrir || (X & ~bz) == 0) res |= 4; }
            else for (u32 m = z1s; m; m &= m - 1) { u32 b1 = m & (~m + 1); if (!cubrir || (X & ~(bz | b1)) == 0) res |= 4; }
        }
        // F4: e' < e, Q apta, z anterior a e', e' < z < e.
        if (e1 < e) for (int z = e1 + 1; z < e; z++) if (pos[z] < pe1) {
            u32 bz = 1u << z;
            if (normal) { if (!cubrir || (X & ~bz) == 0) res |= 8; }
            else for (u32 m = z1s; m; m &= m - 1) { u32 b1 = m & (~m + 1); if (!cubrir || (X & ~(bz | b1)) == 0) res |= 8; }
        }
        // F5: e < e', Q apta, w y z anteriores a e', w anterior a z, e < w < e', z < e.
        if (e < e1) for (int wl = e + 1; wl < e1; wl++) if (pos[wl] < pe1) for (int z = 0; z < e; z++) if (pos[z] > pos[wl] && pos[z] < pe1) {
            u32 bz = (1u << z) | (1u << wl);
            if (normal) { if (!cubrir || (X & ~bz) == 0) res |= 16; }
            else for (u32 m = z1s; m; m &= m - 1) { u32 b1 = m & (~m + 1); if (!cubrir || (X & ~(bz | b1)) == 0) res |= 16; }
        }
    }
    return res;
}

// ---------- extensiones lineales de un orden parcial sobre bloques ----------
struct ExtLin {
    int nb; u32 pred[16]; int ord[16]; int posB[16];
    template <class F> void rec(u32 puestos, int d, F& f) {
        if (d == nb) { f(); return; }
        for (int b = 0; b < nb; b++) if (!((puestos >> b) & 1) && (pred[b] & ~puestos) == 0) {
            ord[d] = b; posB[b] = d;
            rec(puestos | (1u << b), d + 1, f);
        }
    }
    void limpia(int n) { nb = n; for (int i = 0; i < n; i++) pred[i] = 0; }
    bool antes(int a, int b) { if (a == b) return false; pred[b] |= 1u << a; return true; }   // a antes que b
};

// ---------- asignaciones de papeles: otra forma de escribir los rasgos, para cruzar ----------
struct Asig { int rasgo; int nres; unsigned char ra[28], rb[28]; bool mala; };
struct Armador {
    Asig a;
    void inicia() { a.nres = 0; a.mala = false; a.rasgo = 0; }
    void antes(int x, int y) { if (x == y) { a.mala = true; return; } a.ra[a.nres] = (unsigned char)x; a.rb[a.nres] = (unsigned char)y; a.nres++; }
};
// Caso final: W_{c-2} tiene la sola pareja Q. X = letras extra. Lado alfa.
static vector<Asig> asignaciones(const Vent& w, u32 X) {
    vector<Asig> out;
    auto B = [&](int l) { return w.WC.bloqueDe[l]; };
    int bq = B(w.pa[0]);
    u32 Qm = (1u << w.pa[0]) | (1u << w.pb[0]);
    for (int o = 0; o < 2; o++) {
        int e1 = o ? w.h : w.p, e = o ? w.p : w.h;
        Armador base; base.inicia();
        base.antes(B(e1), B(e));
        base.antes(B(e1), B(w.r)); base.antes(B(w.r), B(e));
        for (u32 m = w.pesadas; m; m &= m - 1) { int l = __builtin_ctz(m); base.antes(B(e1), B(l)); base.antes(B(l), B(e)); }
        if (base.a.mala) continue;
        auto cubre = [&](u32 marcas) { return (X & ~marcas) == 0; };
        auto pone = [&](Armador& ar, int rasgo) { if (!ar.a.mala) { ar.a.rasgo = rasgo; out.push_back(ar.a); } };
        auto salto = [&](Armador& ar, int z1) { ar.antes(B(w.r), bq); if (B(z1) != bq) ar.antes(bq, B(z1)); };
        auto esOmega = [&](int l) { return l > e1 && l != w.r && l != e; };
        // F1
        if (cubre(0)) { Armador ar = base; ar.antes(bq, B(w.r)); if (B(e1) != bq) ar.antes(bq, B(e1)); pone(ar, 1); }
        // F2 normal
        for (int om = 0; om < w.L; om++) if (esOmega(om) && cubre(1u << om)) {
            Armador ar = base; ar.antes(B(e1), bq); ar.antes(bq, B(w.r)); if (B(om) != bq) ar.antes(bq, B(om)); pone(ar, 2);
        }
        // F2 con salto
        for (u32 m = w.pesadas; m; m &= m - 1) { int z1 = __builtin_ctz(m);
            for (int om = 0; om < w.L; om++) if (om != z1 && esOmega(om) && cubre((1u << om) | (1u << z1))) {
                Armador ar = base; salto(ar, z1); if (B(om) != bq) ar.antes(bq, B(om)); pone(ar, 2);
            } }
        // F3
        for (int z = 0; z < e; z++) {
            if (cubre(1u << z)) { Armador ar = base; ar.antes(B(e1), B(z)); ar.antes(B(z), bq); ar.antes(bq, B(w.r)); pone(ar, 3); }
            for (u32 m = w.pesadas; m; m &= m - 1) { int z1 = __builtin_ctz(m);
                if (cubre((1u << z) | (1u << z1))) { Armador ar = base; ar.antes(B(e1), B(z)); ar.antes(B(z), bq); salto(ar, z1); pone(ar, 3); } }
        }
        // F4
        if (e1 < e) for (int z = e1 + 1; z < e; z++) {
            if (cubre(1u << z)) { Armador ar = base; ar.antes(B(z), B(e1)); ar.antes(bq, B(w.r)); pone(ar, 4); }
            for (u32 m = w.pesadas; m; m &= m - 1) { int z1 = __builtin_ctz(m);
                if (cubre((1u << z) | (1u << z1))) { Armador ar = base; ar.antes(B(z), B(e1)); salto(ar, z1); pone(ar, 4); } }
        }
        // F5
        if (e < e1) for (int wl = e + 1; wl < e1; wl++) for (int z = 0; z < e; z++) {
            u32 mk = (1u << wl) | (1u << z);
            if (cubre(mk)) { Armador ar = base; ar.antes(B(wl), B(z)); ar.antes(B(z), B(e1)); ar.antes(bq, B(w.r)); pone(ar, 5); }
            for (u32 m = w.pesadas; m; m &= m - 1) { int z1 = __builtin_ctz(m);
                if (cubre(mk | (1u << z1))) { Armador ar = base; ar.antes(B(wl), B(z)); ar.antes(B(z), B(e1)); salto(ar, z1); pone(ar, 5); } }
        }
        (void)Qm;
    }
    return out;
}

// ---------- contadores de errores ----------
struct Err { long n = 0; string ej; void suma(const string& s) { if (n < 4) ej += "      " + s + "\n"; n++; } };
static string ventTxt(const Vent& w) {
    char buf[256];
    snprintf(buf, sizeof buf, "c=%d W_{c-2}=%s W_{c-1}=%s W_c=%s", w.c, parejasTxt(w.WC.par).c_str(), parejasTxt(w.WB.par).c_str(), parejasTxt(w.WE.par).c_str());
    return buf;
}

// Arma las palabras de una ventana de tipo T.
static void armaVent(Vent& w, int c, int u, int v, int x, int y, int p, int h, int r, const Parejas& p2) {
    w.c = c; w.L = c - 2; w.u = u; w.v = v; w.x = x; w.y = y; w.p = p; w.h = h; w.r = r;
    w.esp = (1u << u) | (1u << v) | (1u << x) | (1u << y) | (1u << p) | (1u << h) | (1u << r);
    w.pesadas = 0; for (int l = r + 1; l <= c - 3; l++) w.pesadas |= 1u << l;
    w.WC.arma(c - 2, p2);
    w.npar = (int)p2.size();
    for (int i = 0; i < w.npar; i++) { w.pa[i] = p2[i].first; w.pb[i] = p2[i].second; }
}

// Recorre los pares (W_{c-1}, W_c) de tipo T con (K1) y (K2). sink2: variante sin (K2).
template <class F> static void paresT(int c, bool sink2, F&& f) {
    int n = c - 2;
    for (int r = 0; r <= c - 3; r++)
      for (int h = 0; h < r; h++) for (int p = 0; p < h; p++)
        for (int y = 0; y < r; y++) for (int x = 0; x < y; x++) for (int v = 0; v < x; v++) for (int u = 0; u < v; u++) {
            if (!sink2) { if (!(y < h)) continue; }                 // (K2): h pesa mas que y
            else { if (!(h <= y)) continue; if (p == x && h == y) continue; }   // sin (K2); (H) pide {p,h} != {x,y}
            Palabra WB(c - 1, Parejas{{p, h}, {r, n}}), WE(c, Parejas{{u, v}, {x, y}});
            f(u, v, x, y, p, h, r, WB, WE);
        }
}

static int modo_final(int c, int k, bool gen, int mod, int res) {
    long ventanas = 0, ventPH = 0, ventRegVacio = 0, evaluadas = 0, sinCadena = 0, grupos = 0, asigTot = 0;
    long porRasgo[6] = {0};
    u64 suma = 0;   // suma de control de las disposiciones evaluadas, sin orden
    Err err;
    long idx = 0;
    Cadena cad;
    paresT(c, false, [&](int u, int v, int x, int y, int p, int h, int r, Palabra& WB, Palabra& WE) {
        if ((idx++ % mod) != res) return;
        bool fijada = false;
        u32 esp = (1u << u) | (1u << v) | (1u << x) | (1u << y) | (1u << p) | (1u << h) | (1u << r);
        for (int a = 0; a <= c - 3; a++) for (int b = a + 1; b <= c - 3; b++) {
            if (a == r || b == r) continue;                           // r suelta en W_{c-2}
            u32 Qm = (1u << a) | (1u << b);
            u32 todas = (1u << (c - 2)) - 1;
            u32 X = todas & ~esp & ~Qm;
            if (pc(X) != k) continue;
            if (a == p && b == h) { ventPH++; continue; }             // Q = {p,h}: r no queda entre p y h
            Vent w; armaVent(w, c, u, v, x, y, p, h, r, Parejas{{a, b}});
            w.WB = WB; w.WE = WE;
            ventanas++;
            if (!fijada) { cad.fija(WB, WE); fijada = true; grupos++; }
            long antes = evaluadas;
            int pos[20]; u32 DPc[24];
            auto evalua = [&](const int* ord) {
                evaluadas++;
                u64 hsh = 1469598103934665603ULL;
                for (int i = 0; i < w.WC.nb; i++) hsh = (hsh ^ (u64)(ord[i] + 1)) * 1099511628211ULL;
                hsh ^= (u64)ventanas * 0x9E3779B97F4A7C15ULL; hsh *= 0xff51afd7ed558ccdULL; hsh ^= hsh >> 33;
                suma += hsh;
                prefijos(w.WC, ord, DPc);
                int cl = cad.clase(DPc, w.L);
                if (cl != 0) { sinCadena++; err.suma(ventTxt(w) + " C=" + dispTxt(w.WC, ord) + " clase=" + to_string(cl)); }
            };
            ExtLin el;
            if (!gen) {
                // filtro: toda disposicion del regimen, y el predicado directo con marcas que cubren X
                bool algun = false;
                for (int o = 0; o < 2; o++) {
                    int e1 = o ? h : p, e = o ? p : h;
                    el.limpia(w.WC.nb);
                    bool ok = true;
                    auto B = [&](int l) { return w.WC.bloqueDe[l]; };
                    ok &= el.antes(B(e1), B(r)); ok &= el.antes(B(r), B(e));
                    for (u32 m = w.pesadas; m; m &= m - 1) { int l = __builtin_ctz(m); ok &= el.antes(B(e1), B(l)); ok &= el.antes(B(l), B(e)); }
                    if (!ok) continue;
                    algun = true;
                    auto hoja = [&]() {
                        for (int l = 0; l < w.L; l++) pos[l] = el.posB[w.WC.bloqueDe[l]];
                        if (!enRegimen(w, pos)) { err.suma("regimen mal generado"); return; }
                        u32 f = rasgosAlfa(w, pos, true, X);
                        if (!f) return;
                        for (int i = 0; i < 5; i++) if ((f >> i) & 1) porRasgo[i + 1]++;
                        evalua(el.ord);
                    };
                    el.rec(0, 0, hoja);
                }
                if (!algun) ventRegVacio++;
            } else {
                vector<Asig> as = asignaciones(w, X);
                asigTot += (long)as.size();
                for (size_t i = 0; i < as.size(); i++) {
                    el.limpia(w.WC.nb);
                    for (int t = 0; t < as[i].nres; t++) el.antes(as[i].ra[t], as[i].rb[t]);
                    auto hoja = [&]() {
                        for (size_t i2 = 0; i2 < i; i2++) {       // se evalua una sola vez
                            bool vale = true;
                            for (int t = 0; t < as[i2].nres && vale; t++) if (el.posB[as[i2].ra[t]] >= el.posB[as[i2].rb[t]]) vale = false;
                            if (vale) return;
                        }
                        porRasgo[as[i].rasgo]++;
                        evalua(el.ord);
                    };
                    el.rec(0, 0, hoja);
                }
            }
            (void)antes;
        }
    });
    printf("final c=%d k=%d modo=%s mod=%d res=%d: ventanas=%ld (con Q={p,h} aparte: %ld; con regimen vacio: %ld) grupos=%ld evaluadas=%ld sin_cadena=%ld suma=%016llx\n",
           c, k, gen ? "gen" : "filtro", mod, res, ventanas, ventPH, ventRegVacio, grupos, evaluadas, sinCadena, (unsigned long long)suma);
    printf("   por rasgo (%s): F1=%ld F2=%ld F3=%ld F4=%ld F5=%ld   asignaciones=%ld   cpu=%.1f s\n",
           gen ? "primera asignacion" : "con repeticion", porRasgo[1], porRasgo[2], porRasgo[3], porRasgo[4], porRasgo[5], asigTot, seg());
    if (err.n) { printf("   ERRORES: %ld\n%s", err.n, err.ej.c_str()); return 1; }
    printf("   TODO BIEN\n");
    return 0;
}

// apret: 0 = todas las ventanas; 1 = solo apretadas (r = c-3); 2 = solo no apretadas.
static int modo_rec(int c, int k, int mod, int res, int apret = 0) {
    long ventanas = 0, ventPH = 0, disp = 0, conRasgo = 0, sinRasgo = 0, conCadena = 0, conCont = 0, soloAlfa = 0, soloBeta = 0, ambos = 0;
    Err eRC, eSC, eFalla;
    long idx = 0;
    Cadena cad;
    paresT(c, false, [&](int u, int v, int x, int y, int p, int h, int r, Palabra& WB, Palabra& WE) {
        if ((idx++ % mod) != res) return;
        if (apret == 1 && r != c - 3) return;
        if (apret == 2 && r == c - 3) return;
        bool fijada = false;
        u32 esp = (1u << u) | (1u << v) | (1u << x) | (1u << y) | (1u << p) | (1u << h) | (1u << r);
        for (int a = 0; a <= c - 3; a++) for (int b = a + 1; b <= c - 3; b++) {
            if (a == r || b == r) continue;
            u32 Qm = (1u << a) | (1u << b);
            u32 X = ((1u << (c - 2)) - 1) & ~esp & ~Qm;
            if (pc(X) != k) continue;
            if (a == p && b == h) { ventPH++; continue; }
            Vent w; armaVent(w, c, u, v, x, y, p, h, r, Parejas{{a, b}});
            w.WB = WB; w.WE = WE;
            ventanas++;
            if (!fijada) { cad.fija(WB, WE); fijada = true; }
            int pos[20], posR[20]; u32 DPc[24];
            ExtLin el;
            for (int o = 0; o < 2; o++) {
                int e1 = o ? h : p, e = o ? p : h;
                el.limpia(w.WC.nb);
                bool ok = true;
                auto B = [&](int l) { return w.WC.bloqueDe[l]; };
                ok &= el.antes(B(e1), B(r)); ok &= el.antes(B(r), B(e));
                for (u32 m = w.pesadas; m; m &= m - 1) { int l = __builtin_ctz(m); ok &= el.antes(B(e1), B(l)); ok &= el.antes(B(l), B(e)); }
                if (!ok) continue;
                auto hoja = [&]() {
                    int nb = w.WC.nb;
                    for (int l = 0; l < w.L; l++) { pos[l] = el.posB[w.WC.bloqueDe[l]]; posR[l] = nb - 1 - pos[l]; }
                    disp++;
                    u32 fa = rasgosAlfa(w, pos, false, 0), fb = rasgosAlfa(w, posR, false, 0);
                    prefijos(w.WC, el.ord, DPc);
                    int cl = cad.clase(DPc, w.L);
                    bool rasgo = (fa | fb) != 0;
                    if (rasgo) { conRasgo++; if (fa && fb) ambos++; else if (fa) soloAlfa++; else soloBeta++; } else sinRasgo++;
                    if (cl == 0) conCadena++;
                    if (cl != 2) conCont++;
                    if (rasgo && cl != 0) eRC.suma(ventTxt(w) + " C=" + dispTxt(w.WC, el.ord) + " con rasgo, clase=" + to_string(cl));
                    if (!rasgo && cl != 2) eSC.suma(ventTxt(w) + " C=" + dispTxt(w.WC, el.ord) + " sin rasgo, clase=" + to_string(cl));
                    if (cl == 1) eFalla.suma(ventTxt(w) + " C=" + dispTxt(w.WC, el.ord) + " falla de dos pasos");
                };
                el.rec(0, 0, hoja);
            }
        }
    });
    if (apret) printf("[%s] ", apret == 1 ? "solo apretadas" : "solo no apretadas");
    printf("rec c=%d k=%d mod=%d res=%d: ventanas=%ld (Q={p,h} aparte: %ld) disposiciones=%ld con_rasgo=%ld sin_rasgo=%ld con_cadena=%ld con_continuacion=%ld\n",
           c, k, mod, res, ventanas, ventPH, disp, conRasgo, sinRasgo, conCadena, conCont);
    printf("   con rasgo: solo alfa=%ld solo beta=%ld los dos lados=%ld   cpu=%.1f s\n", soloAlfa, soloBeta, ambos, seg());
    int mal = 0;
    if (eRC.n) { printf("   ERROR con rasgo y sin cadena: %ld\n%s", eRC.n, eRC.ej.c_str()); mal = 1; }
    if (eSC.n) { printf("   ERROR sin rasgo y con continuacion: %ld\n%s", eSC.n, eSC.ej.c_str()); mal = 1; }
    if (eFalla.n) { printf("   ERROR fallas de dos pasos: %ld\n%s", eFalla.n, eFalla.ej.c_str()); mal = 1; }
    if (!mal) printf("   TODO BIEN\n");
    return mal;
}

// Comprueba, en una continuacion B del caso alfa, los datos del Lema de cuentas y sus salidas.
// Devuelve 0 si todo vale; si no, un codigo de error.
static int controlCuentas(const Vent& w, const int* ordC, const int* posC, const int* ob, int j, u32 fa, long* salidas) {
    int e1 = posC[w.p] < posC[w.h] ? w.p : w.h;
    int e = (e1 == w.p) ? w.h : w.p;
    if (fa & 1) return 0;                                  // F1 vale: el lema no se usa
    // lista de letras de C y de B por lugar
    int Cl[20], Bl[20]; bool Cini[20], Bini[20]; int nc = 0, nbq = 0;
    for (int k = 0; k < w.WC.nb; k++) { u32 b = w.WC.blk[ordC[k]]; bool par = pc(b) == 2; bool pri = true;
        for (u32 m = b; m; m &= m - 1) { Cl[nc] = __builtin_ctz(m); Cini[nc] = par && pri; pri = false; nc++; } }
    for (int k = 0; k < w.WB.nb; k++) { u32 b = w.WB.blk[ob[k]]; bool par = pc(b) == 2; bool pri = true;
        for (u32 m = b; m; m &= m - 1) { Bl[nbq] = __builtin_ctz(m); Bini[nbq] = par && pri; pri = false; nbq++; } }
    // Q = pareja de C en los lugares j y j+1
    if (!Cini[j - 1]) return 10;
    int qa = Cl[j - 1];
    bool salto = posC[qa] > posC[w.r];
    DatosCuentas d; d.n = j - 1; d.e1 = e1; d.e = e; d.T = w.r; d.Bj = false; d.Bextra = -1;
    if (j < 2) return 11;                                  // la nota afirma j >= 2
    for (int i = 0; i < j - 1; i++) { d.Cl[i] = Cl[i]; d.Cini[i] = Cini[i]; d.Bl[i] = Bl[i]; d.Bini[i] = Bini[i]; }
    int z1 = -1;
    if (salto) {
        // z1: letra pesada de Y fuera de C_{j-1}. El cambio de letra: r en el lugar de z1.
        bool rEnC = false; for (int i = 0; i < j - 1; i++) if (Cl[i] == w.r) rEnC = true;
        if (!rEnC) return 12;
        for (int i = 0; i < j - 1; i++) if (Bl[i] > w.r) { bool enC = false; for (int t = 0; t < j - 1; t++) if (Cl[t] == Bl[i]) enC = true; if (!enC) { z1 = Bl[i]; d.Bl[i] = w.r; break; } }
        if (z1 < 0) return 13;                             // la nota afirma que z1 existe
        if (posC[z1] < posC[qa]) return 14;                // en Q o posterior a Q
    }
    // hipotesis del lema
    int I = -1; for (int i = 0; i < j - 1; i++) if (d.Cl[i] == e1) I = i;
    if (I < 0) return 15;                                  // e' en C_{j-1}
    for (int i = 0; i <= I; i++) if (d.Cini[i]) return 16; // todo bloque hasta e' es suelto
    for (int i = 0; i < j - 1; i++) if (d.Cl[i] == e) return 17;   // e fuera de C_{j-1}
    for (int i = 0; i < j - 1; i++) if (d.Bini[i]) { int a = d.Bl[i], b = d.Bl[i + 1]; if (!((a == e1 && b == e) || (a == e && b == e1))) return 18; if (i + 1 >= j - 1) return 19; }
    if (!(d.T > e && d.T > e1)) return 20;
    if (!sirveHastaT(d)) return 21;                        // servir hasta T
    int s = salidasCuentas(d);
    if (s <= 0) return 22;                                 // el lema: alguna salida
    for (int i = 0; i < 5; i++) if ((s >> i) & 1) salidas[i]++;
    // de cada salida al rasgo que dice la nota
    if ((s & 1) && !(fa & 2)) return 23;                   // (A) da F2
    if ((s & 2) && !(fa & 4)) return 24;                   // (B) da F3
    if ((s & 4) && !(fa & 8)) return 25;                   // (C) da F4
    if ((s & 8) && !(fa & 16)) return 26;                  // (D) da F5
    if ((s & 16) && !(fa & 2)) return 27;                  // (E) da F2
    return 0;
}

static int modo_nofinal(int c, int minPar, int maxPar, bool rpar, bool sink2, bool cont, int mod, int res) {
    long ventanas = 0, disp = 0, fuera = 0, dentro = 0, conRasgo = 0, sinRasgo = 0, conCadena = 0, conCont = 0, fallas = 0;
    long continuaciones = 0, casoA = 0, casoB = 0, casoG = 0, usosCuentas = 0;
    long salidas[5] = {0};
    Err e1, e2a, e2b, e3, eRig, eLemA, eLemB, eCu;
    long idx = 0;
    Cadena cad;
    paresT(c, sink2, [&](int u, int v, int x, int y, int p, int h, int r, Palabra& WB, Palabra& WE) {
        if ((idx++ % mod) != res) return;
        cad.fija(WB, WE);
        u32 letras = ((1u << (c - 2)) - 1);
        vector<Parejas> ms = emparejamientos(rpar ? letras : (letras & ~(1u << r)), minPar, maxPar);
        for (auto& p2 : ms) {
            if (rpar) { bool rp = false; for (auto& q : p2) if (q.first == r || q.second == r) rp = true; if (!rp) continue; }
            Vent w; armaVent(w, c, u, v, x, y, p, h, r, p2);
            w.WB = WB; w.WE = WE;
            ventanas++;
            int pos[20], posR[20]; u32 DPc[24];
            ExtLin el; el.limpia(w.WC.nb);
            auto hoja = [&]() {
                int nb = w.WC.nb;
                for (int l = 0; l < w.L; l++) { pos[l] = el.posB[w.WC.bloqueDe[l]]; posR[l] = nb - 1 - pos[l]; }
                disp++;
                prefijos(w.WC, el.ord, DPc);
                int cl = cad.clase(DPc, w.L);
                if (cl == 0) conCadena++;
                if (cl != 2) conCont++;
                if (cl == 1) { fallas++; e3.suma(ventTxt(w) + " C=" + dispTxt(w.WC, el.ord) + " falla de dos pasos"); }
                if (!enRegimen(w, pos)) {
                    fuera++;
                    if (cl != 0) e1.suma(ventTxt(w) + " C=" + dispTxt(w.WC, el.ord) + " fuera del regimen, clase=" + to_string(cl));
                    return;
                }
                dentro++;
                u32 fa = rasgosAlfa(w, pos, false, 0), fb = rasgosAlfa(w, posR, false, 0);
                bool rasgo = (fa | fb) != 0;
                if (rasgo) conRasgo++; else sinRasgo++;
                if (rasgo && cl != 0) e2a.suma(ventTxt(w) + " C=" + dispTxt(w.WC, el.ord) + " con rasgo, clase=" + to_string(cl));
                if (!rasgo && cl != 2) e2b.suma(ventTxt(w) + " C=" + dispTxt(w.WC, el.ord) + " sin rasgo, clase=" + to_string(cl));
                if (cont && cl != 2) {
                    int ob[20];
                    // cad.cb quedo preparado con C
                    cad.cb.recorre(0, 0, 0, ob, [&](const int* obb) {
                        continuaciones++;
                        int antes = 0, j = -1;
                        for (int t = 0; t < WB.nb; t++) { u32 b = WB.blk[obb[t]]; if ((b >> r) & 1) { j = antes + 1; break; } antes += pc(b); }
                        // rigidez: pareja de C en los lugares j y j+1 (alfa) o j-1 y j (beta)
                        bool pj1 = (j - 1 >= 0) && DPc[j - 1] != NADA;     // j-1 es tamano de prefijo de C
                        bool pj = (j <= w.L) && DPc[j] != NADA;            // j es tamano de prefijo de C
                        bool alfa = pj1 && !pj;
                        bool beta = !pj1;
                        if (alfa) {
                            casoA++;
                            if (!fa) eLemA.suma(ventTxt(w) + " C=" + dispTxt(w.WC, el.ord) + " B=" + dispTxt(WB, obb) + " caso alfa sin rasgo alfa");
                            else if (!rpar && !sink2) {
                                int cod = controlCuentas(w, el.ord, pos, obb, j, fa, salidas);
                                if (!(fa & 1)) usosCuentas++;
                                if (cod) eCu.suma(ventTxt(w) + " C=" + dispTxt(w.WC, el.ord) + " B=" + dispTxt(WB, obb) + " codigo " + to_string(cod));
                            }
                        } else if (beta) {
                            casoB++;
                            if (!fb) eLemB.suma(ventTxt(w) + " C=" + dispTxt(w.WC, el.ord) + " B=" + dispTxt(WB, obb) + " caso beta sin rasgo beta");
                        } else {
                            casoG++;
                            eRig.suma(ventTxt(w) + " C=" + dispTxt(w.WC, el.ord) + " B=" + dispTxt(WB, obb) + " sin pareja en j ni en j-1");
                        }
                        return false;
                    });
                }
            };
            el.rec(0, 0, hoja);
        }
    });
    printf("nofinal c=%d parejas=%d..%d%s%s%s mod=%d res=%d: ventanas=%ld disposiciones=%ld fuera_del_regimen=%ld en_el_regimen=%ld con_rasgo=%ld sin_rasgo=%ld con_cadena=%ld con_continuacion=%ld fallas=%ld\n",
           c, minPar, maxPar, rpar ? " [r emparejada]" : "", sink2 ? " [sin K2]" : "", cont ? " [continuaciones]" : "", mod, res,
           ventanas, disp, fuera, dentro, conRasgo, sinRasgo, conCadena, conCont, fallas);
    if (cont) printf("   continuaciones en el regimen=%ld caso alfa=%ld caso beta=%ld sin pareja=%ld; usos del Lema de cuentas=%ld; salidas A=%ld B=%ld C=%ld D=%ld E=%ld\n",
                     continuaciones, casoA, casoB, casoG, usosCuentas, salidas[0], salidas[1], salidas[2], salidas[3], salidas[4]);
    printf("   cpu=%.1f s\n", seg());
    int mal = 0;
    auto dice = [&](Err& e, const char* nombre) { if (e.n) { printf("   VIOLACION %s: %ld\n%s", nombre, e.n, e.ej.c_str()); mal = 1; } };
    dice(e1, "punto 1 (fuera del regimen sin cadena)");
    dice(e2a, "punto 2 (rasgo sin cadena)");
    dice(e2b, "punto 2 (sin rasgo y con continuacion)");
    dice(e3, "punto 3 (falla de dos pasos)");
    dice(eRig, "rigidez");
    dice(eLemA, "Lema de los rasgos, caso alfa");
    dice(eLemB, "Lema de los rasgos, caso beta");
    dice(eCu, "datos o salidas del Lema de cuentas");
    if (!mal) printf("   TODO BIEN\n");
    return mal;
}

// ---------- rasgos debilitados (tarea D): se quita o se afloja una condicion por vez ----------
// var: 1 = F2 con salto pide una sola letra (la pareja apta con salto alcanza: "rasgo mas simple")
//      2 = toda pareja posterior a r es apta, sin letra pesada, con las marcas del caso normal
//      3 = F2 admite omega = r
//      4 = F2 admite omega = e
//      5 = F2 no pide omega > e'
//      6 = F3 no pide z < e
//      7 = F4 pide solo z > e' (no z < e)
//      8 = F5 no pide w anterior a z
//      9 = F5 no pide z < e
//     10 = F3 admite z anterior a e' (no "entre e' y Q")
//     11 = F4 no pide e' < e (pide solo z anterior a e', entre las dos letras en peso)
//     12 = la letra pesada del salto puede ser anterior a Q (posterior a r)
static u32 rasgosVar(const Vent& w, const int* pos, int var) {
    int e1 = pos[w.p] < pos[w.h] ? w.p : w.h;
    int e = (e1 == w.p) ? w.h : w.p;
    int pr = pos[w.r], pe1 = pos[e1];
    u32 res = 0;
    for (int q = 0; q < w.npar; q++) {
        int pq = pos[w.pa[q]];
        if (pq == pr) continue;
        bool normal = pq < pr;
        bool salto = false;
        if (!normal) {
            u32 z1s = 0;
            for (u32 m = w.pesadas; m; m &= m - 1) { int l = __builtin_ctz(m); if (pos[l] >= pq || (var == 12 && pos[l] > pr)) z1s |= 1u << l; }
            if (!z1s) { if (var != 2) continue; }
            else salto = true;
        }
        if (normal && pq <= pe1) res |= 1;
        if (pq > pe1) {
            int cuenta = 0;
            for (int l = 0; l < w.L; l++) if (pos[l] >= pq) {
                bool ok = (l > e1 || var == 5) && (l != w.r || var == 3) && (l != e || var == 4);
                if (ok) cuenta++;
            }
            int pide = (salto && var != 1) ? 2 : 1;
            if (cuenta >= pide) res |= 2;
        }
        for (int z = 0; z < w.L; z++) {
            if (z == e1 || z == e) continue;
            bool lugar = (pos[z] > pe1 && pos[z] < pq) || (var == 10 && pos[z] < pe1);
            if (lugar && (z < e || var == 6)) res |= 4;
        }
        if (e1 < e) { for (int z = e1 + 1; z < w.L; z++) if (z != e && pos[z] < pe1 && (z < e || var == 7)) res |= 8; }
        else if (var == 11) { for (int z = e + 1; z < e1; z++) if (pos[z] < pe1) res |= 8; }
        if (e < e1) for (int wl = e + 1; wl < e1; wl++) if (pos[wl] < pe1) for (int z = 0; z < w.L; z++) {
            if (z == e || z == e1 || z == wl) continue;
            if (!(z < e || var == 9)) continue;
            if (!(pos[z] < pe1)) continue;
            if (pos[z] > pos[wl] || (var == 8 && pos[z] != pos[wl])) res |= 16;
        }
    }
    return res;
}

static int modo_debil(int c, int minPar, int maxPar) {
    const int NV = 13;
    const char* nombre[NV] = {"definicion de la nota", "F2 con salto con una sola letra (la pareja apta con salto alcanza)", "pareja posterior a r apta sin letra pesada",
        "F2 admite omega = r", "F2 admite omega = e", "F2 sin omega > e'", "F3 sin z < e", "F4 sin z < e", "F5 sin el orden de w y z", "F5 sin z < e",
        "F3 con z anterior a e'", "F4 sin e' < e", "salto con la letra pesada anterior a Q"};
    long conVar[NV] = {0}, sinCadena[NV] = {0}, sinCadenaFinal[NV] = {0}, distinto[NV] = {0};
    string ej[NV];
    long disp = 0, dentro = 0, control = 0;
    Cadena cad;
    paresT(c, false, [&](int u, int v, int x, int y, int p, int h, int r, Palabra& WB, Palabra& WE) {
        cad.fija(WB, WE);
        u32 letras = ((1u << (c - 2)) - 1);
        vector<Parejas> ms = emparejamientos(letras & ~(1u << r), minPar, maxPar);
        for (auto& p2 : ms) {
            Vent w; armaVent(w, c, u, v, x, y, p, h, r, p2);
            w.WB = WB; w.WE = WE;
            u32 cub = 0; for (auto& q : p2) cub |= (1u << q.first) | (1u << q.second);
            bool esFinal = (p2.size() == 1) && ((letras & ~w.esp & ~cub) == 0);
            int pos[20], posR[20]; u32 DPc[24];
            ExtLin el; el.limpia(w.WC.nb);
            auto hoja = [&]() {
                int nb = w.WC.nb;
                for (int l = 0; l < w.L; l++) { pos[l] = el.posB[w.WC.bloqueDe[l]]; posR[l] = nb - 1 - pos[l]; }
                disp++;
                if (!enRegimen(w, pos)) return;
                dentro++;
                prefijos(w.WC, el.ord, DPc);
                int cl = cad.clase(DPc, w.L);
                u32 base = rasgosAlfa(w, pos, false, 0) | rasgosAlfa(w, posR, false, 0);
                for (int var = 0; var < NV; var++) {
                    u32 f = rasgosVar(w, pos, var) | rasgosVar(w, posR, var);
                    if (var == 0 && (f != 0) != (base != 0)) control++;
                    if (!f) continue;
                    conVar[var]++;
                    if (!base) distinto[var]++;
                    if (cl != 0) { sinCadena[var]++; if (esFinal) sinCadenaFinal[var]++; if (ej[var].empty()) ej[var] = ventTxt(w) + " C=" + dispTxt(w.WC, el.ord); }
                }
            };
            el.rec(0, 0, hoja);
        }
    });
    printf("debil c=%d parejas=%d..%d: disposiciones=%ld en_el_regimen=%ld (desacuerdos de la variante 0 con el predicado directo: %ld)   cpu=%.1f s\n", c, minPar, maxPar, disp, dentro, control, seg());
    for (int var = 0; var < NV; var++) {
        printf("   variante %2d [%s]: con el rasgo=%ld, fuera de la definicion=%ld, sin cadena=%ld (en casos finales: %ld)\n", var, nombre[var], conVar[var], distinto[var], sinCadena[var], sinCadenaFinal[var]);
        if (!ej[var].empty()) printf("        ejemplo sin cadena: %s\n", ej[var].c_str());
    }
    return control ? 1 : 0;
}

// Ventanas de tipo T al azar, con c grande: W_{c-2} con 0 a 4 parejas y r suelta. Comprueba los tres puntos del teorema.
// La mitad de las disposiciones se sortea dentro del regimen.
static int modo_azar(int c, long muestras, unsigned long long semilla) {
    mt19937_64 rng(semilla);
    long disp = 0, fuera = 0, dentro = 0, conRasgo = 0, sinRasgo = 0, conCadena = 0, conCont = 0, fallas = 0, conSalto = 0, ventanas = 0;
    Err e1, e2a, e2b, e3;
    Cadena cad;
    int L = c - 2;
    for (long it = 0; it < muestras; ) {
        // r al azar entre 5 y c-3: la cantidad de letras pesadas queda pareja. Las otras cinco, debajo de r.
        int r = 5 + (int)(rng() % (unsigned)(L - 5));
        vector<int> ls(r); for (int i = 0; i < r; i++) ls[i] = i;
        shuffle(ls.begin(), ls.end(), rng);
        vector<int> s5(ls.begin(), ls.begin() + 5); sort(s5.begin(), s5.end());
        int u = s5[0], v = s5[1], x = s5[2], y = s5[3], h = s5[4];
        int p = (int)(rng() % (unsigned)h);
        if (p == x && h == y) continue;
        Palabra WB(c - 1, Parejas{{p, h}, {r, c - 2}}), WE(c, Parejas{{u, v}, {x, y}});
        cad.fija(WB, WE);
        // W_{c-2}: 0 a 4 parejas al azar, r suelta
        int np = (int)(rng() % 5);
        vector<int> otras; for (int i = 0; i < L; i++) if (i != r) otras.push_back(i);
        shuffle(otras.begin(), otras.end(), rng);
        Parejas p2; for (int i = 0; i < np && 2 * i + 1 < (int)otras.size(); i++) p2.push_back({otras[2 * i], otras[2 * i + 1]});
        Vent w; armaVent(w, c, u, v, x, y, p, h, r, p2);
        w.WB = WB; w.WE = WE;
        ventanas++;
        int nb = w.WC.nb;
        vector<int> ord(nb); int pos[20], posR[20]; u32 DPc[24];
        for (int rep = 0; rep < 24 && it < muestras; rep++) {
            for (int i = 0; i < nb; i++) ord[i] = i;
            shuffle(ord.begin(), ord.end(), rng);
            bool quiereRegimen = (rep % 2 == 0);
            bool ok = false;
            for (int intento = 0; intento < 400; intento++) {
                for (int i = 0; i < nb; i++) for (u32 m = w.WC.blk[ord[i]]; m; m &= m - 1) pos[__builtin_ctz(m)] = i;
                if (enRegimen(w, pos) == quiereRegimen) { ok = true; break; }
                shuffle(ord.begin(), ord.end(), rng);
            }
            if (!ok) continue;
            for (int l = 0; l < L; l++) posR[l] = nb - 1 - pos[l];
            it++; disp++;
            prefijos(w.WC, ord.data(), DPc);
            int cl = cad.clase(DPc, L);
            if (cl == 0) conCadena++;
            if (cl != 2) conCont++;
            if (cl == 1) { fallas++; e3.suma(ventTxt(w) + " C=" + dispTxt(w.WC, ord.data()) + " falla de dos pasos"); }
            if (!enRegimen(w, pos)) { fuera++; if (cl != 0) e1.suma(ventTxt(w) + " C=" + dispTxt(w.WC, ord.data()) + " fuera del regimen, clase=" + to_string(cl)); continue; }
            dentro++;
            u32 fa = rasgosAlfa(w, pos, false, 0), fb = rasgosAlfa(w, posR, false, 0);
            bool rasgo = (fa | fb) != 0;
            if (rasgo) conRasgo++; else sinRasgo++;
            if (rasgo && w.pesadas) conSalto++;
            if (rasgo && cl != 0) e2a.suma(ventTxt(w) + " C=" + dispTxt(w.WC, ord.data()) + " con rasgo, clase=" + to_string(cl));
            if (!rasgo && cl != 2) e2b.suma(ventTxt(w) + " C=" + dispTxt(w.WC, ord.data()) + " sin rasgo, clase=" + to_string(cl));
        }
    }
    printf("azar c=%d semilla=%llu: ventanas=%ld disposiciones=%ld fuera_del_regimen=%ld en_el_regimen=%ld con_rasgo=%ld (en ventanas no apretadas: %ld) sin_rasgo=%ld con_cadena=%ld con_continuacion=%ld fallas=%ld   cpu=%.1f s\n",
           c, semilla, ventanas, disp, fuera, dentro, conRasgo, conSalto, sinRasgo, conCadena, conCont, fallas, seg());
    int mal = 0;
    auto dice = [&](Err& e, const char* nombre) { if (e.n) { printf("   VIOLACION %s: %ld\n%s", nombre, e.n, e.ej.c_str()); mal = 1; } };
    dice(e1, "punto 1 (fuera del regimen sin cadena)");
    dice(e2a, "punto 2 (rasgo sin cadena)");
    dice(e2b, "punto 2 (sin rasgo y con continuacion)");
    dice(e3, "punto 3 (falla de dos pasos)");
    if (!mal) printf("   TODO BIEN\n");
    return mal;
}

// Esqueletos con (K1) y (K2): control del nucleo contra la tabla de CRITERIO_DEL_ESQUELETO §3.
static int modo_esq(int c) {
    int n = c - 2;
    long vent = 0, tT = 0, tL = 0, tF = 0, tO = 0, cerr[4] = {0}, conCont[4] = {0}, disps = 0;
    Cadena cad;
    for (int y = 3; y <= c - 4; y++) for (int x = 2; x < y; x++) for (int v = 1; v < x; v++) for (int u = 0; u < v; u++) {
        u32 cima = (1u << u) | (1u << v) | (1u << x) | (1u << y);
        vector<Parejas> ms = emparejamientos((1u << (c - 1)) - 1, 2, 2);
        for (auto& p1 : ms) {
            bool k2 = true; u32 esp = cima;
            for (auto& q : p1) { if (max(q.first, q.second) <= y) k2 = false; esp |= (1u << q.first) | (1u << q.second); }
            if (!k2) continue;
            esp &= ~(1u << n);
            if (esp != (1u << (c - 2)) - 1) continue;                 // toda letra de 0 a c-3 es especial
            // tipo
            int tipo = 3;   // 0 T, 1 L, 2 F, 3 otro
            int idxn = -1, comp = -1;
            for (int t = 0; t < 2; t++) { if (p1[t].first == n) { idxn = t; comp = p1[t].second; } if (p1[t].second == n) { idxn = t; comp = p1[t].first; } }
            if (idxn >= 0) {
                auto otra = p1[1 - idxn];
                bool masPesada = true;
                for (int z = 0; z <= c - 3; z++) if (((esp >> z) & 1) && z > comp) masPesada = false;
                int o0 = min(otra.first, otra.second), o1 = max(otra.first, otra.second);
                if (masPesada) tipo = 0;
                else if ((comp == v && o0 == u && o1 > y) || (comp == u && o0 == v && o1 > y)) tipo = 2;
            } else {
                for (int t = 0; t < 2; t++) { auto A = p1[t], Bq = p1[1 - t]; if (min(A.first, A.second) > max(Bq.first, Bq.second)) tipo = 1; }
            }
            vent++; (tipo == 0 ? tT : tipo == 1 ? tL : tipo == 2 ? tF : tO)++;
            Palabra WC(c - 2, Parejas{}), WB(c - 1, p1), WE(c, Parejas{{u, v}, {x, y}});
            cad.fija(WB, WE);
            vector<int> ord(WC.nb); for (int i = 0; i < WC.nb; i++) ord[i] = i;
            u32 DPc[24];
            do {
                disps++;
                prefijos(WC, ord.data(), DPc);
                int cl = cad.clase(DPc, WC.m);
                if (cl != 0) { cerr[tipo]++; if (cl == 1) conCont[tipo]++; }
            } while (next_permutation(ord.begin(), ord.end()));
        }
    }
    printf("esq c=%d: ventanas=%ld tipoT=%ld tipoL=%ld tipoF=%ld otro=%ld disposiciones=%ld\n", c, vent, tT, tL, tF, tO, disps);
    printf("   cerradas: T=%ld L=%ld F=%ld otro=%ld ; de ellas con continuacion (fallas): T=%ld L=%ld F=%ld otro=%ld   cpu=%.1f s\n",
           cerr[0], cerr[1], cerr[2], cerr[3], conCont[0], conCont[1], conCont[2], conCont[3], seg());
    return 0;
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "uso: ver el encabezado\n"); return 2; }
    string m = argv[1];
    if (m == "final") {
        int c = atoi(argv[2]), k = atoi(argv[3]);
        bool gen = argc > 4 && string(argv[4]) == "gen";
        int mod = argc > 6 ? atoi(argv[5]) : 1, res = argc > 6 ? atoi(argv[6]) : 0;
        return modo_final(c, k, gen, mod, res);
    }
    if (m == "rec") {
        int c = atoi(argv[2]), k = atoi(argv[3]);
        int apret = 0;
        if (argc > 4 && string(argv[argc - 1]) == "a") { apret = 1; argc--; }
        else if (argc > 4 && string(argv[argc - 1]) == "n") { apret = 2; argc--; }
        int mod = argc > 5 ? atoi(argv[4]) : 1, res = argc > 5 ? atoi(argv[5]) : 0;
        return modo_rec(c, k, mod, res, apret);
    }
    if (m == "nofinal") {
        int c = atoi(argv[2]), a = atoi(argv[3]), b = atoi(argv[4]);
        bool rpar = false, sink2 = false, cont = false; int mod = 1, res = 0;
        for (int i = 5; i < argc; i++) {
            string s = argv[i];
            if (s == "rpar") rpar = true; else if (s == "sink2") sink2 = true; else if (s == "cont") cont = true;
            else { mod = atoi(argv[i]); res = atoi(argv[i + 1]); i++; }
        }
        return modo_nofinal(c, a, b, rpar, sink2, cont, mod, res);
    }
    if (m == "esq") return modo_esq(atoi(argv[2]));
    if (m == "debil") return modo_debil(atoi(argv[2]), atoi(argv[3]), atoi(argv[4]));
    if (m == "azar") return modo_azar(atoi(argv[2]), atol(argv[3]), argc > 4 ? strtoull(argv[4], nullptr, 10) : 1ULL);
    return 2;
}
