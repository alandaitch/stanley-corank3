// Árboles en 11D puro (Teoremas W2-Y, W2-X, W2-Z, W3-X y W3-Z + Lema EC) para PG(2,3) completo.
//
// Reducción exacta de PG(2,3) (13 puntos) a 10.080 órbitas de 11 puntos:
//   Dado cualquier vector de pesos a >= 1 en PG(2,3), llevá los dos puntos más pesados a (0, 10)
//   mediante Aut(PG(2,3)) (2-transitivo, |Aut| = 5.616). La recta 0-10 es {0, 10, 11, 12}.
//   Llevá el orden de AG(2,3) = {1..9} a su representante canónico bajo G_{0,10} (|G| = 36).
//   Quedan 9!/36 = 10.080 órbitas "0 10 s_2 ... s_10". Los pesos a(11) >= 1 y a(12) >= 1
//   se cancelan idénticamente en las cinco familias de hojas 11D:
//     - modo "y"  (Teorema W2-Y): quita 12 por z (B_4={11}uK0), 11 por x (A_4=K0), pila por y.
//     - modo "x"  (Teorema W2-X): quita 12 por z (B_1={11}uK0), 11 por x (A_1=K0), pila por x.
//     - modo "z"  (Teorema W2-Z): simétrico de W2-X intercambiando 11 <-> 12.
//     - modo "wx" (Teorema W3-X): quita 12 por z (B_4={11}uK0), 11 por x (A_4=K0), u por y, pila por x.
//     - modo "wz" (Teorema W3-Z): simétrico de W3-X intercambiando 11 <-> 12.
//
// Uso: ./arbol_w2xyz salida.jsonl entrada [desde] [paso]
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
typedef vector<int> VI;
typedef long long ll;
typedef __int128 i128;
typedef unsigned __int128 u128;

static inline int popcount128(u128 x) {
    return __builtin_popcountll((uint64_t)x) + __builtin_popcountll((uint64_t)(x >> 64));
}

static const int N = 11, FULL = (1 << N) - 1;
static signed char CV[1 << N][N];
static uint64_t PC[1 << N], GUARDA;
static inline bool domClasica(int B, int A) {
    return (((PC[A] | GUARDA) - PC[B]) & GUARDA) == GUARDA;
}

// ---------- geometría de PG(2,3) ----------
static int lineaP[N][N];
static VI rectas11;
static int B_OTHER_P[3], A_OTHER_P[3];
static const int K0_P = (1 << 0) | (1 << 10);

static void generar() {
    int pt[13][3], c = 0;
    for (int a = 0; a < 3; a++)
        for (int b = 0; b < 3; b++)
            for (int d = 0; d < 3; d++) {
                int v[3] = {a, b, d};
                int k = 0;
                while (k < 3 && v[k] == 0) k++;
                if (k == 3 || v[k] != 1) continue;
                pt[c][0] = a; pt[c][1] = b; pt[c][2] = d; c++;
            }
    VI rectas13;
    for (int u = 0; u < 13; u++) {
        int H = 0;
        for (int x = 0; x < 13; x++)
            if ((pt[u][0] * pt[x][0] + pt[u][1] * pt[x][1] + pt[u][2] * pt[x][2]) % 3 == 0) H |= 1 << x;
        rectas13.push_back(H);
    }
    rectas11.clear();
    int nb = 0, na = 0;
    for (int H : rectas13) {
        int H11 = H & FULL;
        if (__builtin_popcount(H11) >= 2) rectas11.push_back(H11);
        bool h12 = (H >> 12) & 1, h11 = (H >> 11) & 1;
        if (h12 && !h11) B_OTHER_P[nb++] = H11;
        if (h11 && !h12) A_OTHER_P[na++] = H11;
    }
    if (nb != 3 || na != 3) { fprintf(stderr, "geometría inválida\n"); exit(1); }
    for (int a = 0; a < N; a++)
        for (int b = 0; b < N; b++) {
            lineaP[a][b] = 0;
            if (a != b) for (int H : rectas11) if ((H >> a & 1) && (H >> b & 1)) lineaP[a][b] = H;
        }
}

// ---------- orden actual (rangos 0..10) ----------
static int rk[16], inv_[16];
static int lineaR[N][N];
static VI porR[N];
static int B_OTHER_R[3], A_OTHER_R[3], K0_R;

static inline bool colineal(int Q) {
    if (__builtin_popcount(Q) <= 2) return true;
    int p = __builtin_ctz(Q); int Q1 = Q & (Q - 1); int q = __builtin_ctz(Q1);
    return (Q & ~lineaR[p][q]) == 0;
}
static int a_puntos(int X) {
    int Y = 0;
    for (int q = 0; q < N; q++) if (X >> q & 1) Y |= 1 << inv_[q];
    return Y;
}

// ---------- vectores ----------
struct Vec { ll v[N]; };
static i128 gcd128(i128 a, i128 b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { i128 t = a % b; a = b; b = t; } return a; }
static i128 dotv(const ll *h, const ll *v) { i128 s = 0; for (int k = 0; k < N; k++) s += (i128)h[k] * v[k]; return s; }
static i128 dotv128(const ll *h, const i128 *v) { i128 s = 0; for (int k = 0; k < N; k++) s += (i128)h[k] * v[k]; return s; }
static void forma(int A, int B, ll *f) { for (int k = 0; k < N; k++) f[k] = CV[A][k] - CV[B][k]; }

// ---------- celda actual: generadores y tablas ----------
static const vector<Vec> *GENS;
static int M;
static vector<ll> TLO, THI; // 64 x M y 32 x M (11 bits)
static bool ecArista, ecInterior, magnitudMala;
static i128 Wp[1 << N];
static bool modoPunto;
static bool prefK = true;
static int reglaCorte = 1;
static bool usarEC = true;
static bool heredarPos = true;

static inline const ll *colL(int X) { return &TLO[(size_t)(X & 63) * M]; }
static inline const ll *colH(int X) { return &THI[(size_t)(X >> 6) * M]; }
static inline ll Wg(int i, int X) { return TLO[(size_t)(X & 63) * M + i] + THI[(size_t)(X >> 6) * M + i]; }

static void pesosPunto(const i128 *p) {
    i128 a[N], acc = 0;
    for (int i = N - 1; i >= 0; i--) { acc += p[i]; a[i] = acc; }
    Wp[0] = 0;
    for (int X = 1; X < (1 << N); X++) { int low = __builtin_ctz(X); Wp[X] = Wp[X & (X - 1)] + a[low]; }
}

struct Clave { uint64_t a, b; };
template <int ANCHO> struct Tabla {
    vector<uint64_t> k;
    vector<int> v;
    vector<uint32_t> g, usados;
    uint32_t gen = 1, mask = 0;
    Tabla() { iniciar(14); }
    void iniciar(int bits) {
        size_t n = (size_t)1 << bits;
        k.assign(n * ANCHO, 0); v.assign(n, 0); g.assign(n, 0); usados.clear(); gen = 1; mask = n - 1;
    }
    void limpiar() { usados.clear(); if (++gen == 0) { fill(g.begin(), g.end(), 0); gen = 1; } }
    static inline uint32_t mezcla(const uint64_t *x) {
        uint64_t h = x[0] * 0x9E3779B97F4A7C15ULL;
        if (ANCHO > 1) h ^= (x[ANCHO - 1] + 0x632BE59BD9B4E019ULL) * 0xC2B2AE3D27D4EB4FULL;
        return (uint32_t)(h ^ (h >> 29) ^ (h >> 47));
    }
    inline bool igual(uint32_t i, const uint64_t *x) const {
        for (int w = 0; w < ANCHO; w++) if (k[(size_t)i * ANCHO + w] != x[w]) return false;
        return true;
    }
    int *buscar(const uint64_t *x) {
        uint32_t i = mezcla(x) & mask;
        while (g[i] == gen) { if (igual(i, x)) return &v[i]; i = (i + 1) & mask; }
        return nullptr;
    }
    void poner(const uint64_t *x, int val) {
        if (2 * (usados.size() + 1) > mask) crecer();
        uint32_t i = mezcla(x) & mask;
        while (g[i] == gen) { if (igual(i, x)) { v[i] = val; return; } i = (i + 1) & mask; }
        g[i] = gen; v[i] = val; usados.push_back(i);
        for (int w = 0; w < ANCHO; w++) k[(size_t)i * ANCHO + w] = x[w];
    }
    void crecer() {
        vector<uint64_t> kk; vector<int> vv;
        for (uint32_t i : usados) { for (int w = 0; w < ANCHO; w++) kk.push_back(k[(size_t)i * ANCHO + w]); vv.push_back(v[i]); }
        iniciar(__builtin_ctz(mask + 1) + 1);
        for (size_t e = 0; e < vv.size(); e++) poner(&kk[e * ANCHO], vv[e]);
    }
};
static Tabla<1> memoDom;
static Tabla<2> memoEC;

struct Herencia { vector<uint32_t> posDom; vector<Clave> posEC; };
static vector<int> ordGen, posGen;
static inline void alFrente(int t) {
    if (t) { int x = ordGen[t], y = ordGen[0]; ordGen[t] = y; ordGen[0] = x; posGen[y] = t; posGen[x] = 0; }
}

static void prepararCelda(const vector<Vec> &gens, const Herencia *hp) {
    GENS = &gens; M = gens.size();
    TLO.assign((size_t)M * 64, 0); THI.assign((size_t)M * 32, 0);
    i128 maxTot = 0;
    for (int i = 0; i < M; i++) {
        i128 A[N], acc = 0, tot = 0;
        for (int x = N - 1; x >= 0; x--) { acc += gens[i].v[x]; A[x] = acc; tot += acc; }
        if (tot > maxTot) maxTot = tot;
        if (tot >= ((i128)1 << 61)) { magnitudMala = true; continue; }
        for (int X = 1; X < 64; X++) {
            int b = __builtin_ctz(X);
            TLO[(size_t)X * M + i] = TLO[(size_t)(X & (X - 1)) * M + i] + (ll)A[b];
        }
        for (int Y = 1; Y < 32; Y++) {
            int b = __builtin_ctz(Y) + 6;
            THI[(size_t)Y * M + i] = THI[(size_t)(Y & (Y - 1)) * M + i] + (ll)A[b];
        }
    }
    ecArista = usarEC && maxTot < ((i128)1 << 60);
    ecInterior = usarEC && maxTot < ((i128)1 << 29);
    i128 p[N];
    for (int k = 0; k < N; k++) { i128 s = 0; for (auto &g : gens) s += g.v[k]; p[k] = s; }
    pesosPunto(p);
    memoDom.limpiar(); memoEC.limpiar();
    if (hp) {
        for (uint32_t k : hp->posDom) { uint64_t x = k; memoDom.poner(&x, 1); }
        for (const Clave &k : hp->posEC) { uint64_t x[2] = {k.a, k.b}; memoEC.poner(x, 2); }
    }
    ordGen.resize(M); posGen.resize(M);
    for (int i = 0; i < M; i++) { ordGen[i] = i; posGen[i] = i; }
}

static inline int primeroMenor(const ll *a1, const ll *a2, const ll *b1, const ll *b2) {
    for (int i0 = 0; i0 < M; i0 += 16) {
        int e = min(M, i0 + 16), malo = 0;
        for (int i = i0; i < e; i++) malo |= (a1[i] + a2[i] < b1[i] + b2[i]);
        if (malo) for (int i = i0; i < e; i++) if (a1[i] + a2[i] < b1[i] + b2[i]) return i;
    }
    return -1;
}

static inline bool domR(int B, int A) {
    if (Wp[B] > Wp[A]) return false;
    if (modoPunto) return true;
    uint32_t key = (uint32_t)B << 11 | (uint32_t)A;
    uint64_t xk = key;
    if (int *it = memoDom.buscar(&xk)) return *it > 0;
    if (domClasica(B, A)) { memoDom.poner(&xk, 1); return true; }
    int malo = -1;
    int K0 = min(M, 8);
    for (int t = 0; t < K0 && malo < 0; t++) { int i = ordGen[t]; if (Wg(i, A) < Wg(i, B)) { malo = i; alFrente(t); } }
    if (malo < 0) {
        int i = primeroMenor(colL(A), colH(A), colL(B), colH(B));
        if (i >= 0) { malo = i; alFrente(posGen[i]); }
    }
    memoDom.poner(&xk, malo < 0 ? 1 : -(malo + 1));
    return malo < 0;
}

// ---------- λ y recorte del símplex ----------
static ll gcdll(ll a, ll b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { ll t = a % b; a = b; b = t; } return a; }
static bool verificarLam(const vector<ll> &F, int n, const ll *lam) {
    for (int w = 0; w < 3; w++) if (lam[w] < 0) return false;
    if (lam[0] == 0 && lam[1] == 0 && lam[2] == 0) return false;
    for (int k = 0; k < n; k++) {
        i128 s = (i128)lam[0] * F[k * 3] + (i128)lam[1] * F[k * 3 + 1] + (i128)lam[2] * F[k * 3 + 2];
        if (s < 0) return false;
    }
    return true;
}
static void reducir(ll *lam) {
    ll g = gcdll(gcdll(lam[0], lam[1]), lam[2]);
    if (g > 1) for (int w = 0; w < 3; w++) lam[w] /= g;
}
static bool arista(const vector<ll> &F, int n, int w1, int w2, ll *lam) {
    i128 lp = 0, lq = 1, hp = 1, hq = 1;
    for (int k = 0; k < n; k++) {
        i128 a0 = F[k * 3 + w1], dl = (i128)F[k * 3 + w2] - F[k * 3 + w1];
        if (dl == 0) { if (a0 < 0) return false; continue; }
        if (dl > 0) { i128 p = -a0, q = dl; if (p * lq > lp * q) { lp = p; lq = q; } }
        else { i128 p = a0, q = -dl; if (p * hq < hp * q) { hp = p; hq = q; } }
    }
    if (lp * hq > hp * lq) return false;
    if (lp < 0) { lp = 0; lq = 1; }
    i128 g = gcd128(lp, lq);
    if (g > 1) { lp /= g; lq /= g; }
    if (lq >= ((i128)1 << 62)) return false;
    lam[0] = lam[1] = lam[2] = 0;
    lam[w1] = (ll)(lq - lp); lam[w2] = (ll)lp;
    return true;
}
static void cruz(const ll *u, const ll *v, ll *x) {
    x[0] = u[1] * v[2] - u[2] * v[1];
    x[1] = u[2] * v[0] - u[0] * v[2];
    x[2] = u[0] * v[1] - u[1] * v[0];
}
static void normalizarV(ll *x) {
    if (x[0] < 0 || x[1] < 0 || x[2] < 0) for (int w = 0; w < 3; w++) x[w] = -x[w];
    reducir(x);
}
static bool recorte(int r, const vector<ll> &F, int n, ll *lam) {
    const int TOPE = 48;
    static ll V[2][TOPE][3], E[2][TOPE][3];
    int k = 0, cur = 0;
    if (r == 2) {
        ll v0[3] = {1, 0, 0}, v1[3] = {0, 1, 0}, l[3] = {0, 0, 1};
        memcpy(V[0][0], v0, sizeof v0); memcpy(E[0][0], l, sizeof l);
        memcpy(V[0][1], v1, sizeof v1); memcpy(E[0][1], l, sizeof l);
        k = 2;
    } else {
        ll v[3][3] = {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, l[3][3] = {{0, 0, 1}, {1, 0, 0}, {0, 1, 0}};
        for (int i = 0; i < 3; i++) { memcpy(V[0][i], v[i], sizeof v[i]); memcpy(E[0][i], l[i], sizeof l[i]); }
        k = 3;
    }
    i128 sv[TOPE];
    for (int f = 0; f < n; f++) {
        const ll *u = &F[f * 3];
        bool todos = true, ninguno = true;
        for (int i = 0; i < k; i++) {
            sv[i] = (i128)u[0] * V[cur][i][0] + (i128)u[1] * V[cur][i][1] + (i128)u[2] * V[cur][i][2];
            if (sv[i] < 0) todos = false; else ninguno = false;
        }
        if (todos) continue;
        if (ninguno) return false;
        int nx = cur ^ 1, m = 0;
        for (int i = 0; i < k; i++) {
            int j = (i + 1) % k;
            if (m + 2 > TOPE) return false;
            if (sv[i] >= 0) {
                memcpy(V[nx][m], V[cur][i], sizeof V[cur][i]);
                if (sv[i] == 0 && sv[j] < 0) memcpy(E[nx][m], u, 3 * sizeof(ll));
                else memcpy(E[nx][m], E[cur][i], sizeof E[cur][i]);
                m++;
                if (sv[i] > 0 && sv[j] < 0) {
                    cruz(E[cur][i], u, V[nx][m]); normalizarV(V[nx][m]);
                    memcpy(E[nx][m], u, 3 * sizeof(ll)); m++;
                }
            } else if (sv[j] > 0) {
                cruz(E[cur][i], u, V[nx][m]); normalizarV(V[nx][m]);
                memcpy(E[nx][m], E[cur][i], sizeof E[cur][i]); m++;
            }
        }
        int q = 0;
        for (int i = 0; i < m; i++) {
            if (q > 0 && memcmp(V[nx][q - 1], V[nx][i], sizeof V[nx][i]) == 0) { memcpy(E[nx][q - 1], E[nx][i], sizeof E[nx][i]); continue; }
            if (q != i) { memcpy(V[nx][q], V[nx][i], sizeof V[nx][i]); memcpy(E[nx][q], E[nx][i], sizeof E[nx][i]); }
            q++;
        }
        while (q > 1 && memcmp(V[nx][q - 1], V[nx][0], sizeof V[nx][0]) == 0) q--;
        if (q == 0) return false;
        k = q; cur = nx;
    }
    int mejor = -1; ll mmax = 0;
    for (int i = 0; i < k; i++) {
        ll mx = max(V[cur][i][0], max(V[cur][i][1], V[cur][i][2]));
        if (mejor < 0 || mx < mmax) { mejor = i; mmax = mx; }
    }
    if (mejor < 0 || !verificarLam(F, n, V[cur][mejor])) return false;
    for (int w = 0; w < 3; w++) lam[w] = V[cur][mejor][w];
    return true;
}
static bool seleccion(int r, const vector<ll> &F, int n, ll *lam) {
    for (int w = 0; w < r; w++) {
        bool ok = true;
        for (int k = 0; k < n && ok; k++) if (F[k * 3 + w] < 0) ok = false;
        if (ok) { lam[0] = lam[1] = lam[2] = 0; lam[w] = 1; return true; }
    }
    if (ecInterior) return recorte(r, F, n, lam);
    for (int w1 = 0; w1 < r; w1++)
        for (int w2 = w1 + 1; w2 < r; w2++)
            if (arista(F, n, w1, w2, lam)) return true;
    return false;
}

static vector<ll> VF, VG, FILAS;
static vector<unsigned char> NEGF, NEGG;
static int genFalla;
static bool decidirEC(int L, int U, const int *pL, const int *pU, int r, vector<array<ll, 3>> *lams) {
    VF.resize((size_t)M * 3); VG.resize((size_t)M * 3); NEGF.resize(M); NEGG.resize(M);
    genFalla = -1;
    unsigned char anyF = 0, anyG = 0;
    for (int t = 0; t < min(M, 8); t++) {
        int i = ordGen[t];
        ll wl = Wg(i, L), wu = Wg(i, U);
        bool alguno = false;
        for (int w = 0; w < r && !alguno; w++) if (Wg(i, pL[w]) >= wl && Wg(i, pU[w]) >= wu) alguno = true;
        if (!alguno) { genFalla = i; alFrente(t); return false; }
    }
    for (int t = 0; t < M; t++) {
        int i = ordGen[t];
        ll wl = Wg(i, L), wu = Wg(i, U);
        bool alguno = false;
        unsigned char nf = 0, ng = 0;
        for (int w = 0; w < r; w++) {
            ll f = Wg(i, pL[w]) - wl, g = Wg(i, pU[w]) - wu;
            VF[i * 3 + w] = f; VG[i * 3 + w] = g;
            if (f >= 0 && g >= 0) alguno = true;
            if (f < 0) nf |= 1 << w;
            if (g < 0) ng |= 1 << w;
        }
        if (!alguno) { genFalla = i; alFrente(t); return false; }
        NEGF[i] = nf; NEGG[i] = ng;
        anyF |= nf; anyG |= ng;
    }
    static int sgFalla = 0;
    int S = 1 << r;
    for (int q = 0; q < S; q++) {
        int sg = lams ? q : (q + sgFalla) % S;
        int w0 = -1;
        for (int w = 0; w < r && w0 < 0; w++) if (!(((sg >> w & 1) ? anyG : anyF) >> w & 1)) w0 = w;
        if (w0 >= 0) {
            if (lams) { array<ll, 3> e = {0, 0, 0}; e[w0] = 1; lams->push_back(e); }
            continue;
        }
        FILAS.clear();
        int n = 0;
        for (int i = 0; i < M; i++) {
            if (!((NEGF[i] & ~sg) | (NEGG[i] & sg))) continue;
            ll u[3] = {0, 0, 0};
            for (int w = 0; w < r; w++) u[w] = (sg >> w & 1) ? VG[i * 3 + w] : VF[i * 3 + w];
            FILAS.push_back(u[0]); FILAS.push_back(u[1]); FILAS.push_back(u[2]); n++;
        }
        ll lam[3];
        if (!seleccion(r, FILAS, n, lam)) { sgFalla = sg; return false; }
        if (lams) lams->push_back({lam[0], lam[1], lam[2]});
    }
    return true;
}

static int cubreK(int L, int U, const int *pL, const int *pU, int r) {
    for (int w = 0; w < r; w++) if (domR(L, pL[w]) && domR(U, pU[w])) return 1;
    if (modoPunto || !ecArista || r < 2) return 0;
    bool alguno = false;
    for (int w = 0; w < r && !alguno; w++) if (Wp[pL[w]] >= Wp[L] && Wp[pU[w]] >= Wp[U]) alguno = true;
    if (!alguno) return 0;
    Clave k;
    k.a = (uint64_t)L | (uint64_t)U << 11 | (uint64_t)pL[0] << 22 | (uint64_t)pL[1] << 33
        | (uint64_t)(r > 2 ? pL[2] : 0) << 44;
    k.b = (uint64_t)pU[0] | (uint64_t)pU[1] << 11 | (uint64_t)(r > 2 ? pU[2] : 0) << 22 | (uint64_t)r << 33;
    uint64_t xk[2] = {k.a, k.b};
    if (int *it = memoEC.buscar(xk)) return *it == 2 ? 2 : 0;
    bool ok = decidirEC(L, U, pL, pU, r, nullptr);
    memoEC.poner(xk, ok ? 2 : (genFalla >= 0 ? -(genFalla + 1) : 0));
    return ok ? 2 : 0;
}

// ---------- fracciones 128 bits y símplex ----------
static bool desborde;
struct Fr {
    i128 n, d;
    Fr(i128 a = 0, i128 b = 1) : n(a), d(b) { norm(); }
    void norm() {
        if (d < 0) { n = -n; d = -d; }
        i128 g = gcd128(n, d);
        if (g > 1) { n /= g; d /= g; }
        const i128 TOPE = (i128)1 << 100;
        if (n > TOPE || n < -TOPE || d > TOPE) desborde = true;
    }
};
static Fr operator-(Fr a, Fr b) { return Fr(a.n * b.d - b.n * a.d, a.d * b.d); }
static Fr operator*(Fr a, Fr b) { return Fr(a.n * b.n, a.d * b.d); }
static Fr operator/(Fr a, Fr b) { return Fr(a.n * b.d, a.d * b.n); }
static bool neg(Fr a) { return a.n < 0; }
static bool pos(Fr a) { return a.n > 0; }
static bool menor(Fr a, Fr b) { return a.n * b.d < b.n * a.d; }
static string s128(i128 x) { string s; bool ng = x < 0; if (ng) x = -x; do { s.push_back('0' + (int)(x % 10)); x /= 10; } while (x); if (ng) s.push_back('-'); reverse(s.begin(), s.end()); return s; }
static string fstr(Fr a) { return a.d == 1 ? s128(a.n) : s128(a.n) + "/" + s128(a.d); }

static bool multiplicadores(const ll *f, const vector<Vec> &H, vector<Fr> &mu) {
    int m = H.size();
    mu.assign(m, Fr(0));
    bool todo = true;
    for (int k = 0; k < N; k++) if (f[k] < 0) todo = false;
    if (todo) return true;
    for (int j = 0; j < m; j++) {
        Fr lo(0), hi(-1); bool hayhi = false, ok = true;
        desborde = false;
        for (int k = 0; k < N && ok; k++) {
            ll hk = H[j].v[k], fk = f[k];
            if (hk == 0) { if (fk < 0) ok = false; }
            else if (hk > 0) { Fr c(fk, hk); if (!hayhi || menor(c, hi)) { hi = c; hayhi = true; } }
            else { Fr c(fk, hk); if (menor(lo, c)) lo = c; }
        }
        if (!ok || desborde) continue;
        if (hayhi && menor(hi, lo)) continue;
        mu[j] = lo;
        return true;
    }
    desborde = false;
    int R = N, C = m + 2 * N;
    vector<vector<Fr>> T(R, vector<Fr>(C + 1, Fr(0)));
    vector<int> base(R);
    vector<char> art(C, 0), usable(C, 1);
    for (int k = 0; k < N; k++) {
        int sg = f[k] < 0 ? -1 : 1;
        for (int j = 0; j < m; j++) T[k][j] = Fr(sg * H[j].v[k]);
        T[k][m + k] = Fr(sg);
        T[k][C] = Fr((i128)sg * f[k]);
        if (sg < 0) { T[k][m + N + k] = Fr(1); base[k] = m + N + k; art[m + N + k] = 1; }
        else base[k] = m + k;
    }
    for (int k = 0; k < N; k++) if (!(f[k] < 0)) usable[m + N + k] = 0;
    for (int it = 0; it < 2000; it++) {
        int e = -1;
        for (int c = 0; c < C && e < 0; c++) {
            if (!usable[c]) continue;
            bool enbase = false;
            for (int r = 0; r < R; r++) if (base[r] == c) enbase = true;
            if (enbase) continue;
            Fr rc((art[c] ? 1 : 0));
            for (int r = 0; r < R; r++) if (art[base[r]]) rc = rc - T[r][c];
            if (neg(rc)) e = c;
        }
        if (desborde) return false;
        if (e < 0) break;
        int sal = -1; Fr mejor(0);
        for (int r = 0; r < R; r++) {
            if (!pos(T[r][e])) continue;
            Fr q = T[r][C] / T[r][e];
            if (sal < 0 || menor(q, mejor) || (!menor(mejor, q) && base[r] < base[sal])) { sal = r; mejor = q; }
        }
        if (sal < 0) return false;
        Fr pv = T[sal][e];
        for (int c = 0; c <= C; c++) T[sal][c] = T[sal][c] / pv;
        for (int r = 0; r < R; r++) {
            if (r == sal || T[r][e].n == 0) continue;
            Fr fac = T[r][e];
            for (int c = 0; c <= C; c++) T[r][c] = T[r][c] - fac * T[sal][c];
        }
        base[sal] = e;
        if (desborde) return false;
    }
    for (int r = 0; r < R; r++) if (art[base[r]] && T[r][C].n != 0) return false;
    for (int r = 0; r < R; r++) if (base[r] < m) mu[base[r]] = T[r][C];
    for (int k = 0; k < N; k++) {
        Fr s(f[k]);
        for (int j = 0; j < m; j++) if (mu[j].n != 0) s = s - mu[j] * Fr(H[j].v[k]);
        if (neg(s)) return false;
    }
    for (int j = 0; j < m; j++) if (neg(mu[j])) return false;
    return !desborde;
}

static string muJson(const vector<Fr> &mu) {
    string s = "[";
    bool pri = true;
    for (size_t j = 0; j < mu.size(); j++)
        if (mu[j].n != 0) { s += (pri ? "" : ",") + string("[") + to_string(j) + ",\"" + fstr(mu[j]) + "\"]"; pri = false; }
    return s + "]";
}

// ---------- doble descripción 128 bits en 11D ----------
struct Celda { vector<Vec> gens; vector<u128> T; int ncons; };
static bool agregar(const Celda &c, const ll *h, Celda &out) {
    int idx = c.ncons;
    if (idx >= 128) return false;
    u128 bit = (u128)1 << idx;
    vector<i128> s(c.gens.size());
    for (size_t i = 0; i < c.gens.size(); i++) s[i] = dotv(h, c.gens[i].v);
    out.gens.clear(); out.T.clear(); out.ncons = idx + 1;
    for (size_t i = 0; i < c.gens.size(); i++) {
        if (s[i] > 0) { out.gens.push_back(c.gens[i]); out.T.push_back(c.T[i]); }
        else if (s[i] == 0) { out.gens.push_back(c.gens[i]); out.T.push_back(c.T[i] | bit); }
    }
    for (size_t i = 0; i < c.gens.size(); i++) {
        if (!(s[i] > 0)) continue;
        for (size_t j = 0; j < c.gens.size(); j++) {
            if (!(s[j] < 0)) continue;
            u128 t = c.T[i] & c.T[j];
            if (popcount128(t) < N - 2) continue;
            bool ady = true;
            for (size_t u = 0; u < c.gens.size() && ady; u++)
                if (u != i && u != j && (c.T[u] & t) == t) ady = false;
            if (!ady) continue;
            i128 w[N]; i128 g = 0;
            for (int k = 0; k < N; k++) {
                w[k] = s[i] * (i128)c.gens[j].v[k] - s[j] * (i128)c.gens[i].v[k];
                g = gcd128(g, w[k]);
            }
            Vec nv;
            for (int k = 0; k < N; k++) {
                i128 x = g ? w[k] / g : w[k];
                if (x > ((i128)1 << 60) || x < -((i128)1 << 60)) return false;
                nv.v[k] = (ll)x;
            }
            out.gens.push_back(nv); out.T.push_back(t | bit);
        }
    }
    return true;
}

// ---------- certificación y evaluación de cortes ----------
static bool certificarCorte(int L, int U, const int *pL, const int *pU, int np,
                            const vector<Vec> &camino, string &tesOut, string &mulOut, int &nec) {
    int w = -1;
    for (int k = 0; k < np && w < 0; k++) if (domR(L, pL[k]) && domR(U, pU[k])) w = k;
    if (w >= 0) {
        tesOut = to_string(w);
        mulOut = "[";
        for (int lado = 0; lado < 2; lado++) {
            ll f[N];
            if (lado == 0) forma(pL[w], L, f); else forma(pU[w], U, f);
            vector<Fr> mu;
            if (!multiplicadores(f, camino, mu)) return false;
            mulOut += (lado ? "," : "") + muJson(mu);
        }
        mulOut += "]";
        return true;
    }
    vector<array<ll, 3>> lams;
    if (!ecArista || np < 2 || !decidirEC(L, U, pL, pU, np, &lams)) return false;
    if ((int)lams.size() != (1 << np)) return false;
    nec++;
    tesOut = "-1";
    mulOut = "{\"ec\":[";
    for (int sg = 0; sg < (1 << np); sg++) {
        ll F[N];
        for (int k = 0; k < N; k++) {
            i128 acc = 0;
            for (int q = 0; q < np; q++) {
                int A = (sg >> q & 1) ? pU[q] : pL[q], B = (sg >> q & 1) ? U : L;
                acc += (i128)lams[sg][q] * (CV[A][k] - CV[B][k]);
            }
            if (acc > ((i128)1 << 62) || acc < -((i128)1 << 62)) return false;
            F[k] = (ll)acc;
        }
        vector<Fr> mu;
        if (!multiplicadores(F, camino, mu)) return false;
        string ls = "[";
        for (int q = 0; q < np; q++) ls += (q ? "," : "") + to_string(lams[sg][q]);
        ls += "]";
        mulOut += (sg ? "," : "") + string("[") + ls + "," + muJson(mu) + "]";
    }
    mulOut += "]}";
    return true;
}

static bool evaluarCorte(int L, int U, const int *pL, const int *pU, int np,
                         const i128 *p, const Celda &c, bool &hay, i128 &peorTot, ll *hbest) {
    bool hayc = false; i128 mejorPeor = 0; ll hf[N], hg[N]; i128 mf = 0, mg = 0;
    for (int w = 0; w < np; w++) {
        ll f[N], g[N];
        forma(pL[w], L, f); forma(pU[w], U, g);
        if (dotv128(f, p) < 0 || dotv128(g, p) < 0) continue;
        i128 minf = 0, ming = 0; bool pri = true;
        for (auto &v : c.gens) {
            i128 a = dotv(f, v.v), b = dotv(g, v.v);
            if (pri || a < minf) minf = a;
            if (pri || b < ming) ming = b;
            pri = false;
        }
        i128 peor = min(minf, ming);
        if (!hayc || peor > mejorPeor) {
            hayc = true; mejorPeor = peor;
            memcpy(hf, f, sizeof hf); memcpy(hg, g, sizeof hg); mf = minf; mg = ming;
        }
    }
    if (!hayc) return false;
    if (mejorPeor < 0) {
        if (reglaCorte == 3) {
            for (int w = 0; w < np; w++) {
                ll ff[2][N];
                forma(pL[w], L, ff[0]); forma(pU[w], U, ff[1]);
                if (dotv128(ff[0], p) < 0 || dotv128(ff[1], p) < 0) continue;
                for (int lado = 0; lado < 2; lado++) {
                    long long np_ = 0, nn_ = 0;
                    for (auto &v : c.gens) { i128 x = dotv(ff[lado], v.v); if (x > 0) np_++; else if (x < 0) nn_++; }
                    if (nn_ == 0) continue;
                    i128 puntaje = -(i128)min(np_, nn_);
                    if (!hay || puntaje < peorTot) { hay = true; peorTot = puntaje; memcpy(hbest, ff[lado], N * sizeof(ll)); }
                }
            }
            return true;
        }
        ll hc[N];
        if (mf <= mg) memcpy(hc, hf, sizeof hf); else memcpy(hc, hg, sizeof hg);
        i128 puntaje = mejorPeor;
        if (reglaCorte == 1) {
            long long np_ = 0, nn_ = 0;
            for (auto &v : c.gens) { i128 x = dotv(hc, v.v); if (x > 0) np_++; else if (x < 0) nn_++; }
            puntaje = -(i128)min(np_, nn_);
        } else if (reglaCorte == 2) puntaje = -mejorPeor;
        if (!hay || puntaje < peorTot) { hay = true; peorTot = puntaje; memcpy(hbest, hc, sizeof hc); }
    }
    return true;
}

// ---------- búsqueda unificada W2-Y (0), W2-X (1), W2-Z (2), W3-X (3), W3-Z (4), W2-3E / g3 (5) ----------
struct Etapa { int j; int ax = -1; VI cl; vector<pair<int, int>> cortes; };
struct EtapaF { int j, ax, ncl, nc; int cl[4]; pair<int, int> cortes[3]; };
struct Sol { int modo; int bOrd[3], aOrd[3]; int u = -1; int uCl[4] = {0,0,0,0}; vector<Etapa> etapas; };

static EtapaF trz[12];
static int ntrz;
static ll nodos, limite;
static bool cortado;
static Tabla<1> memo;
static int curPL[3], curPU[3], curRL[3], curRU[3];
static int curUL[3], curUU[3], curU, curN3;
static bool curForceK0, curAllowAll;

static uint64_t clave(int Q, const pair<int, int> *prev, int nprev) {
    int v[4];
    for (int i = 0; i < nprev; i++) v[i] = prev[i].first;
    sort(v, v + nprev);
    uint64_t k = (uint64_t)Q;
    for (int i = 0; i < nprev; i++) k |= (uint64_t)v[i] << (11 * (i + 1));
    return k;
}

static bool etapaY(int Q, const pair<int, int> *prev, int nprev, bool hayprev) {
    uint64_t key = 0;
    if (hayprev) { key = clave(Q, prev, nprev); if (memo.buscar(&key)) return false; }
    int Cprev = FULL ^ Q;
    int pL[4], pU[4], np = 0;
    if (hayprev) for (int q = 0; q < nprev; q++) { pL[np] = prev[q].first; pU[np] = prev[q].second; np++; }

    int minJ = curAllowAll ? 0 : 2;
    for (int j = minJ; j < N; j++) {
        if (!(Q >> j & 1)) continue;
        int Q2 = Q ^ (1 << j);
        int Ccur = Cprev | (1 << j);
        if (Wp[Ccur] > Wp[curRL[2]] || Wp[Ccur] > Wp[curPL[2]]) continue;
        int cl[4], d = 0;
        for (int H : porR[j]) if (H & Q2) cl[d++] = H & Q2;
        if (d < 2) continue;

        int vf[4], nvf = 0, vl[4], nvl = 0;
        if (curForceK0) {
            int i0 = -1, i1 = -1;
            for (int i = 0; i < d; i++) {
                if (cl[i] & 1) i0 = i;
                if (cl[i] & 2) i1 = i;
            }
            if (i0 < 0 || i1 < 0 || i0 == i1) continue;
            if (!cubreK(Ccur, Q2 ^ cl[i0], curPL, curPU, 3)) continue;
            if (!cubreK(Ccur, Q2 ^ cl[i1], curRL, curRU, 3)) continue;
            vf[nvf++] = i0; vl[nvl++] = i1;
        } else {
            for (int i = 0; i < d; i++) {
                if (cubreK(Ccur, Q2 ^ cl[i], curPL, curPU, 3)) vf[nvf++] = i;
                if (cubreK(Ccur, Q2 ^ cl[i], curRL, curRU, 3)) vl[nvl++] = i;
            }
            if (!nvf || !nvl) continue;
        }

        bool ultimo = curAllowAll ? colineal(Q2) : (Q2 == K0_R);
        int pasadas = (modoPunto && prefK && curForceK0) ? 2 : 1;
        for (int pasada = 0; pasada < pasadas; pasada++)
        for (int ai = 0; ai < nvf; ai++) {
            int i0 = vf[ai];
            for (int bi = 0; bi < nvl; bi++) {
                int i1 = vl[bi];
                if (i0 == i1) continue;
                int mid[2], nm = 0;
                for (int i = 0; i < d; i++) if (i != i0 && i != i1) mid[nm++] = i;
                int nperm = (nm <= 1) ? 1 : 2;
                for (int pm = 0; pm < nperm; pm++) {
                    if (pasada == 0 && ++nodos > limite) { cortado = true; return false; }
                    int ord[4];
                    ord[0] = i0;
                    if (nm == 1) { ord[1] = mid[0]; ord[2] = i1; }
                    else if (nm == 2) { ord[1] = mid[pm]; ord[2] = mid[1 - pm]; ord[3] = i1; }
                    else { ord[1] = i1; }

                    pair<int, int> cortes[3];
                    int L = 0; bool ok = true;
                    for (int k = 0; k < d - 1; k++) {
                        L |= cl[ord[k]]; int U = Q2 ^ L;
                        if (hayprev && !cubreK(L, U, pL, pU, np)) { ok = false; break; }
                        cortes[k] = {L, U};
                    }
                    if (!ok) continue;
                    if (pasadas == 2) {
                        modoPunto = false;
                        bool enK = cubreK(Ccur, Q2 ^ cl[i0], curPL, curPU, 3) != 0
                                && cubreK(Ccur, Q2 ^ cl[i1], curRL, curRU, 3) != 0;
                        if (enK && hayprev)
                            for (int k = 0; k < d - 1 && enK; k++)
                                if (!cubreK(cortes[k].first, cortes[k].second, pL, pU, np)) enK = false;
                        modoPunto = true;
                        if ((pasada == 0) != enK) continue;
                    }
                    EtapaF &e = trz[ntrz++];
                    e.j = j; e.ncl = d; e.nc = d - 1;
                    for (int k = 0; k < d; k++) e.cl[k] = cl[ord[k]];
                    for (int k = 0; k < d - 1; k++) e.cortes[k] = cortes[k];
                    if (ultimo || etapaY(Q2, e.cortes, e.nc, true)) return true;
                    ntrz--;
                    if (cortado) return false;
                }
            }
        }
    }
    if (hayprev) memo.poner(&key, 1);
    return false;
}

static bool etapaXZ(int Q, const pair<int, int> *prev, int nprev, bool hayprev);
static bool ordenarXZ(int Q2, int Ccur, const int *cl, int d, int usados, int bajo, int k, int *ord,
                      pair<int, int> *cortes, const int *pL, const int *pU, int np, bool ultimo, int j) {
    if (k == d - 1) {
        for (int i = 0; i < d; i++) if (!(usados >> i & 1)) ord[k] = i;
        EtapaF &e = trz[ntrz++];
        e.j = j; e.ncl = d; e.nc = d - 1;
        for (int i = 0; i < d; i++) e.cl[i] = cl[ord[i]];
        for (int i = 0; i < d - 1; i++) e.cortes[i] = cortes[i];
        bool ok = ultimo || etapaXZ(Q2, e.cortes, e.nc, true);
        if (!ok) ntrz--;
        return ok;
    }
    int pasadas = (modoPunto && prefK && M <= 160) ? 2 : 1;
    for (int pasada = 0; pasada < pasadas; pasada++)
    for (int i = 0; i < d; i++) {
        if (usados >> i & 1) continue;
        if (pasada == 0 && ++nodos > limite) { cortado = true; return false; }
        if (k == 0 && !cubreK(Ccur, Q2 ^ cl[i], curRL, curRU, 3)) continue;
        int L = bajo | cl[i], U = Q2 ^ L;
        if (!cubreK(L, U, pL, pU, np)) continue;
        if (pasadas == 2) {
            modoPunto = false;
            bool enK = (k > 0 || cubreK(Ccur, Q2 ^ cl[i], curRL, curRU, 3) != 0)
                    && cubreK(L, U, pL, pU, np) != 0;
            modoPunto = true;
            if ((pasada == 0) != enK) continue;
        }
        ord[k] = i; cortes[k] = {L, U};
        if (ordenarXZ(Q2, Ccur, cl, d, usados | (1 << i), L, k + 1, ord, cortes, pL, pU, np, ultimo, j)) return true;
        if (cortado) return false;
    }
    return false;
}

static bool etapaXZ(int Q, const pair<int, int> *prev, int nprev, bool hayprev) {
    uint64_t key = 0;
    if (hayprev) { key = clave(Q, prev, nprev); if (memo.buscar(&key)) return false; }
    int Cprev = FULL ^ Q;
    int pL[4], pU[4], np;
    if (hayprev) {
        np = nprev;
        for (int q = 0; q < nprev; q++) { pL[q] = prev[q].first; pU[q] = prev[q].second; }
    } else {
        np = 3;
        for (int q = 0; q < 3; q++) { pL[q] = curPL[q]; pU[q] = curPU[q]; }
    }

    for (int j = 0; j < N; j++) {
        if (!(Q >> j & 1)) continue;
        int Q2 = Q ^ (1 << j);
        int Ccur = Cprev | (1 << j);
        if (Wp[Ccur] > Wp[curRL[2]]) continue;
        int cl[4], d = 0;
        for (int H : porR[j]) if (H & Q2) cl[d++] = H & Q2;
        if (d < 2) continue;
        bool ultimo = colineal(Q2);
        int ord[4]; pair<int, int> cortes[3];
        if (ordenarXZ(Q2, Ccur, cl, d, 0, 0, 0, ord, cortes, pL, pU, np, ultimo, j)) return true;
        if (cortado) return false;
    }
    if (hayprev) memo.poner(&key, 1);
    return false;
}

static const int PERMS3[6][3] = { {0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0} };
static const int PERMS4[24][4] = {
    {0,1,2,3},{0,1,3,2},{0,2,1,3},{0,2,3,1},{0,3,1,2},{0,3,2,1},
    {1,0,2,3},{1,0,3,2},{1,2,0,3},{1,2,3,0},{1,3,0,2},{1,3,2,0},
    {2,0,1,3},{2,0,3,1},{2,1,0,3},{2,1,3,0},{2,3,0,1},{2,3,1,0},
    {3,0,1,2},{3,0,2,1},{3,1,0,2},{3,1,2,0},{3,2,0,1},{3,2,1,0}
};

static void llenarSol(int modo, const int *bp, const int *ap, Sol &sol, int u = -1, const int *uCl = nullptr) {
    sol.modo = modo;
    for (int k = 0; k < 3; k++) { sol.bOrd[k] = B_OTHER_R[bp[k]]; sol.aOrd[k] = A_OTHER_R[ap[k]]; }
    sol.u = u;
    for (int k = 0; k < 4; k++) sol.uCl[k] = uCl ? uCl[k] : 0;
    sol.etapas.clear();
    for (int t = 0; t < ntrz; t++) {
        Etapa e; e.j = trz[t].j; e.ax = (modo == 5) ? trz[t].ax : -1;
        e.cl.assign(trz[t].cl, trz[t].cl + trz[t].ncl);
        e.cortes.assign(trz[t].cortes, trz[t].cortes + trz[t].nc);
        sol.etapas.push_back(e);
    }
}

// ---------- Teorema W2-3E (modo "g3" = 5): pelado general en 3 ejes (a11, a12 libres) ----------
struct ParedG3 { int n = 0; int L[3] = {0,0,0}, U[3] = {0,0,0}; };
static Tabla<2> memoG3;

static inline void hashEstadoG3(int Q, const int C[3], const ParedG3 w[3], uint64_t out[2]) {
    uint64_t a = (uint64_t)Q | ((uint64_t)C[0] << 11) | ((uint64_t)C[1] << 22) | ((uint64_t)C[2] << 33);
    uint64_t b = (uint64_t)w[0].n | ((uint64_t)w[1].n << 3) | ((uint64_t)w[2].n << 6);
    uint64_t h1 = a * 0x9E3779B97F4A7C15ULL;
    uint64_t h2 = b * 0xBF58476D1CE4E5B9ULL;
    for (int ax = 0; ax < 3; ax++) {
        for (int k = 0; k < w[ax].n; k++) {
            uint64_t v = (uint64_t)w[ax].L[k] | ((uint64_t)w[ax].U[k] << 11) | ((uint64_t)(ax * 4 + k) << 22);
            h1 = (h1 ^ (v * 0x94D049BB133111EBULL)) * 0xD6E8FEB86659FD93ULL;
            h2 = (h2 ^ ((v + 0x517CC1B727220A95ULL) * 0xA0761D6478BD642FULL)) * 0xE7037ED1A0B428DBULL;
        }
    }
    out[0] = h1 ^ (h1 >> 31);
    out[1] = h2 ^ (h2 >> 29);
}

static inline i128 areaPared(const ParedG3 &w) {
    i128 area = 0, prevL = 0;
    for (int k = 0; k < w.n; k++) {
        i128 wl = Wp[w.L[k]];
        area += (wl - prevL) * Wp[w.U[k]];
        prevL = wl;
    }
    return area;
}

struct CandG3 {
    int axRank, ax, j, d;
    i128 score;
    int ordCl[4];
    pair<int, int> locCuts[3];
    ParedG3 nw;
};

static bool dfsG3(int Q, const int C[3], const ParedG3 w[3], int bCap) {
    if (colineal(Q)) return true;
    uint64_t key[2];
    hashEstadoG3(Q, C, w, key);
    if (memoG3.buscar(key)) return false;

    // Ejes ordenados por menor offset acumulado Wp[C[ax]], desempate y(1) < x(0) < z(2)
    int axOrd[3] = {1, 0, 2};
    auto axKey = [&](int ax) { return make_pair(Wp[C[ax]], ax == 1 ? 0 : (ax == 0 ? 1 : 2)); };
    sort(axOrd, axOrd + 3, [&](int a, int b) { return axKey(a) < axKey(b); });

    i128 maxL[3] = {0, 0, 0}, maxU[3] = {0, 0, 0};
    for (int a = 0; a < 3; a++) {
        for (int k = 0; k < w[a].n; k++) {
            if (Wp[w[a].L[k]] > maxL[a]) maxL[a] = Wp[w[a].L[k]];
            if (Wp[w[a].U[k]] > maxU[a]) maxU[a] = Wp[w[a].U[k]];
        }
    }

    // Puntos de Q: no-K0 primero (rangos 2..10, pesados primero), K0 (0, 1) al final
    int js[N], njs = 0;
    for (int j = 2; j < N; j++) if (Q >> j & 1) js[njs++] = j;
    for (int j = 0; j < 2; j++) if (Q >> j & 1) js[njs++] = j;

    CandG3 cands[36];
    int nc = 0;
    for (int ar = 0; ar < 3; ar++) {
        int ax = axOrd[ar];
        int a1 = (ax + 1) % 3, a2 = (ax + 2) % 3;
        for (int ji = 0; ji < njs; ji++) {
            int j = js[ji];
            int Q2 = Q ^ (1 << j);
            int Cnew = C[ax] | (1 << j);
            if (w[a1].n > 0 && Wp[Cnew] > maxU[a1]) continue;
            if (w[a2].n > 0 && Wp[Cnew] > maxL[a2]) continue;
            int cl[4], d = 0;
            for (int H : porR[j]) if (H & Q2) cl[d++] = H & Q2;
            if (d < 2) continue;

            int vf[4], nvf = 0, vl[4], nvl = 0;
            for (int i = 0; i < d; i++) {
                if (w[a1].n == 0 || cubreK(C[a2] | (Q2 ^ cl[i]), Cnew, w[a1].L, w[a1].U, w[a1].n)) vf[nvf++] = i;
                if (w[a2].n == 0 || cubreK(Cnew, C[a1] | (Q2 ^ cl[i]), w[a2].L, w[a2].U, w[a2].n)) vl[nvl++] = i;
            }
            if (!nvf || !nvl) continue;

            bool hayBest = false;
            CandG3 best;
            for (int ai = 0; ai < nvf; ai++) {
                int i0 = vf[ai];
                for (int bi = 0; bi < nvl; bi++) {
                    int i1 = vl[bi];
                    if (i0 == i1) continue;
                    int mid[2], nm = 0;
                    for (int i = 0; i < d; i++) if (i != i0 && i != i1) mid[nm++] = i;
                    int nperm = (nm <= 1) ? 1 : 2;
                    for (int pm = 0; pm < nperm; pm++) {
                        int ord[4];
                        ord[0] = i0;
                        if (nm == 1) { ord[1] = mid[0]; ord[2] = i1; }
                        else if (nm == 2) { ord[1] = mid[pm]; ord[2] = mid[1 - pm]; ord[3] = i1; }
                        else { ord[1] = i1; }

                        ParedG3 nw; nw.n = d - 1;
                        pair<int, int> loc[3];
                        int L = 0; bool ok = true;
                        for (int k = 0; k < d - 1; k++) {
                            L |= cl[ord[k]]; int U = Q2 ^ L;
                            int cL = C[a1] | L, cU = C[a2] | U;
                            if (w[ax].n > 0 && !cubreK(cL, cU, w[ax].L, w[ax].U, w[ax].n)) { ok = false; break; }
                            nw.L[k] = cL; nw.U[k] = cU;
                            loc[k] = {L, U};
                        }
                        if (!ok) continue;
                        i128 sc = areaPared(nw);
                        if (!hayBest || sc > best.score) {
                            hayBest = true;
                            best.axRank = ar; best.ax = ax; best.j = j; best.d = d; best.score = sc;
                            for (int k = 0; k < d; k++) best.ordCl[k] = cl[ord[k]];
                            for (int k = 0; k < d - 1; k++) best.locCuts[k] = loc[k];
                            best.nw = nw;
                        }
                    }
                }
            }
            if (hayBest) cands[nc++] = best;
        }
    }
    sort(cands, cands + nc, [](const CandG3 &a, const CandG3 &b) {
        if (a.axRank != b.axRank) return a.axRank < b.axRank;
        return a.score > b.score;
    });
    int limC = min(nc, bCap);
    for (int ci = 0; ci < limC; ci++) {
        if (++nodos > limite) { cortado = true; return false; }
        const CandG3 &cd = cands[ci];
        EtapaF &e = trz[ntrz++];
        e.j = cd.j; e.ax = cd.ax; e.ncl = cd.d; e.nc = cd.d - 1;
        for (int k = 0; k < cd.d; k++) e.cl[k] = cd.ordCl[k];
        for (int k = 0; k < cd.d - 1; k++) e.cortes[k] = cd.locCuts[k];

        int C2[3] = {C[0], C[1], C[2]};
        C2[cd.ax] |= (1 << cd.j);
        ParedG3 w2[3] = {w[0], w[1], w[2]};
        w2[cd.ax] = cd.nw;
        if (dfsG3(Q ^ (1 << cd.j), C2, w2, bCap)) return true;
        ntrz--;
        if (cortado) return false;
    }
    memoG3.poner(key, 1);
    return false;
}

static bool buscarG3(ll limPerPair, int maxPairs, Sol &sol) {
    int bIdx[6] = {0,1,2,3,4,5}, aIdx[6] = {0,1,2,3,4,5};
    auto pB = [](int i){ return make_tuple(-Wp[B_OTHER_R[PERMS3[i][0]]], -Wp[B_OTHER_R[PERMS3[i][1]]]); };
    auto pA = [](int i){ return make_tuple(-Wp[A_OTHER_R[PERMS3[i][0]]], -Wp[A_OTHER_R[PERMS3[i][1]]]); };
    sort(bIdx, bIdx + 6, [&](int x, int y){ return pB(x) < pB(y); });
    sort(aIdx, aIdx + 6, [&](int x, int y){ return pA(x) < pA(y); });

    // Pares ordenados por bi + ai
    vector<pair<int, int>> pairs;
    for (int s = 0; s <= 10; s++)
        for (int bi = 0; bi < 6; bi++) {
            int ai = s - bi;
            if (ai >= 0 && ai < 6) pairs.push_back({bi, ai});
        }
    int npairs = min((int)pairs.size(), maxPairs);
    const int caps[3] = {2, 4, 8};
    for (int pi = 0; pi < npairs; pi++) {
        const int *bp = PERMS3[bIdx[pairs[pi].first]];
        const int *ap = PERMS3[aIdx[pairs[pi].second]];
        ParedG3 w0[3];
        w0[0].n = 3; w0[1].n = 0; w0[2].n = 3;
        int accA = 0, accB = 0;
        for (int r = 0; r < 3; r++) {
            accA |= A_OTHER_R[ap[r]]; w0[0].L[r] = accA; w0[0].U[r] = FULL ^ accA;
            accB |= B_OTHER_R[bp[r]]; w0[2].L[r] = FULL ^ accB; w0[2].U[r] = accB;
        }
        int C0[3] = {0, 0, 0};
        for (int ci = 0; ci < 3; ci++) {
            memoG3.limpiar(); ntrz = 0; nodos = 0; cortado = false; limite = limPerPair;
            if (dfsG3(FULL, C0, w0, caps[ci])) {
                llenarSol(5, bp, ap, sol);
                return true;
            }
        }
    }
    return false;
}

static bool etapaW3(int Q, const pair<int, int> *prev, int nprev, bool hayprev) {
    uint64_t key = 0;
    if (hayprev) { key = clave(Q, prev, nprev); if (memo.buscar(&key)) return false; }
    int Cprev = curN3 ^ Q;
    int ub = 1 << curU;
    int pL[4], pU[4], np = 0;
    if (hayprev) for (int q = 0; q < nprev; q++) { pL[np] = prev[q].first; pU[np] = prev[q].second; np++; }

    for (int j = 0; j < N; j++) {
        if (!(Q >> j & 1)) continue;
        int Q2 = Q ^ (1 << j);
        int Ccur = Cprev | (1 << j);
        if (Wp[Ccur] > Wp[curUL[2]] || Wp[Ccur] > Wp[curRU[0]]) continue;
        int cl[4], d = 0;
        for (int H : porR[j]) if (H & Q2) cl[d++] = H & Q2;
        if (d < 2) continue;

        int vf[4], nvf = 0, vl[4], nvl = 0;
        for (int i = 0; i < d; i++) {
            if (cubreK(Ccur, Q2 ^ cl[i], curUL, curUU, 3)) vf[nvf++] = i;
            if (cubreK(ub | (Q2 ^ cl[i]), Ccur, curRL, curRU, 3)) vl[nvl++] = i;
        }
        if (!nvf || !nvl) continue;

        bool ultimo = colineal(Q2);
        int pasadas = (modoPunto && prefK && M <= 160) ? 2 : 1;
        for (int pasada = 0; pasada < pasadas; pasada++)
        for (int ai = 0; ai < nvf; ai++) {
            int i0 = vf[ai];
            for (int bi = 0; bi < nvl; bi++) {
                int i1 = vl[bi];
                if (i0 == i1) continue;
                int mid[2], nm = 0;
                for (int i = 0; i < d; i++) if (i != i0 && i != i1) mid[nm++] = i;
                int nperm = (nm <= 1) ? 1 : 2;
                for (int pm = 0; pm < nperm; pm++) {
                    if (pasada == 0 && ++nodos > limite) { cortado = true; return false; }
                    int ord[4];
                    ord[0] = i0;
                    if (nm == 1) { ord[1] = mid[0]; ord[2] = i1; }
                    else if (nm == 2) { ord[1] = mid[pm]; ord[2] = mid[1 - pm]; ord[3] = i1; }
                    else { ord[1] = i1; }

                    pair<int, int> cortes[3];
                    int L = 0; bool ok = true;
                    for (int k = 0; k < d - 1; k++) {
                        L |= cl[ord[k]]; int U = Q2 ^ L;
                        if (hayprev) {
                            if (!cubreK(L, U, pL, pU, np)) { ok = false; break; }
                        } else {
                            if (!cubreK(ub | L, U, curPL, curPU, 3)) { ok = false; break; }
                        }
                        cortes[k] = {L, U};
                    }
                    if (!ok) continue;
                    if (pasadas == 2) {
                        modoPunto = false;
                        bool enK = cubreK(Ccur, Q2 ^ cl[i0], curUL, curUU, 3) != 0
                                && cubreK(ub | (Q2 ^ cl[i1]), Ccur, curRL, curRU, 3) != 0;
                        for (int k = 0; k < d - 1 && enK; k++) {
                            if (hayprev) { if (!cubreK(cortes[k].first, cortes[k].second, pL, pU, np)) enK = false; }
                            else         { if (!cubreK(ub | cortes[k].first, cortes[k].second, curPL, curPU, 3)) enK = false; }
                        }
                        modoPunto = true;
                        if ((pasada == 0) != enK) continue;
                    }
                    EtapaF &e = trz[ntrz++];
                    e.j = j; e.ncl = d; e.nc = d - 1;
                    for (int k = 0; k < d; k++) e.cl[k] = cl[ord[k]];
                    for (int k = 0; k < d - 1; k++) e.cortes[k] = cortes[k];
                    if (ultimo || etapaW3(Q2, e.cortes, e.nc, true)) return true;
                    ntrz--;
                    if (cortado) return false;
                }
            }
        }
    }
    if (hayprev) memo.poner(&key, 1);
    return false;
}

static int ultimoU = -1;
static bool buscarW3(int modo, ll limPerU, bool todasPerms, Sol &sol) {
    // modo == 3 ('wx'): RL/RU = B_OTHER_R (E_12 en (y,x')), PL/PU = A_OTHER_R (E_11 en (y,z))
    // modo == 4 ('wz'): RL/RU = A_OTHER_R (E_11 en (y,z')), PL/PU = B_OTHER_R (E_12 en (y,x))
    const int *W_ARR = (modo == 3) ? B_OTHER_R : A_OTHER_R;
    const int *S_ARR = (modo == 3) ? A_OTHER_R : B_OTHER_R;
    int wIdx[6] = {0,1,2,3,4,5}, sIdx[6] = {0,1,2,3,4,5};
    auto pW = [&](int i){ return make_tuple(-Wp[W_ARR[PERMS3[i][0]]], -Wp[W_ARR[PERMS3[i][1]]]); };
    auto pS = [&](int i){ return make_tuple(-Wp[S_ARR[PERMS3[i][0]]], -Wp[S_ARR[PERMS3[i][1]]]); };
    sort(wIdx, wIdx + 6, [&](int x, int y){ return pW(x) < pW(y); });
    sort(sIdx, sIdx + 6, [&](int x, int y){ return pS(x) < pS(y); });
    int uOrd[N], nu = 0;
    if (ultimoU >= 0 && ultimoU < N) uOrd[nu++] = ultimoU;
    for (int u = N - 1; u >= 0; u--) if (u != ultimoU) uOrd[nu++] = u;
    int maxP = todasPerms ? 6 : 1;
    for (int wi = 0; wi < maxP; wi++) {
        const int *wp = PERMS3[wIdx[wi]];
        int accR = 0;
        for (int r = 0; r < 3; r++) { accR |= W_ARR[wp[r]]; curRL[r] = accR; curRU[r] = FULL ^ accR; }
        for (int si = 0; si < maxP; si++) {
            const int *sp = PERMS3[sIdx[si]];
            int accP = 0;
            for (int r = 0; r < 3; r++) { accP |= S_ARR[sp[r]]; curPL[r] = accP; curPU[r] = FULL ^ accP; }
            for (int ui0 = 0; ui0 < nu; ui0++) {
                int u = uOrd[ui0];
                curU = u; curN3 = FULL ^ (1 << u);
                int ub = 1 << u;
                int clU[4], du = 0;
                for (int H : porR[u]) if (H & curN3) clU[du++] = H & curN3;
                if (du != 4) continue;
                int uIdx[24];
                for (int i = 0; i < 24; i++) uIdx[i] = i;
                auto pU = [&](int i){
                    return -(Wp[clU[PERMS4[i][0]]] + Wp[clU[PERMS4[i][3]]]);
                };
                sort(uIdx, uIdx + 24, [&](int x, int y){ return pU(x) < pU(y); });
                nodos = 0; cortado = false; limite = limPerU;
                for (int ui = 0; ui < 24; ui++) {
                    const int *up = PERMS4[uIdx[ui]];
                    int ordU[4] = { clU[up[0]], clU[up[1]], clU[up[2]], clU[up[3]] };
                    if (!cubreK(ub, curN3 ^ ordU[3], curRL, curRU, 3)) continue;
                    if (!cubreK(ub, curN3 ^ ordU[0], curPL, curPU, 3)) continue;
                    int accU = 0;
                    for (int r = 0; r < 3; r++) { accU |= ordU[r]; curUL[r] = accU; curUU[r] = curN3 ^ accU; }
                    memo.limpiar(); ntrz = 0;
                    if (etapaW3(curN3, nullptr, 0, false)) {
                        ultimoU = u;
                        if (modo == 3) llenarSol(3, wp, sp, sol, u, ordU);
                        else           llenarSol(4, sp, wp, sol, u, ordU);
                        return true;
                    }
                    if (cortado) break;
                }
            }
        }
    }
    return false;
}

static bool buscarY(ll lim, Sol &sol) {
    int bIdx[6] = {0,1,2,3,4,5}, aIdx[6] = {0,1,2,3,4,5};
    auto pB = [](int i){ return make_tuple(-Wp[B_OTHER_R[PERMS3[i][0]]], -Wp[B_OTHER_R[PERMS3[i][1]]]); };
    auto pA = [](int i){ return make_tuple(-Wp[A_OTHER_R[PERMS3[i][0]]], -Wp[A_OTHER_R[PERMS3[i][1]]]); };
    sort(bIdx, bIdx + 6, [&](int x, int y){ return pB(x) < pB(y); });
    sort(aIdx, aIdx + 6, [&](int x, int y){ return pA(x) < pA(y); });
    nodos = 0; cortado = false; limite = lim;
    for (int fmode = 0; fmode < 3; fmode++) {
        curForceK0 = (fmode == 0);
        curAllowAll = (fmode == 2);
        for (int bi = 0; bi < 6; bi++) {
            const int *bp = PERMS3[bIdx[bi]];
            int accR = 0;
            for (int r = 0; r < 3; r++) { accR |= B_OTHER_R[bp[r]]; curRL[r] = accR; curRU[r] = FULL ^ accR; }
            for (int ai = 0; ai < 6; ai++) {
                const int *ap = PERMS3[aIdx[ai]];
                int accP = 0;
                for (int t = 0; t < 3; t++) { accP |= A_OTHER_R[ap[t]]; curPL[t] = accP; curPU[t] = FULL ^ accP; }
                memo.limpiar(); ntrz = 0;
                if (etapaY(FULL, nullptr, 0, false)) { llenarSol(0, bp, ap, sol); return true; }
                if (cortado) return false;
            }
        }
    }
    return false;
}

static bool buscarXZ(int modo, ll lim, Sol &sol) {
    // modo == 1 ('x'): wall = B_OTHER_R (K0 primero), st0 = A_OTHER_R (K0 primero)
    // modo == 2 ('z'): wall = A_OTHER_R (K0 primero), st0 = B_OTHER_R (K0 primero)
    const int *W_ARR = (modo == 1) ? B_OTHER_R : A_OTHER_R;
    const int *S_ARR = (modo == 1) ? A_OTHER_R : B_OTHER_R;
    int wIdx[6] = {0,1,2,3,4,5}, sIdx[6] = {0,1,2,3,4,5};
    auto pW = [&](int i){ return make_tuple(-Wp[W_ARR[PERMS3[i][0]]], -Wp[W_ARR[PERMS3[i][1]]]); };
    auto pS = [&](int i){ return make_tuple(-Wp[S_ARR[PERMS3[i][0]]], -Wp[S_ARR[PERMS3[i][1]]]); };
    sort(wIdx, wIdx + 6, [&](int x, int y){ return pW(x) < pW(y); });
    sort(sIdx, sIdx + 6, [&](int x, int y){ return pS(x) < pS(y); });
    nodos = 0; cortado = false; limite = lim;
    for (int wi = 0; wi < 6; wi++) {
        const int *wp = PERMS3[wIdx[wi]];
        curRL[0] = K0_R; curRU[0] = FULL ^ K0_R;
        curRL[1] = K0_R | W_ARR[wp[0]]; curRU[1] = FULL ^ curRL[1];
        curRL[2] = curRL[1] | W_ARR[wp[1]]; curRU[2] = FULL ^ curRL[2];
        for (int si = 0; si < 6; si++) {
            const int *sp = PERMS3[sIdx[si]];
            curPL[0] = K0_R; curPU[0] = FULL ^ K0_R;
            curPL[1] = K0_R | S_ARR[sp[0]]; curPU[1] = FULL ^ curPL[1];
            curPL[2] = curPL[1] | S_ARR[sp[1]]; curPU[2] = FULL ^ curPL[2];
            memo.limpiar(); ntrz = 0;
            if (etapaXZ(FULL, nullptr, 0, false)) {
                if (modo == 1) llenarSol(1, wp, sp, sol);
                else           llenarSol(2, sp, wp, sol);
                return true;
            }
            if (cortado) return false;
        }
    }
    return false;
}

static void cortesDeSol(const Sol &sol, int *pPL, int *pPU, int *pRL, int *pRU) {
    if (sol.modo == 0) {
        int accP = 0, accR = 0;
        for (int k = 0; k < 3; k++) {
            accP |= sol.aOrd[k]; pPL[k] = accP; pPU[k] = FULL ^ accP;
            accR |= sol.bOrd[k]; pRL[k] = accR; pRU[k] = FULL ^ accR;
        }
    } else if (sol.modo == 1 || sol.modo == 2) {
        const int *W = (sol.modo == 1) ? sol.bOrd : sol.aOrd;
        const int *S = (sol.modo == 1) ? sol.aOrd : sol.bOrd;
        pRL[0] = K0_R; pRU[0] = FULL ^ K0_R;
        pRL[1] = K0_R | W[0]; pRU[1] = FULL ^ pRL[1];
        pRL[2] = pRL[1] | W[1]; pRU[2] = FULL ^ pRL[2];
        pPL[0] = K0_R; pPU[0] = FULL ^ K0_R;
        pPL[1] = K0_R | S[0]; pPU[1] = FULL ^ pPL[1];
        pPL[2] = pPL[1] | S[1]; pPU[2] = FULL ^ pPL[2];
    } else {
        const int *W = (sol.modo == 3) ? sol.bOrd : sol.aOrd;
        const int *S = (sol.modo == 3) ? sol.aOrd : sol.bOrd;
        int accR = 0, accP = 0;
        for (int k = 0; k < 3; k++) {
            accR |= W[k]; pRL[k] = accR; pRU[k] = FULL ^ accR;
            accP |= S[k]; pPL[k] = accP; pPU[k] = FULL ^ accP;
        }
    }
}

static void cortesDeU(const Sol &sol, int *pUL, int *pUU) {
    int N3 = FULL ^ (1 << sol.u);
    int acc = 0;
    for (int k = 0; k < 3; k++) { acc |= sol.uCl[k]; pUL[k] = acc; pUU[k] = N3 ^ acc; }
}

// ---------- caché de soluciones ----------
static vector<Sol> cacheSol;
static void recordarSol(const Sol &s) {
    for (size_t i = 0; i < cacheSol.size(); i++) {
        bool ig = cacheSol[i].modo == s.modo
               && memcmp(cacheSol[i].bOrd, s.bOrd, sizeof s.bOrd) == 0
               && memcmp(cacheSol[i].aOrd, s.aOrd, sizeof s.aOrd) == 0
               && cacheSol[i].u == s.u
               && memcmp(cacheSol[i].uCl, s.uCl, sizeof s.uCl) == 0
               && cacheSol[i].etapas.size() == s.etapas.size();
        for (size_t k = 0; k < s.etapas.size() && ig; k++)
            ig = cacheSol[i].etapas[k].j == s.etapas[k].j
              && cacheSol[i].etapas[k].ax == s.etapas[k].ax
              && cacheSol[i].etapas[k].cl == s.etapas[k].cl;
        if (ig) { auto x = cacheSol[i]; cacheSol.erase(cacheSol.begin() + i); cacheSol.insert(cacheSol.begin(), x); return; }
    }
    cacheSol.insert(cacheSol.begin(), s);
    if (cacheSol.size() > 64) cacheSol.pop_back();
}

static void initParedesG3(const Sol &sol, ParedG3 w[3]) {
    w[0].n = 3; w[1].n = 0; w[2].n = 3;
    int accA = 0, accB = 0;
    for (int r = 0; r < 3; r++) {
        accA |= sol.aOrd[r]; w[0].L[r] = accA; w[0].U[r] = FULL ^ accA;
        accB |= sol.bOrd[r]; w[2].L[r] = FULL ^ accB; w[2].U[r] = accB;
    }
}

static bool probarSol(const Sol &sol) {
    if (sol.modo == 5) {
        ParedG3 w[3]; initParedesG3(sol, w);
        int Q = FULL, C[3] = {0, 0, 0};
        for (size_t s = 0; s < sol.etapas.size(); s++) {
            const Etapa &e = sol.etapas[s];
            int ax = e.ax, a1 = (ax + 1) % 3, a2 = (ax + 2) % 3, j = e.j;
            Q ^= (1 << j); C[ax] |= (1 << j);
            int F = e.cl.front(), G = e.cl.back();
            if (w[a1].n > 0 && !cubreK(C[a2] | (Q ^ F), C[ax], w[a1].L, w[a1].U, w[a1].n)) return false;
            if (w[a2].n > 0 && !cubreK(C[ax], C[a1] | (Q ^ G), w[a2].L, w[a2].U, w[a2].n)) return false;
            ParedG3 nw; nw.n = (int)e.cortes.size();
            for (int k = 0; k < nw.n; k++) {
                int cL = C[a1] | e.cortes[k].first, cU = C[a2] | e.cortes[k].second;
                if (w[ax].n > 0 && !cubreK(cL, cU, w[ax].L, w[ax].U, w[ax].n)) return false;
                nw.L[k] = cL; nw.U[k] = cU;
            }
            w[ax] = nw;
        }
        return true;
    }
    int pPL[3], pPU[3], pRL[3], pRU[3], pUL[3], pUU[3];
    cortesDeSol(sol, pPL, pPU, pRL, pRU);
    int Q = FULL, C = 0, ub = 0;
    if (sol.modo >= 3) {
        cortesDeU(sol, pUL, pUU);
        ub = 1 << sol.u;
        int N3 = FULL ^ ub;
        if (!cubreK(ub, N3 ^ sol.uCl[3], pRL, pRU, 3)) return false;
        if (!cubreK(ub, N3 ^ sol.uCl[0], pPL, pPU, 3)) return false;
        Q = N3;
    }
    for (size_t s = 0; s < sol.etapas.size(); s++) {
        int j = sol.etapas[s].j; Q ^= (1 << j); C |= (1 << j);
        int F = sol.etapas[s].cl.front(), G = sol.etapas[s].cl.back();
        if (sol.modo == 0) {
            if (!cubreK(C, Q ^ F, pPL, pPU, 3)) return false;
            if (!cubreK(C, Q ^ G, pRL, pRU, 3)) return false;
        } else if (sol.modo == 1 || sol.modo == 2) {
            if (!cubreK(C, Q ^ F, pRL, pRU, 3)) return false;
            if (s == 0) {
                for (auto &nc : sol.etapas[0].cortes) if (!cubreK(nc.first, nc.second, pPL, pPU, 3)) return false;
            }
        } else {
            if (!cubreK(C, Q ^ F, pUL, pUU, 3)) return false;
            if (!cubreK(ub | (Q ^ G), C, pRL, pRU, 3)) return false;
            if (s == 0) {
                for (auto &nc : sol.etapas[0].cortes) if (!cubreK(ub | nc.first, nc.second, pPL, pPU, 3)) return false;
            }
        }
        if (s > 0) {
            int pL[4], pU[4], np = 0;
            for (auto &pr : sol.etapas[s - 1].cortes) { pL[np] = pr.first; pU[np] = pr.second; np++; }
            for (auto &nc : sol.etapas[s].cortes) if (!cubreK(nc.first, nc.second, pL, pU, np)) return false;
        }
    }
    return true;
}

static bool certificarSol(const Sol &sol, const vector<Vec> &camino, string &js, int &nec) {
    nec = 0;
    if (sol.modo == 5) {
        ParedG3 w[3]; initParedesG3(sol, w);
        int Q = FULL, C[3] = {0, 0, 0};
        string f1t = "[", f1m = "[", f2t = "[", f2m = "[", fct = "[", fcm = "[", ets = "[";
        static const char AXC[3] = {'x', 'y', 'z'};
        for (size_t s = 0; s < sol.etapas.size(); s++) {
            const Etapa &e = sol.etapas[s];
            int ax = e.ax, a1 = (ax + 1) % 3, a2 = (ax + 2) % 3, j = e.j;
            Q ^= (1 << j); C[ax] |= (1 << j);
            int F = e.cl.front(), G = e.cl.back();
            string t1 = "null", m1 = "null", t2 = "null", m2 = "null";
            if (w[a1].n > 0) {
                if (!certificarCorte(C[a2] | (Q ^ F), C[ax], w[a1].L, w[a1].U, w[a1].n, camino, t1, m1, nec)) return false;
            }
            if (w[a2].n > 0) {
                if (!certificarCorte(C[ax], C[a1] | (Q ^ G), w[a2].L, w[a2].U, w[a2].n, camino, t2, m2, nec)) return false;
            }
            string ct = "[", cm = "[";
            ParedG3 nw; nw.n = (int)e.cortes.size();
            for (int k = 0; k < nw.n; k++) {
                int cL = C[a1] | e.cortes[k].first, cU = C[a2] | e.cortes[k].second;
                if (w[ax].n > 0) {
                    string tk, mk;
                    if (!certificarCorte(cL, cU, w[ax].L, w[ax].U, w[ax].n, camino, tk, mk, nec)) return false;
                    if (k) { ct += ","; cm += ","; }
                    ct += tk; cm += mk;
                }
                nw.L[k] = cL; nw.U[k] = cU;
            }
            ct += "]"; cm += "]";
            w[ax] = nw;
            if (s) { f1t += ","; f1m += ","; f2t += ","; f2m += ","; fct += ","; fcm += ","; ets += ","; }
            f1t += t1; f1m += m1; f2t += t2; f2m += m2; fct += ct; fcm += cm;
            ets += string("[\"") + AXC[ax] + "\"," + to_string(inv_[j]) + ",[";
            for (size_t i = 0; i < e.cl.size(); i++) ets += (i ? "," : "") + to_string(a_puntos(e.cl[i]));
            ets += "]]";
        }
        f1t += "]"; f1m += "]"; f2t += "]"; f2m += "]"; fct += "]"; fcm += "]"; ets += "]";
        string bs = "[", as_ = "[";
        for (int k = 0; k < 3; k++) {
            bs += (k ? "," : "") + to_string(a_puntos(sol.bOrd[k]));
            as_ += (k ? "," : "") + to_string(a_puntos(sol.aOrd[k]));
        }
        bs += "]"; as_ += "]";
        js = "{\"modo\":\"g3\",\"B_ord\":" + bs + ",\"A_ord\":" + as_ + ",\"etapas\":" + ets
           + ",\"f1_tes\":" + f1t + ",\"f1_mult\":" + f1m
           + ",\"f2_tes\":" + f2t + ",\"f2_mult\":" + f2m
           + ",\"fc_tes\":" + fct + ",\"fc_mult\":" + fcm + "}";
        return true;
    }
    int pPL[3], pPU[3], pRL[3], pRU[3], pUL[3], pUU[3];
    cortesDeSol(sol, pPL, pPU, pRL, pRU);

    string upzt, upzm, upxt, upxm;
    int ub = 0, N3 = FULL;
    if (sol.modo >= 3) {
        cortesDeU(sol, pUL, pUU);
        ub = 1 << sol.u; N3 = FULL ^ ub;
        if (!certificarCorte(ub, N3 ^ sol.uCl[3], pRL, pRU, 3, camino, upzt, upzm, nec)) return false;
        if (!certificarCorte(ub, N3 ^ sol.uCl[0], pPL, pPU, 3, camino, upxt, upxm, nec)) return false;
    }

    string e0t, e0m;
    if (sol.modo != 0) {
        e0t = "["; e0m = "[";
        const auto &cur = sol.etapas[0].cortes;
        for (size_t i = 0; i < cur.size(); i++) {
            string to, mo;
            int L0 = (sol.modo >= 3) ? (ub | cur[i].first) : cur[i].first;
            if (!certificarCorte(L0, cur[i].second, pPL, pPU, 3, camino, to, mo, nec)) return false;
            if (i) { e0t += ","; e0m += ","; }
            e0t += to; e0m += mo;
        }
        e0t += "]"; e0m += "]";
    }

    string tes = "[", mul = "[";
    for (size_t s = 1; s < sol.etapas.size(); s++) {
        const auto &prev = sol.etapas[s - 1].cortes, &cur = sol.etapas[s].cortes;
        int pL[4], pU[4], np = 0;
        for (auto &pr : prev) { pL[np] = pr.first; pU[np] = pr.second; np++; }
        tes += (s > 1 ? ",[" : "["); mul += (s > 1 ? ",[" : "[");
        for (size_t i = 0; i < cur.size(); i++) {
            string to, mo;
            if (!certificarCorte(cur[i].first, cur[i].second, pL, pU, np, camino, to, mo, nec)) return false;
            if (i) { tes += ","; mul += ","; }
            tes += to; mul += mo;
        }
        tes += "]"; mul += "]";
    }
    tes += "]"; mul += "]";

    string pxt = "[", pxm = "[", pyt = "[", pym = "[", pzt = "[", pzm = "[";
    int Q = (sol.modo >= 3) ? N3 : FULL, C = 0;
    for (size_t s = 0; s < sol.etapas.size(); s++) {
        int j = sol.etapas[s].j; Q ^= (1 << j); C |= (1 << j);
        int F = sol.etapas[s].cl.front(), G = sol.etapas[s].cl.back();
        if (sol.modo == 0) {
            string tx, mx, tz, mz;
            if (!certificarCorte(C, Q ^ F, pPL, pPU, 3, camino, tx, mx, nec)) return false;
            if (!certificarCorte(C, Q ^ G, pRL, pRU, 3, camino, tz, mz, nec)) return false;
            if (s) { pxt += ","; pxm += ","; pzt += ","; pzm += ","; }
            pxt += tx; pxm += mx; pzt += tz; pzm += mz;
        } else if (sol.modo == 1 || sol.modo == 2) {
            string tz, mz;
            if (!certificarCorte(C, Q ^ F, pRL, pRU, 3, camino, tz, mz, nec)) return false;
            if (s) { pzt += ","; pzm += ","; }
            pzt += tz; pzm += mz;
        } else {
            string ty, my, tz, mz;
            if (!certificarCorte(C, Q ^ F, pUL, pUU, 3, camino, ty, my, nec)) return false;
            if (!certificarCorte(ub | (Q ^ G), C, pRL, pRU, 3, camino, tz, mz, nec)) return false;
            if (s) { pyt += ","; pym += ","; pzt += ","; pzm += ","; }
            pyt += ty; pym += my; pzt += tz; pzm += mz;
        }
    }
    pxt += "]"; pxm += "]"; pyt += "]"; pym += "]"; pzt += "]"; pzm += "]";

    string bs = "[", as_ = "[";
    for (int k = 0; k < 3; k++) {
        bs += (k ? "," : "") + to_string(a_puntos(sol.bOrd[k]));
        as_ += (k ? "," : "") + to_string(a_puntos(sol.aOrd[k]));
    }
    bs += "]"; as_ += "]";
    string tipo = "[";
    for (size_t s = 0; s < sol.etapas.size(); s++) {
        tipo += (s ? ",[" : "[") + to_string(inv_[sol.etapas[s].j]) + ",[";
        for (size_t i = 0; i < sol.etapas[s].cl.size(); i++)
            tipo += (i ? "," : "") + to_string(a_puntos(sol.etapas[s].cl[i]));
        tipo += "]]";
    }
    tipo += "]";

    if (sol.modo == 0) {
        js = "{\"modo\":\"y\",\"B_ord\":" + bs + ",\"A_ord\":" + as_ + ",\"tipo\":" + tipo
           + ",\"testigos\":" + tes + ",\"mult\":" + mul
           + ",\"px_tes\":" + pxt + ",\"px_mult\":" + pxm
           + ",\"pz_tes\":" + pzt + ",\"pz_mult\":" + pzm + "}";
    } else if (sol.modo == 1 || sol.modo == 2) {
        string ms = (sol.modo == 1) ? "x" : "z";
        js = "{\"modo\":\"" + ms + "\",\"B_ord\":" + bs + ",\"A_ord\":" + as_ + ",\"tipo\":" + tipo
           + ",\"e0_tes\":" + e0t + ",\"e0_mult\":" + e0m
           + ",\"testigos\":" + tes + ",\"mult\":" + mul
           + ",\"pz_tes\":" + pzt + ",\"pz_mult\":" + pzm + "}";
    } else {
        string ms = (sol.modo == 3) ? "wx" : "wz";
        string ucls = "[";
        for (int k = 0; k < 4; k++) ucls += (k ? "," : "") + to_string(a_puntos(sol.uCl[k]));
        ucls += "]";
        js = "{\"modo\":\"" + ms + "\",\"B_ord\":" + bs + ",\"A_ord\":" + as_
           + ",\"u\":" + to_string(inv_[sol.u]) + ",\"u_cl\":" + ucls
           + ",\"u_pz_tes\":" + upzt + ",\"u_pz_mult\":" + upzm
           + ",\"u_px_tes\":" + upxt + ",\"u_px_mult\":" + upxm
           + ",\"tipo\":" + tipo
           + ",\"e0_tes\":" + e0t + ",\"e0_mult\":" + e0m
           + ",\"testigos\":" + tes + ",\"mult\":" + mul
           + ",\"py_tes\":" + pyt + ",\"py_mult\":" + pym
           + ",\"pz_tes\":" + pzt + ",\"pz_mult\":" + pzm + "}";
    }
    return true;
}

// ---------- árbol 11D ----------
static string error_, contraejemplo;
static int hojasY, hojasX, hojasZ, hojasWX, hojasWZ, hojasG3, profMax, hojasEC, cortesEC, genMax;
static long long hojasTope, limHoja, limPunto;
static int profTope = 115;
static bool usarG3 = true;
static bool soloG3 = false;
static bool hacerReintentos = true;

static bool refinar(const Celda &c, vector<Vec> &camino, int prof, string &js, const Herencia *hp, bool enW3 = false) {
    prepararCelda(c.gens, hp);
    genMax = max(genMax, (int)c.gens.size());
    if (magnitudMala) { error_ = "magnitud"; return false; }
    modoPunto = false;

    auto contar = [&](int modo, int nec) {
        if (nec) { hojasEC++; cortesEC += nec; }
        if (modo == 0) hojasY++;
        else if (modo == 1) hojasX++;
        else if (modo == 2) hojasZ++;
        else if (modo == 3) hojasWX++;
        else if (modo == 4) hojasWZ++;
        else hojasG3++;
        profMax = max(profMax, prof);
    };

    for (size_t i = 0; i < cacheSol.size(); i++) {
        if (!probarSol(cacheSol[i])) continue;
        int nec; auto s = cacheSol[i];
        if (certificarSol(s, camino, js, nec)) {
            contar(s.modo, nec); recordarSol(s); return true;
        }
    }
    {
        Sol sol;
        bool ok = false;
        if (soloG3) {
            ok = buscarG3(2000, 1, sol);
        } else {
            ok = buscarY(limHoja, sol)
              || buscarXZ(1, limHoja, sol)
              || buscarXZ(2, limHoja, sol)
              || (enW3 && usarG3 && buscarG3(2000, 1, sol))
              || (enW3 && (buscarW3(3, 1500, false, sol) || buscarW3(4, 1500, false, sol)));
        }
        if (ok) {
            int nec;
            if (certificarSol(sol, camino, js, nec)) {
                contar(sol.modo, nec); recordarSol(sol); return true;
            }
        }
    }
    if (!error_.empty()) return false;
    if (prof >= profTope) { error_ = "profundidad"; return false; }
    if (hojasY + hojasX + hojasZ + hojasWX + hojasWZ + hojasG3 > hojasTope) { error_ = "hojas"; return false; }

    i128 p[N];
    for (int k = 0; k < N; k++) { i128 s = 0; for (auto &g : c.gens) s += g.v[k]; p[k] = s; }
    pesosPunto(p);
    modoPunto = true;
    Sol tp;
    bool okp = false;
    if (soloG3) {
        okp = buscarG3(3000, 1, tp) || buscarG3(15000, 6, tp) || buscarG3(30000, 36, tp);
    } else {
        okp = buscarY(limPunto, tp)
           || buscarXZ(1, limPunto, tp)
           || buscarXZ(2, limPunto, tp)
           || (usarG3 && buscarG3(3000, 1, tp))
           || buscarW3(3, 2000, false, tp)
           || buscarW3(4, 2000, false, tp);
        if (!okp) {
            okp = (usarG3 && buscarG3(15000, 6, tp))
               || (usarG3 && buscarG3(30000, 36, tp))
               || buscarW3(3, 5000, true, tp)
               || buscarW3(4, 5000, true, tp)
               || buscarY(500000, tp)
               || buscarXZ(1, 500000, tp)
               || buscarXZ(2, 500000, tp);
        }
    }
    modoPunto = false;
    if (!okp) {
        string q = "[";
        for (int k = 0; k < N; k++) q += (k ? "," : "") + s128(p[k]);
        contraejemplo = q + "]";
        error_ = "sin pila W2/W3/G3 en p";
        return false;
    }
    recordarSol(tp);
    if (probarSol(tp)) {
        int nec;
        if (certificarSol(tp, camino, js, nec)) { contar(tp.modo, nec); return true; }
    }

    bool hay = false; i128 peorTot = 0; ll hbest[N];
    if (tp.modo == 5) {
        ParedG3 w[3]; initParedesG3(tp, w);
        int Q = FULL, C[3] = {0, 0, 0};
        for (size_t s = 0; s < tp.etapas.size(); s++) {
            const Etapa &e = tp.etapas[s];
            int ax = e.ax, a1 = (ax + 1) % 3, a2 = (ax + 2) % 3, j = e.j;
            Q ^= (1 << j); C[ax] |= (1 << j);
            int F = e.cl.front(), G = e.cl.back();
            if (w[a1].n > 0 && !evaluarCorte(C[a2] | (Q ^ F), C[ax], w[a1].L, w[a1].U, w[a1].n, p, c, hay, peorTot, hbest)) { error_ = "g3 f1 sin testigo"; return false; }
            if (w[a2].n > 0 && !evaluarCorte(C[ax], C[a1] | (Q ^ G), w[a2].L, w[a2].U, w[a2].n, p, c, hay, peorTot, hbest)) { error_ = "g3 f2 sin testigo"; return false; }
            ParedG3 nw; nw.n = (int)e.cortes.size();
            for (int k = 0; k < nw.n; k++) {
                int cL = C[a1] | e.cortes[k].first, cU = C[a2] | e.cortes[k].second;
                if (w[ax].n > 0 && !evaluarCorte(cL, cU, w[ax].L, w[ax].U, w[ax].n, p, c, hay, peorTot, hbest)) { error_ = "g3 fc sin testigo"; return false; }
                nw.L[k] = cL; nw.U[k] = cU;
            }
            w[ax] = nw;
        }
    } else {
        int pPL[3], pPU[3], pRL[3], pRU[3], pUL[3], pUU[3];
        cortesDeSol(tp, pPL, pPU, pRL, pRU);
        int Q = FULL, C = 0, ub = 0;
        if (tp.modo >= 3) {
            cortesDeU(tp, pUL, pUU);
            ub = 1 << tp.u;
            int N3 = FULL ^ ub;
            if (!evaluarCorte(ub, N3 ^ tp.uCl[3], pRL, pRU, 3, p, c, hay, peorTot, hbest)) { error_ = "u_pz sin testigo"; return false; }
            if (!evaluarCorte(ub, N3 ^ tp.uCl[0], pPL, pPU, 3, p, c, hay, peorTot, hbest)) { error_ = "u_px sin testigo"; return false; }
            Q = N3;
        }
        for (size_t s = 0; s < tp.etapas.size(); s++) {
            int j = tp.etapas[s].j; Q ^= (1 << j); C |= (1 << j);
            int F = tp.etapas[s].cl.front(), G = tp.etapas[s].cl.back();
            if (tp.modo == 0) {
                if (!evaluarCorte(C, Q ^ F, pPL, pPU, 3, p, c, hay, peorTot, hbest)) { error_ = "pared x sin testigo"; return false; }
                if (!evaluarCorte(C, Q ^ G, pRL, pRU, 3, p, c, hay, peorTot, hbest)) { error_ = "pared z sin testigo"; return false; }
            } else if (tp.modo == 1 || tp.modo == 2) {
                if (!evaluarCorte(C, Q ^ F, pRL, pRU, 3, p, c, hay, peorTot, hbest)) { error_ = "pared xz sin testigo"; return false; }
                if (s == 0) {
                    for (auto &nc : tp.etapas[0].cortes)
                        if (!evaluarCorte(nc.first, nc.second, pPL, pPU, 3, p, c, hay, peorTot, hbest)) { error_ = "e0 sin testigo"; return false; }
                }
            } else {
                if (!evaluarCorte(C, Q ^ F, pUL, pUU, 3, p, c, hay, peorTot, hbest)) { error_ = "pared py sin testigo"; return false; }
                if (!evaluarCorte(ub | (Q ^ G), C, pRL, pRU, 3, p, c, hay, peorTot, hbest)) { error_ = "pared pz w3 sin testigo"; return false; }
                if (s == 0) {
                    for (auto &nc : tp.etapas[0].cortes)
                        if (!evaluarCorte(ub | nc.first, nc.second, pPL, pPU, 3, p, c, hay, peorTot, hbest)) { error_ = "e0 w3 sin testigo"; return false; }
                }
            }
            if (s > 0) {
                int pL[4], pU[4], np = 0;
                for (auto &pr : tp.etapas[s - 1].cortes) { pL[np] = pr.first; pU[np] = pr.second; np++; }
                for (auto &nc : tp.etapas[s].cortes)
                    if (!evaluarCorte(nc.first, nc.second, pL, pU, np, p, c, hay, peorTot, hbest)) { error_ = "pila sin testigo"; return false; }
            }
        }
    }
    if (!hay) {
        int nec;
        if (certificarSol(tp, camino, js, nec)) { contar(tp.modo, nec); return true; }
        error_ = "sin forma violada"; return false;
    }

    Celda c1, c2; ll hm[N];
    for (int k = 0; k < N; k++) hm[k] = -hbest[k];
    if (!agregar(c, hbest, c1) || !agregar(c, hm, c2)) { error_ = "doble descripcion"; return false; }
    Vec vh, vm; memcpy(vh.v, hbest, sizeof hbest); memcpy(vm.v, hm, sizeof hm);
    Herencia pos;
    if (heredarPos) {
        for (uint32_t ci : memoDom.usados) if (memoDom.v[ci] > 0) pos.posDom.push_back((uint32_t)memoDom.k[ci]);
        for (uint32_t ci : memoEC.usados) if (memoEC.v[ci] == 2) pos.posEC.push_back({memoEC.k[(size_t)ci * 2], memoEC.k[(size_t)ci * 2 + 1]});
    }
    string j1, j2;
    bool subW3 = enW3 || (tp.modo >= 3);
    camino.push_back(vh);
    bool ok1 = refinar(c1, camino, prof + 1, j1, heredarPos ? &pos : nullptr, subW3);
    camino.pop_back();
    if (!ok1) return false;
    camino.push_back(vm);
    bool ok2 = refinar(c2, camino, prof + 1, j2, heredarPos ? &pos : nullptr, subW3);
    camino.pop_back();
    if (!ok2) return false;
    string hs = "[";
    for (int k = 0; k < N; k++) hs += (k ? "," : "") + to_string(hbest[k]);
    hs += "]";
    js = "{\"h\":" + hs + ",\"mayor\":" + j1 + ",\"menor\":" + j2 + "}";
    return true;
}

int main(int argc, char **argv) {
    if (argc < 3) { fprintf(stderr, "uso: salida.jsonl entrada [desde] [paso]\n"); return 1; }
    int desde = argc > 3 ? atoi(argv[3]) : 0, paso = argc > 4 ? atoi(argv[4]) : 1;
    hojasTope = getenv("HOJAS") ? atoll(getenv("HOJAS")) : 60000;
    profTope = getenv("PROF") ? atoi(getenv("PROF")) : 115;
    limHoja = getenv("LIMHOJA") ? atoll(getenv("LIMHOJA")) : 25000;
    limPunto = getenv("LIMPUNTO") ? atoll(getenv("LIMPUNTO")) : 50000;
    usarEC = !(getenv("EC") && atoi(getenv("EC")) == 0);
    prefK = !(getenv("PREF") && atoi(getenv("PREF")) == 0);
    reglaCorte = getenv("CORTE") ? atoi(getenv("CORTE")) : 1;
    usarG3 = !(getenv("G3") && atoi(getenv("G3")) == 0);
    soloG3 = (getenv("SOLOG3") && atoi(getenv("SOLOG3")) != 0);
    hacerReintentos = !(getenv("REINTENTOS") && atoi(getenv("REINTENTOS")) == 0);

    GUARDA = 0;
    for (int k = 0; k < N; k++) GUARDA |= (uint64_t)16 << (5 * k);
    for (int X = 0; X < (1 << N); X++) {
        int c = 0; uint64_t v = 0;
        for (int k = 0; k < N; k++) { c += X >> k & 1; CV[X][k] = (signed char)c; v |= (uint64_t)c << (5 * k); }
        PC[X] = v;
    }
    generar();

    FILE *fo = fopen(argv[1], "w");
    FILE *fi = fopen(argv[2], "r");
    if (!fo || !fi) { fprintf(stderr, "archivos\n"); return 1; }
    char linea[512];
    long long casos = 0, con = 0, sin = 0, hojasTot = 0, linea_i = -1;
    auto t0 = chrono::steady_clock::now();
    while (fgets(linea, sizeof linea, fi)) {
        char *p = strstr(linea, "orden");
        if (!p) continue;
        linea_i++;
        if (linea_i % paso != desde) continue;
        p += 5;
        int s[16];
        for (int i = 0; i < N; i++) s[i] = (int)strtol(p, &p, 10);
        if (s[0] != 0 || s[1] != 10) { fprintf(stderr, "orden inválido\n"); return 1; }
        casos++;
        auto t1 = chrono::steady_clock::now();
        for (int i = 0; i < N; i++) { rk[s[i]] = i; inv_[i] = s[i]; }
        auto map11 = [&](int X) { int Y = 0; for (int q = 0; q < N; q++) if (X >> q & 1) Y |= 1 << rk[q]; return Y; };
        K0_R = map11(K0_P);
        for (int k = 0; k < 3; k++) { B_OTHER_R[k] = map11(B_OTHER_P[k]); A_OTHER_R[k] = map11(A_OTHER_P[k]); }
        for (int a = 0; a < N; a++) porR[a].clear();
        for (int H : rectas11) { int G = map11(H); for (int q = 0; q < N; q++) if (G >> q & 1) porR[q].push_back(G); }
        for (int a = 0; a < N; a++) for (int b = 0; b < N; b++) lineaR[a][b] = a == b ? 0 : map11(lineaP[inv_[a]][inv_[b]]);

        Celda c0; c0.ncons = N;
        for (int i = 0; i < N; i++) {
            Vec v; memset(&v, 0, sizeof v); v.v[i] = 1;
            c0.gens.push_back(v);
            c0.T.push_back((((u128)1 << N) - 1) & ~((u128)1 << i));
        }
        vector<Vec> camino; string js;
        error_.clear(); contraejemplo.clear();
        hojasY = hojasX = hojasZ = hojasWX = hojasWZ = hojasG3 = profMax = hojasEC = cortesEC = genMax = 0;
        magnitudMala = false; cacheSol.clear(); ultimoU = -1;
        bool ok = refinar(c0, camino, 0, js, nullptr);
        int reglaUsada = reglaCorte;
        if (!ok && hacerReintentos && error_ != "sin pila W2/W3/G3 en p") {
            const int reglasR[3] = {0, 2, 3};
            int gR = reglaCorte; long long gH = hojasTope;
            for (int q = 0; q < 3 && !ok && error_ != "sin pila W2/W3/G3 en p"; q++) {
                reglaCorte = reglasR[q]; reglaUsada = reglasR[q];
                hojasTope = max(gH, 120000LL);
                error_.clear(); contraejemplo.clear();
                hojasY = hojasX = hojasZ = hojasWX = hojasWZ = hojasG3 = profMax = hojasEC = cortesEC = genMax = 0;
                magnitudMala = false; cacheSol.clear(); ultimoU = -1; camino.clear(); js.clear();
                ok = refinar(c0, camino, 0, js, nullptr);
            }
            reglaCorte = gR; hojasTope = gH;
        }
        double seg = chrono::duration<double>(chrono::steady_clock::now() - t1).count();
        string os; for (int i = 0; i < N; i++) os += (i ? " " : "") + to_string(s[i]);
        if (ok) {
            con++; hojasTot += hojasY + hojasX + hojasZ + hojasWX + hojasWZ + hojasG3;
            string oj = "["; for (int i = 0; i < N; i++) oj += (i ? "," : "") + to_string(s[i]); oj += "]";
            fprintf(fo, "{\"N\":11,\"orden\":%s,\"arbol\":%s}\n", oj.c_str(), js.c_str());
            printf("orden %s y %d x %d z %d wx %d wz %d g3 %d prof %d ec %d gen %d regla %d seg %.3f\n",
                   os.c_str(), hojasY, hojasX, hojasZ, hojasWX, hojasWZ, hojasG3, profMax, hojasEC, genMax, reglaUsada, seg);
        } else {
            sin++;
            printf("SIN CERTIFICADO orden %s: %s %s\n", os.c_str(), error_.c_str(), contraejemplo.c_str());
        }
        fflush(stdout); fflush(fo);
    }
    fclose(fo);
    double seg = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    printf("casos %lld con %lld sin %lld hojas %lld seg %.1f\n", casos, con, sin, hojasTot, seg);
    return 0;
}
