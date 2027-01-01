// descenso.cpp
// Sube un nivel por insercion. No recorre todas las palabras.
// Lee una lista de fallas de dos pasos con c. Inserta una letra generica en cada
// falla: todo rango de peso y todo lugar. Guarda las inserciones que son fallas con c+1.
// Por el Lema D y el criterio del hilo, el resultado es la lista de las fallas con c+1
// que tienen una letra borrable y bajan a una falla de la lista leida.
// Uso: descenso salida archivo [archivo ...]
#include "formas.hpp"
#include <map>
#include <set>
#include <sstream>
#include <unordered_map>
#include <unordered_set>

static std::vector<uint8_t> buf(1 << MAXB), fin(1 << MAXB);
static const int fact[13] = {1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880, 3628800, 39916800, 479001600};

static inline Mask subir(Mask X, int r) {
    Mask bajo = X & (bit(r) - 1);
    Mask alto = (X >> r) << (r + 1);
    return bajo | alto;
}
static Palabra subir_pal(const Palabra& W, int r) {
    Palabra R; R.m = W.m + 1;
    for (auto& p : W.par) R.par.push_back({p.first >= r ? p.first + 1 : p.first, p.second >= r ? p.second + 1 : p.second});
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
        if (t[0] == '#') break;
        r.push_back({hexval(t[0]), hexval(t[1])});
    }
    return r;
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
struct Falla { int c; Palabra W2, W1, W0; std::vector<Mask> C; };
static std::string clave(const Falla& F) {
    std::string s = "c=" + std::to_string(F.c) + " m1:" + hexpar(F.W2.par) + " | m2:" + hexpar(F.W1.par) + " | m3:" + hexpar(F.W0.par) + " | C (prefijos):";
    Mask acc = 0;
    for (Mask b : F.C) { acc |= b; char t[16]; snprintf(t, sizeof t, " %x", acc); s += t; }
    return s;
}
static bool compatibles(const Falla& F) {
    std::vector<Mask> t;
    for (auto& p : F.W2.par) t.push_back(bit(p.first) | bit(p.second) | bit(F.c - 2));
    for (auto& p : F.W1.par) t.push_back(bit(p.first) | bit(p.second) | bit(F.c - 1));
    for (auto& p : F.W0.par) t.push_back(bit(p.first) | bit(p.second) | bit(F.c));
    for (size_t i = 0; i < t.size(); i++)
        for (size_t j = i + 1; j < t.size(); j++)
            if (pc(t[i] & t[j]) > 1) return false;
    return true;
}
// Familia ampliada: W_{c-2} sin parejas o con la sola pareja {0,1};
// W_{c-1} con {0,c-3},{1,c-2} o con {0,c-2},{1,c-3}; W_c con {0,1} y {x,y}, 2 <= x < y <= c-4.
static int familia(const Falla& F) {
    int c = F.c;
    bool w1 = F.W1.par.size() == 2 && ((F.W1.espareja(0, c - 3) && F.W1.espareja(1, c - 2)) || (F.W1.espareja(0, c - 2) && F.W1.espareja(1, c - 3)));
    if (!w1 || F.W0.par.size() != 2 || !F.W0.espareja(0, 1)) return 0;
    Cima cm = cima_de(F.W0.par[0], F.W0.par[1]);
    if (!(cm.u == 0 && cm.v == 1 && cm.x >= 2 && cm.y <= c - 4)) return 0;
    if (F.W2.par.empty()) return 1;                                   // familia F de Once puntos
    if (F.W2.par.size() == 1 && F.W2.espareja(0, 1)) return 2;        // con el bloque [0 1]
    return 0;
}

int main(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "uso: descenso salida archivo [archivo ...]\n"); return 1; }
    std::vector<Falla> fallas;
    std::unordered_set<std::string> vistas;
    for (int a = 2; a < argc; a++) {
        FILE* f = fopen(argv[a], "r");
        if (!f) { fprintf(stderr, "no puedo abrir un archivo de entrada\n"); return 1; }
        char linea[1024];
        while (fgets(linea, sizeof linea, f)) {
            std::string s(linea);
            size_t pc_ = s.find("c=");
            if (pc_ == std::string::npos) continue;
            Falla F; F.c = atoi(s.c_str() + pc_ + 2);
            size_t p1 = s.find("m1:"), p2 = s.find("| m2:"), p3 = s.find("| m3:"), p4 = s.find("| C (prefijos):");
            F.W2.m = F.c - 2; F.W2.par = leer_parejas(s.substr(p1 + 3, p2 - p1 - 3));
            F.W1.m = F.c - 1; F.W1.par = leer_parejas(s.substr(p2 + 5, p3 - p2 - 5));
            F.W0.m = F.c; F.W0.par = leer_parejas(s.substr(p3 + 5, p4 - p3 - 5));
            std::istringstream is(s.substr(p4 + 15));
            std::string t;
            Mask ant = 0;
            while (is >> t) {
                if (t[0] == '#') break;
                Mask p = (Mask)strtoul(t.c_str(), nullptr, 16);
                F.C.push_back(p & ~ant); ant = p;
            }
            if (vistas.insert(clave(F)).second) fallas.push_back(F);
        }
        fclose(f);
    }
    printf("fallas leidas, sin repetir: %zu\n", fallas.size());
    if (fallas.empty()) return 0;
    int c = fallas[0].c;
    for (auto& F : fallas) if (F.c != c) { fprintf(stderr, "la lista mezcla valores de c\n"); return 1; }
    {
        long long fam[3] = {0, 0, 0}, sis = 0;
        for (auto& F : fallas) { fam[familia(F)]++; if (compatibles(F)) sis++; }
        printf("  con c = %d: familia F: %lld; con el bloque [0 1]: %lld; fuera: %lld; en ventanas compatibles: %lld\n", c, fam[1], fam[2], fam[0], sis);
    }

    // Tablas de vivas por par de palabras (W_{c-1}, W_c) del nivel nuevo.
    std::unordered_map<std::string, std::vector<uint8_t>> tablas;
    std::unordered_map<std::string, int> estado;   // 1 falla, 2 con continuacion viva, 0 sin continuacion
    long long inserciones = 0, distintas = 0, n_falla = 0, n_viva = 0, n_sin = 0;
    long long pares_falla = 0;
    std::vector<Falla> nuevas;
    for (auto& F : fallas) {
        int nb = (int)F.C.size();
        for (int r = 0; r <= c - 2; r++) {
            Falla G; G.c = c + 1;
            G.W2 = subir_pal(F.W2, r); G.W1 = subir_pal(F.W1, r); G.W0 = subir_pal(F.W0, r);
            std::string kw = hexpar(G.W1.par) + "|" + hexpar(G.W0.par);
            std::vector<Mask> b1 = G.W1.bloques();
            int nb1 = (int)b1.size();
            PalE E1; E1.prepara(b1, c - 1);
            auto it = tablas.find(kw);
            if (it == tablas.end()) {
                PalE E0; E0.prepara(G.W0.bloques(), c);
                std::vector<uint8_t> t(fact[nb1]);
                int ord[MAXB]; Mask B[MAXB];
                for (int k = 0; k < fact[nb1]; k++) {
                    desrango(k, nb1, ord);
                    for (int j = 0; j < nb1; j++) B[j] = b1[ord[j]];
                    Pref pb; prefijos(B, nb1, c, pb);
                    t[k] = viva(pb, E0, buf.data());
                }
                it = tablas.emplace(kw, std::move(t)).first;
            }
            const std::vector<uint8_t>& tv = it->second;
            for (int lugar = 0; lugar <= nb; lugar++) {
                G.C.clear();
                for (int j = 0; j <= nb; j++) {
                    if (j == lugar) G.C.push_back(bit(r));
                    if (j < nb) G.C.push_back(subir(F.C[j], r));
                }
                inserciones++;
                std::string k = clave(G);
                auto ie = estado.find(k);
                int e;
                if (ie != estado.end()) e = ie->second;
                else {
                    distintas++;
                    Pref pfC; prefijos(G.C.data(), nb + 1, c - 1, pfC);
                    long long nc = 0; bool hay = false;
                    continuaciones(pfC, E1, fin.data(), [&](const int* o) {
                        nc++;
                        if (tv[rango(o, nb1)]) { hay = true; return false; }
                        return true;
                    });
                    e = nc == 0 ? 0 : (hay ? 2 : 1);
                    estado.emplace(k, e);
                    if (e == 1) { n_falla++; nuevas.push_back(G); } else if (e == 2) n_viva++; else n_sin++;
                }
                if (e == 1) pares_falla++;
            }
        }
    }
    printf("inserciones: %lld; distintas: %lld\n", inserciones, distintas);
    printf("  dan una falla con c = %d: %lld; dan una C con continuacion viva: %lld; dan una C sin continuacion: %lld\n", c + 1, n_falla, n_viva, n_sin);
    printf("  pares (falla con c = %d, letra borrable): %lld\n", c + 1, pares_falla);
    // Estadistica del nivel nuevo.
    long long fam[3] = {0, 0, 0}, sis = 0, con_par = 0, par_no_uv = 0;
    std::map<std::string, long long> ternas;
    FILE* out = fopen(argv[1], "w");
    std::vector<std::string> lineas;
    for (auto& G : nuevas) {
        int fm = familia(G);
        fam[fm]++;
        bool s = compatibles(G);
        if (s) sis++;
        if (!G.W2.par.empty()) con_par++;
        Cima cm = cima_de(G.W0.par[0], G.W0.par[1]);
        for (auto& p : G.W2.par) if (!((p.first == cm.u && p.second == cm.v) || (p.first == cm.v && p.second == cm.u))) { par_no_uv++; break; }
        if (fm == 0) ternas[hexpar(G.W2.par) + " |" + hexpar(G.W1.par) + " |" + hexpar(G.W0.par)]++;
        lineas.push_back(clave(G) + (s ? "" : " #abstracta"));
    }
    std::sort(lineas.begin(), lineas.end());
    if (out) { for (auto& l : lineas) fprintf(out, "%s\n", l.c_str()); fclose(out); }
    printf("fallas con c = %d y con alguna letra borrable: %zu\n", c + 1, nuevas.size());
    printf("  familia F: %lld; con el bloque [0 1]: %lld; fuera: %lld\n", fam[1], fam[2], fam[0]);
    printf("  en ventanas compatibles: %lld; con alguna pareja en W_{c-2}: %lld; con una pareja distinta de {u,v}: %lld\n", sis, con_par, par_no_uv);
    printf("  ternas de palabras fuera de la familia: %zu\n", ternas.size());
    for (auto& kv : ternas) printf("    palabras:%s : %lld\n", kv.first.c_str(), kv.second);
    return 0;
}
