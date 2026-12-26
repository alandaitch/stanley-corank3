// once.cpp
// El dato de c = 11: fallas de dos pasos con una pareja en W_9.
// Para una terna de palabras (W_9, W_10, W_11) cuenta las fallas de dos pasos
// por busqueda directa: toda disposicion C de W_9, todas sus continuaciones.
// Con la opcion de tres pasos recorre toda palabra abstracta W_8 y toda
// disposicion D suya, y busca una cadena D -> C' -> B -> E.
// Uso:
//   once ternas        las tres ternas de palabras de la nota, con tres pasos
//   once ejemplo       el ejemplo C = [0 8] 1 3 5 6 7 2 4
//   once vecinas       toda palabra W_9 con una sola pareja, con las dos W_10 de la nota
//   once terna c m1 m2 m3 [tres]   una terna de palabras; parejas en hexadecimal, como "15 67"
//   once familia c     la familia F y la familia con el bloque [0 1], con c puntos
//   once cima c u v x y [mod res]   una cima; toda W_{c-1} con dos parejas; toda W_{c-2} con una pareja
//   once pares c lista [mod res]    pares (W_{c-1} | W_c) de una lista; toda W_{c-2} con alguna pareja
#include "formas.hpp"
#include <map>

typedef std::vector<std::pair<int, int>> Pares;
static std::vector<uint8_t> buf(1 << MAXB), fin(1 << MAXB), buf2(1 << MAXB), fin2(1 << MAXB);
static const int fact[13] = {1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880, 3628800, 39916800, 479001600};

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

struct Res {
    long long fallas = 0, con_cont = 0, sin_cont = 0, muertasB = 0;
    long long conts_de_fallas = 0, sin_forma = 0, no_rodeadas = 0;
    long long genericas = 0, borrables = 0, lemaD_malo = 0;
    long long reducidas = 0, con_borrable = 0, todas_borrables = 0, sin_genericas = 0;
    long long D_total = 0, D_con_cadena = 0;
};

static Res analiza(int c, const Pares& p2, const Pares& p1, const Pares& p0, bool tres, int listar) {
    Res R;
    int g = c - 1, n = c - 2;
    Palabra W2, W1, W0;
    W2.m = c - 2; W2.par = p2;
    W1.m = c - 1; W1.par = p1;
    W0.m = c; W0.par = p0;
    Cima cm = cima_de(p0[0], p0[1]);
    std::vector<Mask> b1 = W1.bloques(), b2 = W2.bloques();
    int nb1 = (int)b1.size(), nb2 = (int)b2.size();
    PalE E0; E0.prepara(W0.bloques(), g);
    PalE E1; E1.prepara(b1, n);
    // Tabla de vivas de W_{c-1}.
    std::vector<uint8_t> vivaB(fact[nb1]);
    {
        int ord[MAXB]; Mask B[MAXB];
        for (int r = 0; r < fact[nb1]; r++) {
            desrango(r, nb1, ord);
            for (int k = 0; k < nb1; k++) B[k] = b1[ord[k]];
            Pref pb; prefijos(B, nb1, c - 1, pb);
            vivaB[r] = viva(pb, E0, buf.data());
            if (!vivaB[r]) R.muertasB++;
        }
    }
    bool dos_pesadas = W1.par.size() == 2 && con_pesada(b1[0], cm.y) && con_pesada(b1[1], cm.y);
    // Toda disposicion C de W_{c-2}.
    std::vector<uint8_t> buena(fact[nb2], 0);
    {
        int ordc[MAXB]; Mask C[MAXB];
        for (int rc = 0; rc < fact[nb2]; rc++) {
            desrango(rc, nb2, ordc);
            for (int k = 0; k < nb2; k++) C[k] = b2[ordc[k]];
            Pref pfC; prefijos(C, nb2, c - 2, pfC);
            if (!tabla_fin2(pfC, E1, buf.data(), fin.data())) { R.sin_cont++; continue; }
            R.con_cont++;
            bool alguna_viva = false;
            int ord[MAXB];
            auto f = [&](const int* o) {
                if (vivaB[rango(o, nb1)]) { alguna_viva = true; return false; }
                return true;
            };
            rec_cont(pfC, E1, fin.data(), 0, 0, ord, f);
            if (alguna_viva) { buena[rc] = 1; continue; }
            R.fallas++;
            if (listar > 0) { listar--; printf("    falla: C = %s\n", texto(C, nb2).c_str()); }
            // continuaciones de la falla
            auto f2 = [&](const int* o) {
                R.conts_de_fallas++;
                Mask B[MAXB];
                for (int k = 0; k < nb1; k++) B[k] = b1[o[k]];
                Vista w = vista(B, nb1, c - 1, cm);
                if (!rodeada(w)) R.no_rodeadas++;
                if (dos_pesadas && !forma_N(w, c - 1).todo()) R.sin_forma++;
                return true;
            };
            rec_cont(pfC, E1, fin.data(), 0, 0, ord, f2);
            // letras genericas
            int ngen = 0, nborr = 0;
            for (int z = 0; z <= c - 3; z++) {
                if (!W2.suelta(z) || !W1.suelta(z) || !W0.suelta(z)) continue;
                R.genericas++; ngen++;
                std::vector<Mask> Cm;
                for (int k = 0; k < nb2; k++) if (C[k] != bit(z)) Cm.push_back(quitar(C[k], z));
                Pref pfm; prefijos(Cm.data(), (int)Cm.size(), c - 3, pfm);
                Palabra W1m = quitar_pal(W1, z), W0m = quitar_pal(W0, z);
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
                if (ncont > 0) { R.borrables++; nborr++; }
                if (nvivas > 0) R.lemaD_malo++;
            }
            if (ngen == 0) R.sin_genericas++;
            if (nborr == 0) R.reducidas++; else R.con_borrable++;
            if (ngen > 0 && nborr == ngen) R.todas_borrables++;
        }
    }
    if (!tres) return R;
    // Tres pasos: toda palabra abstracta W_{c-3} y toda disposicion D suya.
    PalE E2; E2.prepara(b2, c - 3);
    auto W3s = emparejamientos(c - 3, 0, 99);
    for (auto& p3 : W3s) {
        Palabra W3; W3.m = c - 3; W3.par = p3;
        std::vector<Mask> b3 = W3.bloques();
        int nb3 = (int)b3.size();
        std::vector<int> perm(nb3);
        for (int i = 0; i < nb3; i++) perm[i] = i;
        Mask D[MAXB];
        do {
            for (int i = 0; i < nb3; i++) D[i] = b3[perm[i]];
            Pref pfD; prefijos(D, nb3, c - 3, pfD);
            R.D_total++;
            if (!tabla_fin2(pfD, E2, buf.data(), fin.data())) continue;
            bool hay = false;
            int ord[MAXB];
            auto f = [&](const int* o) {
                if (buena[rango(o, nb2)]) { hay = true; return false; }
                return true;
            };
            rec_cont(pfD, E2, fin.data(), 0, 0, ord, f);
            if (hay) R.D_con_cadena++;
        } while (std::next_permutation(perm.begin(), perm.end()));
    }
    return R;
}

// Fallas de dos pasos con W_{c-1} y W_c fijas y con cada palabra W_{c-2} de una lista.
// Calcula una sola vez la tabla de vivas de W_{c-1}. Devuelve las fallas por palabra.
static std::vector<long long> fallas_por_palabra(int c, const std::vector<Pares>& w2s, const Pares& p1, const Pares& p0, long long* muertas) {
    int g = c - 1, n = c - 2;
    Palabra W1, W0;
    W1.m = c - 1; W1.par = p1;
    W0.m = c; W0.par = p0;
    std::vector<Mask> b1 = W1.bloques();
    int nb1 = (int)b1.size();
    PalE E0; E0.prepara(W0.bloques(), g);
    PalE E1; E1.prepara(b1, n);
    std::vector<uint8_t> vivaB(fact[nb1]);
    long long nm = 0;
    {
        int ord[MAXB]; Mask B[MAXB];
        for (int r = 0; r < fact[nb1]; r++) {
            desrango(r, nb1, ord);
            for (int k = 0; k < nb1; k++) B[k] = b1[ord[k]];
            Pref pb; prefijos(B, nb1, c - 1, pb);
            vivaB[r] = viva(pb, E0, buf.data());
            if (!vivaB[r]) nm++;
        }
    }
    if (muertas) *muertas = nm;
    std::vector<long long> out(w2s.size(), 0);
    if (nm == 0) return out;
    for (size_t i = 0; i < w2s.size(); i++) {
        Palabra W2; W2.m = c - 2; W2.par = w2s[i];
        std::vector<Mask> b2 = W2.bloques();
        int nb2 = (int)b2.size();
        std::vector<int> perm(nb2);
        for (int k = 0; k < nb2; k++) perm[k] = k;
        Mask C[MAXB];
        do {
            for (int k = 0; k < nb2; k++) C[k] = b2[perm[k]];
            Pref pfC; prefijos(C, nb2, c - 2, pfC);
            if (!tabla_fin2(pfC, E1, buf.data(), fin.data())) continue;
            bool alguna_viva = false;
            int ord[MAXB];
            auto f = [&](const int* o) {
                if (vivaB[rango(o, nb1)]) { alguna_viva = true; return false; }
                return true;
            };
            rec_cont(pfC, E1, fin.data(), 0, 0, ord, f);
            if (!alguna_viva) out[i]++;
        } while (std::next_permutation(perm.begin(), perm.end()));
    }
    return out;
}

static void imprime(const char* nombre, const Res& R, bool tres) {
    printf("%s\n", nombre);
    printf("  disposiciones muertas de W_{c-1}: %lld\n", R.muertasB);
    printf("  disposiciones C de W_{c-2} con continuacion: %lld; sin continuacion: %lld\n", R.con_cont, R.sin_cont);
    printf("  fallas de dos pasos: %lld\n", R.fallas);
    printf("  continuaciones de las fallas: %lld; no rodeadas: %lld; sin la forma de la Proposicion N: %lld\n", R.conts_de_fallas, R.no_rodeadas, R.sin_forma);
    printf("  letras genericas en las fallas: %lld; borrables: %lld; Lema D, borrados con continuacion viva: %lld\n", R.genericas, R.borrables, R.lemaD_malo);
    printf("  fallas reducidas: %lld; con alguna letra borrable: %lld; con todas sus genericas borrables: %lld; sin letras genericas: %lld\n", R.reducidas, R.con_borrable, R.todas_borrables, R.sin_genericas);
    if (tres) printf("  tres pasos: disposiciones D de toda palabra W_{c-3}: %lld; con cadena D -> C' -> B -> E: %lld\n", R.D_total, R.D_con_cadena);
    fflush(stdout);
}

static int hexval(char ch) {
    if (ch >= '0' && ch <= '9') return ch - '0';
    if (ch >= 'a' && ch <= 'f') return ch - 'a' + 10;
    return -1;
}
static Pares leer_pares(const char* s) {
    Pares r;
    for (const char* p = s; *p; p++) {
        if (*p == ' ') continue;
        r.push_back({hexval(p[0]), hexval(p[1])});
        p++;
    }
    return r;
}

int main(int argc, char** argv) {
    std::string modo = argc > 1 ? argv[1] : "ternas";
    if (modo == "terna" && argc >= 6) {
        int cc = atoi(argv[2]);
        Pares a = leer_pares(argv[3]), b = leer_pares(argv[4]), d = leer_pares(argv[5]);
        bool tres = argc > 6;
        Res r = analiza(cc, a, b, d, tres, 0);
        std::string nombre = "c = " + std::to_string(cc) + "; W_{c-2} = " + texto_par(a) + "; W_{c-1} = " + texto_par(b) + "; W_c = " + texto_par(d);
        imprime(nombre.c_str(), r, tres);
        return 0;
    }
    if (modo == "cima" && argc >= 7) {
        // Toda palabra W_{c-1} con dos parejas y toda palabra W_{c-2} con una sola pareja.
        int cc = atoi(argv[2]);
        Pares cm = {{atoi(argv[3]), atoi(argv[4])}, {atoi(argv[5]), atoi(argv[6])}};
        int mod = argc > 8 ? atoi(argv[7]) : 1, res = argc > 8 ? atoi(argv[8]) : 0;
        std::vector<Pares> w2s;
        for (int a = 0; a < cc - 2; a++) for (int b = a + 1; b < cc - 2; b++) w2s.push_back({{a, b}});
        auto w1s = emparejamientos(cc - 1, 2, 2);
        long long con_muertas = 0, total = 0, total_uv = 0, vistas = 0;
        printf("c = %d, cima %s, palabras W_{c-1} con dos parejas: %zu, reparto %d de %d\n", cc, texto_par(cm).c_str(), w1s.size(), res, mod);
        for (size_t i = 0; i < w1s.size(); i++) {
            if ((int)(i % mod) != res) continue;
            vistas++;
            long long nm = 0;
            std::vector<long long> f = fallas_por_palabra(cc, w2s, w1s[i], cm, &nm);
            if (nm) con_muertas++;
            for (size_t k = 0; k < w2s.size(); k++) {
                if (!f[k]) continue;
                bool uv = (w2s[k][0].first == cm[0].first && w2s[k][0].second == cm[0].second);
                printf("  W_{c-2} = %s; W_{c-1} = %s: fallas %lld%s\n", texto_par(w2s[k]).c_str(), texto_par(w1s[i]).c_str(), f[k], uv ? " (pareja {u,v})" : "");
                total += f[k];
                if (uv) total_uv += f[k];
                fflush(stdout);
            }
        }
        printf("palabras W_{c-1} vistas: %lld; con alguna disposicion muerta: %lld\n", vistas, con_muertas);
        printf("fallas con una sola pareja en W_{c-2}: %lld; con la pareja {u,v}: %lld; con otra pareja: %lld\n", total, total_uv, total - total_uv);
        return 0;
    }
    if (modo == "pares" && argc >= 4) {
        // Lista de pares (W_{c-1}, W_c). Toda palabra W_{c-2} con alguna pareja.
        int cc = atoi(argv[2]);
        int mod = argc > 5 ? atoi(argv[4]) : 1, res = argc > 5 ? atoi(argv[5]) : 0;
        FILE* f = fopen(argv[3], "r");
        if (!f) { fprintf(stderr, "no puedo abrir la lista\n"); return 1; }
        std::vector<Pares> w2s = emparejamientos(cc - 2, 1, 99);
        char linea[256];
        long long total = 0, total_uv = 0, total_otra = 0; int idx = 0;
        printf("c = %d, palabras W_{c-2} con alguna pareja: %zu, reparto %d de %d\n", cc, w2s.size(), res, mod);
        while (fgets(linea, sizeof linea, f)) {
            std::string s(linea);
            size_t bar = s.find('|');
            if (bar == std::string::npos) continue;
            if ((idx++ % mod) != res) continue;
            std::string s1 = s.substr(0, bar), s0 = s.substr(bar + 1);
            while (!s0.empty() && (s0.back() == '\n' || s0.back() == ' ')) s0.pop_back();
            Pares p1 = leer_pares(s1.c_str()), p0 = leer_pares(s0.c_str());
            Cima cm = cima_de(p0[0], p0[1]);
            long long nm = 0;
            std::vector<long long> fl = fallas_por_palabra(cc, w2s, p1, p0, &nm);
            long long aqui = 0, aqui_uv = 0;
            for (size_t k = 0; k < w2s.size(); k++) {
                if (!fl[k]) continue;
                bool solo_uv = w2s[k].size() == 1 && w2s[k][0].first == cm.u && w2s[k][0].second == cm.v;
                aqui += fl[k];
                if (solo_uv) aqui_uv += fl[k];
                else printf("  W_{c-2} = %s; W_{c-1} = %s; W_c = %s: fallas %lld\n", texto_par(w2s[k]).c_str(), texto_par(p1).c_str(), texto_par(p0).c_str(), fl[k]);
            }
            printf("W_{c-1} = %s; W_c = %s: fallas con alguna pareja en W_{c-2}: %lld; con la sola pareja {u,v}: %lld\n", texto_par(p1).c_str(), texto_par(p0).c_str(), aqui, aqui_uv);
            fflush(stdout);
            total += aqui; total_uv += aqui_uv; total_otra += aqui - aqui_uv;
        }
        fclose(f);
        printf("total: fallas con alguna pareja en W_{c-2}: %lld; con la sola pareja {u,v}: %lld; con otra: %lld\n", total, total_uv, total_otra);
        return 0;
    }
    if (modo == "familia" && argc >= 3) {
        int cc = atoi(argv[2]);
        long long tot[2] = {0, 0}, red[2] = {0, 0}, todas[2] = {0, 0}, gen = 0, borr = 0, malo = 0, conts = 0, sinforma = 0;
        for (int k = 0; k < 2; k++) {
            Pares w2; if (k) w2 = {{0, 1}};
            for (int j = 0; j < 2; j++) {
                Pares w1 = j ? Pares{{0, cc - 2}, {1, cc - 3}} : Pares{{0, cc - 3}, {1, cc - 2}};
                for (int x = 2; x <= cc - 4; x++) for (int y = x + 1; y <= cc - 4; y++) {
                    Res r = analiza(cc, w2, w1, {{0, 1}, {x, y}}, false, 0);
                    tot[k] += r.fallas; red[k] += r.reducidas; todas[k] += r.todas_borrables;
                    gen += r.genericas; borr += r.borrables; malo += r.lemaD_malo; conts += r.conts_de_fallas; sinforma += r.sin_forma;
                }
            }
        }
        printf("c = %d\n", cc);
        printf("  familia F (W_{c-2} sin parejas): fallas %lld; reducidas %lld; con todas sus genericas borrables %lld\n", tot[0], red[0], todas[0]);
        printf("  familia con el bloque [0 1]: fallas %lld; reducidas %lld; con todas sus genericas borrables %lld\n", tot[1], red[1], todas[1]);
        printf("  letras genericas: %lld; borrables: %lld; Lema D, borrados con continuacion viva: %lld\n", gen, borr, malo);
        printf("  continuaciones de las fallas: %lld; sin la forma de la Proposicion N: %lld\n", conts, sinforma);
        return 0;
    }
    int c = 11;
    Pares cima = {{1, 2}, {3, 4}};
    if (modo == "ternas") {
        Res a = analiza(c, {{0, 8}}, {{1, 5}, {6, 7}}, cima, true, 0);
        imprime("W_9 = {0,8}; W_10 = {1,5},{6,7}; W_11 = {1,2},{3,4}", a, true);
        Res b = analiza(c, {{0, 8}}, {{2, 5}, {6, 7}}, cima, true, 0);
        imprime("W_9 = {0,8}; W_10 = {2,5},{6,7}; W_11 = {1,2},{3,4}", b, true);
        Res d = analiza(c, {{1, 8}}, {{1, 5}, {6, 7}}, cima, true, 0);
        imprime("W_9 = {1,8}; W_10 = {1,5},{6,7}; W_11 = {1,2},{3,4}", d, true);
        printf("suma de fallas: %lld\n", a.fallas + b.fallas + d.fallas);
    } else if (modo == "ejemplo") {
        // C = [0 8] 1 3 5 6 7 2 4, con W_10 = {2,5},{6,7}.
        Palabra W1; W1.m = 10; W1.par = {{2, 5}, {6, 7}};
        Palabra W0; W0.m = 11; W0.par = cima;
        std::vector<Mask> b1 = W1.bloques();
        PalE E1; E1.prepara(b1, 9);
        PalE E0; E0.prepara(W0.bloques(), 10);
        Mask C[8] = {bit(0) | bit(8), bit(1), bit(3), bit(5), bit(6), bit(7), bit(2), bit(4)};
        Pref pfC; prefijos(C, 8, 9, pfC);
        Cima cm = cima_de(cima[0], cima[1]);
        printf("C = %s, W_10 = {2,5},{6,7}, cima {1,2},{3,4}\n", texto(C, 8).c_str());
        int nc = 0;
        continuaciones(pfC, E1, fin.data(), [&](const int* o) {
            Mask B[MAXB];
            for (int k = 0; k < E1.nb; k++) B[k] = b1[o[k]];
            Pref pb; prefijos(B, E1.nb, 10, pb);
            bool v = viva(pb, E0, buf.data());
            Vista w = vista(B, E1.nb, 10, cm);
            FormaN f = forma_N(w, 10);
            printf("  continuacion %d: %s: %s; forma de la Proposicion N: %s; rodeada: %s\n", ++nc, texto(B, E1.nb).c_str(), v ? "viva" : "muerta", f.todo() ? "si" : "no", rodeada(w) ? "si" : "no");
            return true;
        });
        printf("continuaciones: %d\n", nc);
        // Ejemplo de letra no borrable, c = 10.
        printf("Ejemplo de letra no borrable, c = 10: W_9 = {0,4},{5,6}, W_10 = {0,1},{2,3}, C = 0 2 5 6 3 4 1 7\n");
        Palabra V1; V1.m = 9; V1.par = {{0, 4}, {5, 6}};
        Palabra V0; V0.m = 10; V0.par = {{0, 1}, {2, 3}};
        std::vector<Mask> c1 = V1.bloques();
        PalE F1; F1.prepara(c1, 8);
        PalE F0; F0.prepara(V0.bloques(), 9);
        Mask C2[8] = {bit(0), bit(2), bit(5), bit(6), bit(3), bit(4), bit(1), bit(7)};
        Pref pf2; prefijos(C2, 8, 8, pf2);
        nc = 0;
        continuaciones(pf2, F1, fin.data(), [&](const int* o) {
            Mask B[MAXB];
            for (int k = 0; k < F1.nb; k++) B[k] = c1[o[k]];
            Pref pb; prefijos(B, F1.nb, 9, pb);
            bool v = viva(pb, F0, buf.data());
            // hilo de la letra 7: prefijo anterior a 7 en B y en C
            Mask Qp = 0;
            for (int k = 0; k < F1.nb; k++) { if (B[k] == bit(7)) break; Qp |= B[k]; }
            Mask Q = 0;
            for (int k = 0; k < 8; k++) { if (C2[k] == bit(7)) break; Q |= C2[k]; }
            printf("  continuacion %d: %s: %s; la letra 7 esta en un hilo: %s\n", ++nc, texto(B, F1.nb).c_str(), v ? "viva" : "muerta", sirve(Qp, Q, 8) ? "si" : "no");
            return true;
        });
        printf("continuaciones: %d\n", nc);
        // C sin 7, en la ventana sin 7.
        {
            Palabra U1; U1.m = 8; U1.par = {{0, 4}, {5, 6}};
            std::vector<Mask> d1 = U1.bloques();
            PalE G1; G1.prepara(d1, 7);
            Mask C3[7] = {bit(0), bit(2), bit(5), bit(6), bit(3), bit(4), bit(1)};
            Pref pf3; prefijos(C3, 7, 7, pf3);
            int k3 = 0;
            continuaciones(pf3, G1, fin.data(), [&](const int*) { k3++; return true; });
            printf("C sin 7 = 0 2 5 6 3 4 1: continuaciones en W_8 = {0,4},{5,6}: %d\n", k3);
        }
    } else if (modo == "vecinas") {
        // Toda palabra W_9 con una sola pareja, con cada W_10 de la nota y la cima {1,2},{3,4}.
        Pares w10s[2] = {{{1, 5}, {6, 7}}, {{2, 5}, {6, 7}}};
        long long total = 0, total_no_uv = 0;
        for (int w = 0; w < 2; w++) {
            {
                Res r = analiza(c, {}, w10s[w], cima, false, 0);
                printf("W_9 sin parejas; W_10 = %s: fallas %lld\n", texto_par(w10s[w]).c_str(), r.fallas);
            }
            for (int a = 0; a < 9; a++) for (int b = a + 1; b < 9; b++) {
                Res r = analiza(c, {{a, b}}, w10s[w], cima, false, 0);
                if (r.fallas) {
                    printf("W_9 = {%d,%d}; W_10 = %s: fallas %lld; continuaciones %lld; sin forma %lld\n", a, b, texto_par(w10s[w]).c_str(), r.fallas, r.conts_de_fallas, r.sin_forma);
                    total += r.fallas;
                    if (!(a == 1 && b == 2)) total_no_uv += r.fallas;
                }
                fflush(stdout);
            }
        }
        printf("fallas con una sola pareja en W_9: %lld; con pareja distinta de {u,v}: %lld\n", total, total_no_uv);
    }
    return 0;
}
