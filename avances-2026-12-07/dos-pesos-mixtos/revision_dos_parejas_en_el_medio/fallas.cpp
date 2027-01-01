// fallas.cpp
// Busqueda directa de las fallas de dos pasos con palabras abstractas.
// No usa lemas. Recorre toda palabra W_{c-1}, toda palabra W_c con kc parejas,
// toda palabra W_{c-2} y toda disposicion C suya.
// Una falla es una terna (C, W_{c-1}, W_c): C tiene continuacion en W_{c-1}
// y ninguna continuacion suya tiene continuacion en W_c.
//
// Uso: fallas c [kc] [mod res] [salida]
//   kc: parejas de W_c (2 por defecto).
//   mod res: reparte las palabras W_{c-1} entre procesos.
//   salida: archivo donde escribir las fallas (solo con kc = 2).
#include "formas.hpp"
#include <map>
#include <set>

static std::vector<uint8_t> buf(1 << MAXB), fin(1 << MAXB), buf2(1 << MAXB), fin2(1 << MAXB);

// Quita la letra z de una mascara y baja los rotulos mayores.
static inline Mask quitar(Mask X, int z) {
    Mask bajo = X & (bit(z) - 1);
    Mask alto = (X >> (z + 1)) << z;
    return bajo | alto;
}

static Palabra quitar_pal(const Palabra& W, int z) {
    Palabra R; R.m = W.m - 1;
    for (auto& p : W.par) {
        int a = p.first, b = p.second;
        R.par.push_back({a > z ? a - 1 : a, b > z ? b - 1 : b});
    }
    return R;
}

// Compatibles: las ternas de las tres palabras comparten de a dos a lo sumo un punto.
static bool compatibles(const Palabra& W2, const Palabra& W1, const Palabra& W0, int c) {
    std::vector<Mask> t;
    for (auto& p : W2.par) t.push_back(bit(p.first) | bit(p.second) | bit(c - 2));
    for (auto& p : W1.par) t.push_back(bit(p.first) | bit(p.second) | bit(c - 1));
    for (auto& p : W0.par) t.push_back(bit(p.first) | bit(p.second) | bit(c));
    for (size_t i = 0; i < t.size(); i++)
        for (size_t j = i + 1; j < t.size(); j++)
            if (pc(t[i] & t[j]) > 1) return false;
    return true;
}

static std::string hexpar(const std::vector<std::pair<int, int>>& par) {
    std::vector<std::string> v;
    for (auto p : par) {
        if (p.first > p.second) std::swap(p.first, p.second);
        char s[8]; snprintf(s, sizeof s, "%x%x", p.first, p.second);
        v.push_back(s);
    }
    std::sort(v.begin(), v.end());
    std::string r;
    for (auto& s : v) r += " " + s;
    return r;
}

struct Stats {
    long long fallas = 0, sistemas = 0, sinH = 0;
    long long par_abajo_no_uv = 0, par_abajo_uv = 0;
    long long reducidas = 0, sin_genericas = 0, todas_borrables = 0;
    long long borrados = 0, borrados_falla = 0, borrados_sin_cont = 0, lemaD_malo = 0;
    long long criterio_malo = 0, criterio_casos = 0;
    long long tb1_malo = 0, tb2_malo = 0, tb3_malo = 0, conts = 0;
    std::map<int, long long> por_parejas_medio;
    std::set<std::string> ternas_de_palabras;
};

int main(int argc, char** argv) {
    int c = argc > 1 ? atoi(argv[1]) : 7;
    int kc = argc > 2 ? atoi(argv[2]) : 2;
    int mod = argc > 3 ? atoi(argv[3]) : 1;
    int res = argc > 4 ? atoi(argv[4]) : 0;
    FILE* out = argc > 5 ? fopen(argv[5], "w") : nullptr;
    int g = c - 1, n = c - 2;

    auto W1s = emparejamientos(c - 1, 0, 99);
    auto W0s = emparejamientos(c, kc, kc);
    auto W2s = emparejamientos(c - 2, 0, 99);
    int nc = (int)W0s.size();
    int nw = (nc + 63) / 64;

    // Palabras W_c preparadas.
    std::vector<PalE> E0(nc);
    std::vector<Palabra> P0(nc);
    for (int i = 0; i < nc; i++) {
        P0[i].m = c; P0[i].par = W0s[i];
        E0[i].prepara(P0[i].bloques(), g);
    }
    // Disposiciones C: una lista por palabra W_{c-2}.
    struct DispC { int w2; std::vector<Mask> bl; Pref pf; };
    std::vector<DispC> Cs;
    std::vector<Palabra> P2(W2s.size());
    for (size_t i = 0; i < W2s.size(); i++) {
        P2[i].m = c - 2; P2[i].par = W2s[i];
        std::vector<Mask> bl = P2[i].bloques();
        int nb = (int)bl.size();
        std::vector<int> perm(nb);
        for (int k = 0; k < nb; k++) perm[k] = k;
        do {
            DispC d; d.w2 = (int)i;
            for (int k = 0; k < nb; k++) d.bl.push_back(bl[perm[k]]);
            prefijos(d.bl.data(), nb, c - 2, d.pf);
            Cs.push_back(d);
        } while (std::next_permutation(perm.begin(), perm.end()));
    }

    Stats st;
    long long casos = 0, casos_H = 0;   // (C con continuacion, W_{c-1}, W_c)
    static const int fact[13] = {1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880, 3628800, 39916800, 479001600};

    for (size_t i1 = 0; i1 < W1s.size(); i1++) {
        if ((int)(i1 % mod) != res) continue;
        Palabra W1; W1.m = c - 1; W1.par = W1s[i1];
        std::vector<Mask> b1 = W1.bloques();
        int nb1 = (int)b1.size();
        int np = fact[nb1];
        PalE E1; E1.prepara(b1, n);
        // Tabla de muertas: una fila por disposicion de W_{c-1}, un bit por cima.
        std::vector<uint64_t> dead((size_t)np * nw, 0);
        std::vector<uint64_t> Hmask(nw, 0);
        int ncH = 0;
        for (int i = 0; i < nc; i++) {
            // (H) se define con dos parejas. Con tres, tomamos la pareja de la letra mas pesada.
            int ymax = -1, xcomp = -1;
            for (auto& p : W0s[i]) {
                int hi = std::max(p.first, p.second), lo = std::min(p.first, p.second);
                if (hi > ymax) { ymax = hi; xcomp = lo; }
            }
            bool H = (ymax == g) ? W1.suelta(xcomp) : !W1.espareja(xcomp, ymax);
            if (H) { Hmask[i / 64] |= 1ull << (i % 64); ncH++; }
        }
        {
            int ord[MAXB];
            Mask D[MAXB];
            for (int r = 0; r < np; r++) {
                desrango(r, nb1, ord);
                for (int k = 0; k < nb1; k++) D[k] = b1[ord[k]];
                Pref pf; prefijos(D, nb1, c - 1, pf);
                for (int i = 0; i < nc; i++)
                    if (!viva(pf, E0[i], buf.data())) dead[(size_t)r * nw + i / 64] |= 1ull << (i % 64);
            }
        }
        std::vector<uint64_t> pend(nw);
        for (auto& dc : Cs) {
            if (!tabla_fin2(dc.pf, E1, buf.data(), fin.data())) continue;
            casos += nc; casos_H += ncH;
            for (int k = 0; k < nw; k++) pend[k] = ~0ull;
            if (nc % 64) pend[nw - 1] = (1ull << (nc % 64)) - 1;
            int ord[MAXB];
            auto f = [&](const int* o) {
                int r = rango(o, nb1);
                bool queda = false;
                for (int k = 0; k < nw; k++) { pend[k] &= dead[(size_t)r * nw + k]; if (pend[k]) queda = true; }
                return queda;
            };
            rec_cont(dc.pf, E1, fin.data(), 0, 0, ord, f);
            for (int i = 0; i < nc; i++) {
                if (!(pend[i / 64] >> (i % 64) & 1)) continue;
                // Falla: (C, W1, cima i).
                bool H = Hmask[i / 64] >> (i % 64) & 1;
                st.fallas++;
                if (!H) st.sinH++;
                const Palabra& W2 = P2[dc.w2];
                bool sis = compatibles(W2, W1, P0[i], c);
                if (sis) st.sistemas++;
                st.por_parejas_medio[(int)W1.par.size()]++;
                st.ternas_de_palabras.insert(hexpar(W2.par) + " |" + hexpar(W1.par) + " |" + hexpar(P0[i].par));
                if (out) {
                    std::string s = "c=" + std::to_string(c) + " m1:" + hexpar(W2.par) + " | m2:" + hexpar(W1.par) + " | m3:" + hexpar(P0[i].par) + " | C (prefijos):";
                    Mask acc = 0;
                    for (Mask b : dc.bl) { acc |= b; char t[16]; snprintf(t, sizeof t, " %x", acc); s += t; }
                    fprintf(out, "%s%s%s\n", s.c_str(), sis ? "" : " #abstracta", H ? "" : " #sinH");
                }
                if (kc != 2) continue;
                Cima cm = cima_de(P0[i].par[0], P0[i].par[1]);
                // Pareja en W_{c-2}.
                bool uv = false, otra = false;
                for (auto& p : W2.par) {
                    if ((p.first == cm.u && p.second == cm.v) || (p.first == cm.v && p.second == cm.u)) uv = true;
                    else otra = true;
                }
                if (otra) st.par_abajo_no_uv++;
                else if (uv) st.par_abajo_uv++;
                // Teorema B, puntos 1, 2 y 3.
                if (W1.par.size() > 2) st.tb1_malo++;
                for (auto& p : W1.par) if (!(p.first > cm.y || p.second > cm.y)) { st.tb2_malo++; break; }
                bool dos_pesadas = W1.par.size() == 2 && con_pesada(b1[0], cm.y) && con_pesada(b1[1], cm.y);
                auto f3 = [&](const int* o) {
                    st.conts++;
                    Mask B[MAXB];
                    for (int k = 0; k < nb1; k++) B[k] = b1[o[k]];
                    if (dos_pesadas && cm.separadas) {
                        Vista w = vista(B, nb1, c - 1, cm);
                        if (!forma_N(w, c - 1).todo()) st.tb3_malo++;
                    }
                    return true;
                };
                rec_cont(dc.pf, E1, fin.data(), 0, 0, ord, f3);
                // Letras genericas y borrado. z <= c-3, suelta en las tres palabras.
                int ngen = 0, nborr = 0;
                for (int z = 0; z <= c - 3; z++) {
                    if (!W2.suelta(z) || !W1.suelta(z) || !P0[i].suelta(z)) continue;
                    ngen++;
                    // C sin z, en la ventana sin z.
                    std::vector<Mask> Cm;
                    for (Mask b : dc.bl) if (b != bit(z)) Cm.push_back(quitar(b, z));
                    Pref pfm; prefijos(Cm.data(), (int)Cm.size(), c - 3, pfm);
                    Palabra W1m = quitar_pal(W1, z), W0m = quitar_pal(P0[i], z);
                    std::vector<Mask> b1m = W1m.bloques();
                    PalE E1m; E1m.prepara(b1m, n - 1);
                    PalE E0m; E0m.prepara(W0m.bloques(), g - 1);
                    long long ncont = 0, nvivas = 0;
                    continuaciones(pfm, E1m, fin2.data(), [&](const int* o) {
                        ncont++;
                        Mask B[MAXB];
                        for (int k = 0; k < E1m.nb; k++) B[k] = b1m[o[k]];
                        Pref pb; prefijos(B, E1m.nb, c - 2, pb);
                        if (viva(pb, E0m, buf2.data())) nvivas++;
                        return true;
                    });
                    st.borrados++;
                    if (nvivas > 0) st.lemaD_malo++;
                    bool borrable = ncont > 0;
                    if (borrable) { nborr++; st.borrados_falla++; } else st.borrados_sin_cont++;
                    // Criterio del hilo: z es borrable si y solo si esta en un hilo
                    // de alguna continuacion de C.
                    Mask Q = 0;
                    for (Mask b : dc.bl) { if (b == bit(z)) break; Q |= b; }
                    bool hilo = false;
                    auto fh = [&](const int* o) {
                        Mask Qp = 0;
                        for (int k = 0; k < nb1; k++) { if (b1[o[k]] == bit(z)) break; Qp |= b1[o[k]]; }
                        if (sirve(Qp, Q, n)) { hilo = true; return false; }
                        return true;
                    };
                    rec_cont(dc.pf, E1, fin.data(), 0, 0, ord, fh);
                    st.criterio_casos++;
                    if (hilo != borrable) st.criterio_malo++;
                }
                if (ngen == 0) st.sin_genericas++;
                if (nborr == 0) st.reducidas++;
                if (ngen > 0 && nborr == ngen) st.todas_borrables++;
            }
        }
    }
    if (out) fclose(out);
    printf("c = %d, parejas de W_c = %d, reparto %d de %d\n", c, kc, res, mod);
    printf("casos (C con continuacion, W_{c-1}, W_c): %lld; con (H): %lld\n", casos, casos_H);
    printf("fallas de dos pasos: %lld\n", st.fallas);
    printf("  sin (H): %lld\n", st.sinH);
    printf("  en sistemas de ternas (ventana compatible): %lld\n", st.sistemas);
    printf("  ternas de palabras con fallas: %zu\n", st.ternas_de_palabras.size());
    for (auto& kv : st.por_parejas_medio) printf("  con %d parejas en W_{c-1}: %lld\n", kv.first, kv.second);
    if (kc == 2) {
        printf("  con una pareja en W_{c-2} distinta de {u,v}: %lld\n", st.par_abajo_no_uv);
        printf("  con la sola pareja {u,v} en W_{c-2}: %lld\n", st.par_abajo_uv);
        printf("  Teorema B: fallan el punto 1, el 2 y el 3: %lld, %lld, %lld (continuaciones: %lld)\n", st.tb1_malo, st.tb2_malo, st.tb3_malo, st.conts);
        printf("  sin letras genericas: %lld; reducidas: %lld; con todas sus genericas borrables: %lld\n", st.sin_genericas, st.reducidas, st.todas_borrables);
        printf("  borrados de letras genericas: %lld; dan una falla: %lld; quedan sin continuacion: %lld\n", st.borrados, st.borrados_falla, st.borrados_sin_cont);
        printf("  Lema D: borrados con continuacion viva: %lld\n", st.lemaD_malo);
        printf("  criterio del hilo: %lld casos, %lld diferencias\n", st.criterio_casos, st.criterio_malo);
    }
    for (auto& s : st.ternas_de_palabras) printf("  palabras:%s\n", s.c_str());
    return 0;
}
