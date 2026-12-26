// Fase 2b en PG(2,3) menos puntos: árbol de cortes con multiplicadores de Farkas (Lema C).
// Traduce diez-clases/construir_conos.py a C++ y lo generaliza a N = 11, 12 y 13.
//
// Marco. Orden s (s[i] = punto de rango i). Coordenadas d >= 0. a(X) = sum_k d_k c_k(X).
// Celda: cono d >= 0 cortado por las formas del camino. Generadores por doble descripción.
// Hoja: un tipo con testigo fijo válido en todos los generadores.
// Multiplicadores: para cada forma requerida f, μ >= 0 con f - sum_j μ_j h_j >= 0 por coeficiente.
// Se calculan con un símplex exacto en fracciones de 128 bits y se comprueban al final.
// Sin hoja: busca una pila anidada en p = suma de generadores (Lema 4 en p).
// Corta la celda con la forma de esa pila más violada en los generadores.
// Si ninguna pila es anidada en p, p da pesos sin pila anidada: lo informa como CONTRAEJEMPLO.
//
// Entrada: líneas "SIN orden s_0 .. s_{N-1} ..." o "N n orden s_0 .. s_{N-1} ...".
// Salida: JSONL {"N":..,"orden":[..],"arbol":..} con el formato de diez-clases/fase2_certificados.
// Uso: ./arbol_pg N salida.jsonl entrada [desde] [paso]
// Variables: HOJAS = tope de hojas por orden (5000). GLOBAL = coordenadas a en todo el ortante (experimento).
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
typedef vector<int> VI;
typedef long long ll;
typedef __int128 i128;

static int N, FULL;
static signed char CV[1 << 13][13];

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
static ll gcdll(ll a, ll b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { ll t = a % b; a = b; b = t; } return a; }
static i128 dotv(const ll *h, const ll *v) { i128 s = 0; for (int k = 0; k < N; k++) s += (i128)h[k] * v[k]; return s; }
static void forma(int A, int B, ll *f) { for (int k = 0; k < N; k++) f[k] = CV[A][k] - CV[B][k]; }

// ---------- dominancia relativa (generadores de la celda o un punto) ----------
static vector<Vec> *GENS;
static ll Wp[1 << 13];
static unordered_map<uint32_t, char> memoDom;
static bool modoPunto;
static inline bool domR(int B, int A) {
    if (Wp[B] > Wp[A]) return false;
    if (modoPunto) return true;
    uint32_t key = (uint32_t)B << 13 | (uint32_t)A;
    auto it = memoDom.find(key);
    if (it != memoDom.end()) return it->second;
    int df[13];
    for (int k = 0; k < N; k++) df[k] = CV[A][k] - CV[B][k];
    bool ok = true;
    for (auto &g : *GENS) {
        i128 s = 0;
        for (int k = 0; k < N; k++) s += (i128)df[k] * g.v[k];
        if (s < 0) { ok = false; break; }
    }
    memoDom[key] = ok;
    return ok;
}
static bool GLOBAL = false;  // modo global: coordenadas a (pesos), sin orden fijo
static void pesosPunto(const ll *p) {
    ll a[13], acc = 0;
    for (int i = N - 1; i >= 0; i--) { acc += p[i]; a[i] = GLOBAL ? p[i] : acc; }
    Wp[0] = 0;
    for (int X = 1; X < (1 << N); X++) { int low = __builtin_ctz(X); Wp[X] = Wp[X & (X - 1)] + a[low]; }
}

// ---------- búsqueda de pila (etiquetas de rango) ----------
struct Etapa { int j; VI cl; vector<pair<int, int>> cortes; };
static vector<Etapa> traza;
static ll nodos, limite;
static bool cortado;
static unordered_set<string> memo;
static string clave(int Q, const vector<pair<int, int>> &prev) {
    VI v; for (auto &p : prev) v.push_back(p.first);
    sort(v.begin(), v.end());
    string s; s.push_back((char)(Q & 255)); s.push_back((char)(Q >> 8));
    for (int x : v) { s.push_back((char)(x & 255)); s.push_back((char)(x >> 8)); }
    return s;
}
static bool etapa(int Q, const vector<pair<int, int>> &prev, bool hayprev);
static bool ordenar(int Q2, const VI &cl, int usados, int bajo, int k, VI &orden, vector<pair<int, int>> &cortes,
                    const vector<pair<int, int>> &prev, bool hayprev, bool ultimo, int j) {
    int d = cl.size();
    if (k == d - 1) {
        for (int i = 0; i < d; i++) if (!(usados >> i & 1)) orden.push_back(i);
        Etapa e; e.j = j;
        for (int i : orden) e.cl.push_back(cl[i]);
        e.cortes = cortes;
        traza.push_back(e);
        bool ok = ultimo ? true : etapa(Q2, cortes, true);
        if (!ok) traza.pop_back();
        orden.pop_back();
        return ok;
    }
    for (int i = 0; i < d; i++) {
        if (usados >> i & 1) continue;
        if (++nodos > limite) { cortado = true; return false; }
        int L = bajo | cl[i], U = Q2 ^ L;
        if (hayprev) {
            bool ok = false;
            for (auto &pr : prev) if (domR(L, pr.first) && domR(U, pr.second)) { ok = true; break; }
            if (!ok) continue;
        }
        orden.push_back(i); cortes.push_back({L, U});
        if (ordenar(Q2, cl, usados | 1 << i, L, k + 1, orden, cortes, prev, hayprev, ultimo, j)) return true;
        cortes.pop_back(); orden.pop_back();
        if (cortado) return false;
    }
    return false;
}
static bool etapa(int Q, const vector<pair<int, int>> &prev, bool hayprev) {
    string key;
    if (hayprev) { key = clave(Q, prev); if (memo.count(key)) return false; }
    for (int j = N - 1; j >= 0; j--) {
        if (!(Q >> j & 1)) continue;
        int Q2 = Q ^ (1 << j);
        VI cl;
        for (int H : porR[j]) if (H & Q2) cl.push_back(H & Q2);
        bool ultimo = colineal(Q2);
        VI orden; vector<pair<int, int>> cortes;
        if (ordenar(Q2, cl, 0, 0, 0, orden, cortes, prev, hayprev, ultimo, j)) return true;
        if (cortado) return false;
    }
    if (hayprev) memo.insert(key);
    return false;
}
static bool buscar(ll lim) {
    traza.clear(); memo.clear(); nodos = 0; cortado = false; limite = lim;
    vector<pair<int, int>> vacio;
    return etapa(FULL, vacio, false);
}

// ---------- fracciones de 128 bits ----------
static i128 gcd128(i128 a, i128 b) { if (a < 0) a = -a; if (b < 0) b = -b; while (b) { i128 t = a % b; a = b; b = t; } return a; }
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
static Fr operator+(Fr a, Fr b) { return Fr(a.n * b.d + b.n * a.d, a.d * b.d); }
static Fr operator-(Fr a, Fr b) { return Fr(a.n * b.d - b.n * a.d, a.d * b.d); }
static Fr operator*(Fr a, Fr b) { return Fr(a.n * b.n, a.d * b.d); }
static Fr operator/(Fr a, Fr b) { return Fr(a.n * b.d, a.d * b.n); }
static bool neg(Fr a) { return a.n < 0; }
static bool pos(Fr a) { return a.n > 0; }
static bool menor(Fr a, Fr b) { return a.n * b.d < b.n * a.d; }
static string fstr(Fr a) {
    auto s128 = [](i128 x) { string s; bool ng = x < 0; if (ng) x = -x; do { s.push_back('0' + (int)(x % 10)); x /= 10; } while (x); if (ng) s.push_back('-'); reverse(s.begin(), s.end()); return s; };
    return a.d == 1 ? s128(a.n) : s128(a.n) + "/" + s128(a.d);
}

// μ >= 0 con f - sum_j μ_j H_j >= 0 (coeficiente a coeficiente). Devuelve false si no halla.
static bool multiplicadores(const ll *f, const vector<Vec> &H, vector<Fr> &mu) {
    int m = H.size();
    mu.assign(m, Fr(0));
    bool todo = true;
    for (int k = 0; k < N; k++) if (f[k] < 0) todo = false;
    if (todo) return true;
    // Un solo h_j.
    for (int j = 0; j < m; j++) {
        Fr lo(0), hi(-1); bool hayhi = false, ok = true;
        for (int k = 0; k < N && ok; k++) {
            ll hk = H[j].v[k], fk = f[k];
            if (hk == 0) { if (fk < 0) ok = false; }
            else if (hk > 0) { Fr c(fk, hk); if (!hayhi || menor(c, hi)) { hi = c; hayhi = true; } }
            else { Fr c(fk, hk); if (menor(lo, c)) lo = c; }
        }
        if (!ok) continue;
        if (hayhi && menor(hi, lo)) continue;
        mu[j] = lo;
        return true;
    }
    // Símplex de dos fases con regla de Bland.
    desborde = false;
    int R = N, C = m + 2 * N;
    vector<vector<Fr>> T(R, vector<Fr>(C + 1, Fr(0)));
    vector<int> base(R);
    vector<char> art(C, 0), usable(C, 1);
    for (int k = 0; k < N; k++) {
        int sg = f[k] < 0 ? -1 : 1;
        for (int j = 0; j < m; j++) T[k][j] = Fr(sg * H[j].v[k]);
        T[k][m + k] = Fr(sg);
        T[k][C] = Fr(sg * f[k]);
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
    // Comprobación exacta.
    for (int k = 0; k < N; k++) {
        Fr s(f[k]);
        for (int j = 0; j < m; j++) if (mu[j].n != 0) s = s - mu[j] * Fr(H[j].v[k]);
        if (neg(s)) return false;
    }
    for (int j = 0; j < m; j++) if (neg(mu[j])) return false;
    return !desborde;
}

// ---------- doble descripción ----------
struct Celda { vector<Vec> gens; vector<uint64_t> T; int ncons; };
static bool agregar(const Celda &c, const ll *h, Celda &out) {
    int idx = c.ncons;
    if (idx >= 64) return false;
    uint64_t bit = (uint64_t)1 << idx;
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
static int hojas, profMax;
static long long hojasTope;
static string contraejemplo;

static bool hoja_si(const Celda &c, const vector<Vec> &camino, string &js) {
    GENS = const_cast<vector<Vec> *>(&c.gens);
    ll p[13];
    for (int k = 0; k < N; k++) { i128 s = 0; for (auto &g : c.gens) s += g.v[k]; p[k] = (ll)s; }
    pesosPunto(p);
    modoPunto = false; memoDom.clear();
    if (!buscar(400000)) return false;
    // Testigos fijos y multiplicadores.
    string tes = "[", mul = "[";
    for (size_t t = 1; t < traza.size(); t++) {
        const auto &prev = traza[t - 1].cortes, &cur = traza[t].cortes;
        tes += (t > 1 ? ",[" : "["); mul += (t > 1 ? ",[" : "[");
        for (size_t i = 0; i < cur.size(); i++) {
            int w = -1;
            for (size_t k = 0; k < prev.size() && w < 0; k++)
                if (domR(cur[i].first, prev[k].first) && domR(cur[i].second, prev[k].second)) w = k;
            if (w < 0) { error_ = "sin testigo"; return false; }
            tes += (i ? "," : "") + to_string(w);
            mul += (i ? ",[" : "[");
            for (int lado = 0; lado < 2; lado++) {
                ll f[13];
                if (lado == 0) forma(prev[w].first, cur[i].first, f);
                else forma(prev[w].second, cur[i].second, f);
                vector<Fr> mu;
                if (!multiplicadores(f, camino, mu)) { error_ = "sin multiplicadores"; return false; }
                mul += (lado ? ",[" : "[");
                bool pri = true;
                for (size_t j = 0; j < mu.size(); j++)
                    if (mu[j].n != 0) { mul += (pri ? "" : ",") + string("[") + to_string(j) + ",\"" + fstr(mu[j]) + "\"]"; pri = false; }
                mul += "]";
            }
            mul += "]";
        }
        tes += "]"; mul += "]";
    }
    tes += "]"; mul += "]";
    string tipo = "[";
    for (size_t t = 0; t < traza.size(); t++) {
        tipo += (t ? ",[" : "[") + to_string(inv_[traza[t].j]) + ",[";
        for (size_t i = 0; i < traza[t].cl.size(); i++) tipo += (i ? "," : "") + to_string(a_puntos(traza[t].cl[i]));
        tipo += "]]";
    }
    tipo += "]";
    js = "{\"tipo\":" + tipo + ",\"testigos\":" + tes + ",\"mult\":" + mul + "}";
    return true;
}

static bool refinar(const Celda &c, vector<Vec> &camino, int prof, string &js) {
    if (hoja_si(c, camino, js)) {
        hojas++; profMax = max(profMax, prof);
        if (GLOBAL && hojas % 1000 == 0) { fprintf(stderr, "hojas %d profundidad %d\n", hojas, prof); fflush(stderr); }
        return true;
    }
    if (!error_.empty()) return false;
    if (prof >= 45 || hojas > hojasTope) { error_ = "profundidad u hojas"; return false; }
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
    // Forma más violada.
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
            if (mejorPeor < 0 && (!hay || mejorPeor < peorTot)) {
                hay = true; peorTot = mejorPeor;
                if (mf <= mg) memcpy(hbest, hf, sizeof hf); else memcpy(hbest, hg, sizeof hg);
            }
        }
    }
    if (!hay) { error_ = "sin forma violada"; return false; }
    Celda c1, c2;
    ll hm[13];
    for (int k = 0; k < N; k++) hm[k] = -hbest[k];
    if (!agregar(c, hbest, c1) || !agregar(c, hm, c2)) { error_ = "doble descripcion"; return false; }
    Vec vh, vm;
    memcpy(vh.v, hbest, sizeof hbest); memcpy(vm.v, hm, sizeof hm);
    string j1, j2;
    camino.push_back(vh);
    bool ok1 = refinar(c1, camino, prof + 1, j1);
    camino.pop_back();
    if (!ok1) return false;
    camino.push_back(vm);
    bool ok2 = refinar(c2, camino, prof + 1, j2);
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
    GLOBAL = getenv("GLOBAL") != nullptr;
    for (int X = 0; X < (1 << N); X++) {
        int c = 0;
        for (int k = 0; k < N; k++) { c += X >> k & 1; CV[X][k] = (signed char)(GLOBAL ? (X >> k & 1) : c); }
    }
    generar(N);
    FILE *fo = fopen(argv[2], "w");
    FILE *fi = fopen(argv[3], "r");
    if (!fo || !fi) { fprintf(stderr, "archivos\n"); return 1; }
    char linea[512];
    long long casos = 0, con = 0, sin = 0, hojasTot = 0, linea_i = -1;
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
        for (int i = 0; i < N; i++) { rk[s[i]] = i; inv_[i] = s[i]; }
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
        error_.clear(); contraejemplo.clear(); hojas = 0; profMax = 0;
        bool ok = refinar(c0, camino, 0, js);
        string os;
        for (int i = 0; i < N; i++) os += (i ? " " : "") + to_string(s[i]);
        if (ok) {
            con++; hojasTot += hojas;
            string oj = "[";
            for (int i = 0; i < N; i++) oj += (i ? "," : "") + to_string(s[i]);
            oj += "]";
            fprintf(fo, "{\"N\":%d,\"orden\":%s,\"arbol\":%s}\n", N, oj.c_str(), js.c_str());
            printf("orden %s hojas %d profundidad %d\n", os.c_str(), hojas, profMax);
        } else {
            sin++;
            printf("SIN CERTIFICADO orden %s: %s %s\n", os.c_str(), error_.c_str(), contraejemplo.c_str());
        }
        fflush(stdout); fflush(fo);
    }
    fclose(fo);
    double seg = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    printf("N %d casos %lld con_certificado %lld sin_certificado %lld hojas %lld seg %.1f\n", N, casos, con, sin, hojasTot, seg);
    return 0;
}
