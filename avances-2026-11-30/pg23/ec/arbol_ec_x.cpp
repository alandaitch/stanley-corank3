// EXPERIMENTO. Variante de arbol_ec.cpp con la opción ECDFS=0:
// la búsqueda en profundidad usa solo testigo fijo; el Lema EC se prueba solo
// en los tipos de la caché y en la pila de p antes de cortar.
// Con ECDFS=1 (por defecto) decide igual que arbol_ec.cpp. Resultados: ablacion.log.
// Fase 2b con hojas del Lema EC en PG(2,3) menos puntos.
// Parte de pg23/arbol_pg.cpp. No modifica los archivos de pg23.
//
// Lema EC. Fijá un orden s, un tipo T y una celda K = {d >= 0 : h_j(d) >= 0}.
// Para cada corte nuevo (L', U') con testigos (L_w, U_w), w < r:
//   f_w = c(L_w) - c(L'),  g_w = c(U_w) - c(U').
// Suponé que cada selección σ ∈ {f, g}^r tiene λ >= 0 no nulo y μ >= 0
// con sum_w λ_w φ_w - sum_j μ_j h_j >= 0 en cada coeficiente.
// Entonces T es anidado en toda K. El Lema C es el caso λ = e_w fijo.
//
// Decisión en una celda. K tiene generadores v_i por doble descripción.
// Una selección tiene λ si y solo si algún λ del símplex cumple sum_w λ_w φ_w(v_i) >= 0 en todo i.
// El programa recorta el símplex de λ con esos semiplanos, en enteros exactos.
// Los μ salen del símplex exacto de arbol_pg. Los generadores solo guían. La prueba son λ y μ.
//
// Búsqueda de hoja.
//   1. Probá los tipos recientes del mismo árbol (caché).
//   2. Buscá en profundidad un tipo cuyos cortes nuevos cumplan el Lema EC en la celda.
//   3. Si ninguno sirve, cortá la celda con una forma de la pila anidada en p.
// Regla de corte: 2 (forma menos violada) si los tres puntos más pesados están en una recta
//   de 3 puntos; 1 (forma más pareja en generadores) en los demás órdenes.
//   Si el árbol falla (tope u otro error, salvo "sin pila en p"), reintentos con las reglas 0, 2 y 1.
//
// Formato de hoja: el de arbol_pg con una extensión.
//   "testigos"[t][i] = w >= 0: testigo fijo. "mult"[t][i] = [μ de f_w, μ de g_w].
//   "testigos"[t][i] = -1: certificado EC. "mult"[t][i] = {"ec": [[λ, μ], ...]}.
//   La lista "ec" tiene 2^r pares, en el orden σ = 0, 1, ..., 2^r - 1.
//   Bit w de σ en 1: φ_w = g_w. Bit w de σ en 0: φ_w = f_w.
//   λ: lista de r enteros >= 0, no todos nulos. μ: [[índice del camino, "fracción"], ...].
//
// Entrada: líneas "SIN orden s_0 .. s_{N-1} ..." o "N n orden s_0 .. s_{N-1} ...".
// Uso: ./arbol_ec N salida.jsonl entrada [desde] [paso]
// Variables: HOJAS (tope de hojas, 5000), PROF (tope de profundidad, 45), LIMHOJA (nodos de la
//   búsqueda de hoja, 400000), EC=0 (sin Lema EC: solo testigo fijo), CACHE (tipos recientes, 32),
//   CORTE (regla de corte fija: 0, 1 o 2), PREF=0 (búsqueda en p sin preferencia),
//   POS=0 y NEG=1 (herencia de resultados positivos y negativos entre celdas).
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
using namespace std;
typedef vector<int> VI;
typedef long long ll;
typedef __int128 i128;

static int N, FULL;
static signed char CV[1 << 13][13];
static uint64_t PC[1 << 13], GUARDA;  // c_k(X) en campos de 5 bits, para la dominancia clásica
// Campos k < N - 1 (12 campos, 60 bits). El campo N - 1 es |X|: se compara aparte.
static inline bool domClasica(int B, int A) {
    return (((PC[A] | GUARDA) - PC[B]) & GUARDA) == GUARDA && __builtin_popcount(B) <= __builtin_popcount(A);
}

// ---------- geometría ----------
static int lineaP[16][16];
static VI rectas;
static void generar(int n) {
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
    rectas.clear();
    for (int u = 0; u < 13; u++) {
        int H = 0;
        for (int x = 0; x < n; x++)
            if ((pt[u][0] * pt[x][0] + pt[u][1] * pt[x][1] + pt[u][2] * pt[x][2]) % 3 == 0) H |= 1 << x;
        if (__builtin_popcount(H) >= 2) rectas.push_back(H);
    }
    for (int a = 0; a < n; a++)
        for (int b = 0; b < n; b++) {
            lineaP[a][b] = 0;
            if (a == b) continue;
            for (int H : rectas) if ((H >> a & 1) && (H >> b & 1)) lineaP[a][b] = H;
        }
}

// ---------- orden actual ----------
static int rk[16], inv_[16];
static int lineaR[16][16];
static VI porR[16];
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
struct Vec { ll v[13]; };
static i128 gcd128(i128 a, i128 b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { i128 t = a % b; a = b; b = t; } return a; }
static i128 dotv(const ll *h, const ll *v) { i128 s = 0; for (int k = 0; k < N; k++) s += (i128)h[k] * v[k]; return s; }
static void forma(int A, int B, ll *f) { for (int k = 0; k < N; k++) f[k] = CV[A][k] - CV[B][k]; }

// ---------- celda actual: generadores y tablas de pesos ----------
// Wg(i, X) = c(X) · v_i = suma de los pesos de los puntos de X en el generador v_i.
static const vector<Vec> *GENS;
static int M;
// Tablas transpuestas: TLO[x * M + i] y THI[y * M + i]. Cada columna es contigua en i.
static vector<ll> TLO, THI;
static bool ecArista, ecInterior, magnitudMala;
static ll Wp[1 << 13];
static bool modoPunto;
static bool prefK = true;   // búsqueda en p: prefiere cortes cubiertos en toda la celda
static int reglaCorte = 1;
static bool heredarNeg = false;  // NEG=1 prende la herencia de negativos (sin efecto medible)
static bool heredarPos = true;  // POS=0 apaga la herencia de positivos  // forma de corte: 0 la más violada, 1 la más pareja, 2 la menos violada
static bool usarEC = true;
static bool ecEnDFS = true;   // ECDFS=0: la búsqueda en profundidad usa solo testigo fijo
static bool enDFS = false;    // verdadero dentro de la búsqueda de hoja
static inline const ll *colL(int X) { return &TLO[(size_t)(X & 127) * M]; }
static inline const ll *colH(int X) { return &THI[(size_t)(X >> 7) * M]; }
static inline ll Wg(int i, int X) { return TLO[(size_t)(X & 127) * M + i] + THI[(size_t)(X >> 7) * M + i]; }

static void pesosPunto(const ll *p) {
    ll a[13], acc = 0;
    for (int i = N - 1; i >= 0; i--) { acc += p[i]; a[i] = acc; }
    Wp[0] = 0;
    for (int X = 1; X < (1 << N); X++) { int low = __builtin_ctz(X); Wp[X] = Wp[X & (X - 1)] + a[low]; }
}

struct Clave {
    uint64_t a, b;
    bool operator==(const Clave &o) const { return a == o.a && b == o.b; }
};
// Memorias por celda. Valor > 0: vale en toda la celda. Valor -(i + 1): falla en el generador i.
// Valor 0 en memoEC: falla sin generador testigo (problema lineal sin λ).
// Tabla hash plana: sondeo lineal, borrado en O(1) por generación, lista de casillas usadas.
template <int ANCHO> struct Tabla {
    vector<uint64_t> k;  // ANCHO palabras por casilla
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
static Tabla<1> memoDom;   // clave B << 13 | A
static Tabla<2> memoEC;    // clave Clave {a, b}
// Herencia a una celda hija: los positivos valen en la hija (K hija ⊂ K madre).
// Un negativo vale si su generador testigo sigue en la hija; lleva el índice nuevo.
struct Herencia {
    vector<uint32_t> posDom; vector<pair<uint32_t, int>> negDom;
    vector<Clave> posEC; vector<pair<Clave, int>> negEC;
};
static vector<int> ordGen, posGen;  // orden de prueba de los generadores; el que falla pasa al frente
static inline void alFrente(int t) {
    if (t) { int x = ordGen[t], y = ordGen[0]; ordGen[t] = y; ordGen[0] = x; posGen[y] = t; posGen[x] = 0; }
}

// Prepara la celda: tablas por generador, punto p = suma de generadores.
// Las memorias empiezan con los resultados positivos del padre: K hijo ⊂ K padre.
static void prepararCelda(const vector<Vec> &gens, const Herencia *hp, const Herencia *hn) {
    GENS = &gens; M = gens.size();
    TLO.assign((size_t)M * 128, 0); THI.assign((size_t)M * 64, 0);
    i128 maxTot = 0;
    for (int i = 0; i < M; i++) {
        i128 A[13], acc = 0, tot = 0;
        for (int x = N - 1; x >= 0; x--) { acc += gens[i].v[x]; A[x] = acc; }
        for (int x = 0; x < N; x++) tot += A[x];
        if (tot > maxTot) maxTot = tot;
        if (tot >= ((i128)1 << 61)) { magnitudMala = true; continue; }
        for (int X = 1; X < 128; X++) {
            int b = __builtin_ctz(X);
            TLO[(size_t)X * M + i] = TLO[(size_t)(X & (X - 1)) * M + i] + (b < N ? (ll)A[b] : 0);
        }
        for (int Y = 1; Y < 64; Y++) {
            int b = __builtin_ctz(Y) + 7;
            THI[(size_t)Y * M + i] = THI[(size_t)(Y & (Y - 1)) * M + i] + (b < N ? (ll)A[b] : 0);
        }
    }
    ecArista = usarEC && maxTot < ((i128)1 << 60);
    ecInterior = usarEC && maxTot < ((i128)1 << 29);
    ll p[13];
    for (int k = 0; k < N; k++) { i128 s = 0; for (auto &g : gens) s += g.v[k]; p[k] = (ll)s; }
    pesosPunto(p);
    memoDom.limpiar(); memoEC.limpiar();
    if (hp) {
        for (uint32_t k : hp->posDom) { uint64_t x = k; memoDom.poner(&x, 1); }
        for (const Clave &k : hp->posEC) { uint64_t x[2] = {k.a, k.b}; memoEC.poner(x, 2); }
    }
    if (hn) {
        for (auto &kv : hn->negDom) { uint64_t x = kv.first; memoDom.poner(&x, -(kv.second + 1)); }
        for (auto &kv : hn->negEC) { uint64_t x[2] = {kv.first.a, kv.first.b}; memoEC.poner(x, -(kv.second + 1)); }
    }
    ordGen.resize(M); posGen.resize(M);
    for (int i = 0; i < M; i++) { ordGen[i] = i; posGen[i] = i; }
}

// Primer generador i con a1[i] + a2[i] < b1[i] + b2[i], o -1. Barrido en bloques de 16.
static inline int primeroMenor(const ll *a1, const ll *a2, const ll *b1, const ll *b2) {
    for (int i0 = 0; i0 < M; i0 += 16) {
        int e = min(M, i0 + 16), malo = 0;
        for (int i = i0; i < e; i++) malo |= (a1[i] + a2[i] < b1[i] + b2[i]);
        if (malo) for (int i = i0; i < e; i++) if (a1[i] + a2[i] < b1[i] + b2[i]) return i;
    }
    return -1;
}

// B dominado por A en toda la celda: c(A) - c(B) >= 0 en cada generador.
static inline bool domR(int B, int A) {
    if (Wp[B] > Wp[A]) return false;
    if (modoPunto) return true;
    uint32_t key = (uint32_t)B << 13 | (uint32_t)A;
    uint64_t xk = key;
    if (int *it = memoDom.buscar(&xk)) return *it > 0;
    if (domClasica(B, A)) { memoDom.poner(&xk, 1); return true; }  // vale en todo el ortante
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

// ---------- λ de una selección sobre los generadores ----------
// filas: n filas de 3 valores u_i = (φ_0(v_i), φ_1(v_i), φ_2(v_i)). Busca λ >= 0 no nulo con λ·u_i >= 0.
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
// Arista entre w1 y w2: λ = (1 - t) e_w1 + t e_w2, t en [0, 1].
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
// Recorte exacto del símplex de λ por los semiplanos λ·u_k >= 0 (Sutherland-Hodgman homogéneo).
// Vértices en coordenadas homogéneas enteras. Cada vértice nuevo es el corte de dos rectas: e_w o filas.
// Requiere filas < 2^29: vértices < 2^59 y productos λ·u < 2^90.
static long long estRecorte = 0, estRecorteTope = 0;
static void normalizarV(ll *x) {
    if (x[0] < 0 || x[1] < 0 || x[2] < 0) for (int w = 0; w < 3; w++) x[w] = -x[w];
    reducir(x);
}
static bool recorte(int r, const vector<ll> &F, int n, ll *lam, int *vacia) {
    estRecorte++;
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
        if (ninguno) { if (vacia) *vacia = f; return false; }
        int nx = cur ^ 1, m = 0;
        for (int i = 0; i < k; i++) {
            int j = (i + 1) % k;
            if (m + 2 > TOPE) { estRecorteTope++; return false; }
            if (sv[i] >= 0) {
                memcpy(V[nx][m], V[cur][i], sizeof V[cur][i]);
                if (sv[i] == 0 && sv[j] < 0) memcpy(E[nx][m], u, 3 * sizeof(ll));
                else memcpy(E[nx][m], E[cur][i], 3 * sizeof(ll));
                m++;
                if (sv[i] > 0 && sv[j] < 0) {
                    cruz(E[cur][i], u, V[nx][m]); normalizarV(V[nx][m]);
                    memcpy(E[nx][m], u, 3 * sizeof(ll)); m++;
                }
            } else if (sv[j] > 0) {
                cruz(E[cur][i], u, V[nx][m]); normalizarV(V[nx][m]);
                memcpy(E[nx][m], E[cur][i], 3 * sizeof(ll)); m++;
            }
        }
        // Quitá vértices repetidos consecutivos.
        int q = 0;
        for (int i = 0; i < m; i++) {
            if (q > 0 && memcmp(V[nx][q - 1], V[nx][i], sizeof V[nx][i]) == 0) { memcpy(E[nx][q - 1], E[nx][i], sizeof E[nx][i]); continue; }
            if (q != i) { memcpy(V[nx][q], V[nx][i], sizeof V[nx][i]); memcpy(E[nx][q], E[nx][i], sizeof E[nx][i]); }
            q++;
        }
        while (q > 1 && memcmp(V[nx][q - 1], V[nx][0], sizeof V[nx][0]) == 0) q--;
        if (q == 0) { if (vacia) *vacia = f; return false; }
        k = q; cur = nx;
    }
    // Elegí el vértice de entradas más chicas. Comprobá todas las filas.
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
    if (ecInterior) {
        for (int w = 0; w < r; w++) {
            bool ok = true;
            for (int k = 0; k < n && ok; k++) if (F[k * 3 + w] < 0) ok = false;
            if (ok) { lam[0] = lam[1] = lam[2] = 0; lam[w] = 1; return true; }
        }
        return recorte(r, F, n, lam, nullptr);
    }
    for (int w = 0; w < r; w++) {
        bool ok = true;
        for (int k = 0; k < n && ok; k++) if (F[k * 3 + w] < 0) ok = false;
        if (ok) { lam[0] = lam[1] = lam[2] = 0; lam[w] = 1; return true; }
    }
    // Entradas grandes: solo las aristas del símplex (exactas con productos < 2^122).
    for (int w1 = 0; w1 < r; w1++)
        for (int w2 = w1 + 1; w2 < r; w2++)
            if (arista(F, n, w1, w2, lam)) return true;
    return false;
}

// ---------- cobertura de un corte nuevo en la celda ----------
// Devuelve 1 si un testigo fijo sirve (Lema C), 2 si vale el Lema EC, 0 si no.
static vector<ll> VF, VG, FILAS;
static vector<unsigned char> NEGF, NEGG;  // bit w: f_w < 0 (o g_w < 0) en el generador
static int genFalla;  // generador sin testigo de la última decisión negativa, o -1
static bool decidirEC(int L, int U, const int *pL, const int *pU, int r, vector<array<ll, 3>> *lams) {
    VF.resize((size_t)M * 3); VG.resize((size_t)M * 3); NEGF.resize(M); NEGG.resize(M);
    genFalla = -1;
    unsigned char anyF = 0, anyG = 0;
    // Filtro rápido: los primeros generadores del orden de prueba.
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
        if (!alguno) { genFalla = i; alFrente(t); return false; }  // el generador v_i no tiene testigo
        NEGF[i] = nf; NEGG[i] = ng;
        anyF |= nf; anyG |= ng;
    }
    // En la búsqueda, empezá por la selección que falló la última vez. En el certificado, orden natural.
    static int sgFalla = 0;
    int S = 1 << r;
    for (int q = 0; q < S; q++) {
        int sg = lams ? q : (q + sgFalla) % S;
        // Atajo: una forma elegida sin negativos en ningún generador da λ = e_w (igual que el vértice).
        int w0 = -1;
        for (int w = 0; w < r && w0 < 0; w++) if (!(((sg >> w & 1) ? anyG : anyF) >> w & 1)) w0 = w;
        if (w0 >= 0) {
            if (lams) { array<ll, 3> e = {0, 0, 0}; e[w0] = 1; lams->push_back(e); }
            continue;
        }
        FILAS.clear();
        int n = 0;
        for (int i = 0; i < M; i++) {
            if (!((NEGF[i] & ~sg) | (NEGG[i] & sg))) continue;  // fila con todo >= 0: no restringe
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
    if (modoPunto || !ecArista || r < 2 || (enDFS && !ecEnDFS)) return 0;
    bool alguno = false;
    for (int w = 0; w < r && !alguno; w++) if (Wp[pL[w]] >= Wp[L] && Wp[pU[w]] >= Wp[U]) alguno = true;
    if (!alguno) return 0;
    Clave k;
    k.a = (uint64_t)L | (uint64_t)U << 13 | (uint64_t)pL[0] << 26 | (uint64_t)pL[1] << 39;
    k.b = (uint64_t)(r > 2 ? pL[2] : 0) | (uint64_t)pU[0] << 13;
    uint64_t xk[2] = {k.a, k.b};
    if (int *it = memoEC.buscar(xk)) return *it == 2 ? 2 : 0;
    bool ok = decidirEC(L, U, pL, pU, r, nullptr);
    memoEC.poner(xk, ok ? 2 : (genFalla >= 0 ? -(genFalla + 1) : 0));
    return ok ? 2 : 0;
}

// ---------- búsqueda de pila (etiquetas de rango) ----------
// La búsqueda usa arreglos fijos (a lo sumo 4 clases y 3 cortes por etapa en PG(2,3)).
struct Etapa { int j; VI cl; vector<pair<int, int>> cortes; };
struct EtapaF { int j, ncl, nc; int cl[4]; pair<int, int> cortes[3]; };
static vector<Etapa> traza;
static EtapaF trz[16];
static int ntrz;
static ll nodos, limite;
static bool cortado;
static Tabla<1> memo;  // estados (Q, cortes previos) sin continuación
static uint64_t clave(int Q, const pair<int, int> *prev, int nprev) {
    int v[4];
    for (int i = 0; i < nprev; i++) v[i] = prev[i].first;
    sort(v, v + nprev);
    uint64_t k = (uint64_t)Q;
    for (int i = 0; i < nprev; i++) k |= (uint64_t)v[i] << (13 * (i + 1));
    return k;
}
static bool etapa(int Q, const pair<int, int> *prev, int nprev, bool hayprev);
static bool ordenar(int Q2, const int *cl, int d, int usados, int bajo, int k, int *orden, pair<int, int> *cortes,
                    const pair<int, int> *prev, int nprev, bool hayprev, bool ultimo, int j) {
    if (k == d - 1) {
        for (int i = 0; i < d; i++) if (!(usados >> i & 1)) orden[k] = i;
        EtapaF &e = trz[ntrz++];
        e.j = j; e.ncl = d; e.nc = d - 1;
        for (int i = 0; i < d; i++) e.cl[i] = cl[orden[i]];
        for (int i = 0; i < d - 1; i++) e.cortes[i] = cortes[i];
        bool ok = ultimo ? true : etapa(Q2, e.cortes, e.nc, true);
        if (!ok) ntrz--;
        return ok;
    }
    int pL[16], pU[16], np = 0;
    if (hayprev) for (int q = 0; q < nprev; q++) { pL[np] = prev[q].first; pU[np] = prev[q].second; np++; }
    // En la búsqueda en p con preferencia: primero los cortes cubiertos en toda la celda.
    int pasadas = (modoPunto && prefK && hayprev) ? 2 : 1;
    for (int pasada = 0; pasada < pasadas; pasada++)
    for (int i = 0; i < d; i++) {
        if (usados >> i & 1) continue;
        if (pasada == 0 && ++nodos > limite) { cortado = true; return false; }
        int L = bajo | cl[i], U = Q2 ^ L;
        if (hayprev && !cubreK(L, U, pL, pU, np)) continue;
        if (pasadas == 2) {
            modoPunto = false;
            bool enK = cubreK(L, U, pL, pU, np) != 0;
            modoPunto = true;
            if ((pasada == 0) != enK) continue;
        }
        orden[k] = i; cortes[k] = {L, U};
        if (ordenar(Q2, cl, d, usados | 1 << i, L, k + 1, orden, cortes, prev, nprev, hayprev, ultimo, j)) return true;
        if (cortado) return false;
    }
    return false;
}
static bool etapa(int Q, const pair<int, int> *prev, int nprev, bool hayprev) {
    uint64_t key = 0;
    if (hayprev) { key = clave(Q, prev, nprev); if (memo.buscar(&key)) return false; }
    for (int j = N - 1; j >= 0; j--) {
        if (!(Q >> j & 1)) continue;
        int Q2 = Q ^ (1 << j);
        int cl[4], d = 0;
        for (int H : porR[j]) if (H & Q2) { if (d == 4) { fprintf(stderr, "más de 4 clases\n"); exit(1); } cl[d++] = H & Q2; }
        bool ultimo = colineal(Q2);
        int orden[4]; pair<int, int> cortes[3];
        if (ordenar(Q2, cl, d, 0, 0, 0, orden, cortes, prev, nprev, hayprev, ultimo, j)) return true;
        if (cortado) return false;
    }
    if (hayprev) memo.poner(&key, 1);
    return false;
}
static bool buscar(ll lim) {
    traza.clear(); memo.limpiar(); nodos = 0; cortado = false; limite = lim; ntrz = 0;
    bool ok = etapa(FULL, nullptr, 0, false);
    if (ok)
        for (int t = 0; t < ntrz; t++) {
            Etapa e;
            e.j = trz[t].j;
            e.cl.assign(trz[t].cl, trz[t].cl + trz[t].ncl);
            e.cortes.assign(trz[t].cortes, trz[t].cortes + trz[t].nc);
            traza.push_back(e);
        }
    return ok;
}

// ---------- caché de tipos del árbol actual (etiquetas de rango) ----------
static vector<vector<Etapa>> cache;
static size_t CACHE = 32;
static void recordar(const vector<Etapa> &t) {
    for (size_t i = 0; i < cache.size(); i++) {
        bool igual = cache[i].size() == t.size();
        for (size_t s = 0; s < t.size() && igual; s++) igual = cache[i][s].j == t[s].j && cache[i][s].cl == t[s].cl;
        if (igual) { auto x = cache[i]; cache.erase(cache.begin() + i); cache.insert(cache.begin(), x); return; }
    }
    cache.insert(cache.begin(), t);
    if (cache.size() > CACHE) cache.pop_back();
}
static bool probarTipo(const vector<Etapa> &t) {
    for (size_t s = 1; s < t.size(); s++) {
        int pL[16], pU[16], np = 0;
        for (auto &pr : t[s - 1].cortes) { pL[np] = pr.first; pU[np] = pr.second; np++; }
        for (auto &nc : t[s].cortes) if (!cubreK(nc.first, nc.second, pL, pU, np)) return false;
    }
    return true;
}

// ---------- fracciones de 128 bits ----------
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

// μ >= 0 con f - sum_j μ_j H_j >= 0 (coeficiente a coeficiente). Copia de arbol_pg.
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
    for (int it = 0; it < 500; it++) {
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

// ---------- doble descripción (copia de arbol_pg) ----------
struct Celda { vector<Vec> gens; vector<uint64_t> T; int ncons; };
// mapa[i]: índice en la hija del generador i de la madre, o -1 si no sigue.
static bool agregar(const Celda &c, const ll *h, Celda &out, vector<int> &mapa) {
    int idx = c.ncons;
    if (idx >= 64) return false;
    uint64_t bit = (uint64_t)1 << idx;
    vector<i128> s(c.gens.size());
    for (size_t i = 0; i < c.gens.size(); i++) s[i] = dotv(h, c.gens[i].v);
    out.gens.clear(); out.T.clear(); out.ncons = idx + 1;
    mapa.assign(c.gens.size(), -1);
    for (size_t i = 0; i < c.gens.size(); i++) {
        if (s[i] > 0) { mapa[i] = out.gens.size(); out.gens.push_back(c.gens[i]); out.T.push_back(c.T[i]); }
        else if (s[i] == 0) { mapa[i] = out.gens.size(); out.gens.push_back(c.gens[i]); out.T.push_back(c.T[i] | bit); }
    }
    for (size_t i = 0; i < c.gens.size(); i++) {
        if (!(s[i] > 0)) continue;
        for (size_t j = 0; j < c.gens.size(); j++) {
            if (!(s[j] < 0)) continue;
            uint64_t t = c.T[i] & c.T[j];
            if (__builtin_popcountll(t) < N - 2) continue;
            bool ady = true;
            for (size_t u = 0; u < c.gens.size() && ady; u++)
                if (u != i && u != j && (c.T[u] & t) == t) ady = false;
            if (!ady) continue;
            i128 w[13]; i128 g = 0;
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

// ---------- árbol ----------
static string error_;
static int hojas, profMax, hojasEC, cortesEC, aciertosCache, fallasCert, genMax;
static long long hojasTope, limHoja;
static int profTope = 45;
static string contraejemplo;

// Certificados de una hoja con el tipo t. Devuelve false si algún certificado falla.
static bool certificar(const vector<Etapa> &t, const vector<Vec> &camino, string &js, int &nec) {
    string tes = "[", mul = "[";
    nec = 0;
    for (size_t s = 1; s < t.size(); s++) {
        const auto &prev = t[s - 1].cortes, &cur = t[s].cortes;
        int pL[16], pU[16], np = 0;
        for (auto &pr : prev) { pL[np] = pr.first; pU[np] = pr.second; np++; }
        tes += (s > 1 ? ",[" : "["); mul += (s > 1 ? ",[" : "[");
        for (size_t i = 0; i < cur.size(); i++) {
            int L = cur[i].first, U = cur[i].second;
            int w = -1;
            for (int k = 0; k < np && w < 0; k++) if (domR(L, pL[k]) && domR(U, pU[k])) w = k;
            if (i) { tes += ","; mul += ","; }
            if (w >= 0) {
                tes += to_string(w);
                mul += "[";
                for (int lado = 0; lado < 2; lado++) {
                    ll f[13];
                    if (lado == 0) forma(pL[w], L, f); else forma(pU[w], U, f);
                    vector<Fr> mu;
                    if (!multiplicadores(f, camino, mu)) return false;
                    mul += (lado ? "," : "") + muJson(mu);
                }
                mul += "]";
                continue;
            }
            // Lema EC: λ por selección, después μ para F = sum_w λ_w φ_w.
            vector<array<ll, 3>> lams;
            if (!ecArista || np < 2 || !decidirEC(L, U, pL, pU, np, &lams)) return false;
            if ((int)lams.size() != (1 << np)) return false;
            nec++;
            tes += "-1";
            mul += "{\"ec\":[";
            for (int sg = 0; sg < (1 << np); sg++) {
                ll F[13];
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
                mul += (sg ? "," : "") + string("[") + ls + "," + muJson(mu) + "]";
            }
            mul += "]}";
        }
        tes += "]"; mul += "]";
    }
    tes += "]"; mul += "]";
    string tipo = "[";
    for (size_t s = 0; s < t.size(); s++) {
        tipo += (s ? ",[" : "[") + to_string(inv_[t[s].j]) + ",[";
        for (size_t i = 0; i < t[s].cl.size(); i++) tipo += (i ? "," : "") + to_string(a_puntos(t[s].cl[i]));
        tipo += "]]";
    }
    tipo += "]";
    js = "{\"tipo\":" + tipo + ",\"testigos\":" + tes + ",\"mult\":" + mul + "}";
    return true;
}

static bool hoja_si(const Celda &c, const vector<Vec> &camino, string &js) {
    modoPunto = false;
    // 1. Caché de tipos recientes.
    for (size_t i = 0; i < cache.size(); i++) {
        if (!probarTipo(cache[i])) continue;
        int nec;
        auto t = cache[i];
        if (certificar(t, camino, js, nec)) {
            aciertosCache++; if (nec) { hojasEC++; cortesEC += nec; }
            recordar(t);
            return true;
        }
        fallasCert++;
    }
    // 2. Búsqueda en profundidad con la cobertura del Lema EC.
    enDFS = true;
    bool okb = buscar(limHoja);
    enDFS = false;
    if (!okb) return false;
    vector<Etapa> t = traza;
    int nec;
    if (!certificar(t, camino, js, nec)) { fallasCert++; return false; }
    if (nec) { hojasEC++; cortesEC += nec; }
    recordar(t);
    return true;
}

static bool refinar(const Celda &c, vector<Vec> &camino, int prof, string &js,
                    const Herencia *hp, const Herencia *hn) {
    prepararCelda(c.gens, hp, hn);
    genMax = max(genMax, (int)c.gens.size());
    if (magnitudMala) { error_ = "magnitud"; return false; }
    if (hoja_si(c, camino, js)) {
        hojas++; profMax = max(profMax, prof);
        return true;
    }
    if (!error_.empty()) return false;
    if (prof >= profTope || hojas > hojasTope) { error_ = "profundidad u hojas"; return false; }
    ll p[13];
    for (int k = 0; k < N; k++) { i128 s = 0; for (auto &g : c.gens) s += g.v[k]; p[k] = (ll)s; }
    pesosPunto(p);
    modoPunto = true;
    if (!buscar(50000000)) {
        if (cortado) { error_ = "busqueda en p cortada"; return false; }
        string q = "[";
        for (int k = 0; k < N; k++) q += (k ? "," : "") + to_string(p[k]);
        contraejemplo = q + "]";
        error_ = "sin pila en p";
        return false;
    }
    vector<Etapa> tp = traza;
    modoPunto = false;
    recordar(tp);
    if (!ecEnDFS && probarTipo(tp)) {
        int nec;
        if (certificar(tp, camino, js, nec)) {
            if (nec) { hojasEC++; cortesEC += nec; }
            hojas++; profMax = max(profMax, prof);
            return true;
        }
    }
    // Forma más violada (igual que arbol_pg).
    bool hay = false; i128 peorTot = 0; ll hbest[13];
    for (size_t t = 1; t < tp.size(); t++) {
        const auto &prev = tp[t - 1].cortes, &cur = tp[t].cortes;
        for (auto &nc : cur) {
            bool hayc = false; i128 mejorPeor = 0; ll hf[13], hg[13]; i128 mf = 0, mg = 0;
            for (auto &pc : prev) {
                ll f[13], g[13];
                forma(pc.first, nc.first, f); forma(pc.second, nc.second, g);
                if (dotv(f, p) < 0 || dotv(g, p) < 0) continue;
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
                    memcpy(hf, f, sizeof f); memcpy(hg, g, sizeof g); mf = minf; mg = ming;
                }
            }
            if (!hayc) { error_ = "pila en p sin testigo"; return false; }
            if (reglaCorte == 3 && mejorPeor < 0) {
                for (auto &pc : prev) {
                    ll ff[2][13];
                    forma(pc.first, nc.first, ff[0]); forma(pc.second, nc.second, ff[1]);
                    if (dotv(ff[0], p) < 0 || dotv(ff[1], p) < 0) continue;
                    for (int lado = 0; lado < 2; lado++) {
                        long long np_ = 0, nn_ = 0;
                        for (auto &v : c.gens) { i128 x = dotv(ff[lado], v.v); if (x > 0) np_++; else if (x < 0) nn_++; }
                        if (nn_ == 0) continue;
                        i128 puntaje = -(i128)min(np_, nn_);
                        if (!hay || puntaje < peorTot) { hay = true; peorTot = puntaje; memcpy(hbest, ff[lado], sizeof ff[lado]); }
                    }
                }
                continue;
            }
            if (mejorPeor < 0) {
                ll hc[13];
                if (mf <= mg) memcpy(hc, hf, sizeof hf); else memcpy(hc, hg, sizeof hg);
                i128 puntaje = mejorPeor;  // regla 0: la más violada (la de menor mínimo)
                if (reglaCorte == 1) {     // regla 1: la más pareja en generadores
                    long long np_ = 0, nn_ = 0;
                    for (auto &v : c.gens) { i128 x = dotv(hc, v.v); if (x > 0) np_++; else if (x < 0) nn_++; }
                    puntaje = -(i128)min(np_, nn_);
                } else if (reglaCorte == 2) puntaje = -mejorPeor;  // regla 2: la menos violada
                if (!hay || puntaje < peorTot) { hay = true; peorTot = puntaje; memcpy(hbest, hc, sizeof hc); }
            }
        }
    }
    if (!hay) {
        // Ninguna forma de la pila de p falla en los generadores: probala como hoja.
        int nec;
        if (certificar(tp, camino, js, nec)) {
            if (nec) { hojasEC++; cortesEC += nec; }
            hojas++; profMax = max(profMax, prof);
            return true;
        }
        error_ = "sin forma violada"; return false;
    }
    Celda c1, c2;
    ll hm[13];
    for (int k = 0; k < N; k++) hm[k] = -hbest[k];
    vector<int> mapa1, mapa2;
    if (!agregar(c, hbest, c1, mapa1) || !agregar(c, hm, c2, mapa2)) { error_ = "doble descripcion"; return false; }
    Vec vh, vm;
    memcpy(vh.v, hbest, sizeof hbest); memcpy(vm.v, hm, sizeof hm);
    // Herencia: positivos a las dos hijas; negativos a la hija que conserva su generador testigo.
    Herencia pos, neg1, neg2;
    if (heredarPos || heredarNeg)
    for (uint32_t ci : memoDom.usados) {
        uint32_t clave_ = (uint32_t)memoDom.k[ci]; int val = memoDom.v[ci];
        if (val > 0) { pos.posDom.push_back(clave_); continue; }
        if (!heredarNeg) continue;
        int gi = -val - 1;
        if (mapa1[gi] >= 0) neg1.negDom.push_back({clave_, mapa1[gi]});
        if (mapa2[gi] >= 0) neg2.negDom.push_back({clave_, mapa2[gi]});
    }
    if (heredarPos || heredarNeg)
    for (uint32_t ci : memoEC.usados) {
        Clave clave_ = {memoEC.k[(size_t)ci * 2], memoEC.k[(size_t)ci * 2 + 1]}; int val = memoEC.v[ci];
        if (val == 2) { pos.posEC.push_back(clave_); continue; }
        if (val == 0 || !heredarNeg) continue;
        int gi = -val - 1;
        if (mapa1[gi] >= 0) neg1.negEC.push_back({clave_, mapa1[gi]});
        if (mapa2[gi] >= 0) neg2.negEC.push_back({clave_, mapa2[gi]});
    }
    string j1, j2;
    camino.push_back(vh);
    bool ok1 = refinar(c1, camino, prof + 1, j1, heredarPos ? &pos : nullptr, heredarNeg ? &neg1 : nullptr);
    camino.pop_back();
    if (!ok1) return false;
    camino.push_back(vm);
    bool ok2 = refinar(c2, camino, prof + 1, j2, heredarPos ? &pos : nullptr, heredarNeg ? &neg2 : nullptr);
    camino.pop_back();
    if (!ok2) return false;
    string hs = "[";
    for (int k = 0; k < N; k++) hs += (k ? "," : "") + to_string(hbest[k]);
    hs += "]";
    js = "{\"h\":" + hs + ",\"mayor\":" + j1 + ",\"menor\":" + j2 + "}";
    return true;
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "uso: N salida entrada [desde] [paso]\n"); return 1; }
    N = atoi(argv[1]);
    FULL = (1 << N) - 1;
    int desde = argc > 4 ? atoi(argv[4]) : 0, paso = argc > 5 ? atoi(argv[5]) : 1;
    hojasTope = getenv("HOJAS") ? atoll(getenv("HOJAS")) : 5000;
    profTope = getenv("PROF") ? atoi(getenv("PROF")) : 45;
    if (profTope > 63 - atoi(argv[1])) profTope = 63 - atoi(argv[1]);  // la doble descripción usa 64 bits
    limHoja = getenv("LIMHOJA") ? atoll(getenv("LIMHOJA")) : 400000;
    usarEC = !(getenv("EC") && atoi(getenv("EC")) == 0);
    CACHE = getenv("CACHE") ? (size_t)atoll(getenv("CACHE")) : 32;
    prefK = !(getenv("PREF") && atoi(getenv("PREF")) == 0);
    // Regla de corte: CORTE fija una regla. Sin CORTE: regla 2 si los tres puntos más pesados
    // están en una recta de 3 puntos; regla 1 en los demás órdenes.
    int reglaFija = getenv("CORTE") ? atoi(getenv("CORTE")) : -1;
    heredarNeg = getenv("NEG") && atoi(getenv("NEG")) == 1;
    heredarPos = !(getenv("POS") && atoi(getenv("POS")) == 0);
    ecEnDFS = !(getenv("ECDFS") && atoi(getenv("ECDFS")) == 0);
    GUARDA = 0;
    for (int k = 0; k + 1 < N; k++) GUARDA |= (uint64_t)16 << (5 * k);
    for (int X = 0; X < (1 << N); X++) {
        int c = 0;
        uint64_t v = 0;
        for (int k = 0; k < N; k++) { c += X >> k & 1; CV[X][k] = (signed char)c; if (k + 1 < N) v |= (uint64_t)c << (5 * k); }
        PC[X] = v;
    }
    generar(N);
    FILE *fo = fopen(argv[2], "w");
    FILE *fi = fopen(argv[3], "r");
    if (!fo || !fi) { fprintf(stderr, "archivos\n"); return 1; }
    char linea[512];
    long long casos = 0, con = 0, sin = 0, hojasTot = 0, linea_i = -1, hojasECTot = 0, reintentos = 0;
    auto t0 = chrono::steady_clock::now();
    while (fgets(linea, sizeof linea, fi)) {
        char *p = strstr(linea, "orden");
        if (!p) continue;
        if (strncmp(linea, "SIN", 3) != 0 && strncmp(linea, "N ", 2) != 0) continue;
        linea_i++;
        if (linea_i % paso != desde) continue;
        p += 5;
        int s[16];
        for (int i = 0; i < N; i++) s[i] = (int)strtol(p, &p, 10);
        casos++;
        auto t1 = chrono::steady_clock::now();
        for (int i = 0; i < N; i++) { rk[s[i]] = i; inv_[i] = s[i]; }
        {
            int H = lineaP[s[0]][s[1]];
            bool corta = (H >> s[2] & 1) && __builtin_popcount(H) == 3;
            reglaCorte = reglaFija >= 0 ? reglaFija : (corta ? 2 : 1);
        }
        auto mapear = [&](int X) { int Y = 0; for (int q = 0; q < N; q++) if (X >> q & 1) Y |= 1 << rk[q]; return Y; };
        for (int a = 0; a < N; a++) porR[a].clear();
        for (int H : rectas) {
            int G = mapear(H);
            for (int q = 0; q < N; q++) if (G >> q & 1) porR[q].push_back(G);
        }
        for (int a = 0; a < N; a++)
            for (int b = 0; b < N; b++) lineaR[a][b] = a == b ? 0 : mapear(lineaP[inv_[a]][inv_[b]]);
        Celda c0;
        c0.ncons = N;
        for (int i = 0; i < N; i++) {
            Vec v; for (int k = 0; k < N; k++) v.v[k] = (k == i);
            c0.gens.push_back(v);
            c0.T.push_back((((uint64_t)1 << N) - 1) & ~((uint64_t)1 << i));
        }
        vector<Vec> camino;
        string js;
        error_.clear(); contraejemplo.clear(); hojas = 0; profMax = 0; hojasEC = 0; cortesEC = 0;
        aciertosCache = 0; fallasCert = 0; genMax = 0; magnitudMala = false;
        cache.clear();
        bool ok = refinar(c0, camino, 0, js, nullptr, nullptr);
        int reglaUsada = reglaCorte;
        // Reintentos ante cualquier falla que no sea "sin pila en p" (posible contraejemplo).
        // Orden: regla 0 (la de arbol_pg) y regla 2 con topes 50 y 20.000; regla 1 con topes máximos.
        {
            const int reglasR[3] = {0, 2, 1};
            const long long hojasR[3] = {20000, 20000, 50000};
            const int profR[3] = {min(50, 63 - N), min(50, 63 - N), 63 - N};
            int guardada = reglaCorte;
            long long hojasTopeG = hojasTope; int profTopeG = profTope;
            for (int q = 0; q < 3 && !ok && error_ != "sin pila en p"; q++) {
                reglaCorte = reglasR[q]; reglaUsada = reglasR[q];
                hojasTope = max(hojasTopeG, hojasR[q]); profTope = max(profTopeG, profR[q]);
                error_.clear(); contraejemplo.clear(); hojas = 0; profMax = 0; hojasEC = 0; cortesEC = 0;
                aciertosCache = 0; fallasCert = 0; genMax = 0; magnitudMala = false;
                cache.clear(); camino.clear(); js.clear();
                ok = refinar(c0, camino, 0, js, nullptr, nullptr);
                reintentos++;
            }
            reglaCorte = guardada; hojasTope = hojasTopeG; profTope = profTopeG;
        }
        double seg = chrono::duration<double>(chrono::steady_clock::now() - t1).count();
        string os;
        for (int i = 0; i < N; i++) os += (i ? " " : "") + to_string(s[i]);
        if (ok) {
            con++; hojasTot += hojas; hojasECTot += hojasEC;
            string oj = "[";
            for (int i = 0; i < N; i++) oj += (i ? "," : "") + to_string(s[i]);
            oj += "]";
            fprintf(fo, "{\"N\":%d,\"orden\":%s,\"arbol\":%s}\n", N, oj.c_str(), js.c_str());
            printf("orden %s hojas %d profundidad %d hojas_ec %d cortes_ec %d cache %d fallas_cert %d gen_max %d regla %d seg %.3f\n",
                   os.c_str(), hojas, profMax, hojasEC, cortesEC, aciertosCache, fallasCert, genMax, reglaUsada, seg);
        } else {
            sin++;
            printf("SIN CERTIFICADO orden %s: %s %s\n", os.c_str(), error_.c_str(), contraejemplo.c_str());
        }
        fflush(stdout); fflush(fo);
    }
    fclose(fo);
    double seg = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    printf("N %d casos %lld con_certificado %lld sin_certificado %lld hojas %lld hojas_ec %lld recortes %lld "
           "recorte_tope %lld reintentos %lld seg %.1f\n",
           N, casos, con, sin, hojasTot, hojasECTot, estRecorte, estRecorteTope, reintentos, seg);
    return 0;
}
