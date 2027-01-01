// Programa de la nota «Forma normal de una continuación», §8: cota para los casos mínimos sin parejas.
// Ningún humano revisó este programa.
//
// Origen S sin parejas, por rangos: 0 clase 0, 1 a, 2 clase 1, 3 b, 4 clase 2, 5 e, 6 clase 3, 7 f, 8 clase 4. g tiene rango 9.
// Destino Y: T1, P1, T2, T3, P2, T4, con {P1, P2} = {{a,b}, {e,f}}.
// Cortes de S: B1, c1, B2, c2, B3, c3, B4, con |Bi| = |Ti|.
// Vectores en los umbrales t = 1..9 (Corolario N):
//   F1 = L(B1) - L(T1) >= 0            (C1)
//   E1 = L(P1) - [c1<t] - F1 >= 0      (C2)
//   E2 = E1 + L(T2) - L(B2) >= 0       (C3)
//   F2 = [c2<t] - E2 >= 0              (C4)
//   F3 = F2 + L(B3) - L(T3) >= 0       (C5)
//   E3 = L(P2) - [c3<t] - F3 >= 0      (C6)
//   L(B4) - L(T4) = E3                 (los totales coinciden)
// Un candidato es (orden, c1, c2, c3, F1, E2, F3) con Bi y Ti sin clases comunes.
// Entonces Bi sale de D1 = F1, D2 = E1 - E2, D3 = F3 - F2, D4 = E3.
//
// Órdenes:
//   cota_sin_parejas            enumera los candidatos, calcula las estructuras mínimas y prueba sus palabras
//   cota_sin_parejas cruce K    además compara, para toda palabra sin parejas con hasta K letras de más,
//                               la decisión por estructuras con la búsqueda directa
//
// Compilar: c++ -O2 -std=c++17 -o cota_sin_parejas cota_sin_parejas.cpp
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <array>
#include <map>
#include <set>
#include <string>
#include <algorithm>

typedef std::array<int, 11> Vec;                 // índices 1..9; [0] y [10] valen 0
struct Est { int c[3]; int n[4][9]; };            // estructura: cortes y cantidades por rango en B1..B4
static bool especial(int r) { return r == 1 || r == 3 || r == 5 || r == 7; }
static const char* NOM[10] = {"0", "a", "1", "b", "2", "e", "3", "f", "4", "g"};

static std::string clave(const Est& e) {
    std::string s(39, 0);
    for (int j = 0; j < 3; ++j) s[j] = (char)e.c[j];
    for (int i = 0; i < 4; ++i) for (int r = 0; r < 9; ++r) s[3 + 9 * i + r] = (char)e.n[i][r];
    return s;
}
static int letras_de_mas(const Est& e) {
    int k = 0;
    for (int j = 0; j < 3; ++j) if (!especial(e.c[j])) ++k;
    for (int i = 0; i < 4; ++i) for (int r = 0; r < 9; r += 2) k += e.n[i][r];
    return k;
}
static bool menor_o_igual(const Est& a, const Est& b) {     // mismos cortes y a.Bi contenido en b.Bi
    for (int j = 0; j < 3; ++j) if (a.c[j] != b.c[j]) return false;
    for (int i = 0; i < 4; ++i) for (int r = 0; r < 9; ++r) {
        if (especial(r)) { if (a.n[i][r] != b.n[i][r]) return false; }
        else if (a.n[i][r] > b.n[i][r]) return false;
    }
    return true;
}
// D realizable: en rangos especiales el salto es 0 o 1; en el rango 9 es 0 o -1. Llena las cantidades de B.
static bool realizable(const Vec& D, int* nB) {
    for (int r = 0; r <= 9; ++r) {
        int d = ((r == 9) ? 0 : D[r + 1]) - ((r == 0) ? 0 : D[r]);
        if (especial(r)) { if (d != 0 && d != 1) return false; if (nB) nB[r] = d; }
        else if (r == 9) { if (d != 0 && d != -1) return false; }
        else if (nB) nB[r] = d > 0 ? d : 0;
    }
    return true;
}
static Vec Lpar(int r1, int r2) { Vec v{}; for (int t = 1; t <= 9; ++t) v[t] = (r1 < t) + (r2 < t); return v; }
static Vec ind(int c) { Vec v{}; for (int t = 1; t <= 9; ++t) v[t] = (c < t); return v; }
static void caja(const Vec& tope, std::vector<Vec>& out) {  // todos los vectores 0 <= v <= tope
    for (int t = 1; t <= 9; ++t) if (tope[t] < 0) return;
    long long total = 1;
    for (int t = 1; t <= 9; ++t) total *= (tope[t] + 1);
    Vec v{};
    for (long long code = 0; code < total; ++code) {
        long long c = code;
        for (int t = 1; t <= 9; ++t) { v[t] = (int)(c % (tope[t] + 1)); c /= (tope[t] + 1); }
        out.push_back(v);
    }
}

// ---- búsqueda directa: ¿una palabra de rangos sin parejas tiene continuación? ----
struct Directa {
    int N; int LS[32][10]; int disp[10]; bool parAB, parEF;
    bool sirveI(int n, const int* LY) const { for (int t = 1; t <= 9; ++t) if (LY[t] > LS[n][t]) return false; return true; }
    bool sirveII(int m, const int* LY) const { for (int t = 1; t <= 9; ++t) if (LY[t] < LS[m][t]) return false; return true; }
    bool rec(int n, int* LY) {
        if (n == N + 1) return true;
        bool pide = (n >= 1 && n <= N - 1);
        bool okI = !pide || sirveI(n, LY);
        // una letra suelta
        for (int r = 0; r <= 9; ++r) {
            if (especial(r) || disp[r] == 0) continue;
            int L2[10];
            for (int t = 1; t <= 9; ++t) L2[t] = LY[t] + (r < t);
            if (!okI && !sirveII(n, L2)) continue;
            --disp[r];
            bool ok = rec(n + 1, L2);
            ++disp[r];
            if (ok) return true;
        }
        // una pareja: el lugar n pide (i); el lugar n+1 pide (ii)
        if (okI && n + 2 <= N + 1) {
            for (int q = 0; q < 2; ++q) {
                bool& libre = q == 0 ? parAB : parEF;
                if (!libre) continue;
                int r1 = q == 0 ? 1 : 5, r2 = q == 0 ? 3 : 7;
                int L2[10];
                for (int t = 1; t <= 9; ++t) L2[t] = LY[t] + (r1 < t) + (r2 < t);
                if (n + 1 >= 1 && n + 1 <= N - 1 && !sirveII(n + 1, L2)) continue;
                libre = false;
                bool ok = rec(n + 2, L2);
                libre = true;
                if (ok) return true;
            }
        }
        return false;
    }
    bool viva(const std::vector<int>& S) {
        N = (int)S.size();
        for (int t = 1; t <= 9; ++t) LS[0][t] = 0;
        for (int m = 1; m <= N; ++m) for (int t = 1; t <= 9; ++t) LS[m][t] = LS[m - 1][t] + (S[m - 1] < t);
        for (int r = 0; r <= 9; ++r) disp[r] = 0;
        for (int x : S) if (!especial(x)) ++disp[x];
        disp[9] = 1; parAB = parEF = true;
        int LY[10] = {0};
        return rec(0, LY);
    }
};
static bool es_minima(Directa& dir, const std::vector<int>& S) {
    if (!dir.viva(S)) return false;
    for (size_t i = 0; i < S.size(); ++i) {
        if (especial(S[i])) continue;
        std::vector<int> R(S);
        R.erase(R.begin() + i);
        if (dir.viva(R)) return false;
    }
    return true;
}
static bool en_regimen(const std::vector<int>& S) {
    int pos[10];
    for (size_t i = 0; i < S.size(); ++i) pos[S[i]] = (int)i;
    return pos[1] < pos[5] && pos[1] < pos[7] && pos[5] < pos[3] && pos[7] < pos[3];
}
static void escribe(const std::vector<int>& S) { for (int x : S) std::printf("%s ", NOM[x]); }

int main(int argc, char** argv) {
    int cruce = (argc > 2 && !std::strcmp(argv[1], "cruce")) ? std::atoi(argv[2]) : 0;
    // ---- 1. candidatos ----
    std::map<std::string, Est> todas;
    long long candidatos = 0;
    for (int orden = 0; orden < 2; ++orden) {
        Vec LP1 = orden == 0 ? Lpar(1, 3) : Lpar(5, 7);
        Vec LP2 = orden == 0 ? Lpar(5, 7) : Lpar(1, 3);
        for (int c1 = 0; c1 <= 8; ++c1) {
            Vec tope1{}; Vec i1 = ind(c1);
            for (int t = 1; t <= 9; ++t) tope1[t] = LP1[t] - i1[t];
            std::vector<Vec> F1s; caja(tope1, F1s);
            for (auto& F1 : F1s) {
                Est e; std::memset(&e, 0, sizeof e);
                if (!realizable(F1, e.n[0])) continue;
                e.c[0] = c1;
                Vec E1{};
                for (int t = 1; t <= 9; ++t) E1[t] = tope1[t] - F1[t];
                for (int c2 = 0; c2 <= 8; ++c2) {
                    Vec tope2 = ind(c2);
                    std::vector<Vec> E2s; caja(tope2, E2s);
                    for (auto& E2 : E2s) {
                        Vec D2{}, F2{};
                        for (int t = 1; t <= 9; ++t) { D2[t] = E1[t] - E2[t]; F2[t] = tope2[t] - E2[t]; }
                        if (!realizable(D2, e.n[1])) continue;
                        e.c[1] = c2;
                        for (int c3 = 0; c3 <= 8; ++c3) {
                            Vec tope3{}; Vec i3 = ind(c3);
                            for (int t = 1; t <= 9; ++t) tope3[t] = LP2[t] - i3[t];
                            std::vector<Vec> F3s; caja(tope3, F3s);
                            for (auto& F3 : F3s) {
                                Vec D3{}, D4{};
                                for (int t = 1; t <= 9; ++t) { D3[t] = F3[t] - F2[t]; D4[t] = tope3[t] - F3[t]; }
                                if (!realizable(D3, e.n[2]) || !realizable(D4, e.n[3])) continue;
                                e.c[2] = c3;
                                ++candidatos;
                                todas.emplace(clave(e), e);
                            }
                        }
                    }
                }
            }
        }
    }
    std::printf("candidatos %lld; estructuras distintas %zu\n", candidatos, todas.size());
    // ---- 2. estructuras mínimas ----
    std::vector<Est> porK[64];
    int maxk = 0;
    for (auto& kv : todas) { int k = letras_de_mas(kv.second); porK[k].push_back(kv.second); maxk = std::max(maxk, k); }
    std::printf("estructuras por letras de mas:");
    for (int k = 0; k <= maxk; ++k) std::printf(" k=%d:%zu", k, porK[k].size());
    std::printf("\n");
    std::map<int, std::vector<Est>> minimas;       // por código de cortes
    std::vector<Est> lista;
    long long mink[64] = {0};
    for (int k = 0; k <= maxk; ++k) for (auto& e : porK[k]) {
        int cod = e.c[0] * 81 + e.c[1] * 9 + e.c[2];
        bool tapada = false;
        for (auto& m : minimas[cod]) if (menor_o_igual(m, e)) { tapada = true; break; }
        if (!tapada) { minimas[cod].push_back(e); lista.push_back(e); ++mink[k]; }
    }
    std::printf("estructuras minimas %zu:", lista.size());
    for (int k = 0; k <= maxk; ++k) if (mink[k]) std::printf(" k=%d:%lld", k, mink[k]);
    std::printf("\n");
    // ---- 3. palabras de las estructuras mínimas y prueba directa ----
    std::set<std::vector<int>> palabras;
    for (auto& e : lista) {
        std::vector<int> seg[4];
        for (int i = 0; i < 4; ++i) for (int r = 0; r < 9; ++r) for (int j = 0; j < e.n[i][r]; ++j) seg[i].push_back(r);
        do { do { do { do {
            std::vector<int> S;
            for (int i = 0; i < 4; ++i) { S.insert(S.end(), seg[i].begin(), seg[i].end()); if (i < 3) S.push_back(e.c[i]); }
            palabras.insert(S);
        } while (std::next_permutation(seg[3].begin(), seg[3].end()));
        } while (std::next_permutation(seg[2].begin(), seg[2].end()));
        } while (std::next_permutation(seg[1].begin(), seg[1].end()));
        } while (std::next_permutation(seg[0].begin(), seg[0].end()));
    }
    Directa dir;
    long long pal_k[64] = {0}, min_k[64] = {0}, min_reg[64] = {0}, muertas = 0;
    std::vector<std::vector<int>> verdaderas;
    for (auto& S : palabras) {
        int k = (int)S.size() - 4;
        ++pal_k[k];
        if (!dir.viva(S)) { ++muertas; continue; }
        if (es_minima(dir, S)) { ++min_k[k]; if (en_regimen(S)) ++min_reg[k]; verdaderas.push_back(S); }
    }
    std::printf("palabras de las estructuras minimas %zu; sin continuacion %lld (debe ser 0)\n", palabras.size(), muertas);
    for (int k = 0; k <= maxk; ++k) if (pal_k[k])
        std::printf("  k=%d: palabras %lld; casos minimos %lld; en el regimen %lld\n", k, pal_k[k], min_k[k], min_reg[k]);
    for (auto& S : verdaderas) { std::printf("  minima k=%d%s: ", (int)S.size() - 4, en_regimen(S) ? " regimen" : ""); escribe(S); std::printf("\n"); }
    // ---- 4. cruce con la búsqueda directa ----
    for (int k = 0; k <= cruce; ++k) {
        long long total = 0, vivas = 0, dif = 0, mins = 0, mins_fuera = 0;
        int N = k + 4;
        std::vector<int> gen(k, 0);
        while (true) {
            std::vector<int> S;
            for (int x : gen) S.push_back(2 * x);
            S.push_back(1); S.push_back(3); S.push_back(5); S.push_back(7);
            std::sort(S.begin(), S.end());
            do {
                ++total;
                bool v = dir.viva(S);
                // decisión por estructuras: algún corte con una estructura mínima debajo
                bool d = false;
                for (int h1 = 1; h1 <= N - 2 && !d; ++h1) for (int p = h1 + 1; p <= N - 1 && !d; ++p) for (int h2 = p + 1; h2 <= N && !d; ++h2) {
                    Est e; std::memset(&e, 0, sizeof e);
                    e.c[0] = S[h1 - 1]; e.c[1] = S[p - 1]; e.c[2] = S[h2 - 1];
                    for (int m = 1; m <= N; ++m) {
                        if (m == h1 || m == p || m == h2) continue;
                        int i = m < h1 ? 0 : m < p ? 1 : m < h2 ? 2 : 3;
                        ++e.n[i][S[m - 1]];
                    }
                    auto it = minimas.find(e.c[0] * 81 + e.c[1] * 9 + e.c[2]);
                    if (it == minimas.end()) continue;
                    for (auto& m : it->second) if (menor_o_igual(m, e)) { d = true; break; }
                }
                if (v) ++vivas;
                if (v != d) ++dif;
                if (v && es_minima(dir, S)) { ++mins; if (!palabras.count(S)) ++mins_fuera; }
            } while (std::next_permutation(S.begin(), S.end()));
            int i = k - 1;
            while (i >= 0 && gen[i] == 4) --i;
            if (i < 0) break;
            ++gen[i];
            for (int j = i + 1; j < k; ++j) gen[j] = gen[i];
        }
        std::printf("cruce k=%d: palabras %lld; con continuacion %lld; diferencias %lld; casos minimos %lld; fuera de la lista %lld\n",
                    k, total, vivas, dif, mins, mins_fuera);
    }
    return 0;
}
