// publicadas.cpp
// Teorema B en las fallas publicadas de dos pasos (c de 7 a 10).
// Lee las listas publicadas. Para cada falla calcula todas sus continuaciones.
// Comprueba: cada continuacion es muerta; W_{c-1} tiene a lo sumo dos parejas;
// cada una tiene una letra mas pesada que y; con dos parejas, cada continuacion
// tiene la forma de la Proposicion N. Mira ademas las letras genericas.
// Uso: publicadas archivo [archivo ...]
#include "formas.hpp"
#include <map>
#include <sstream>

static std::vector<uint8_t> buf(1 << MAXB), fin(1 << MAXB), buf2(1 << MAXB), fin2(1 << MAXB);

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

static int hexval(char ch) {
    if (ch >= '0' && ch <= '9') return ch - '0';
    if (ch >= 'a' && ch <= 'f') return ch - 'a' + 10;
    return -1;
}

static std::vector<std::pair<int, int>> leer_parejas(const std::string& s) {
    std::vector<std::pair<int, int>> r;
    std::istringstream is(s);
    std::string t;
    while (is >> t) {
        if (t.size() != 2) { fprintf(stderr, "pareja rara: %s\n", t.c_str()); exit(1); }
        r.push_back({hexval(t[0]), hexval(t[1])});
    }
    return r;
}

struct Cuenta {
    long long fallas = 0, conts = 0, conts_vivas = 0, sin_cont = 0;
    long long compat_malo = 0, H_malo = 0, no_separadas = 0, y_alto = 0;
    long long tb1_malo = 0, tb2_malo = 0, tb3_malo = 0, no_rodeada = 0;
    long long enF = 0, fueraF = 0;
    long long sin_genericas = 0, reducidas = 0, todas_borrables = 0;
    long long borrados = 0, borrados_falla = 0, borrados_sin_cont = 0, lemaD_malo = 0;
    long long conts_fueraF = 0;
    std::map<int, long long> parejas_medio;
};

int main(int argc, char** argv) {
    std::map<int, Cuenta> por_c;
    for (int a = 1; a < argc; a++) {
        FILE* f = fopen(argv[a], "r");
        if (!f) { fprintf(stderr, "no puedo abrir %s\n", argv[a]); return 1; }
        char linea[1024];
        while (fgets(linea, sizeof linea, f)) {
            std::string s(linea);
            size_t pc_ = s.find("c=");
            if (pc_ == std::string::npos) continue;
            int c = atoi(s.c_str() + pc_ + 2);
            size_t p1 = s.find("m1:"), p2 = s.find("| m2:"), p3 = s.find("| m3:"), p4 = s.find("| C (prefijos):");
            std::string s1 = s.substr(p1 + 3, p2 - p1 - 3), s2 = s.substr(p2 + 5, p3 - p2 - 5), s3 = s.substr(p3 + 5, p4 - p3 - 5);
            std::string sp = s.substr(p4 + 15);
            Palabra W2, W1, W0;
            W2.m = c - 2; W2.par = leer_parejas(s1);
            W1.m = c - 1; W1.par = leer_parejas(s2);
            W0.m = c; W0.par = leer_parejas(s3);
            std::vector<Mask> pref;
            {
                std::istringstream is(sp);
                std::string t;
                while (is >> t) pref.push_back((Mask)strtoul(t.c_str(), nullptr, 16));
            }
            std::vector<Mask> C;
            Mask ant = 0;
            for (Mask p : pref) { C.push_back(p & ~ant); ant = p; }
            // C tiene que ser una disposicion de W_{c-2}.
            {
                std::vector<Mask> bl = W2.bloques(), cc = C;
                std::sort(bl.begin(), bl.end()); std::sort(cc.begin(), cc.end());
                if (bl != cc) { fprintf(stderr, "C no es disposicion: %s", linea); return 1; }
            }
            Cuenta& q = por_c[c];
            q.fallas++;
            q.parejas_medio[(int)W1.par.size()]++;
            int g = c - 1, n = c - 2;
            // compatibilidad de las tres palabras
            {
                std::vector<Mask> t;
                for (auto& p : W2.par) t.push_back(bit(p.first) | bit(p.second) | bit(c - 2));
                for (auto& p : W1.par) t.push_back(bit(p.first) | bit(p.second) | bit(c - 1));
                for (auto& p : W0.par) t.push_back(bit(p.first) | bit(p.second) | bit(c));
                bool ok = true;
                for (size_t i = 0; i < t.size(); i++) for (size_t j = i + 1; j < t.size(); j++) if (pc(t[i] & t[j]) > 1) ok = false;
                if (!ok) q.compat_malo++;
            }
            if (W0.par.size() != 2) { fprintf(stderr, "cima sin dos parejas\n"); return 1; }
            Cima cm = cima_de(W0.par[0], W0.par[1]);
            if (!cm.separadas) q.no_separadas++;
            if (!hipotesis_H(W1, cm, g)) q.H_malo++;
            if (cm.y > c - 4) q.y_alto++;
            if (W1.par.size() > 2) q.tb1_malo++;
            for (auto& p : W1.par) if (!(p.first > cm.y || p.second > cm.y)) { q.tb2_malo++; break; }
            // familia F de Once puntos: W_{c-2} sin parejas, W_{c-1} con {0,c-3},{1,c-2} o {0,c-2},{1,c-3},
            // W_c con {0,1} y otra pareja de letras entre 2 y c-4.
            bool F = W2.par.empty() && W1.par.size() == 2 && W0.espareja(0, 1) && cm.u == 0 && cm.v == 1 && cm.x >= 2 && cm.y <= c - 4 &&
                     ((W1.espareja(0, c - 3) && W1.espareja(1, c - 2)) || (W1.espareja(0, c - 2) && W1.espareja(1, c - 3)));
            if (F) q.enF++; else q.fueraF++;
            Pref pfC; prefijos(C.data(), (int)C.size(), c - 2, pfC);
            std::vector<Mask> b1 = W1.bloques();
            int nb1 = (int)b1.size();
            PalE E1; E1.prepara(b1, n);
            PalE E0; E0.prepara(W0.bloques(), g);
            bool dos_pesadas = W1.par.size() == 2 && con_pesada(b1[0], cm.y) && con_pesada(b1[1], cm.y);
            long long nc = 0;
            continuaciones(pfC, E1, fin.data(), [&](const int* o) {
                nc++;
                Mask B[MAXB];
                for (int k = 0; k < nb1; k++) B[k] = b1[o[k]];
                Pref pb; prefijos(B, nb1, c - 1, pb);
                if (viva(pb, E0, buf.data())) q.conts_vivas++;
                Vista w = vista(B, nb1, c - 1, cm);
                if (!rodeada(w)) q.no_rodeada++;
                if (dos_pesadas && !forma_N(w, c - 1).todo()) q.tb3_malo++;
                return true;
            });
            q.conts += nc;
            if (!F) q.conts_fueraF += nc;
            if (nc == 0) q.sin_cont++;
            // letras genericas
            int ngen = 0, nborr = 0;
            for (int z = 0; z <= c - 3; z++) {
                if (!W2.suelta(z) || !W1.suelta(z) || !W0.suelta(z)) continue;
                ngen++;
                std::vector<Mask> Cm;
                for (Mask b : C) if (b != bit(z)) Cm.push_back(quitar(b, z));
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
                q.borrados++;
                if (nvivas > 0) q.lemaD_malo++;
                if (ncont > 0) { nborr++; q.borrados_falla++; } else q.borrados_sin_cont++;
            }
            if (ngen == 0) q.sin_genericas++;
            if (nborr == 0) q.reducidas++;
            if (ngen > 0 && nborr == ngen) q.todas_borrables++;
        }
        fclose(f);
    }
    for (auto& kv : por_c) {
        const Cuenta& q = kv.second;
        printf("c = %d\n", kv.first);
        printf("  fallas leidas: %lld; en la familia F: %lld; fuera: %lld\n", q.fallas, q.enF, q.fueraF);
        printf("  continuaciones: %lld (fuera de F: %lld); vivas: %lld; fallas sin continuacion: %lld\n", q.conts, q.conts_fueraF, q.conts_vivas, q.sin_cont);
        printf("  ventanas no compatibles: %lld; sin (H): %lld; parejas no separadas: %lld; y > c-4: %lld\n", q.compat_malo, q.H_malo, q.no_separadas, q.y_alto);
        for (auto& pm : q.parejas_medio) printf("  con %d parejas en W_{c-1}: %lld\n", pm.first, pm.second);
        printf("  Teorema B: fallan el punto 1, el 2 y el 3: %lld, %lld, %lld; continuaciones no rodeadas: %lld\n", q.tb1_malo, q.tb2_malo, q.tb3_malo, q.no_rodeada);
        printf("  sin letras genericas: %lld; reducidas: %lld; con todas sus genericas borrables: %lld\n", q.sin_genericas, q.reducidas, q.todas_borrables);
        printf("  borrados: %lld; dan una falla: %lld; quedan sin continuacion: %lld; Lema D, borrados con continuacion viva: %lld\n", q.borrados, q.borrados_falla, q.borrados_sin_cont, q.lemaD_malo);
    }
    return 0;
}
