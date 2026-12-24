// revision_amalgama.cpp
//
// Programa del revisor independiente de AMALGAMA_CASOS_CHICOS.md.
// 24 de diciembre de 2026. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch.
// Ningún humano revisó este programa.
//
// Escrito desde las definiciones de la nota (§1), de LG1 (§2 a §5) y del puente (§3).
// No usa el control del autor ni su registro.
//
// Modelo: orden por peso puro, pila de un lado. Letras = rangos de peso.
// X ⪯ Y (Gale): para todo umbral t, #{x en X: x>=t} <= #{y en Y: y>=t}.
// A -> B con letra nueva g: todo prefijo P de A tiene un prefijo V de B con
//   (i) |V|=|P| y P ⪯ V, o (ii) |V|=|P|+1 y V ⪯ P+g.
//
// Compilar: clang++ -O2 -std=c++17 -o revision_amalgama revision_amalgama.cpp
// Correr:   ./revision_amalgama todo        (partes 0 P L K E S T F J V C Z U A)
//           ./revision_amalgama N N2        (listas universales con c=9; lento)
//           ./revision_amalgama B           (control negativo de la bondad)
//           ./revision_amalgama Z2          (segunda vuelta: z al final con todo orden de phi)
// Partes: 0 autopruebas; P Proposición AF; L Lema TA y variantes; K fila 11 de LG1;
//         E ejemplos sueltos; S Corolario AF; T Corolario TA; F z en una pareja;
//         J tirar y empujar; V vecinas o jugada, e hipótesis de LG1; C lista común;
//         Z z al final; U listas universales con c<=8; A Observación V (en la nota
//         nueva, «Observación de varias parejas»);
//         N listas universales con c=9 y una pareja; N2 con c=9 y dos parejas o más;
//         B todos los sistemas de 6 y 7 puntos: cuenta los malos;
//         Z2 toda M de la Proposición AF en el caso 4, con z al final.

#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <vector>
#include <array>
#include <algorithm>
#include <string>
#include <random>

using namespace std;
typedef uint32_t Mask;
typedef vector<Mask> Disp;

static const int NL = 10;            // letras 0..9
static const int NM = 1 << NL;
static uint8_t GT[NM][NM];           // GT[X][Y] = (X ⪯ Y)

static inline int pc(Mask x) { return __builtin_popcount(x); }
static inline Mask bit(int i) { return 1u << i; }
static inline int hi(Mask x) { return 31 - __builtin_clz(x); }
static inline int lo(Mask x) { return __builtin_ctz(x); }

// ---------------------------------------------------------------- primitivas

// Gale por umbrales, literal. El umbral 0 compara los tamaños.
static bool galeLit(Mask X, Mask Y) {
    for (int t = 0; t < NL; t++) {
        Mask h = ((1u << NL) - 1) & ~((1u << t) - 1);
        if (pc(X & h) > pc(Y & h)) return false;
    }
    return true;
}

// Gale por comparación ordenada (segunda forma, para la autoprueba):
// X ⪯ Y sii |X|<=|Y| y la j-ésima más pesada de X no supera a la j-ésima más pesada de Y.
static bool galeOrd(Mask X, Mask Y) {
    if (pc(X) > pc(Y)) return false;
    vector<int> x, y;
    for (int i = NL - 1; i >= 0; i--) { if (X >> i & 1) x.push_back(i); if (Y >> i & 1) y.push_back(i); }
    for (size_t j = 0; j < x.size(); j++) if (x[j] > y[j]) return false;
    return true;
}

static void initGT() {
    for (int X = 0; X < NM; X++)
        for (int Y = 0; Y < NM; Y++) GT[X][Y] = galeLit(X, Y);
}

static Mask minus_max(Mask X) { return X ? (X & ~bit(hi(X))) : 0; }

static vector<Mask> prefixes(const Disp& d) {
    vector<Mask> p(1, 0);
    Mask a = 0;
    for (Mask b : d) { a |= b; p.push_back(a); }
    return p;
}

static const int SZ = NL + 4;
static void bySize(const vector<Mask>& pre, int* s) {
    for (int i = 0; i < SZ; i++) s[i] = -1;
    for (Mask P : pre) s[pc(P)] = (int)P;
}

// Transición literal: recorre todo prefijo viejo y todo prefijo nuevo.
static bool transLit(const Disp& A, const Disp& B, int g) {
    vector<Mask> pa = prefixes(A), pb = prefixes(B);
    for (Mask P : pa) {
        bool ok = false;
        for (Mask V : pb) {
            int p = pc(P), v = pc(V);
            if (v == p && galeLit(P, V)) { ok = true; break; }
            if (v == p + 1 && galeLit(V, P | bit(g))) { ok = true; break; }
        }
        if (!ok) return false;
    }
    return true;
}

// Transición rápida: los prefijos nuevos están encajados; hay a lo sumo uno por tamaño.
static bool transFast(const vector<Mask>& pa, const int* sb, int g) {
    for (Mask P : pa) {
        int p = pc(P);
        int v = sb[p];
        if (v >= 0 && GT[P][v]) continue;
        int w = sb[p + 1];
        if (w >= 0 && GT[w][P | bit(g)]) continue;
        return false;
    }
    return true;
}
static bool transF(const Disp& A, const Disp& B, int g) {
    int sb[SZ];
    bySize(prefixes(B), sb);
    return transFast(prefixes(A), sb, g);
}

static bool hasPair(const vector<Mask>& m, Mask p) { return find(m.begin(), m.end(), p) != m.end(); }

static bool isDispOf(const Disp& d, Mask letters, const vector<Mask>& pairs) {
    Mask u = 0;
    for (Mask b : d) {
        if (b & u) return false;
        u |= b;
        int k = pc(b);
        if (k < 1 || k > 2) return false;
        if (k == 2 && !hasPair(pairs, b)) return false;
    }
    if (u != letters) return false;
    for (Mask p : pairs) if (!hasPair(d, p)) return false;
    return true;
}

static Disp wordBlocks(Mask letters, const vector<Mask>& pairs) {
    Disp b;
    Mask used = 0;
    for (Mask p : pairs) { b.push_back(p); used |= p; }
    for (int x = 0; x < NL; x++) if ((letters >> x & 1) && !(used >> x & 1)) b.push_back(bit(x));
    sort(b.begin(), b.end());
    return b;
}

static void matchingsRec(Mask rem, vector<Mask>& cur, vector<vector<Mask>>& out) {
    if (!rem) { out.push_back(cur); return; }
    int x = lo(rem);
    Mask r2 = rem & ~bit(x);
    matchingsRec(r2, cur, out);
    for (Mask t = r2; t; t &= t - 1) {
        int y = lo(t);
        cur.push_back(bit(x) | bit(y));
        matchingsRec(r2 & ~bit(y), cur, out);
        cur.pop_back();
    }
}
static vector<vector<Mask>> matchings(Mask letters) {
    vector<vector<Mask>> out;
    vector<Mask> cur;
    matchingsRec(letters, cur, out);
    return out;
}
static bool noCommonPairs(const vector<Mask>& a, const vector<Mask>& b) {
    for (Mask p : a) if (hasPair(b, p)) return false;
    return true;
}
static void partners(const vector<Mask>& m, int* part) {
    for (int i = 0; i < NL; i++) part[i] = -1;
    for (Mask p : m) { int x = lo(p), y = hi(p); part[x] = y; part[y] = x; }
}

static string sdisp(const Disp& d) {
    string s;
    for (Mask b : d) {
        if (!s.empty()) s += " ";
        if (pc(b) == 1) s += to_string(lo(b));
        else s += "[" + to_string(lo(b)) + " " + to_string(hi(b)) + "]";
    }
    return s.empty() ? "(vacía)" : s;
}
static string spairs(const vector<Mask>& m) {
    vector<Mask> s = m;
    sort(s.begin(), s.end(), [](Mask x, Mask y) { return lo(x) < lo(y); });
    string r = "{";
    for (size_t i = 0; i < s.size(); i++) { if (i) r += ","; r += to_string(lo(s[i])) + to_string(hi(s[i])); }
    return r + "}";
}
// pares escritos en decimal: 34 -> {3,4}; 3 -> {0,3}. Se ordenan como los da matchings().
static vector<Mask> P2(std::initializer_list<int> v) {
    vector<Mask> r;
    for (int x : v) r.push_back(bit(x / 10) | bit(x % 10));
    return r;
}
static bool samePairs(vector<Mask> a, vector<Mask> b) {
    sort(a.begin(), a.end());
    sort(b.begin(), b.end());
    return a == b;
}

// Lista U_j: letras 0..c-4 crecientes, con c-3 en el lugar j (desde 0).
static Disp listU(int c, int j) {
    Disp d;
    int k = 0;
    for (int pos = 0; pos <= c - 3; pos++) {
        if (pos == j) d.push_back(bit(c - 3));
        else d.push_back(bit(k++));
    }
    return d;
}
static Disp listI(int n) { Disp d; for (int x = 0; x < n; x++) d.push_back(bit(x)); return d; }
static Disp minusLetter(const Disp& D, int x) {   // quita x; su compañera queda suelta en su lugar
    Disp r;
    for (Mask b : D) { Mask t = b & ~bit(x); if (t) r.push_back(t); }
    return r;
}

// ---------------------------------------------------- búsqueda de continuación
// ¿Hay una disposición B de la palabra nueva (bloques dados) con A -> B?
// Recorrido con memoria sobre los conjuntos de bloques ya puestos.
// Estado (V, f): V = prefijo nuevo actual; f = el prefijo viejo de tamaño |V|
// ya está servido por (i). Los prefijos viejos más chicos ya están servidos.
struct Cont {
    int as[SZ];
    int g, nb, zlast;
    Disp blk;
    vector<uint8_t> vis;
    vector<int> path;
    bool dfs(int sub, Mask V, int f) {
        if (sub == (1 << nb) - 1) return true;
        int key = (sub << 1) | f;
        if (vis[key]) return false;
        vis[key] = 1;
        int v = pc(V);
        for (int i = 0; i < nb; i++) {
            if (sub >> i & 1) continue;
            int nsub = sub | (1 << i);
            if (i == zlast && nsub != (1 << nb) - 1) continue;
            Mask b = blk[i];
            Mask V2 = V | b;
            int v2 = v + pc(b);
            if (pc(b) == 1) {
                // el prefijo viejo de tamaño v, si sigue pendiente, solo puede servirse ahora por (ii)
                if (as[v] >= 0 && !f && !GT[V2][as[v] | bit(g)]) continue;
            } else {
                // no hay prefijo nuevo de tamaño v+1
                if (as[v] >= 0 && !f) continue;
                if (as[v + 1] >= 0 && !GT[V2][as[v + 1] | bit(g)]) continue;
            }
            int f2 = (as[v2] >= 0) ? GT[as[v2]][V2] : 1;
            path.push_back(i);
            if (dfs(nsub, V2, f2)) return true;
            path.pop_back();
        }
        return false;
    }
    bool solve(const vector<Mask>& oldPre, const Disp& newBlocks, int g_, int zl, Disp* out) {
        for (int i = 0; i < SZ; i++) as[i] = -1;
        for (Mask P : oldPre) as[pc(P)] = (int)P;
        g = g_; blk = newBlocks; nb = (int)blk.size(); zlast = zl;
        vis.assign((size_t)2 << nb, 0);
        path.clear();
        bool ok = dfs(0, 0, 1);
        if (ok && out) { out->clear(); for (int i : path) out->push_back(blk[i]); }
        return ok;
    }
};
static Cont CS;

// zl: índice en newBlocks del bloque que debe ir último, o -1.
static bool contExists(const Disp& A, const Disp& newBlocks, int g, int zl = -1, Disp* out = nullptr) {
    Disp tmp;
    bool ok = CS.solve(prefixes(A), newBlocks, g, zl, &tmp);
    if (ok) {
        // toda continuación hallada se revisa con la definición literal
        if (!transLit(A, tmp, g)) { printf("ERROR: continuación inválida\n"); exit(1); }
        if (out) *out = tmp;
    }
    return ok;
}
static int idxOf(const Disp& blocks, Mask b) {
    for (size_t i = 0; i < blocks.size(); i++) if (blocks[i] == b) return (int)i;
    return -1;
}

// Cadena D -> M -> E. W_{c-1}: letras 0..n, parejas nu. W_c: letras 0..n+1, parejas mu.
static bool chainFrom(const Disp& D, int n, const vector<Mask>& nu, const vector<Mask>& mu,
                      bool zlastE, Disp* Mo = nullptr, Disp* Eo = nullptr) {
    int z = n + 1;
    Mask L1 = (1u << (n + 1)) - 1;
    Disp bM = wordBlocks(L1, nu), bE = wordBlocks(L1 | bit(z), mu);
    int zl = zlastE ? idxOf(bE, bit(z)) : -1;
    int sb[SZ];
    vector<Mask> pD = prefixes(D);
    do {
        bySize(prefixes(bM), sb);
        if (!transFast(pD, sb, n)) continue;
        Disp E;
        if (contExists(bM, bE, z, zl, &E)) {
            if (!transLit(D, bM, n)) { printf("ERROR: D->M\n"); exit(1); }
            if (Mo) *Mo = bM;
            if (Eo) *Eo = E;
            return true;
        }
    } while (next_permutation(bM.begin(), bM.end()));
    return false;
}

static double secs() { return (double)clock() / CLOCKS_PER_SEC; }
static void cabecera(const char* s) { printf("\n==================== %s\n", s); fflush(stdout); }
static void pie(double t0) { printf("   [procesador de la parte: %.1f s]\n", secs() - t0); fflush(stdout); }

// ------------------------------------------------------ sistemas y bondad
static void allSystemsRec(int p, const vector<array<int, 3>>& T, size_t i, uint64_t cov, vector<array<int, 3>>& cur,
                          vector<pair<vector<array<int, 3>>, uint64_t>>& out) {
    if (i == T.size()) { out.push_back({cur, cov}); return; }
    allSystemsRec(p, T, i + 1, cov, cur, out);
    auto t = T[i];
    uint64_t q = (1ull << (t[0] * p + t[1])) | (1ull << (t[0] * p + t[2])) | (1ull << (t[1] * p + t[2]));
    if (cov & q) return;
    cur.push_back(t);
    allSystemsRec(p, T, i + 1, cov | q, cur, out);
    cur.pop_back();
}
// todos los sistemas de ternas sobre los puntos 0..p-1 (p<=8), con sus pares cubiertos
static vector<pair<vector<array<int, 3>>, uint64_t>> allSystems(int p) {
    vector<array<int, 3>> T;
    for (int a = 0; a < p; a++) for (int b = a + 1; b < p; b++) for (int c = b + 1; c < p; c++) T.push_back({a, b, c});
    vector<pair<vector<array<int, 3>>, uint64_t>> out;
    vector<array<int, 3>> cur;
    allSystemsRec(p, T, 0, 0, cur, out);
    return out;
}

static vector<vector<Mask>> wordPairs(int N, const vector<array<int, 3>>& tri) {
    vector<vector<Mask>> pairs(N);
    for (auto& t : tri) {
        int a = min({t[0], t[1], t[2]}), c = max({t[0], t[1], t[2]});
        int b = t[0] + t[1] + t[2] - a - c;
        pairs[c].push_back(bit(a) | bit(b));
    }
    return pairs;
}

// ¿El sistema (puntos 0..N-1) tiene pila de un lado en el orden puro?
static bool isGood(int N, const vector<array<int, 3>>& tri) {
    if (N <= 2) return true;
    auto pairs = wordPairs(N, tri);
    vector<Disp> R(1, Disp());   // disposiciones alcanzables de W_0 (vacía)
    for (int k = 1; k <= N - 2; k++) {
        Disp blocks = wordBlocks((1u << k) - 1, pairs[k]);
        vector<vector<Mask>> preR;
        for (auto& D : R) preR.push_back(prefixes(D));
        vector<Disp> R2;
        int sb[SZ];
        do {
            bySize(prefixes(blocks), sb);
            for (auto& pD : preR) if (transFast(pD, sb, k - 1)) { R2.push_back(blocks); break; }
        } while (next_permutation(blocks.begin(), blocks.end()));
        R.swap(R2);
        if (R.empty()) return false;
    }
    int k = N - 1;
    Disp blocks = wordBlocks((1u << k) - 1, pairs[k]);
    for (auto& D : R) if (contExists(D, blocks, k - 1)) return true;
    return false;
}
// Cantidad de disposiciones alcanzables de cada palabra, literal (autoprueba).
static vector<int> reachLit(int N, const vector<array<int, 3>>& tri) {
    auto pairs = wordPairs(N, tri);
    vector<Disp> R(1, Disp());
    vector<int> cnt;
    for (int k = 1; k <= N - 1; k++) {
        Disp blocks = wordBlocks((1u << k) - 1, pairs[k]);
        vector<Disp> R2;
        do {
            for (auto& D : R) if (transLit(D, blocks, k - 1)) { R2.push_back(blocks); break; }
        } while (next_permutation(blocks.begin(), blocks.end()));
        R.swap(R2);
        cnt.push_back((int)R.size());
    }
    return cnt;
}

// ------------------------------------------------------------------ parte 0
static void parte0() {
    double t0 = secs();
    cabecera("Parte 0: autopruebas");
    long long bad = 0;
    for (int X = 0; X < NM; X++) for (int Y = 0; Y < NM; Y++) if (galeLit(X, Y) != galeOrd(X, Y)) bad++;
    printf("Gale por umbrales vs por orden: %d pares, %lld diferencias\n", NM * NM, bad);
    printf("Emparejamientos de 0..9 letras:");
    for (int m = 0; m <= 9; m++) printf(" %zu", matchings((1u << m) - 1).size());
    printf("  (esperado 1 1 2 4 10 26 76 232 764 2620)\n");
    mt19937 rng(12345);
    long long ntr = 0, dtr = 0, ncont = 0, dcont = 0;
    for (int it = 0; it < 4000; it++) {
        int m = 1 + rng() % 5;        // letras viejas 0..m-1, letra nueva m
        Mask Lold = (1u << m) - 1, Lnew = (1u << (m + 1)) - 1;
        auto mo = matchings(Lold), mn = matchings(Lnew);
        auto& po = mo[rng() % mo.size()];
        auto& pn = mn[rng() % mn.size()];
        Disp A = wordBlocks(Lold, po), B = wordBlocks(Lnew, pn);
        shuffle(A.begin(), A.end(), rng);
        bool anyB = false;
        do {
            bool a = transLit(A, B, m), b = transF(A, B, m);
            ntr++;
            if (a != b) dtr++;
            if (a) anyB = true;
        } while (next_permutation(B.begin(), B.end()));
        bool dp = contExists(A, wordBlocks(Lnew, pn), m);
        ncont++;
        if (dp != anyB) dcont++;
    }
    printf("Transición rápida vs literal: %lld pares, %lld diferencias\n", ntr, dtr);
    printf("Búsqueda de continuación vs fuerza bruta: %lld casos, %lld diferencias\n", ncont, dcont);
    long long nz = 0, dz = 0;
    for (int it = 0; it < 3000; it++) {
        int m = 1 + rng() % 5;
        Mask Lold = (1u << m) - 1;
        auto mo = matchings(Lold);
        auto& po = mo[rng() % mo.size()];
        auto& pn = mo[rng() % mo.size()];   // la letra nueva m queda suelta
        Disp A = wordBlocks(Lold, po);
        shuffle(A.begin(), A.end(), rng);
        Disp B0 = wordBlocks(Lold, pn);
        bool any = false;
        do { Disp B = B0; B.push_back(bit(m)); if (transLit(A, B, m)) any = true; } while (next_permutation(B0.begin(), B0.end()));
        Disp bE = wordBlocks(Lold | bit(m), pn);
        bool dp = contExists(A, bE, m, idxOf(bE, bit(m)));
        nz++;
        if (dp != any) dz++;
    }
    printf("Continuación con la letra nueva al final vs fuerza bruta: %lld casos, %lld diferencias\n", nz, dz);
    // bondad: alcanzables literales vs isGood, en sistemas al azar de 4 a 6 puntos
    long long ns = 0, ds = 0, malos = 0;
    for (int it = 0; it < 300; it++) {
        int N = 4 + rng() % 3;
        vector<array<int, 3>> T;
        for (int a = 0; a < N; a++) for (int b = a + 1; b < N; b++) for (int c = b + 1; c < N; c++) T.push_back({a, b, c});
        shuffle(T.begin(), T.end(), rng);
        vector<array<int, 3>> tri;
        vector<vector<int>> used(N, vector<int>(N, 0));
        for (auto& t : T) {
            if (rng() % 3 == 0) continue;
            if (used[t[0]][t[1]] || used[t[0]][t[2]] || used[t[1]][t[2]]) continue;
            used[t[0]][t[1]] = used[t[0]][t[2]] = used[t[1]][t[2]] = 1;
            tri.push_back(t);
        }
        auto cnt = reachLit(N, tri);
        bool lit = cnt.back() > 0;
        bool fast = isGood(N, tri);
        ns++;
        if (lit != fast) ds++;
        if (!lit) malos++;
    }
    printf("Bondad rápida vs literal: %lld sistemas de 4 a 6 puntos, %lld diferencias, %lld malos\n", ns, ds, malos);
    pie(t0);
}

// ------------------------------------------------------------------ parte P
static void parteP() {
    double t0 = secs();
    cabecera("Parte P: Proposición AF, construcción de la nota, definición literal");
    printf("W_{c-2} sin parejas; W_{c-1} = {ab} con a<b<=n; z suelta; mu sin {ab}.\n");
    printf("Tres órdenes de phi: creciente; inverso con cada pareja invertida en hat-phi; al azar.\n");
    mt19937 rng(777);
    long long totAll = 0, failAll = 0;
    for (int c = 4; c <= 10; c++) {
        int n = c - 2, z = n + 1;
        Mask L1 = (1u << (n + 1)) - 1;
        auto mus = matchings(L1);
        long long cnt = 0, fail = 0, caso[5] = {0, 0, 0, 0, 0}, bn = 0;
        Disp I = listI(n);
        for (int a = 0; a <= n; a++) for (int b = a + 1; b <= n; b++) {
            Mask ab = bit(a) | bit(b);
            for (auto& mu : mus) {
                if (hasPair(mu, ab)) continue;
                int part[NL];
                partners(mu, part);
                int ap = part[a], bp = part[b];
                Mask F = L1 & ~ab;
                if (ap >= 0) F &= ~bit(ap);
                if (bp >= 0) F &= ~bit(bp);
                bool okF = true;   // toda pareja de mu con una letra en F tiene la otra en F
                for (Mask p : mu) if ((p & F) && (p & ~F)) okF = false;
                int cs = -1;
                for (int ord = 0; ord < 3; ord++) {
                    Disp phi;
                    for (int x = 0; x <= n; x++) if (F >> x & 1) {
                        if (part[x] < 0) phi.push_back(bit(x));
                        else if (part[x] > x) phi.push_back(bit(x) | bit(part[x]));
                    }
                    if (ord == 1) reverse(phi.begin(), phi.end());
                    if (ord == 2) shuffle(phi.begin(), phi.end(), rng);
                    Disp M, E;
                    for (Mask bl : phi) {
                        if (pc(bl) == 1) M.push_back(bl);
                        else {
                            bool hiFirst = (ord == 1) || (ord == 2 && (rng() & 1));
                            if (!hiFirst) { M.push_back(bit(lo(bl))); M.push_back(bit(hi(bl))); }
                            else { M.push_back(bit(hi(bl))); M.push_back(bit(lo(bl))); }
                        }
                    }
                    if (ap >= 0) M.push_back(bit(ap));
                    if (bp >= 0) M.push_back(bit(bp));
                    M.push_back(ab);
                    E = phi;
                    if (ap < 0 && bp < 0) { cs = 0; E.push_back(bit(a)); E.push_back(bit(b)); E.push_back(bit(z)); }
                    else if (ap >= 0 && bp < 0) { cs = 1; E.push_back(bit(a) | bit(ap)); E.push_back(bit(b)); E.push_back(bit(z)); }
                    else if (ap < 0 && bp >= 0) { cs = 2; E.push_back(bit(b) | bit(bp)); E.push_back(bit(a)); E.push_back(bit(z)); }
                    else if (bp < a) { cs = 3; E.push_back(bit(a) | bit(ap)); E.push_back(bit(b) | bit(bp)); E.push_back(bit(z)); }
                    else { cs = 4; E.push_back(bit(a) | bit(ap)); E.push_back(bit(z)); E.push_back(bit(b) | bit(bp)); }
                    bool ok = okF && isDispOf(M, L1, {ab}) && isDispOf(E, L1 | bit(z), mu)
                              && transLit(I, M, n) && transLit(M, E, z);
                    if (!ok) {
                        if (fail < 3) printf("  FALLA c=%d ab=%d%d mu=%s M=%s E=%s\n", c, a, b, spairs(mu).c_str(), sdisp(M).c_str(), sdisp(E).c_str());
                        fail++;
                    }
                    if (c == 7 && a == 0 && b == 1 && samePairs(mu, P2({3, 14, 25})) && ord == 0)
                        printf("  Ejemplo del §2.1 (c=7, ab=01, mu={03,14,25}): caso %d, M = %s, E = %s, I->M %s, M->E %s\n",
                               cs, sdisp(M).c_str(), sdisp(E).c_str(), transLit(I, M, n) ? "sí" : "no", transLit(M, E, z) ? "sí" : "no");
                }
                cnt++;
                caso[cs]++;
                if (b == n) bn++;
            }
        }
        printf("c=%d: ternas (a,b,mu) %lld (con b=n: %lld); casos 0..4: %lld %lld %lld %lld %lld; fallas (tres órdenes) %lld\n",
               c, cnt, bn, caso[0], caso[1], caso[2], caso[3], caso[4], fail);
        totAll += cnt;
        failAll += fail;
    }
    printf("TOTAL Parte P: %lld ternas, %lld fallas\n", totAll, failAll);
    pie(t0);
}

// ------------------------------------------------------------------ parte L
// variante 0: la nota (x_{2k} = la más pesada del ciclo; E empieza con [x1 x_{2k}]; z al final)
// variante 1: control negativo de la nota (lo mismo con la más liviana)
// variante 2: Filas sueltas, Lema 3, y Último punto libre, Lema B, condición 1
//             (z1 la más liviana; M: (z1z2)(z3z4)..., E: (z2z3)...(z_{2l} z1); z al final)
// variante 3: Rectas de tres, Lema T (y1 la más liviana, {y1,y2} en mu;
//             E: z primero y después (y1y2)(y3y4)...; M: (y2y3)...(y_{2c} y1))
static void buildTA(int n, const vector<Mask>& nu, const vector<Mask>& mu, int variant, Disp& M, Disp& E) {
    int z = n + 1;
    int pn[NL], pm[NL];
    partners(nu, pn);
    partners(mu, pm);
    M.clear(); E.clear();
    if (variant == 3) E.push_back(bit(z));
    vector<int> seen(n + 1, 0);
    for (int s = 0; s <= n; s++) {
        if (seen[s]) continue;
        vector<int> comp, st(1, s);
        seen[s] = 1;
        while (!st.empty()) {
            int x = st.back(); st.pop_back();
            comp.push_back(x);
            for (int y : {pn[x], pm[x]}) if (y >= 0 && !seen[y]) { seen[y] = 1; st.push_back(y); }
        }
        bool cycle = true;
        for (int x : comp) if (pn[x] < 0 || pm[x] < 0) cycle = false;
        if (!cycle) {
            int s0 = -1;
            for (int x : comp) if ((pn[x] < 0 || pm[x] < 0) && (s0 < 0 || x < s0)) s0 = x;
            vector<int> path;
            int prev = -1, cur = s0;
            while (cur >= 0) {
                path.push_back(cur);
                int nx = -1;
                if (pn[cur] >= 0 && pn[cur] != prev) nx = pn[cur];
                else if (pm[cur] >= 0 && pm[cur] != prev) nx = pm[cur];
                prev = cur; cur = nx;
            }
            for (size_t i = 0; i < path.size();) {
                if (i + 1 < path.size() && pn[path[i]] == path[i + 1]) { M.push_back(bit(path[i]) | bit(path[i + 1])); i += 2; }
                else { M.push_back(bit(path[i])); i++; }
            }
            for (size_t i = 0; i < path.size();) {
                if (i + 1 < path.size() && pm[path[i]] == path[i + 1]) { E.push_back(bit(path[i]) | bit(path[i + 1])); i += 2; }
                else { E.push_back(bit(path[i])); i++; }
            }
        } else {
            int mx = *max_element(comp.begin(), comp.end()), mn = *min_element(comp.begin(), comp.end());
            if (variant == 0 || variant == 1) {
                int m = (variant == 0) ? mx : mn;
                vector<int> x;          // x[0]=x_1 ... x[K-1]=x_{2k}=m
                int cur = pm[m];
                while (true) {
                    x.push_back(cur);
                    int y = pn[cur];
                    x.push_back(y);
                    if (y == m) break;
                    cur = pm[y];
                }
                int K = (int)x.size();
                for (int i = 0; i < K; i += 2) M.push_back(bit(x[i]) | bit(x[i + 1]));
                E.push_back(bit(x[0]) | bit(x[K - 1]));
                for (int i = 1; i + 1 <= K - 2; i += 2) E.push_back(bit(x[i]) | bit(x[i + 1]));
            } else if (variant == 2) {
                vector<int> w;          // w[0]=z_1 (la más liviana), {w0,w1} en nu
                int cur = mn;
                while (true) {
                    w.push_back(cur);
                    int y = pn[cur];
                    w.push_back(y);
                    int nx = pm[y];
                    if (nx == mn) break;
                    cur = nx;
                }
                int K = (int)w.size();
                for (int i = 0; i < K; i += 2) M.push_back(bit(w[i]) | bit(w[i + 1]));
                for (int i = 1; i + 1 < K; i += 2) E.push_back(bit(w[i]) | bit(w[i + 1]));
                E.push_back(bit(w[K - 1]) | bit(w[0]));
            } else {
                vector<int> y;          // y[0]=y_1 (la más liviana), {y0,y1} en mu
                int cur = mn;
                while (true) {
                    y.push_back(cur);
                    int t = pm[cur];
                    y.push_back(t);
                    int nx = pn[t];
                    if (nx == mn) break;
                    cur = nx;
                }
                int K = (int)y.size();
                for (int i = 0; i < K; i += 2) E.push_back(bit(y[i]) | bit(y[i + 1]));
                for (int i = 1; i + 1 < K; i += 2) M.push_back(bit(y[i]) | bit(y[i + 1]));
                M.push_back(bit(y[K - 1]) | bit(y[0]));
            }
        }
    }
    if (variant != 3) E.push_back(bit(z));
}

static void parteL() {
    double t0 = secs();
    cabecera("Parte L: Lema TA y variantes, todo par (nu, mu) sin parejas comunes");
    const char* nom[4] = {"nota (máximo al final)", "control negativo (mínimo al final)",
                          "Filas sueltas L3 / ULP Lema B cond. 1 (mínimo al principio)", "Rectas de tres, Lema T (z primero)"};
    long long tot = 0, fails[4] = {0, 0, 0, 0}, litChecked = 0, litDiff = 0, conCiclo = 0;
    for (int c = 3; c <= 10; c++) {
        int n = c - 2, z = n + 1;
        Mask L1 = (1u << (n + 1)) - 1;
        auto ms = matchings(L1);
        long long cnt = 0, f[4] = {0, 0, 0, 0}, cic = 0;
        for (auto& nu : ms) for (auto& mu : ms) {
            if (!noCommonPairs(nu, mu)) continue;
            cnt++;
            Disp Mv[4], Ev[4];
            for (int v = 0; v < 4; v++) {
                Disp& M = Mv[v];
                Disp& E = Ev[v];
                buildTA(n, nu, mu, v, M, E);
                if (!isDispOf(M, L1, nu) || !isDispOf(E, L1 | bit(z), mu)) { printf("ERROR de construcción v=%d\n", v); exit(1); }
                bool ok = transF(M, E, z);
                if (c <= 7) { bool okl = transLit(M, E, z); litChecked++; if (okl != ok) litDiff++; }
                if (!ok) {
                    if (fails[v] + f[v] == 0)
                        printf("  primera falla de la variante «%s»: c=%d nu=%s mu=%s M=%s E=%s\n", nom[v], c,
                               spairs(nu).c_str(), spairs(mu).c_str(), sdisp(M).c_str(), sdisp(E).c_str());
                    f[v]++;
                }
            }
            if (Mv[0] != Mv[1] || Ev[0] != Ev[1]) cic++;
            if (c == 5 && samePairs(nu, P2({1, 23})) && samePairs(mu, P2({2, 13}))) {
                for (int v = 0; v < 4; v++)
                    printf("  Ejemplo del §2.3 (c=5, nu={01,23}, mu={02,13}), variante «%s»: M = %s, E = %s, M->E %s\n",
                           nom[v], sdisp(Mv[v]).c_str(), sdisp(Ev[v]).c_str(), transLit(Mv[v], Ev[v], z) ? "sí" : "no");
            }
        }
        printf("c=%d: pares %lld (con ciclo: %lld); fallas por variante: %lld %lld %lld %lld\n",
               c, cnt, cic, f[0], f[1], f[2], f[3]);
        tot += cnt;
        conCiclo += cic;
        for (int v = 0; v < 4; v++) fails[v] += f[v];
    }
    printf("TOTAL Parte L: %lld pares (c=3..10); con ciclo: %lld\n", tot, conCiclo);
    for (int v = 0; v < 4; v++) printf("  variante «%s»: %lld fallas\n", nom[v], fails[v]);
    printf("Comprobación literal con c<=7: %lld transiciones, %lld diferencias con la rápida\n", litChecked, litDiff);
    pie(t0);
}

// ------------------------------------------------------------------ partes S y T
static void parteS() {
    double t0 = secs();
    cabecera("Parte S: Corolario AF; sistemas con las hipótesis, prefijo 0..c-3 cualquiera");
    long long tot = 0, malos = 0;
    for (int c = 4; c <= 7; c++) {
        int N = c + 1, p = c - 2;     // prefijo: puntos 0..c-3
        auto sys = allSystems(p);
        long long cnt = 0, bad = 0, prefMalos = 0;
        auto ms = matchings((1u << (c - 1)) - 1);   // sobre 0..c-2
        for (auto& sc : sys) {
            auto& T = sc.first;
            if (!isGood(p, T)) prefMalos++;
            auto covered = [&](int a, int b) { if (b >= p) return false; return (sc.second >> (a * p + b) & 1ull) != 0; };
            for (int a = 0; a <= c - 2; a++) for (int b = a + 1; b <= c - 2; b++) {
                if (covered(a, b)) continue;
                for (auto& mu : ms) {
                    bool ok = true;
                    for (Mask q : mu) { int u = lo(q), v = hi(q); if (covered(u, v) || (u == a && v == b)) ok = false; }
                    if (!ok) continue;
                    vector<array<int, 3>> tri = T;
                    tri.push_back({a, b, c - 1});
                    for (Mask q : mu) tri.push_back({lo(q), hi(q), c});
                    cnt++;
                    if (!isGood(N, tri)) { bad++; if (bad <= 3) printf("  MALO: c=%d ab=%d%d mu=%s\n", c, a, b, spairs(mu).c_str()); }
                }
            }
        }
        printf("c=%d: prefijos %zu (malos %lld), sistemas %lld, malos %lld\n", c, sys.size(), prefMalos, cnt, bad);
        tot += cnt; malos += bad;
    }
    printf("TOTAL Parte S: %lld sistemas, %lld malos\n", tot, malos);
    pie(t0);
}

static void parteT() {
    double t0 = secs();
    cabecera("Parte T: Corolario TA; sistemas con las hipótesis, prefijo 0..c-4 cualquiera");
    long long tot = 0, malos = 0;
    for (int c = 4; c <= 7; c++) {
        int N = c + 1, p = c - 3;     // prefijo: puntos 0..c-4
        auto sys = allSystems(p);
        auto ms = matchings((1u << (c - 1)) - 1);   // sobre 0..c-2
        long long cnt = 0, bad = 0, porGrado[5] = {0, 0, 0, 0, 0};
        for (auto& sc : sys) {
            auto& T = sc.first;
            auto covered = [&](int a, int b) { if (b >= p) return false; return (sc.second >> (a * p + b) & 1ull) != 0; };
            for (auto& nu : ms) {
                bool ok = true;
                for (Mask q : nu) if (covered(lo(q), hi(q))) ok = false;
                if (!ok) continue;
                for (auto& mu : ms) {
                    bool ok2 = noCommonPairs(nu, mu);
                    for (Mask q : mu) if (covered(lo(q), hi(q))) ok2 = false;
                    if (!ok2) continue;
                    vector<array<int, 3>> tri = T;
                    for (Mask q : nu) tri.push_back({lo(q), hi(q), c - 1});
                    for (Mask q : mu) tri.push_back({lo(q), hi(q), c});
                    cnt++;
                    porGrado[nu.size()]++;
                    if (!isGood(N, tri)) { bad++; if (bad <= 3) printf("  MALO: c=%d nu=%s mu=%s\n", c, spairs(nu).c_str(), spairs(mu).c_str()); }
                }
            }
        }
        printf("c=%d: prefijos %zu, sistemas %lld (grado de z 0..3: %lld %lld %lld %lld), malos %lld\n",
               c, sys.size(), cnt, porGrado[0], porGrado[1], porGrado[2], porGrado[3], bad);
        tot += cnt; malos += bad;
    }
    printf("TOTAL Parte T: %lld sistemas, %lld malos\n", tot, malos);
    pie(t0);
}

// ------------------------------------------------------------------ parte K
static void parteK() {
    double t0 = secs();
    cabecera("Parte K: fila 11 de LG1, §8 (c=7, nu={04,15}, mu={01,23,45}, D=I)");
    int n = 5, z = 6;
    vector<Mask> nu = P2({4, 15}), mu = P2({1, 23, 45});
    Mask L1 = (1u << (n + 1)) - 1;
    Disp I = listI(n);
    Disp bM = wordBlocks(L1, nu), bE = wordBlocks(L1 | bit(z), mu), bE0 = wordBlocks(L1, mu);
    int cntM = 0, contM = 0, contMn = 0;
    do {
        if (!transLit(I, bM, n)) continue;
        cntM++;
        bool ce = contExists(bM, bE, z);
        Disp Mn = minusLetter(bM, n);
        bool cn = contExists(Mn, bE0, n);
        printf("  M = %s: continuación en W_7 %s; M-n = %s con continuación en W'_7 %s\n", sdisp(bM).c_str(), ce ? "sí" : "no", sdisp(Mn).c_str(), cn ? "sí" : "no");
        if (ce) contM++;
        if (cn) contMn++;
    } while (next_permutation(bM.begin(), bM.end()));
    printf("Disposiciones M con I->M: %d; con continuación: %d; con M-n continuable: %d\n", cntM, contM, contMn);
    Disp e = bE0;
    do { if (transLit(I, e, n)) printf("  continuación de I en W'_7: %s\n", sdisp(e).c_str()); } while (next_permutation(e.begin(), e.end()));
    Disp D = I;
    int nd = 0, conCadena = 0;
    do { nd++; if (chainFrom(D, n, nu, mu, false)) conCadena++; } while (next_permutation(D.begin(), D.end()));
    printf("Listas D de W_5 con cadena: %d de %d\n", conCadena, nd);
    pie(t0);
}

// ------------------------------------------------------------------ parte A
static void parteA(int cmax) {
    double t0 = secs();
    cabecera("Parte A: Observación V (Lema de alineación con h=n, cualquier cantidad de parejas)");
    printf("Toda M de W_{c-1}, toda E_0 de W'_c con M-n -> E_0 y todo Q con R |> Q\n");
    printf("(Q = E_0 entera si R es el total de M-n): E = E_0 con z tras Q; se pide M -> E.\n");
    long long tot = 0, tot2 = 0, fallas = 0, litc = 0, litd = 0;
    for (int c = 4; c <= cmax; c++) {
        int n = c - 2, z = n + 1;
        Mask L1 = (1u << (n + 1)) - 1;
        auto ms = matchings(L1);
        long long porNu[6] = {0, 0, 0, 0, 0, 0};
        for (auto& nu : ms) {
            if (c == 8 && (nu.size() < 2 || nu.size() > 3)) continue;
            for (auto& mu : ms) {
                if (!noCommonPairs(nu, mu)) continue;
                Disp b0 = wordBlocks(L1, mu);
                vector<Disp> E0s;
                vector<vector<Mask>> E0p;
                vector<array<int, SZ>> E0s_sz;
                do {
                    E0s.push_back(b0);
                    E0p.push_back(prefixes(b0));
                    array<int, SZ> s;
                    bySize(E0p.back(), s.data());
                    E0s_sz.push_back(s);
                } while (next_permutation(b0.begin(), b0.end()));
                Disp bM = wordBlocks(L1, nu);
                do {
                    Disp Dpp;
                    Mask acc = 0, R = 0;
                    for (Mask bl : bM) {
                        if (bl & bit(n)) { Mask r = bl & ~bit(n); if (r) { Dpp.push_back(r); acc |= r; } R = acc; }
                        else { Dpp.push_back(bl); acc |= bl; }
                    }
                    bool Rtotal = (R == (L1 & ~bit(n)));
                    vector<Mask> pD = prefixes(Dpp), pM = prefixes(bM);
                    for (size_t e = 0; e < E0s.size(); e++) {
                        if (!transFast(pD, E0s_sz[e].data(), n)) continue;
                        for (Mask Q : E0p[e]) {
                            bool take;
                            if (Rtotal) take = (Q == L1);
                            else take = (pc(Q) == pc(R) && GT[R][Q]) || (pc(Q) == pc(R) + 1 && GT[minus_max(Q)][R]);
                            if (!take) continue;
                            int sE[SZ];
                            for (int i = 0; i < SZ; i++) sE[i] = -1;
                            int q = pc(Q);
                            for (int s = 0; s <= q; s++) sE[s] = E0s_sz[e][s];
                            for (int s = q + 1; s <= n + 2; s++) if (E0s_sz[e][s - 1] >= 0) sE[s] = E0s_sz[e][s - 1] | (int)bit(z);
                            bool ok = transFast(pM, sE, z);
                            tot++;
                            porNu[nu.size()]++;
                            if (nu.size() >= 2) tot2++;
                            if (c <= 6 || (tot % 9973) == 0) {
                                Disp E;
                                Mask accE = 0;
                                bool put = false;
                                if (Q == 0) { E.push_back(bit(z)); put = true; }
                                for (Mask bl : E0s[e]) { E.push_back(bl); accE |= bl; if (!put && accE == Q) { E.push_back(bit(z)); put = true; } }
                                bool okl = transLit(bM, E, z);
                                litc++;
                                if (okl != ok) litd++;
                            }
                            if (!ok) { fallas++; if (fallas <= 3) printf("  FALLA c=%d nu=%s mu=%s M=%s\n", c, spairs(nu).c_str(), spairs(mu).c_str(), sdisp(bM).c_str()); }
                        }
                    }
                } while (next_permutation(bM.begin(), bM.end()));
            }
        }
        printf("c=%d: ternas (M,E_0,Q) por cantidad de parejas de nu 0..4: %lld %lld %lld %lld %lld\n",
               c, porNu[0], porNu[1], porNu[2], porNu[3], porNu[4]);
        fflush(stdout);
    }
    printf("TOTAL Parte A: %lld ternas; con dos parejas o más: %lld; fallas: %lld\n", tot, tot2, fallas);
    printf("Comprobación literal (todas con c<=6, muestra con c>=7): %lld, diferencias %lld\n", litc, litd);
    pie(t0);
}

// ------------------------------------------------------------------ parte U
// Para cada (nu, mu) sin parejas comunes en 0..n, z suelta, W_{c-2} sin parejas:
// ¿alguna U_j tiene cadena? ¿I? ¿U_0? Con |nu|=1: ¿hay M de AL desde alguna U_j?
static void parteU(int cmin, int cmax, int numin, int numax, bool soloAny) {
    double t0 = secs();
    char buf[200];
    snprintf(buf, sizeof buf, "Parte U: listas universales, c=%d..%d, |nu|=%d..%d%s", cmin, cmax, numin, numax,
             soloAny ? " (solo «alguna U_j»)" : "");
    cabecera(buf);
    for (int c = cmin; c <= cmax; c++) {
        int n = c - 2, z = n + 1;
        Mask L1 = (1u << (n + 1)) - 1;
        auto ms = matchings(L1);
        vector<vector<Mask>> Up;
        for (int j = 0; j <= c - 3; j++) Up.push_back(prefixes(listU(c, j)));
        long long pares[6] = {0}, sinAny[6] = {0}, sinI[6] = {0}, sinU0[6] = {0}, sinAL[6] = {0};
        long long sinAnyMu[6][6];
        memset(sinAnyMu, 0, sizeof sinAnyMu);
        bool primero[6] = {true, true, true, true, true, true};
        for (auto& nu : ms) {
            int k = (int)nu.size();
            if (k < numin || k > numax) continue;
            for (auto& mu : ms) {
                if (!noCommonPairs(nu, mu)) continue;
                pares[k]++;
                Disp bM = wordBlocks(L1, nu), bE = wordBlocks(L1 | bit(z), mu), bE0 = wordBlocks(L1, mu);
                bool fAny = false, fI = soloAny, fU0 = soloAny, fAL = soloAny || k != 1;
                int sb[SZ];
                do {
                    bySize(prefixes(bM), sb);
                    int maskj = 0;
                    for (int j = 0; j <= c - 3; j++) if (transFast(Up[j], sb, n)) maskj |= 1 << j;
                    if (!maskj) continue;
                    bool needCont = !fAny || (!fI && (maskj >> (c - 3) & 1)) || (!fU0 && (maskj & 1));
                    if (needCont && contExists(bM, bE, z)) {
                        fAny = true;
                        if (maskj >> (c - 3) & 1) fI = true;
                        if (maskj & 1) fU0 = true;
                    }
                    if (!fAL && contExists(minusLetter(bM, n), bE0, n)) fAL = true;
                    if (fAny && fI && fU0 && fAL) break;
                } while (next_permutation(bM.begin(), bM.end()));
                if (!fAny) {
                    sinAny[k]++;
                    sinAnyMu[k][mu.size()]++;
                    if (primero[k]) { printf("  c=%d |nu|=%d: primer par sin cadena desde ninguna U_j: nu=%s mu=%s\n", c, k, spairs(nu).c_str(), spairs(mu).c_str()); primero[k] = false; }
                }
                if (!fI) { if (sinI[k] == 0) printf("  c=%d |nu|=%d: primer par sin cadena desde I: nu=%s mu=%s\n", c, k, spairs(nu).c_str(), spairs(mu).c_str()); sinI[k]++; }
                if (!fU0) sinU0[k]++;
                if (!fAL) { if (sinAL[k] == 0) printf("  c=%d: primer par sin M de AL desde ninguna U_j: nu=%s mu=%s\n", c, spairs(nu).c_str(), spairs(mu).c_str()); sinAL[k]++; }
            }
        }
        for (int k = numin; k <= numax; k++) {
            if (!pares[k]) continue;
            printf("c=%d |nu|=%d: pares %lld; sin cadena desde ninguna U_j %lld", c, k, pares[k], sinAny[k]);
            if (sinAny[k]) { printf(" (por |mu|:"); for (int t = 0; t < 6; t++) if (sinAnyMu[k][t]) printf(" %d:%lld", t, sinAnyMu[k][t]); printf(")"); }
            if (!soloAny) printf("; sin cadena desde I %lld; desde U_0 %lld", sinI[k], sinU0[k]);
            if (!soloAny && k == 1) printf("; sin M de AL desde ninguna U_j %lld", sinAL[k]);
            printf("\n");
        }
        fflush(stdout);
    }
    pie(t0);
}

// ------------------------------------------------------------------ parte F
static void parteF() {
    double t0 = secs();
    cabecera("Parte F: z en una pareja de W_c; W_{c-2} sin parejas; una pareja {ab} en W_{c-1}; cadena desde I");
    printf("«Compatible»: la compañera de z no es a ni b. Si lo es, {a,b,z} y {a o b, z, c} comparten dos puntos.\n");
    for (int c = 5; c <= 8; c++) {
        int n = c - 2, z = n + 1;
        Mask L1 = (1u << (n + 1)) - 1, L2 = L1 | bit(z);
        auto ms = matchings(L2);
        Disp I = listI(n);
        long long all[6] = {0}, comp[6] = {0}, fAll[6] = {0}, fComp[6] = {0};
        for (int a = 0; a <= n; a++) for (int b = a + 1; b <= n; b++) {
            Mask ab = bit(a) | bit(b);
            for (auto& mu : ms) {
                int part[NL];
                partners(mu, part);
                if (part[z] < 0 || hasPair(mu, ab)) continue;
                int k = (int)mu.size();
                if (c == 8 && k != 4) continue;
                bool cp = (part[z] != a && part[z] != b);
                all[k]++;
                if (cp) comp[k]++;
                if (!chainFrom(I, n, {ab}, mu, false)) {
                    fAll[k]++;
                    if (cp) fComp[k]++;
                    if (fAll[k] == 1) printf("  c=%d |mu|=%d: primera falla: ab=%d%d mu=%s (%s)\n", c, k, a, b, spairs(mu).c_str(), cp ? "compatible" : "incompatible");
                }
            }
        }
        long long sa = 0, sc = 0, sfa = 0, sfc = 0;
        for (int k = 1; k <= 4; k++) if (all[k]) {
            printf("c=%d |mu|=%d: casos %lld (compatibles %lld); sin cadena desde I: %lld (compatibles %lld)\n", c, k, all[k], comp[k], fAll[k], fComp[k]);
            sa += all[k]; sc += comp[k]; sfa += fAll[k]; sfc += fComp[k];
        }
        printf("c=%d total: casos %lld (compatibles %lld); sin cadena desde I: %lld (compatibles %lld)\n", c, sa, sc, sfa, sfc);
        fflush(stdout);
    }
    pie(t0);
}

// ------------------------------------------------ pruebas de las rutas fallidas
static bool hypU(int c, int j, const vector<Mask>& mu) {   // U_j tiene continuación en W'_c
    int n = c - 2;
    Mask L1 = (1u << (n + 1)) - 1;
    return contExists(listU(c, j), wordBlocks(L1, mu), n);
}
// vecinas (con la hipótesis de LG1 si pedirHip) o jugada (a)/(b), desde alguna U_j
static bool vecJug(int c, int a, int b, const vector<Mask>& mu, bool pedirHip) {
    int n = c - 2;
    Mask L1 = (1u << (n + 1)) - 1;
    int part[NL];
    partners(mu, part);
    for (int j = 0; j <= c - 3; j++) {
        Disp D = listU(c, j);
        int pa = -1, pb = -1;
        for (int i = 0; i < (int)D.size(); i++) { if (D[i] == bit(a)) pa = i; if (D[i] == bit(b)) pb = i; }
        int p = (pa < pb) ? a : b, q = (pa < pb) ? b : a;
        if (abs(pa - pb) == 1 && (!pedirHip || hypU(c, j, mu))) return true;
        for (int x : {q, p}) {
            if (part[x] >= 0) continue;
            if (contExists(minusLetter(D, x), wordBlocks(L1 & ~bit(x), mu), n)) return true;
        }
    }
    return false;
}
// tirar o empujar desde I, con n en cualquier lugar; se pide I->M y continuación de M
static bool tirarEmpujar(int c, int a, int b, const vector<Mask>& mu) {
    int n = c - 2, z = n + 1;
    Mask L1 = (1u << (n + 1)) - 1, ab = bit(a) | bit(b);
    Disp I = listI(n), bE = wordBlocks(L1 | bit(z), mu);
    for (int mv = 0; mv < 2; mv++) {
        Disp base;   // tirar: [ab] en el lugar de a; empujar: en el lugar de b
        for (int x = 0; x < n; x++) {
            if (x == a) { if (mv == 0) base.push_back(ab); }
            else if (x == b) { if (mv == 1) base.push_back(ab); }
            else base.push_back(bit(x));
        }
        for (size_t pos = 0; pos <= base.size(); pos++) {
            Disp M = base;
            M.insert(M.begin() + pos, bit(n));
            if (transLit(I, M, n) && contExists(M, bE, z)) return true;
        }
    }
    return false;
}
static void commonLists(int n, const vector<Mask>& nu, const vector<Mask>& mu, vector<vector<int>>& out) {
    int pn[NL], pm[NL];
    partners(nu, pn);
    partners(mu, pm);
    vector<vector<int>> paths;
    vector<int> seen(n + 1, 0);
    for (int s = 0; s <= n; s++) {
        if (seen[s]) continue;
        vector<int> comp, st(1, s);
        seen[s] = 1;
        while (!st.empty()) { int x = st.back(); st.pop_back(); comp.push_back(x); for (int y : {pn[x], pm[x]}) if (y >= 0 && !seen[y]) { seen[y] = 1; st.push_back(y); } }
        bool cyc = true;
        for (int x : comp) if (pn[x] < 0 || pm[x] < 0) cyc = false;
        if (cyc) { out.clear(); return; }
        int s0 = -1;
        for (int x : comp) if ((pn[x] < 0 || pm[x] < 0) && (s0 < 0 || x < s0)) s0 = x;
        vector<int> path;
        int prev = -1, cur = s0;
        while (cur >= 0) { path.push_back(cur); int nx = -1; if (pn[cur] >= 0 && pn[cur] != prev) nx = pn[cur]; else if (pm[cur] >= 0 && pm[cur] != prev) nx = pm[cur]; prev = cur; cur = nx; }
        paths.push_back(path);
    }
    int K = (int)paths.size();
    vector<int> perm(K);
    for (int i = 0; i < K; i++) perm[i] = i;
    do {
        for (int o = 0; o < (1 << K); o++) {
            bool okO = true;
            for (int i = 0; i < K; i++) if ((o >> i & 1) && paths[perm[i]].size() == 1) okO = false;
            if (!okO) continue;
            vector<int> L;
            for (int i = 0; i < K; i++) {
                auto pth = paths[perm[i]];
                if (o >> i & 1) reverse(pth.begin(), pth.end());
                L.insert(L.end(), pth.begin(), pth.end());
            }
            out.push_back(L);
        }
    } while (next_permutation(perm.begin(), perm.end()));
}
static Disp readAs(const vector<int>& L, const vector<Mask>& pairs) {
    int part[NL];
    partners(pairs, part);
    Disp d;
    for (size_t i = 0; i < L.size();) {
        if (i + 1 < L.size() && part[L[i]] == L[i + 1]) { d.push_back(bit(L[i]) | bit(L[i + 1])); i += 2; }
        else { d.push_back(bit(L[i])); i++; }
    }
    return d;
}
// 1: hay cadena con lista común desde alguna U_j; 0: no; -1: no hay lista común.
static int listaComun(int c, int a, int b, const vector<Mask>& mu, bool zFinal) {
    int n = c - 2, z = n + 1;
    vector<vector<int>> Ls;
    commonLists(n, {bit(a) | bit(b)}, mu, Ls);
    if (Ls.empty()) return -1;
    for (auto& L : Ls) {
        Disp M = readAs(L, {bit(a) | bit(b)}), E0 = readAs(L, mu);
        bool fromU = false;
        for (int j = 0; j <= c - 3 && !fromU; j++) if (transF(listU(c, j), M, n)) fromU = true;
        if (!fromU) continue;
        for (size_t pos = (zFinal ? E0.size() : 0); pos <= E0.size(); pos++) {
            Disp E = E0;
            E.insert(E.begin() + pos, bit(z));
            if (transF(M, E, z)) return 1;
        }
    }
    return 0;
}

static void parteJ(int cmax) {
    double t0 = secs();
    cabecera("Parte J: tirar y empujar desde I, con n en cualquier lugar (b<n, z suelta)");
    for (int c = 5; c <= cmax; c++) {
        int n = c - 2;
        Mask L1 = (1u << (n + 1)) - 1;
        auto ms = matchings(L1);
        long long cnt[6] = {0}, fail[6] = {0};
        for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) {
            Mask ab = bit(a) | bit(b);
            for (auto& mu : ms) {
                if (hasPair(mu, ab)) continue;
                int k = (int)mu.size();
                cnt[k]++;
                if (!tirarEmpujar(c, a, b, mu)) {
                    fail[k]++;
                    if (fail[k] == 1) printf("  c=%d |mu|=%d: primera falla: ab=%d%d mu=%s\n", c, k, a, b, spairs(mu).c_str());
                }
            }
        }
        printf("c=%d: casos por |mu| 0..4: %lld %lld %lld %lld %lld; fallas: %lld %lld %lld %lld %lld\n", c,
               cnt[0], cnt[1], cnt[2], cnt[3], cnt[4], fail[0], fail[1], fail[2], fail[3], fail[4]);
        fflush(stdout);
    }
    pie(t0);
}

static void parteV(int cmax) {
    double t0 = secs();
    cabecera("Parte V: vecinas o jugada desde alguna U_j; hipótesis de LG1 desde alguna U_j (b<n, z suelta)");
    for (int c = 5; c <= cmax; c++) {
        int n = c - 2;
        Mask L1 = (1u << (n + 1)) - 1;
        auto ms = matchings(L1);
        long long cnt = 0, fVJ = 0, fVJsinHip = 0, fHip = 0;
        for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) {
            Mask ab = bit(a) | bit(b);
            for (auto& mu : ms) {
                if (hasPair(mu, ab)) continue;
                cnt++;
                bool anyHyp = false;
                for (int j = 0; j <= c - 3 && !anyHyp; j++) if (hypU(c, j, mu)) anyHyp = true;
                if (!anyHyp) { if (fHip == 0) printf("  c=%d: primer caso sin U_j con continuación en W'_c: ab=%d%d mu=%s\n", c, a, b, spairs(mu).c_str()); fHip++; }
                if (!vecJug(c, a, b, mu, true)) { if (fVJ == 0) printf("  c=%d: primera falla de vecinas o jugada: ab=%d%d mu=%s\n", c, a, b, spairs(mu).c_str()); fVJ++; }
                if (!vecJug(c, a, b, mu, false)) fVJsinHip++;
            }
        }
        printf("c=%d: casos %lld; sin vecinas ni jugada desde ninguna U_j: %lld (sin pedir la hipótesis a las vecinas: %lld); sin U_j con continuación en W'_c: %lld\n",
               c, cnt, fVJ, fVJsinHip, fHip);
        fflush(stdout);
    }
    pie(t0);
}

static void parteC(int cmax) {
    double t0 = secs();
    cabecera("Parte C: lista común desde alguna U_j (b<n, z suelta)");
    for (int c = 5; c <= cmax; c++) {
        int n = c - 2;
        Mask L1 = (1u << (n + 1)) - 1;
        auto ms = matchings(L1);
        long long cnt = 0, sinLista = 0, fail = 0, failZ = 0;
        for (int a = 0; a < n; a++) for (int b = a + 1; b < n; b++) {
            Mask ab = bit(a) | bit(b);
            for (auto& mu : ms) {
                if (hasPair(mu, ab)) continue;
                cnt++;
                int r = listaComun(c, a, b, mu, false);
                if (r < 0) { sinLista++; continue; }
                if (r == 0) { fail++; if (fail == 1) printf("  c=%d: primera falla (z en cualquier lugar): ab=%d%d mu=%s\n", c, a, b, spairs(mu).c_str()); }
                if (listaComun(c, a, b, mu, true) == 0) failZ++;
            }
        }
        printf("c=%d: casos %lld; sin lista común %lld; sin cadena así: %lld con z en cualquier lugar, %lld con z al final\n", c, cnt, sinLista, fail, failZ);
    }
    {
        int c = 7, n = 5, z = 6;
        Mask L1 = (1u << (n + 1)) - 1;
        vector<Mask> nu = P2({34}), mu = P2({5, 13, 24});
        Disp bM = wordBlocks(L1, nu), bE = wordBlocks(L1 | bit(z), mu);
        long long pares = 0, Mcount = 0;
        do {
            bool fromU = false;
            for (int j = 0; j <= c - 3; j++) if (transF(listU(c, j), bM, n)) fromU = true;
            if (!fromU) continue;
            Mcount++;
            Disp E = bE;
            do { if (transF(bM, E, z)) pares++; } while (next_permutation(E.begin(), E.end()));
        } while (next_permutation(bM.begin(), bM.end()));
        printf("Ejemplo c=7, ab=34, mu={05,13,24}: lista común %s; M con U_j->M para algún j: %lld; pares (M,E) con U_j->M->E: %lld\n",
               listaComun(c, 3, 4, mu, false) == 1 ? "con cadena" : "sin cadena", Mcount, pares);
    }
    pie(t0);
}

static void parteZ(int cmax) {
    double t0 = secs();
    cabecera("Parte Z: z al final");
    {   // ejemplo c=5, ab=01, mu={02,13}, M = 2 3 [0 1]
        int z = 4;
        Mask L1 = 15;
        vector<Mask> mu = P2({2, 13});
        Disp M = {bit(2), bit(3), bit(0) | bit(1)};
        printf("M = %s; I -> M: %s\n", sdisp(M).c_str(), transLit(listI(3), M, 3) ? "sí" : "no");
        Disp b0 = wordBlocks(L1, mu);
        int nE = 0, sirven = 0;
        do {
            Disp E = b0;
            E.push_back(bit(z));
            nE++;
            Mask P = bit(2) | bit(3);
            bool srv = false;
            for (Mask V : prefixes(E)) {
                if (pc(V) == 2 && galeLit(P, V)) srv = true;
                if (pc(V) == 3 && galeLit(V, P | bit(z))) srv = true;
            }
            if (srv) sirven++;
            printf("  E = %s: sirve al prefijo {2,3}: %s; M->E: %s\n", sdisp(E).c_str(), srv ? "sí" : "no", transLit(M, E, z) ? "sí" : "no");
        } while (next_permutation(b0.begin(), b0.end()));
        printf("Ejemplo c=5: disposiciones con z al final %d; sirven al prefijo {2,3}: %d\n", nE, sirven);
    }
    {   // fila 4 de LG1: c=5, nu={23}, mu={02,13}, D=2 0 1
        vector<Mask> nu = P2({23}), mu = P2({2, 13});
        Disp D = {bit(2), bit(0), bit(1)};
        printf("Fila 4 de LG1 (c=5, nu={23}, mu={02,13}, D=2 0 1): cadena con z al final %s; cadena cualquiera %s\n",
               chainFrom(D, 3, nu, mu, true) ? "sí" : "no", chainFrom(D, 3, nu, mu, false) ? "sí" : "no");
    }
    for (int c = 4; c <= cmax; c++) {
        int n = c - 2;
        Mask L1 = (1u << (n + 1)) - 1;
        auto ms = matchings(L1);
        Disp I = listI(n);
        long long cnt = 0, fail = 0, fM = 0, cruz = 0, fMcruz = 0;
        for (int a = 0; a <= n; a++) for (int b = a + 1; b <= n; b++) {
            Mask ab = bit(a) | bit(b);
            for (auto& mu : ms) {
                if (hasPair(mu, ab)) continue;
                int part[NL];
                partners(mu, part);
                int ap = part[a], bp = part[b];
                if (ap < 0 || bp < 0 || bp < a) continue;    // solo el caso 4
                cnt++;
                bool cr = (ap > b && bp > a);
                if (cr) cruz++;
                if (!chainFrom(I, n, {ab}, mu, true)) { fail++; if (fail == 1) printf("  c=%d: primer caso 4 sin cadena desde I con z al final: ab=%d%d mu=%s\n", c, a, b, spairs(mu).c_str()); }
                Mask F = L1 & ~ab & ~bit(ap) & ~bit(bp);
                Disp M;
                for (int x = 0; x <= n; x++) if (F >> x & 1) M.push_back(bit(x));
                M.push_back(bit(ap)); M.push_back(bit(bp)); M.push_back(ab);
                Disp bE = wordBlocks(L1 | bit(n + 1), mu);
                if (!contExists(M, bE, n + 1, idxOf(bE, bit(n + 1)))) { fM++; if (cr) fMcruz++; }
            }
        }
        printf("c=%d: casos 4: %lld (cruzados %lld); sin cadena desde I con z al final: %lld; la M de AF (hat-phi creciente) sin E con z al final: %lld (cruzados %lld)\n",
               c, cnt, cruz, fail, fM, fMcruz);
        fflush(stdout);
    }
    pie(t0);
}

// ------------------------------------------------------------------ parte E
static void parteE() {
    double t0 = secs();
    cabecera("Parte E: ejemplos sueltos de la nota y de sus antecedentes");
    Disp M, E;
    {   // §4.2 y Tres pasos con dos parejas §6: c=6, nu={34}, mu={03,14,25}; z=5 en la pareja {2,5}
        int c = 6, n = 4;
        vector<Mask> nu = P2({34}), mu = P2({3, 14, 25});
        printf("§4.2: c=6, nu={34}, mu={03,14,25}:");
        for (int j = 0; j <= c - 3; j++) printf(" U_%d %s;", j, chainFrom(listU(c, j), n, nu, mu, false) ? "con cadena" : "sin cadena");
        printf(" (U_3 = I)\n");
        Disp B = {bit(0), bit(3) | bit(4), bit(1), bit(2)}, Ee = {bit(0) | bit(3), bit(1) | bit(4), bit(2) | bit(5)};
        printf("  cadena de Tres pasos §6 desde U_1: U_1->B %s, B->E %s\n", transLit(listU(c, 1), B, n) ? "sí" : "no", transLit(B, Ee, 5) ? "sí" : "no");
    }
    {   // intento 1, c=9: nu={45,67}, mu={04,15,26,37}
        int c = 9, n = 7;
        vector<Mask> nu = P2({45, 67}), mu = P2({4, 15, 26, 37});
        bool any = false;
        for (int j = 0; j <= c - 3; j++) if (chainFrom(listU(c, j), n, nu, mu, false)) any = true;
        printf("Intento 1 (c=9, nu={45,67}, mu={04,15,26,37}): cadena desde alguna U_j: %s\n", any ? "sí" : "no");
        buildTA(n, nu, mu, 0, M, E);
        printf("  Lema TA ahí: M = %s, E = %s, M->E %s\n", sdisp(M).c_str(), sdisp(E).c_str(), transLit(M, E, n + 1) ? "sí" : "no");
    }
    {   // intento 1, tres parejas: c=8, nu={03,14,25}, mu vacío
        int c = 8, n = 6;
        vector<Mask> nu = P2({3, 14, 25}), mu = {};
        bool any = false, anyB = false;
        Mask L1 = (1u << (n + 1)) - 1;
        for (int j = 0; j <= c - 3; j++) {
            if (chainFrom(listU(c, j), n, nu, mu, false)) any = true;
            if (contExists(listU(c, j), wordBlocks(L1, nu), n)) anyB = true;
        }
        printf("Intento 1 (c=8, nu={03,14,25}, mu vacío): cadena desde alguna U_j: %s; alguna U_j con continuación en W_7: %s\n", any ? "sí" : "no", anyB ? "sí" : "no");
    }
    {   // intento 2, c=9: nu={45}, mu={04,16,27,35}
        int c = 9, n = 7;
        Mask L1 = (1u << (n + 1)) - 1;
        vector<Mask> nu = P2({45}), mu = P2({4, 16, 27, 35});
        Disp bM = wordBlocks(L1, nu), bE0 = wordBlocks(L1, mu);
        bool al = false;
        do {
            bool fromU = false;
            for (int j = 0; j <= c - 3; j++) if (transF(listU(c, j), bM, n)) fromU = true;
            if (!fromU) continue;
            if (contExists(minusLetter(bM, n), bE0, n)) { al = true; break; }
        } while (next_permutation(bM.begin(), bM.end()));
        bool chI = chainFrom(listI(n), n, nu, mu, false);
        printf("Intento 2 (c=9, nu={45}, mu={04,16,27,35}): M de AL desde alguna U_j: %s; cadena desde I: %s\n", al ? "sí" : "no", chI ? "sí" : "no");
    }
    printf("Intento 3 (c=6, ab=02, mu={01,23}): vecinas o jugada desde alguna U_j: %s\n", vecJug(6, 0, 2, P2({1, 23}), true) ? "sí" : "no");
    {
        bool any = false;
        for (int j = 0; j <= 5; j++) if (hypU(8, j, P2({3, 14, 25}))) any = true;
        printf("Intento 4 (c=8, mu={03,14,25}): alguna U_j con continuación en W'_8: %s\n", any ? "sí" : "no");
    }
    printf("Intento 5 (c=7, ab=01, mu={03,14,25}): tirar o empujar desde I da cadena: %s\n", tirarEmpujar(7, 0, 1, P2({3, 14, 25})) ? "sí" : "no");
    {   // intento 6: c=7, ab=34, mu={05,13,24}
        int c = 7, n = 5;
        vector<Mask> nu = P2({34}), mu = P2({5, 13, 24});
        bool any = false;
        for (int j = 0; j <= c - 3; j++) if (chainFrom(listU(c, j), n, nu, mu, false)) any = true;
        printf("Intento 6 (c=7, ab=34, mu={05,13,24}): cadena desde alguna U_j: %s; con lista común: %s\n", any ? "sí" : "no",
               listaComun(c, 3, 4, mu, false) == 1 ? "sí" : "no");
    }
    pie(t0);
}

// ------------------------------------------------------------------ parte B
// Control negativo de isGood. Recorre todos los sistemas de 6 y de 7 puntos.
// Dato publicado (puente, §8): hay 6 sistemas malos mínimos de 7 puntos, todos
// con la cima llena; ninguno tiene menos puntos. Tres pasos con dos parejas, §6:
// en los seis la cima está en tres ternas y el punto 5 cierra dos.
static void parteB() {
    double t0 = secs();
    cabecera("Parte B: control negativo de la bondad (todos los sistemas de 6 y 7 puntos)");
    for (int p = 6; p <= 7; p++) {
        auto all = allSystems(p);
        long bad = 0, llena = 0, tres = 0, dos = 0;
        int c = p - 1;
        for (auto& s : all) {
            auto& tri = s.first;
            if (isGood(p, tri)) continue;
            bad++;
            Mask vec = 0;
            int enC = 0, cierraAnt = 0;
            for (auto& t : tri) {
                int mx = max({t[0], t[1], t[2]});
                if (mx == c) { enC++; for (int x : t) if (x != c) vec |= bit(x); }
                if (mx == c - 1) cierraAnt++;
            }
            if (vec == (Mask)((1u << c) - 1)) llena++;
            if (enC == 3) tres++;
            if (cierraAnt == 2) dos++;
            if (bad <= 6) {
                printf("  malo:");
                for (auto& t : tri) printf(" %d%d%d", t[0], t[1], t[2]);
                printf("\n");
            }
        }
        printf("  %d puntos: sistemas %zu; malos %ld; con la cima llena %ld; con la cima en tres ternas %ld;"
               " con el punto %d cerrando dos ternas %ld\n", p, all.size(), bad, llena, tres, c - 1, dos);
    }
    pie(t0);
}

// ------------------------------------------------------------------ parte Z2
// Segunda vuelta. La M de la Proposición AF depende del orden de los bloques de phi
// y del orden de las letras de cada pareja en hat-phi. En el caso 4, recorre todas
// esas M y pregunta si alguna E con z al final cumple M -> E.
// Compara con dos órdenes fijos: el del control del autor (bloques por su letra
// menor) y el de la primera vuelta (letras de F en orden creciente).
static void parteZ2(int cmax) {
    double t0 = secs();
    cabecera("Parte Z2: z al final con toda M de la Proposición AF, en el caso 4");
    printf("Índice 0: no cruzado (a'<b). Índice 1: cruzado (a'>b).\n");
    for (int c = 5; c <= cmax; c++) {
        int n = c - 2, z = n + 1;
        Mask L1 = (1u << (n + 1)) - 1;
        auto ms = matchings(L1);
        long long cnt[2] = {0, 0}, todas[2] = {0, 0}, algunas[2] = {0, 0}, ninguna[2] = {0, 0};
        long long fAutor[2] = {0, 0}, fCrec[2] = {0, 0}, crecInval = 0, totM = 0;
        for (int a = 0; a <= n; a++) for (int b = a + 1; b <= n; b++) {
            Mask ab = bit(a) | bit(b);
            for (auto& mu : ms) {
                if (hasPair(mu, ab)) continue;
                int part[NL];
                partners(mu, part);
                int ap = part[a], bp = part[b];
                if (ap < 0 || bp < 0 || bp < a) continue;   // solo el caso 4
                int cr = (ap > b) ? 1 : 0;
                cnt[cr]++;
                Mask F = L1 & ~ab & ~bit(ap) & ~bit(bp);
                vector<Mask> blocks;
                for (int x = 0; x <= n; x++) if (F >> x & 1) {
                    if (part[x] < 0) blocks.push_back(bit(x));
                    else if (part[x] > x) blocks.push_back(bit(x) | bit(part[x]));
                }
                Disp bE = wordBlocks(L1 | bit(z), mu);
                int zi = idxOf(bE, bit(z));
                auto armaM = [&](const vector<Mask>& bl, int giro) {
                    Disp M;
                    int pi = 0;
                    for (Mask q : bl) {
                        if (pc(q) == 1) { M.push_back(q); continue; }
                        bool alto = (giro >> pi) & 1;
                        pi++;
                        if (!alto) { M.push_back(bit(lo(q))); M.push_back(bit(hi(q))); }
                        else { M.push_back(bit(hi(q))); M.push_back(bit(lo(q))); }
                    }
                    M.push_back(bit(ap)); M.push_back(bit(bp)); M.push_back(ab);
                    return M;
                };
                int npar = 0;
                for (Mask q : blocks) if (pc(q) == 2) npar++;
                // orden del autor: bloques por su letra menor, letras crecientes
                vector<Mask> porMenor = blocks;   // ya están por su letra menor
                if (!contExists(armaM(porMenor, 0), bE, n + 1, zi)) fAutor[cr]++;
                // orden de la primera vuelta: letras de F crecientes, una por bloque
                {
                    Disp Mc;
                    for (int x = 0; x <= n; x++) if (F >> x & 1) Mc.push_back(bit(x));
                    bool valida = true;     // ¿cada pareja ocupa dos lugares seguidos?
                    for (size_t i = 0; i < Mc.size(); i++) {
                        int x = lo(Mc[i]);
                        if (part[x] >= 0 && part[x] > x && !(i + 1 < Mc.size() && Mc[i + 1] == bit(part[x]))) valida = false;
                    }
                    if (!valida) crecInval++;
                    Mc.push_back(bit(ap)); Mc.push_back(bit(bp)); Mc.push_back(ab);
                    if (!contExists(Mc, bE, n + 1, zi)) fCrec[cr]++;
                }
                // todos los órdenes
                sort(blocks.begin(), blocks.end());
                long long tot = 0, fal = 0;
                Disp Mok, Eok, Mmal;
                do {
                    for (int g = 0; g < (1 << npar); g++) {
                        tot++;
                        Disp Mg = armaM(blocks, g), Eg;
                        if (!contExists(Mg, bE, n + 1, zi, &Eg)) { fal++; Mmal = Mg; }
                        else { Mok = Mg; Eok = Eg; }
                    }
                } while (next_permutation(blocks.begin(), blocks.end()));
                if (cr == 1 && fal > 0 && fal < tot && algunas[1] == 0)
                    printf("  c=%d: primer caso cruzado con órdenes distintos: ab=%d%d mu=%s; M=%s admite E=%s (literal: %s); M=%s no admite E con z al final\n",
                           c, a, b, spairs(mu).c_str(), sdisp(Mok).c_str(), sdisp(Eok).c_str(),
                           transLit(Mok, Eok, z) ? "sí" : "no", sdisp(Mmal).c_str());
                totM += tot;
                if (fal == tot) todas[cr]++;
                else if (fal > 0) algunas[cr]++;
                else ninguna[cr]++;
            }
        }
        printf("c=%d: M recorridas %lld\n", c, totM);
        for (int cr = 0; cr < 2; cr++)
            printf("  %s: casos 4 %lld; fallan todas las M %lld; fallan algunas %lld; no falla ninguna %lld;"
                   " falla la M del autor %lld; falla la M creciente %lld\n",
                   cr ? "cruzado" : "no cruzado", cnt[cr], todas[cr], algunas[cr], ninguna[cr], fAutor[cr], fCrec[cr]);
        printf("  casos 4 donde la M creciente de la primera vuelta no es una M de AF: %lld\n", crecInval);
        fflush(stdout);
    }
    pie(t0);
}

int main(int argc, char** argv) {
    initGT();
    vector<string> parts;
    for (int i = 1; i < argc; i++) parts.push_back(argv[i]);
    if (parts.empty()) parts.push_back("todo");
    auto want = [&](const string& p) {
        for (auto& s : parts) if (s == p || s == "todo") return true;
        return false;
    };
    auto only = [&](const string& p) {
        for (auto& s : parts) if (s == p) return true;
        return false;
    };
    printf("Revisión independiente de AMALGAMA_CASOS_CHICOS.md. Programa propio del revisor.\n");
    printf("Partes pedidas:");
    for (auto& s : parts) printf(" %s", s.c_str());
    printf("\n");
    if (want("0")) parte0();
    if (want("P")) parteP();
    if (want("L")) parteL();
    if (want("K")) parteK();
    if (want("E")) parteE();
    if (want("S")) parteS();
    if (want("T")) parteT();
    if (want("F")) parteF();
    if (want("J")) parteJ(9);
    if (want("V")) parteV(8);
    if (want("C")) parteC(8);
    if (want("Z")) parteZ(8);
    if (want("U")) parteU(5, 8, 1, 4, false);
    if (want("A")) parteA(8);
    if (only("N")) parteU(9, 9, 1, 1, false);
    if (only("N2")) parteU(9, 9, 2, 4, true);
    if (only("B")) parteB();
    if (only("Z2")) parteZ2(8);
    printf("\nProcesador total de esta corrida: %.1f s\n", secs());
    return 0;
}
