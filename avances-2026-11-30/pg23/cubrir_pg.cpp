// Fase 2a en PG(2,3) menos puntos: un tipo anidado en todo el cono de un orden (Lema E de RESULTADO.md).
//
// Marco. Orden s (s[i] = punto de rango i; rango 0 = más pesado). Coordenadas d >= 0.
// Para un conjunto X: a(X) = sum_k d_k c_k(X), con c_k(X) = |X ∩ {s_0, ..., s_k}|.
// Un corte nuevo (L', U') con testigos (L_w, U_w) da formas f_w = c(L_w) - c(L') y g_w = c(U_w) - c(U').
// El corte está cubierto si para todo d >= 0 algún testigo cumple f_w(d) >= 0 y g_w(d) >= 0.
// Certificado: para cada selección σ (f o g por testigo), enteros λ >= 0 no todos nulos
// con sum_w λ_w φ_{w,σ(w)} >= 0 en cada coeficiente. Un testigo con f_w, g_w >= 0 es dominancia.
// Testigos: todos los cortes de la etapa anterior.
//
// Entrada: archivos de fallas de buscar_pg (líneas "N n orden s_0 ... s_{N-1} ...").
// Salida (una línea por orden):
//   orden s_0..s_{N-1} tipo K [j d c_1..c_d]xK cert [por etapa t >= 1, por corte: D w | C r λ...]
//   SIN orden s_0..s_{N-1} exhaustiva|cortada nodos X
// En C, las 2^r selecciones van en orden σ = 0..2^r - 1 (bit w de σ = 1: forma g del testigo w).
// Uso: ./cubrir_pg N salida limite_nodos archivo_fallas...
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
typedef vector<int> VI;
typedef long long ll;

static int N, FULL;
static uint64_t PC[1 << 13], GUARDA;
static inline bool dom(int B, int A) {
    return (((PC[A] | GUARDA) - PC[B]) & GUARDA) == GUARDA && __builtin_popcount(B) <= __builtin_popcount(A);
}
static signed char CV[1 << 13][13];  // CV[X][k] = c_k(X) en etiquetas de rango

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
            int k = 0;
            for (int H : rectas) if ((H >> a & 1) && (H >> b & 1)) { lineaP[a][b] = H; k++; }
            if (k != 1) { fprintf(stderr, "no es espacio lineal\n"); exit(1); }
        }
}

// ---------- muestras para descartar rápido ----------
static const int NMUE = 40;
static int WM[NMUE][1 << 13];  // peso de cada conjunto (etiquetas de rango) en la muestra
static void preparar_muestras() {
    unsigned long long x = 88172645463325252ULL;
    for (int s = 0; s < NMUE; s++) {
        int d[13];
        for (int k = 0; k < N; k++) {
            if (s < N) d[k] = (k == s);
            else if (s == N) d[k] = 1;
            else { x ^= x << 13; x ^= x >> 7; x ^= x << 17; d[k] = (int)(x % 5); }
        }
        int a[13], acc = 0;
        for (int i = N - 1; i >= 0; i--) { acc += d[i]; a[i] = acc; }
        for (int X = 0; X < (1 << N); X++) {
            int w = 0;
            for (int i = 0; i < N; i++) if (X >> i & 1) w += a[i];
            WM[s][X] = w;
        }
    }
}

// ---------- λ para una selección ----------
// phi: r formas de largo N. Busca enteros λ >= 0, no todos nulos, con sum λ_i phi_i >= 0.
static bool lambda_sel(int r, const int phi[3][13], ll lam[3]) {
    for (int i = 0; i < r; i++) {
        bool ok = true;
        for (int k = 0; k < N && ok; k++) if (phi[i][k] < 0) ok = false;
        if (ok) { for (int q = 0; q < r; q++) lam[q] = (q == i); return true; }
    }
    if (r == 1) return false;
    if (r == 2) {
        // λ = (1 - t, t), t en [0,1]: phi0 + t (phi1 - phi0) >= 0.
        ll lp = 0, lq = 1, hp = 1, hq = 1;  // lo = lp/lq, hi = hp/hq
        for (int k = 0; k < N; k++) {
            ll a0 = phi[0][k], dlt = phi[1][k] - phi[0][k];
            if (dlt == 0) { if (a0 < 0) return false; continue; }
            if (dlt > 0) {  // t >= -a0/dlt
                ll p = -a0, q = dlt;
                if (p * lq > lp * q) { lp = p; lq = q; }
            } else {  // t <= a0/(-dlt)
                ll p = a0, q = -dlt;
                if (p * hq < hp * q) { hp = p; hq = q; }
            }
        }
        if (lp * hq > hp * lq) return false;
        if (lp < 0) { lp = 0; lq = 1; }
        lam[0] = lq - lp; lam[1] = lp;
        return true;
    }
    // r == 3: vértices de {λ >= 0, sum λ = 1, Φλ >= 0}.
    int R[16][3], nr = 0;
    for (int i = 0; i < 3; i++) { for (int q = 0; q < 3; q++) R[nr][q] = (q == i); nr++; }
    for (int k = 0; k < N; k++) { for (int q = 0; q < 3; q++) R[nr][q] = phi[q][k]; nr++; }
    for (int u = 0; u < nr; u++)
        for (int v = u + 1; v < nr; v++) {
            ll c0 = (ll)R[u][1] * R[v][2] - (ll)R[u][2] * R[v][1];
            ll c1 = -((ll)R[u][0] * R[v][2] - (ll)R[u][2] * R[v][0]);
            ll c2 = (ll)R[u][0] * R[v][1] - (ll)R[u][1] * R[v][0];
            ll D = c0 + c1 + c2;
            if (D == 0) continue;
            if (D < 0) { c0 = -c0; c1 = -c1; c2 = -c2; }
            if (c0 < 0 || c1 < 0 || c2 < 0) continue;
            bool ok = true;
            for (int k = 0; k < N && ok; k++) if (c0 * phi[0][k] + c1 * phi[1][k] + c2 * phi[2][k] < 0) ok = false;
            if (ok) { lam[0] = c0; lam[1] = c1; lam[2] = c2; return true; }
        }
    return false;
}

// ---------- cobertura de un corte ----------
struct CertCorte { int dom_w; int r; vector<ll> lam; };
static bool cubre(int Lp, int Up, const int *pL, const int *pU, int r, CertCorte *cc) {
    for (int w = 0; w < r; w++)
        if (dom(Lp, pL[w]) && dom(Up, pU[w])) { if (cc) { cc->dom_w = w; cc->r = r; } return true; }
    for (int s = 0; s < NMUE; s++) {
        bool alguno = false;
        for (int w = 0; w < r && !alguno; w++)
            if (WM[s][pL[w]] >= WM[s][Lp] && WM[s][pU[w]] >= WM[s][Up]) alguno = true;
        if (!alguno) return false;
    }
    if (r > 3) { fprintf(stderr, "r > 3\n"); exit(1); }
    int F[3][13], G[3][13];
    for (int w = 0; w < r; w++)
        for (int k = 0; k < N; k++) {
            F[w][k] = CV[pL[w]][k] - CV[Lp][k];
            G[w][k] = CV[pU[w]][k] - CV[Up][k];
        }
    if (cc) { cc->dom_w = -1; cc->r = r; cc->lam.clear(); }
    for (int sg = 0; sg < (1 << r); sg++) {
        int phi[3][13];
        for (int w = 0; w < r; w++) memcpy(phi[w], (sg >> w & 1) ? G[w] : F[w], sizeof(int) * 13);
        ll lam[3];
        if (!lambda_sel(r, phi, lam)) return false;
        if (cc) for (int w = 0; w < r; w++) cc->lam.push_back(lam[w]);
    }
    return true;
}

// ---------- orden actual ----------
static int rk[16], inv_[16];
static int tlo[128], thi[128];
static inline int mapear(int X) { return tlo[X & 127] | thi[X >> 7]; }

struct Etapa { int j; VI cl; };
struct Tipo { vector<Etapa> et; VI Q2; vector<VI> cortes; };
static void preparar(Tipo &T) {
    int Q = FULL;
    T.Q2.clear(); T.cortes.clear();
    for (auto &e : T.et) {
        int Q2 = Q ^ (1 << e.j);
        VI c; int L = 0;
        for (size_t i = 0; i + 1 < e.cl.size(); i++) { L |= e.cl[i]; c.push_back(L); }
        T.Q2.push_back(Q2); T.cortes.push_back(c);
        Q = Q2;
    }
}
// Prueba un tipo (etiquetas de punto) en el orden actual. Con cert != null guarda los certificados.
static bool probar(const Tipo &T, vector<CertCorte> *cert) {
    int pL[16], pU[16], np = 0, cL[16], cU[16];
    for (size_t s = 0; s < T.et.size(); s++) {
        int Q2r = mapear(T.Q2[s]);
        int nc = 0;
        for (int L0 : T.cortes[s]) {
            int L = mapear(L0), U = Q2r ^ L;
            if (s > 0) {
                CertCorte cc;
                if (!cubre(L, U, pL, pU, np, cert ? &cc : nullptr)) return false;
                if (cert) cert->push_back(cc);
            }
            cL[nc] = L; cU[nc] = U; nc++;
        }
        memcpy(pL, cL, sizeof(int) * nc); memcpy(pU, cU, sizeof(int) * nc); np = nc;
    }
    return true;
}

// ---------- búsqueda en etiquetas de rango ----------
static int lineaR[16][16];
static VI porR[16];
static inline bool colineal(int Q) {
    if (__builtin_popcount(Q) <= 2) return true;
    int p = __builtin_ctz(Q); int Q1 = Q & (Q - 1); int q = __builtin_ctz(Q1);
    return (Q & ~lineaR[p][q]) == 0;
}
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
        traza.push_back(e);
        bool ok = ultimo ? true : etapa(Q2, cortes, true);
        if (!ok) traza.pop_back();
        orden.pop_back();
        return ok;
    }
    int pL[16], pU[16], np = 0;
    if (hayprev) for (auto &pr : prev) { pL[np] = pr.first; pU[np] = pr.second; np++; }
    for (int i = 0; i < d; i++) {
        if (usados >> i & 1) continue;
        if (++nodos > limite) { cortado = true; return false; }
        int L = bajo | cl[i], U = Q2 ^ L;
        if (hayprev && !cubre(L, U, pL, pU, np, nullptr)) continue;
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

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "uso: N salida limite archivos...\n"); return 1; }
    N = atoi(argv[1]);
    string salida = argv[2];
    limite = atoll(argv[3]);
    FULL = (1 << N) - 1;
    GUARDA = 0;
    for (int k = 0; k + 1 < N; k++) GUARDA |= (uint64_t)16 << (5 * k);
    for (int X = 0; X < (1 << N); X++) {
        uint64_t v = 0; int c = 0;
        for (int k = 0; k < N; k++) {
            c += X >> k & 1;
            CV[X][k] = (signed char)c;
            if (k + 1 < N) v |= (uint64_t)c << (5 * k);
        }
        PC[X] = v;
    }
    generar(N);
    preparar_muestras();
    FILE *fo = fopen(salida.c_str(), "w");
    vector<Tipo> tipos;
    VI cache;
    const size_t CACHE = 256;
    ll casos = 0, con = 0, sin = 0, cort = 0, busq = 0, nodosTot = 0;
    auto t0 = chrono::steady_clock::now();
    for (int ai = 4; ai < argc; ai++) {
        FILE *fi = fopen(argv[ai], "r");
        if (!fi) { fprintf(stderr, "no abre %s\n", argv[ai]); return 1; }
        char linea[512];
        while (fgets(linea, sizeof linea, fi)) {
            int n0, s[16];
            char *p = linea;
            if (sscanf(p, "N %d orden", &n0) != 1 || n0 != N) continue;
            p = strstr(p, "orden") + 5;
            for (int i = 0; i < N; i++) s[i] = (int)strtol(p, &p, 10);
            casos++;
            for (int i = 0; i < N; i++) { rk[s[i]] = i; inv_[i] = s[i]; }
            for (int x = 0; x < 128; x++) {
                int a = 0, b = 0;
                for (int bt = 0; bt < 7; bt++) {
                    if ((x >> bt & 1) && bt < N) a |= 1 << rk[bt];
                    if ((x >> bt & 1) && bt + 7 < N) b |= 1 << rk[bt + 7];
                }
                tlo[x] = a; thi[x] = b;
            }
            int elegido = -1;
            for (size_t ci = 0; ci < cache.size(); ci++)
                if (probar(tipos[cache[ci]], nullptr)) {
                    elegido = cache[ci];
                    cache.erase(cache.begin() + ci);
                    cache.insert(cache.begin(), elegido);
                    break;
                }
            if (elegido < 0) {
                busq++;
                for (int a = 0; a < N; a++) porR[a].clear();
                for (int H : rectas) {
                    int G = mapear(H);
                    for (int q = 0; q < N; q++) if (G >> q & 1) porR[q].push_back(G);
                }
                for (int a = 0; a < N; a++)
                    for (int b = 0; b < N; b++) lineaR[a][b] = a == b ? 0 : mapear(lineaP[inv_[a]][inv_[b]]);
                traza.clear(); memo.clear(); nodos = 0; cortado = false;
                vector<pair<int, int>> vacio;
                bool ok = etapa(FULL, vacio, false);
                nodosTot += nodos;
                if (ok) {
                    Tipo T;
                    for (auto &e : traza) {
                        Etapa o; o.j = inv_[e.j];
                        for (int c : e.cl) {
                            int X = 0;
                            for (int q = 0; q < N; q++) if (c >> q & 1) X |= 1 << inv_[q];
                            o.cl.push_back(X);
                        }
                        T.et.push_back(o);
                    }
                    preparar(T);
                    tipos.push_back(T);
                    elegido = tipos.size() - 1;
                    cache.insert(cache.begin(), elegido);
                    if (cache.size() > CACHE) cache.pop_back();
                } else {
                    if (cortado) cort++; else sin++;
                    fprintf(fo, "SIN orden");
                    for (int i = 0; i < N; i++) fprintf(fo, " %d", s[i]);
                    fprintf(fo, " %s nodos %lld\n", cortado ? "cortada" : "exhaustiva", nodos);
                    continue;
                }
            }
            vector<CertCorte> cert;
            const Tipo &T = tipos[elegido];
            if (!probar(T, &cert)) { fprintf(stderr, "tipo invalido\n"); return 1; }
            con++;
            fprintf(fo, "orden");
            for (int i = 0; i < N; i++) fprintf(fo, " %d", s[i]);
            fprintf(fo, " tipo %zu", T.et.size());
            for (auto &e : T.et) {
                fprintf(fo, " %d %zu", e.j, e.cl.size());
                for (int c : e.cl) fprintf(fo, " %d", c);
            }
            fprintf(fo, " cert");
            for (auto &cc : cert) {
                if (cc.dom_w >= 0) fprintf(fo, " D %d", cc.dom_w);
                else {
                    fprintf(fo, " C %d", cc.r);
                    for (ll x : cc.lam) fprintf(fo, " %lld", x);
                }
            }
            fprintf(fo, "\n");
        }
        fclose(fi);
    }
    fclose(fo);
    double seg = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    printf("N %d casos %lld con_tipo %lld sin_tipo %lld cortadas %lld busquedas %lld tipos %zu nodos %lld seg %.1f\n",
           N, casos, con, sin, cort, busq, tipos.size(), nodosTot, seg);
    return 0;
}
