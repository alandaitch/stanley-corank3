// Fase 1 en PG(2,3) menos puntos: tipos de pila anidados por dominancia.
// Generaliza diez-clases/buscar_diez.cpp a N = 11, 12 y 13 puntos.
//
// Geometría. Puntos de PG(2,3) con primera coordenada no nula igual a 1.
// Numeración: orden lexicográfico de las ternas, desde 0 (la de CONO_PG13.md).
// Rectas: núcleos de las formas lineales. N = 13: plano completo.
// N = 12: quita el punto 12. N = 11: quita los puntos 11 y 12.
//
// Órbitas. Calcula Aut por vuelta atrás (conserva ternas colineales).
// Representante: el orden menor de su órbita en orden lexicográfico.
// Enumera los representantes con una cadena de estabilizadores sobre prefijos.
// Un prefijo canónico p admite x si x es el menor de su órbita bajo el estabilizador de p.
//
// Tipo. Para cada representante busca un tipo anidado por dominancia (RESULTADO.md raíz, §5).
// Prueba primero los tipos usados hace poco. Después busca en profundidad con memoria de fallas.
//
// Salida:
//   salida.tipos   tabla de tipos (etiquetas de punto)
//   salida.idx     por representante: N bytes del orden más un uint32 (índice de tipo o 0xFFFFFFFF)
//   salida.fallas  representantes sin tipo (búsqueda exhaustiva o cortada)
// Partes: reparte los prefijos canónicos de largo kp en ronda.
// Uso: ./buscar_pg N partes parte salida [limite_nodos] [kp]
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

static int N, FULL;
static const uint32_t SIN_TIPO = 0xFFFFFFFFu;

// ---------- dominancia en etiquetas de rango (bit i = rango i; 0 = más pesado) ----------
// PC[X] guarda c_k(X) en campos de 5 bits para k = 0..N-2. El campo N-1 es el cardinal.
static uint64_t PC[1 << 13], GUARDA;
static inline bool dom(int B, int A) {
    return (((PC[A] | GUARDA) - PC[B]) & GUARDA) == GUARDA && __builtin_popcount(B) <= __builtin_popcount(A);
}

// ---------- geometría (etiquetas de punto) ----------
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

// ---------- orden actual ----------
static int rk[16], inv_[16];
static int tlo[128], thi[128];
static inline int mapear(int X) { return tlo[X & 127] | thi[X >> 7]; }

// ---------- tipos ----------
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
static bool probar(const Tipo &T) {
    int pL[16], pU[16], np = 0, cL[16], cU[16];
    for (size_t s = 0; s < T.et.size(); s++) {
        int Q2r = mapear(T.Q2[s]);
        int nc = 0;
        for (int L0 : T.cortes[s]) {
            int L = mapear(L0), U = Q2r ^ L;
            if (s > 0) {
                bool ok = false;
                for (int k = 0; k < np; k++) if (dom(L, pL[k]) && dom(U, pU[k])) { ok = true; break; }
                if (!ok) return false;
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
static long long nodos, limite;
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
    for (int i = 0; i < d; i++) {
        if (usados >> i & 1) continue;
        if (++nodos > limite) { cortado = true; return false; }
        int L = bajo | cl[i], U = Q2 ^ L;
        if (hayprev) {
            bool ok = false;
            for (auto &pr : prev) if (dom(L, pr.first) && dom(U, pr.second)) { ok = true; break; }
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
    for (int j = N - 1; j >= 0; j--) {  // centros de más liviano a más pesado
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

// ---------- automorfismos por vuelta atrás ----------
static vector<VI> aut;
static int g_[16], usadoA;
static void autRec(int x) {
    if (x == N) { aut.push_back(VI(g_, g_ + N)); return; }
    for (int y = 0; y < N; y++) {
        if (usadoA >> y & 1) continue;
        bool ok = true;
        for (int a = 0; a < x && ok; a++)
            for (int b = a + 1; b < x && ok; b++) {
                bool c1 = lineaP[a][b] >> x & 1;
                bool c2 = lineaP[g_[a]][g_[b]] >> y & 1;
                if (c1 != c2) ok = false;
            }
        if (!ok) continue;
        g_[x] = y; usadoA |= 1 << y;
        autRec(x + 1);
        usadoA &= ~(1 << y);
    }
}

// ---------- estado global de la corrida ----------
static int partes, parte, kp;
static long long contPref = 0;
static FILE *fo, *fb, *ff;
static vector<Tipo> tipos;
static VI cache;
static const size_t CACHE = 128;
static long long reps = 0, busq = 0, fallas = 0, cort = 0, nodosTot = 0;
static int s_[16];

static void procesar() {
    reps++;
    for (int i = 0; i < N; i++) { rk[s_[i]] = i; inv_[i] = s_[i]; }
    for (int x = 0; x < 128; x++) {
        int a = 0, b = 0;
        for (int bt = 0; bt < 7; bt++) {
            if ((x >> bt & 1) && bt < N) a |= 1 << rk[bt];
            if ((x >> bt & 1) && bt + 7 < N) b |= 1 << rk[bt + 7];
        }
        tlo[x] = a; thi[x] = b;
    }
    int elegido = -1;
    for (size_t ci = 0; ci < cache.size(); ci++) {
        if (probar(tipos[cache[ci]])) {
            elegido = cache[ci];
            cache.erase(cache.begin() + ci);
            cache.insert(cache.begin(), elegido);
            break;
        }
    }
    if (elegido < 0) {
        busq++;
        for (int a = 0; a < N; a++) porR[a].clear();
        for (int H : rectas) {
            int G = mapear(H);
            for (int p = 0; p < N; p++) if (G >> p & 1) porR[p].push_back(G);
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
            if (!probar(T)) { fprintf(stderr, "tipo invalido\n"); exit(1); }
            tipos.push_back(T);
            elegido = tipos.size() - 1;
            cache.insert(cache.begin(), elegido);
            if (cache.size() > CACHE) cache.pop_back();
        } else {
            if (cortado) cort++; else fallas++;
            fprintf(ff, "N %d orden", N);
            for (int i = 0; i < N; i++) fprintf(ff, " %d", s_[i]);
            fprintf(ff, " %s nodos %lld\n", cortado ? "cortada" : "exhaustiva", nodos);
            fflush(ff);
        }
    }
    unsigned char buf[20];
    for (int i = 0; i < N; i++) buf[i] = (unsigned char)s_[i];
    uint32_t v = elegido < 0 ? SIN_TIPO : (uint32_t)elegido;
    memcpy(buf + N, &v, 4);
    fwrite(buf, 1, N + 4, fb);
}

static void dfs(int k, const VI &stab, int usados) {
    if (k == kp) {
        long long c = contPref++;
        if (c % partes != parte) return;
    }
    if (k == N) { procesar(); return; }
    for (int x = 0; x < N; x++) {
        if (usados >> x & 1) continue;
        bool ok = true;
        for (int g : stab) if (aut[g][x] < x) { ok = false; break; }
        if (!ok) continue;
        VI ns;
        for (int g : stab) if (aut[g][x] == x) ns.push_back(g);
        s_[k] = x;
        dfs(k + 1, ns, usados | 1 << x);
    }
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "uso: N partes parte salida [limite] [kp]\n"); return 1; }
    N = atoi(argv[1]); partes = atoi(argv[2]); parte = atoi(argv[3]);
    string salida = argv[4];
    limite = argc > 5 ? atoll(argv[5]) : 200000000LL;
    kp = argc > 6 ? atoi(argv[6]) : 5;
    if (N < 11 || N > 13) { fprintf(stderr, "N fuera de rango\n"); return 1; }
    FULL = (1 << N) - 1;
    GUARDA = 0;
    for (int k = 0; k + 1 < N; k++) GUARDA |= (uint64_t)16 << (5 * k);
    for (int X = 0; X < (1 << N); X++) {
        uint64_t v = 0; int c = 0;
        for (int k = 0; k + 1 < N; k++) { c += X >> k & 1; v |= (uint64_t)c << (5 * k); }
        PC[X] = v;
    }
    generar(N);
    aut.clear(); usadoA = 0; autRec(0);
    long long fact = 1;
    for (int i = 2; i <= N; i++) fact *= i;
    fprintf(stderr, "N %d rectas %zu aut %zu orbitas esperadas %lld\n", N, rectas.size(), aut.size(), fact / (long long)aut.size());
    fo = fopen((salida + ".tipos").c_str(), "w");
    fb = fopen((salida + ".idx").c_str(), "wb");
    ff = fopen((salida + ".fallas").c_str(), "w");
    auto t0 = chrono::steady_clock::now();
    VI todo(aut.size());
    for (size_t i = 0; i < aut.size(); i++) todo[i] = i;
    dfs(0, todo, 0);
    fprintf(fo, "N %d aut %zu reps %lld tipos %zu\n", N, aut.size(), reps, tipos.size());
    for (auto &T : tipos) {
        fprintf(fo, "%zu", T.et.size());
        for (auto &e : T.et) {
            fprintf(fo, " %d %zu", e.j, e.cl.size());
            for (int c : e.cl) fprintf(fo, " %d", c);
        }
        fprintf(fo, "\n");
    }
    fclose(fo); fclose(fb); fclose(ff);
    double seg = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
    printf("N %d parte %d/%d kp %d aut %zu prefijos %lld representantes %lld tipos %zu busquedas %lld fallas %lld cortadas %lld nodos %lld seg %.1f\n",
           N, parte, partes, kp, aut.size(), contPref, reps, tipos.size(), busq, fallas, cort, nodosTot, seg);
    return 0;
}
