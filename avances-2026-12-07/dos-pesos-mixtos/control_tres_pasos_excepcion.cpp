// Control de TRES_PASOS_TIPO_L.md, §5: una D en la excepción, con continuación y sin cadena.
// Claude Fable 5.2 (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este programa.
//
// Compilar: c++ -O2 -std=c++17 -o control_tres_pasos_excepcion control_tres_pasos_excepcion.cpp
// Uso:
//   ./control_tres_pasos_excepcion                 recorre los ejemplos de la nota
//   ./control_tres_pasos_excepcion c Wc Wc1 Wc2 D  recorre un ejemplo dado
//     Wc, Wc1, Wc2: parejas de W_c, W_{c-1} y W_{c-2}, como "0,1;2,3". Sin parejas: "-".
//     D: bloques de la disposición de W_{c-3}, separados por espacios. Una pareja se escribe "a+b".
//
// Método: fuerza bruta con la definición literal. No usa búsqueda con poda.
// Recorre toda disposición C de W_{c-2} y se queda con las continuaciones de D.
// Para cada una recorre toda disposición B de W_{c-1}. Para cada continuación B recorre toda E de W_c.
// Servir: V sirve a P si |V| = |P| y P <= V en el orden de Gale, o si |V| = |P| + 1 y V <= P + g.
// g es la letra nueva: la más pesada del destino. Una transición pide un servidor para cada prefijo propio.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
typedef uint32_t mask;
static inline int pc(mask x) { return __builtin_popcount(x); }
static inline bool leq(mask x, mask y) {            // orden de Gale, mismos tamaños
    for (int t = 0; (x >> t) != 0; ++t) if (pc(x >> t) > pc(y >> t)) return false;
    return true;
}
static bool sirve(mask p, mask v, int g) {
    int kp = pc(p), kv = pc(v);
    if (kv == kp) return leq(p, v);
    if (kv == kp + 1) return leq(v, p | (1u << g));
    return false;
}
static bool transicion(const std::vector<mask>& D, const std::vector<mask>& E, int g) {
    mask pe[20]; int ne = 0; mask acc = 0;
    for (size_t i = 0; i + 1 < E.size(); ++i) { acc |= E[i]; pe[ne++] = acc; }
    acc = 0;
    for (size_t i = 0; i + 1 < D.size(); ++i) {
        acc |= D[i];
        bool ok = false;
        for (int j = 0; j < ne && !ok; ++j) ok = sirve(acc, pe[j], g);
        if (!ok) return false;
    }
    return true;
}
static std::vector<mask> bloques(int n, const char* txt) {
    std::vector<mask> b; mask en = 0;
    if (std::strcmp(txt, "-") != 0) {
        std::string s = txt; size_t i = 0;
        while (i < s.size()) {
            size_t j = s.find(';', i); if (j == std::string::npos) j = s.size();
            int x, y; std::sscanf(s.substr(i, j - i).c_str(), "%d,%d", &x, &y);
            b.push_back((1u << x) | (1u << y)); en |= b.back();
            i = j + 1;
        }
    }
    for (int z = 0; z < n; ++z) if (!(en >> z & 1)) b.push_back(1u << z);
    std::sort(b.begin(), b.end());
    return b;
}
static void texto(const std::vector<mask>& X) {
    for (mask b : X) {
        if (pc(b) == 2) { int f = 1; std::printf("["); for (int z = 0; z < 32; ++z) if (b >> z & 1) { std::printf(f ? "%d" : " %d", z); f = 0; } std::printf("] "); }
        else std::printf("%d ", __builtin_ctz(b));
    }
}
struct Cuenta { long long nC, vivasC, paresCB, conE; };
static Cuenta recorre(int c, const char* wc, const char* wc1, const char* wc2, const std::vector<mask>& D, bool detalle) {
    std::vector<mask> blE = bloques(c, wc), blB = bloques(c - 1, wc1), blC = bloques(c - 2, wc2);
    Cuenta q = {0, 0, 0, 0};
    long long totC = 0, totB = 0;
    std::vector<mask> C = blC;
    do {
        ++totC;
        if (!transicion(D, C, c - 3)) continue;
        ++q.nC;
        long long b_aca = 0, e_aca = 0;
        std::vector<mask> B = blB;
        do {
            ++totB;
            if (!transicion(C, B, c - 2)) continue;
            ++b_aca;
            std::vector<mask> E = blE; bool hay = false;
            do { if (transicion(B, E, c - 1)) { hay = true; break; } } while (std::next_permutation(E.begin(), E.end()));
            if (hay) ++e_aca;
        } while (std::next_permutation(B.begin(), B.end()));
        if (detalle) { std::printf("  C = "); texto(C); std::printf(": continuaciones B %lld; con E %lld\n", b_aca, e_aca); }
        if (b_aca) ++q.vivasC;
        q.paresCB += b_aca; q.conE += e_aca;
    } while (std::next_permutation(C.begin(), C.end()));
    std::printf("  disposiciones C recorridas %lld; continuaciones de D %lld; con continuacion B %lld; disposiciones B recorridas %lld; pares (C,B) %lld; con E %lld\n",
                totC, q.nC, q.vivasC, totB, q.paresCB, q.conE);
    std::fflush(stdout);
    return q;
}
static std::vector<mask> lee(const char* txt) {
    std::vector<mask> D; std::string s = txt; size_t i = 0;
    while (i < s.size()) {
        size_t j = s.find(' ', i); if (j == std::string::npos) j = s.size();
        if (j > i) { int x, y; std::string t = s.substr(i, j - i); if (std::sscanf(t.c_str(), "%d+%d", &x, &y) == 2) D.push_back((1u << x) | (1u << y)); else D.push_back(1u << std::atoi(t.c_str())); }
        i = j + 1;
    }
    return D;
}
struct Ejemplo { int c; const char* wc; const char* wc1; const char* wc2; const char* D; };
int main(int argc, char** argv) {
    if (argc >= 6) {
        std::string d; for (int i = 5; i < argc; ++i) { d += argv[i]; d += ' '; }
        recorre(std::atoi(argv[1]), argv[2], argv[3], argv[4], lee(d.c_str()), true);
        return 0;
    }
    // Ejemplos con c = 14. La cima es {0,1},{2,3}. W_13 tiene {p,4} y {5,6}. W_12 tiene {a_1,7} y {8,9}. W_11 no tiene parejas.
    const Ejemplo ej[] = {
        {14, "0,1;2,3", "3,4;5,6", "4,7;8,9", "1 10 0 2 4 5 8 9 6 3 7"},
        {14, "0,1;2,3", "3,4;5,6", "4,7;8,9", "6 3 5 7 9 8 4 1 0 10 2"},
        {14, "0,1;2,3", "3,4;5,6", "4,7;8,9", "5 3 7 6 8 9 4 2 0 1 10"},
        {14, "0,1;2,3", "2,4;5,6", "2,7;8,9", "10 1 0 3 4 5 7 9 8 6 2"},
        {14, "0,1;2,3", "0,4;5,6", "0,7;8,9", "0 6 8 9 7 5 2 3 1 4 10"},
        {14, "0,1;2,3", "0,4;5,6", "0,7;8,9", "10 4 3 1 2 7 5 9 8 6 0"},
    };
    bool bien = true;
    for (const Ejemplo& e : ej) {
        std::printf("c = %d; W_c: %s; W_{c-1}: %s; W_{c-2}: %s; D = %s\n", e.c, e.wc, e.wc1, e.wc2, e.D);
        Cuenta q = recorre(e.c, e.wc, e.wc1, e.wc2, lee(e.D), false);
        // Se pide: D tiene continuación y ninguna cadena.
        if (!(q.nC > 0 && q.conE == 0)) { bien = false; std::printf("  NO ES UN EJEMPLO\n"); }
    }
    std::printf(bien ? "TODO BIEN\n" : "HAY ERRORES\n");
    return bien ? 0 : 1;
}
