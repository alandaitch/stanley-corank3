// Búsqueda de contraejemplos a la Conjetura A en pesos concretos (evidencia, no prueba).
// Para cada orden de la entrada toma k vectores d >= 0 al azar, con muchos ceros (empates).
// Pesos: a(s_i) = d_i + ... + d_{N-1}, con d_{N-1} >= 1.
// Busca una pila anidada en esos pesos (Lema 4 en a), sin dominancia: todos los centros,
// todos los órdenes de clases y cualquier testigo. Si la búsqueda exhaustiva falla, imprime CONTRAEJEMPLO.
// Entrada: líneas con "orden s_0 .. s_{N-1}" (por ejemplo sin_todos.txt de la fase 2a).
// Uso: ./cazar_pg N k semilla entrada [desde] [paso] [modo]
// modo 0: d_k en {0,1,2,...,6} con 40 % de ceros. modo 1: d_k en {0..40} con 50 % de ceros (pesos dispersos).
#include <algorithm>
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

// Etiquetas de punto. W[X] = peso del conjunto X.
static ll W[1 << 13];
static VI porP[16];
static inline bool colineal(int Q) {
    if (__builtin_popcount(Q) <= 2) return true;
    int p = __builtin_ctz(Q); int Q1 = Q & (Q - 1); int q = __builtin_ctz(Q1);
    return (Q & ~lineaP[p][q]) == 0;
}
static ll a_[16];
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
// Ventana del Lema 4: a(L') <= a(L) y a(U') <= a(U).
static bool ordenar(int Q2, const VI &cl, int usados, int bajo, int k, vector<pair<int, int>> &cortes,
                    const vector<pair<int, int>> &prev, bool hayprev, bool ultimo) {
    int d = cl.size();
    if (k == d - 1) return ultimo ? true : etapa(Q2, cortes, true);
    for (int i = 0; i < d; i++) {
        if (usados >> i & 1) continue;
        if (++nodos > limite) { cortado = true; return false; }
        int L = bajo | cl[i], U = Q2 ^ L;
        if (hayprev) {
            bool ok = false;
            for (auto &pr : prev) if (W[L] <= W[pr.first] && W[U] <= W[pr.second]) { ok = true; break; }
            if (!ok) continue;
        }
        cortes.push_back({L, U});
        if (ordenar(Q2, cl, usados | 1 << i, L, k + 1, cortes, prev, hayprev, ultimo)) return true;
        cortes.pop_back();
        if (cortado) return false;
    }
    return false;
}
static bool etapa(int Q, const vector<pair<int, int>> &prev, bool hayprev) {
    string key;
    if (hayprev) { key = clave(Q, prev); if (memo.count(key)) return false; }
    // Centros de más liviano a más pesado.
    VI cen;
    for (int j = 0; j < N; j++) if (Q >> j & 1) cen.push_back(j);
    sort(cen.begin(), cen.end(), [](int x, int y) { return a_[x] < a_[y] || (a_[x] == a_[y] && x < y); });
    for (int j : cen) {
        int Q2 = Q ^ (1 << j);
        VI cl;
        for (int H : porP[j]) if (H & Q2) cl.push_back(H & Q2);
        bool ultimo = colineal(Q2);
        vector<pair<int, int>> cortes;
        if (ordenar(Q2, cl, 0, 0, 0, cortes, prev, hayprev, ultimo)) return true;
        if (cortado) return false;
    }
    if (hayprev) memo.insert(key);
    return false;
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "uso: N k semilla entrada [desde] [paso]\n"); return 1; }
    N = atoi(argv[1]); int K = atoi(argv[2]);
    unsigned long long x = strtoull(argv[3], 0, 10) * 2654435761ULL + 88172645463325252ULL;
    int desde = argc > 5 ? atoi(argv[5]) : 0, paso = argc > 6 ? atoi(argv[6]) : 1;
    int modo = argc > 7 ? atoi(argv[7]) : 0;
    FULL = (1 << N) - 1;
    generar(N);
    for (int p = 0; p < N; p++) for (int H : rectas) if (H >> p & 1) porP[p].push_back(H);
    FILE *fi = fopen(argv[4], "r");
    if (!fi) return 1;
    char linea[512];
    ll li = -1, pruebas = 0, halladas = 0, cortadas = 0, contra = 0, nodosMax = 0;
    while (fgets(linea, sizeof linea, fi)) {
        char *p = strstr(linea, "orden");
        if (!p) continue;
        li++;
        if (li % paso != desde) continue;
        p += 5;
        int s[16];
        for (int i = 0; i < N; i++) s[i] = (int)strtol(p, &p, 10);
        for (int rep = 0; rep < K; rep++) {
            int d[16];
            for (int k = 0; k < N; k++) {
                x ^= x << 13; x ^= x >> 7; x ^= x << 17;
                int r = (int)(x % 10);
                if (modo == 0) d[k] = r < 4 ? 0 : (r < 7 ? 1 : (r < 9 ? 2 : 1 + (int)((x >> 20) % 6)));
                else d[k] = r < 5 ? 0 : 1 + (int)((x >> 20) % 40);
            }
            if (d[N - 1] == 0) d[N - 1] = 1;
            ll acc = 0;
            for (int i = N - 1; i >= 0; i--) { acc += d[i]; a_[s[i]] = acc; }
            W[0] = 0;
            for (int X = 1; X <= FULL; X++) { int low = __builtin_ctz(X); W[X] = W[X & (X - 1)] + a_[low]; }
            memo.clear(); nodos = 0; cortado = false; limite = 200000000LL;
            vector<pair<int, int>> vacio;
            bool ok = etapa(FULL, vacio, false);
            pruebas++;
            nodosMax = max(nodosMax, nodos);
            if (ok) halladas++;
            else if (cortado) { cortadas++; printf("CORTADA pesos"); for (int i = 0; i < N; i++) printf(" %lld", a_[i]); printf("\n"); }
            else { contra++; printf("CONTRAEJEMPLO pesos"); for (int i = 0; i < N; i++) printf(" %lld", a_[i]); printf("\n"); }
        }
    }
    printf("N %d pruebas %lld con_pila %lld cortadas %lld contraejemplos %lld nodos_max %lld\n", N, pruebas, halladas, cortadas, contra, nodosMax);
    return 0;
}
