// Programa de la nota «El paso abstracto por clases de peso». Ningún humano revisó este programa.
//
// Paso abstracto S -> Y en el modelo de un lado.
//   S: disposición de las letras de L, con bloques de una letra o de dos (parejas).
//   Y: disposición de L más la letra nueva g, con las parejas {a,b} y {e,f}, a < b < e < f.
//   Y continúa a S si todo prefijo propio de S tiene un prefijo propio de Y que lo sirve.
//   V sirve a P si |V| = |P| y P ⪯ V, o si |V| = |P| + 1 y V ⪯ P ∪ {g}.
//
// El programa decide «S tiene continuación» con la palabra de clases de S (Lema de clases de la nota).
// Cada letra de S fuera de a, b, e y f entra solo por su clase de peso:
//   clase 0: x < a;  clase 1: a < x < b;  clase 2: b < x < e;  clase 3: e < x < f;  clase 4: x > f.
// Rangos internos: clase0=0, a=1, clase1=2, b=3, clase2=4, e=5, clase3=6, f=7, clase4=8, g=9.
//
// Órdenes:
//   paso_por_clases prueba [casos] [semilla]
//       Autoprueba: sortea S con pesos y con cero a dos parejas, de 5 a 8 letras.
//       Compara la decisión por clases con la definición literal, que recorre toda Y.
//   paso_por_clases k maxpar [parte partes]
//       Recorre toda palabra del régimen con k letras fuera de a, b, e, f y hasta maxpar parejas en S.
//       Régimen: a anterior a b, y e y f entre a y b, por bloques.
//       Cuenta las palabras con continuación y las mínimas. Una palabra es mínima si tiene continuación
//       y la pierde con cada reducción: partir una pareja (en los dos órdenes) o quitar una letra suelta
//       fuera de a, b, e, f.
//       «contadas con pesos»: cada palabra mínima cuenta por sus disposiciones con pesos distintos.
//       parte y partes reparten el recorrido en procesos.
//
// Compilar: c++ -O2 -std=c++17 -o paso_por_clases paso_por_clases.cpp
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cstdint>
#include <vector>
#include <algorithm>
#include <random>
enum { RA = 1, RB = 3, RE = 5, RF = 7, RG = 9 };
struct Palabra { int nb; int len[20]; int sym[20][2]; };
static int letras(const Palabra& S) { int n = 0; for (int i = 0; i < S.nb; ++i) n += S.len[i]; return n; }

// ---- decisión por clases -------------------------------------------------
struct Dec {
    int N, nc[5], cut[24], cs[24][9];          // cs[m][t]: símbolos de rango <= t en el prefijo de tamaño m de S
    int rad[5]; std::vector<signed char> memo;
    int idx(const int* c, int fl, int bits) const { int x = 0; for (int k = 0; k < 5; ++k) x = x * (nc[k] + 1) + c[k]; return (x * 8 + bits) * 2 + fl; }
    static void cuentaY(const int* c, int bits, int* cy) {
        int r[10] = {0}; for (int k = 0; k < 5; ++k) r[2 * k] = c[k];
        if (bits & 1) { r[RA] = 1; r[RB] = 1; } if (bits & 2) { r[RE] = 1; r[RF] = 1; }
        int acc = 0; for (int t = 0; t < 9; ++t) { acc += r[t]; cy[t] = acc; }
    }
    bool I(int m, const int* cy) const { for (int t = 0; t < 9; ++t) if (cy[t] > cs[m][t]) return false; return true; }
    bool II(int m, const int* cy) const { for (int t = 0; t < 9; ++t) if (cy[t] < cs[m][t]) return false; return true; }
    bool baja(int* c, int bits, int fl, int v) {
        if (v == N + 1) return true;
        int id = idx(c, fl, bits); if (memo[id]) return memo[id] == 1;
        bool res = false;
        for (int op = 0; op < 8 && !res; ++op) {            // 0..4: clase; 5: [a b]; 6: [e f]; 7: g
            int len = 1, nbits = bits;
            if (op < 5) { if (c[op] == nc[op]) continue; }
            else if (op == 5) { if (bits & 1) continue; len = 2; nbits |= 1; }
            else if (op == 6) { if (bits & 2) continue; len = 2; nbits |= 2; }
            else { if (bits & 4) continue; nbits |= 4; }
            if (op < 5) ++c[op];
            int v2 = v + len, cy[9]; cuentaY(c, nbits, cy);
            bool ok = true;
            if (v >= 1 && v <= N - 1 && cut[v] && !fl) { if (len == 1) { if (!II(v, cy)) ok = false; } else ok = false; }
            if (ok && len == 2 && v + 1 <= N - 1 && cut[v + 1]) { if (!II(v + 1, cy)) ok = false; }
            if (ok) {
                int fl2 = 1; if (v2 <= N - 1 && cut[v2]) fl2 = I(v2, cy) ? 1 : 0;
                if (v2 <= N - 1 && !cut[v2]) fl2 = 1;
                res = baja(c, nbits, fl2, v2);
            }
            if (op < 5) --c[op];
        }
        memo[id] = res ? 1 : 2; return res;
    }
    bool viva(const Palabra& S) {
        N = letras(S); for (int k = 0; k < 5; ++k) nc[k] = 0; std::memset(cut, 0, sizeof cut);
        int r[10] = {0}, m = 0;
        for (int i = 0; i < S.nb; ++i) {
            for (int j = 0; j < S.len[i]; ++j) { int s = S.sym[i][j]; ++r[s]; if (s % 2 == 0) ++nc[s / 2]; }
            m += S.len[i]; if (m <= N - 1) { cut[m] = 1; int acc = 0; for (int t = 0; t < 9; ++t) { acc += r[t]; cs[m][t] = acc; } }
        }
        int tam = 1; for (int k = 0; k < 5; ++k) tam *= nc[k] + 1; memo.assign(tam * 16, 0);
        int c[5] = {0, 0, 0, 0, 0}; return baja(c, 0, 1, 0);
    }
};

// ---- definición literal, con pesos ---------------------------------------
static bool leq(std::vector<int> P, std::vector<int> V) { std::sort(P.begin(), P.end()); std::sort(V.begin(), V.end()); for (size_t i = 0; i < P.size(); ++i) if (P[i] > V[i]) return false; return true; }
static bool literal(const std::vector<std::vector<int>>& S, int a, int b, int e, int f, int g) {
    std::vector<std::vector<int>> bl; bl.push_back({a, b}); bl.push_back({e, f});
    for (int z = 0; z <= g; ++z) if (z != a && z != b && z != e && z != f) bl.push_back({z});
    std::vector<std::vector<int>> prefS; std::vector<int> acc;
    for (size_t i = 0; i + 1 < S.size(); ++i) { for (int z : S[i]) acc.push_back(z); prefS.push_back(acc); }
    std::vector<int> ord(bl.size()); for (size_t i = 0; i < ord.size(); ++i) ord[i] = (int)i;
    do {
        std::vector<std::vector<int>> prefY; std::vector<int> ay;
        for (size_t i = 0; i + 1 < ord.size(); ++i) { for (int z : bl[ord[i]]) ay.push_back(z); prefY.push_back(ay); }
        bool todo = true;
        for (auto& P : prefS) {
            bool ok = false;
            for (auto& V : prefY) {
                if (V.size() == P.size()) { if (leq(P, V)) { ok = true; break; } }
                else if (V.size() == P.size() + 1) { std::vector<int> Pg = P; Pg.push_back(g); if (leq(V, Pg)) { ok = true; break; } }
            }
            if (!ok) { todo = false; break; }
        }
        if (todo) return true;
    } while (std::next_permutation(ord.begin(), ord.end()));
    return false;
}
static int rango(int z, int a, int b, int e, int f) { return z < a ? 0 : z == a ? 1 : z < b ? 2 : z == b ? 3 : z < e ? 4 : z == e ? 5 : z < f ? 6 : z == f ? 7 : 8; }

static int autoprueba(long long casos, long long semilla) {
    std::mt19937_64 rng(semilla); Dec D; long long vivas = 0, mal = 0;
    for (long long it = 0; it < casos; ++it) {
        int N = 5 + (int)(rng() % 4);                       // 5 a 8 letras
        std::vector<int> perm(N); for (int i = 0; i < N; ++i) perm[i] = i; std::shuffle(perm.begin(), perm.end(), rng);
        std::vector<int> esp(N); for (int i = 0; i < N; ++i) esp[i] = i; std::shuffle(esp.begin(), esp.end(), rng); esp.resize(4); std::sort(esp.begin(), esp.end());
        int a = esp[0], b = esp[1], e = esp[2], f = esp[3];
        if (it % 2 == 0) {                                   // la mitad: régimen, para que haya más vivas
            std::vector<int> pos(N); for (int i = 0; i < N; ++i) pos[perm[i]] = i;
            std::vector<int> cuatro = {pos[a], pos[b], pos[e], pos[f]}; std::sort(cuatro.begin(), cuatro.end());
            perm[cuatro[0]] = a; perm[cuatro[3]] = b; if (rng() & 1) { perm[cuatro[1]] = e; perm[cuatro[2]] = f; } else { perm[cuatro[1]] = f; perm[cuatro[2]] = e; }
        }
        int np = (int)(rng() % 3);                           // 0 a 2 parejas en S
        std::vector<std::vector<int>> S; std::vector<int> une(N, 0);
        for (int q = 0; q < np; ++q) { int i = (int)(rng() % (N - 1)); if (une[i] || une[i + 1] || (i > 0 && une[i - 1] == 1)) continue;
            int x = perm[i], y = perm[i + 1]; if ((std::min(x, y) == a && std::max(x, y) == b) || (std::min(x, y) == e && std::max(x, y) == f)) continue; une[i] = 1; une[i + 1] = 2; }
        for (int i = 0; i < N; ++i) { if (une[i] == 1) { S.push_back({perm[i], perm[i + 1]}); ++i; } else S.push_back({perm[i]}); }
        Palabra W; W.nb = (int)S.size(); for (int i = 0; i < W.nb; ++i) { W.len[i] = (int)S[i].size(); for (int j = 0; j < W.len[i]; ++j) W.sym[i][j] = rango(S[i][j], a, b, e, f); }
        bool v1 = D.viva(W), v2 = literal(S, a, b, e, f, N);
        if (v1) ++vivas; if (v1 != v2) { ++mal; if (mal <= 5) { std::printf("DIFERENCIA clases=%d literal=%d N=%d esp=%d %d %d %d S=", v1, v2, N, a, b, e, f); for (auto& bl : S) { std::printf("["); for (int z : bl) std::printf("%d ", z); std::printf("] "); } std::printf("\n"); } }
    }
    std::printf("autoprueba: casos %lld, con continuacion %lld, diferencias %lld\n", casos, vivas, mal);
    return mal ? 1 : 0;
}

// ---- recorrido de palabras del régimen -----------------------------------
static const char* NOM[10] = {"0", "a", "1", "b", "2", "e", "3", "f", "4", "g"};
static void texto(const Palabra& S) { for (int i = 0; i < S.nb; ++i) { if (S.len[i] == 2) std::printf("[%s %s] ", NOM[S.sym[i][0]], NOM[S.sym[i][1]]); else std::printf("%s ", NOM[S.sym[i][0]]); } }
struct Rec {
    int k, maxpar, N, parte, partes; long long nseq = 0, palabras = 0, vivas = 0; long long minimas[8] = {0}; long long conpesos = 0; int seq[20]; Dec D; int impresas = 0, maximp = 400;
    bool es_minima(const Palabra& W) {
        for (int i = 0; i < W.nb; ++i) {
            if (W.len[i] == 1) { if (W.sym[i][0] % 2) continue; Palabra T; T.nb = 0; for (int q = 0; q < W.nb; ++q) if (q != i) { T.len[T.nb] = W.len[q]; T.sym[T.nb][0] = W.sym[q][0]; T.sym[T.nb][1] = W.sym[q][1]; ++T.nb; } if (D.viva(T)) return false; }
            else for (int o = 0; o < 2; ++o) { Palabra T; T.nb = 0; for (int q = 0; q < W.nb; ++q) { if (q != i) { T.len[T.nb] = W.len[q]; T.sym[T.nb][0] = W.sym[q][0]; T.sym[T.nb][1] = W.sym[q][1]; ++T.nb; } else { T.len[T.nb] = 1; T.sym[T.nb][0] = W.sym[q][o]; ++T.nb; T.len[T.nb] = 1; T.sym[T.nb][0] = W.sym[q][1 - o]; ++T.nb; } } if (D.viva(T)) return false; }
        }
        return true;
    }
    void une(int i, int np, Palabra& W) {               // arma los bloques desde la posición i de seq
        if (i == N) {
            ++palabras; if (!D.viva(W)) return; ++vivas;
            if (es_minima(W)) { ++minimas[np]; { long long mu = 1; int n[5] = {0}; for (int q = 0; q < W.nb; ++q) for (int j = 0; j < W.len[q]; ++j) if (W.sym[q][j] % 2 == 0) ++n[W.sym[q][j] / 2]; for (int c = 0; c < 5; ++c) for (int t = 2; t <= n[c]; ++t) mu *= t; for (int q = 0; q < W.nb; ++q) if (W.len[q] == 2 && W.sym[q][0] == W.sym[q][1]) mu /= 2; conpesos += mu; } if (impresas < maximp) { ++impresas; std::printf("  minima k=%d parejas=%d: ", k, np); texto(W); std::printf("\n"); } }
            return;
        }
        W.len[W.nb] = 1; W.sym[W.nb][0] = seq[i]; ++W.nb; une(i + 1, np, W); --W.nb;
        if (np < maxpar && i + 1 < N) {
            int x = seq[i], y = seq[i + 1]; if (x > y) return;                       // orden canónico dentro de la pareja
            if (x % 2 && y % 2) return;                                              // dos de a, b, e, f: fuera del régimen, o pareja prohibida
            W.len[W.nb] = 2; W.sym[W.nb][0] = x; W.sym[W.nb][1] = y; ++W.nb; une(i + 2, np + 1, W); --W.nb;
        }
    }
    void pone(int i, int extras, int fase) {             // fase: 0 antes de a; 1 tras a; 2 tras a y una de e,f; 3 tras e y f; 4 tras b
        if (i == N) { if ((nseq++ % partes) != parte) return; Palabra W; W.nb = 0; une(0, 0, W); return; }
        if (extras < k) for (int c = 0; c < 5; ++c) { seq[i] = 2 * c; pone(i + 1, extras + 1, fase); }
        if (fase == 0) { seq[i] = RA; pone(i + 1, extras, 1); }
        else if (fase == 1) { seq[i] = RE; usoE = true; pone(i + 1, extras, 2); seq[i] = RF; usoE = false; pone(i + 1, extras, 2); }
        else if (fase == 2) { seq[i] = usoE ? RF : RE; bool g = usoE; pone(i + 1, extras, 3); usoE = g; }
        else if (fase == 3) { seq[i] = RB; pone(i + 1, extras, 4); }
    }
    bool usoE = false;
};
int main(int argc, char** argv) {
    if (argc >= 2 && !std::strcmp(argv[1], "prueba")) return autoprueba(argc > 2 ? atoll(argv[2]) : 20000, argc > 3 ? atoll(argv[3]) : 1);
    if (argc < 3) { std::printf("uso: paso_por_clases prueba [casos] [semilla] | paso_por_clases k maxpar [parte partes]\n"); return 2; }
    Rec R; R.k = atoi(argv[1]); R.maxpar = atoi(argv[2]); R.N = 4 + R.k; R.parte = argc > 3 ? atoi(argv[3]) : 0; R.partes = argc > 4 ? atoi(argv[4]) : 1;
    R.pone(0, 0, 0);
    std::printf("k=%d maxpar=%d parte %d/%d: secuencias %lld, palabras %lld, vivas %lld, minimas por parejas: %lld %lld %lld %lld; minimas contadas con pesos: %lld\n", R.k, R.maxpar, R.parte, R.partes, R.nseq, R.palabras, R.vivas, R.minimas[0], R.minimas[1], R.minimas[2], R.minimas[3], R.conpesos);
    return 0;
}
