// Buscador de tipos de pila anidados por dominancia, diez puntos.
// Entrada: catalogo_10.txt (formato de revision/continuacion/nueve-completo: "aut k rectas_largas...").
// Recorre cada espacio con recta mayor entre rmin y rmax.
// Recorre los órdenes totales salvo automorfismo. Representante: el menor de su órbita en orden lexicográfico.
// Para cada representante busca un tipo anidado por dominancia (RESULTADO.md raíz, sección 5).
// Salida compatible con verificar.cpp de la revisión (índices de 32 bits):
//   salida.tipos  tabla de tipos por espacio
//   salida.idx    índice de tipo por representante (0xFFFFFFFF = sin tipo)
//   salida.fallas representantes sin tipo: falla exhaustiva de la Conjetura B o búsqueda cortada
// Uso: ./buscar_diez partes parte salida rmin rmax [limite_nodos]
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
static const int m = 10, NS = 1 << 10, FULL = NS - 1;
static const uint32_t SIN_TIPO = 0xFFFFFFFFu;
static unsigned char DOM[NS * NS];  // DOM[B*NS+A] = 1 si B está dominado por A (bit i = rango i; 0 = más pesado)
static inline bool dom(int B, int A) { return DOM[B * NS + A]; }

// ---------- espacio actual (etiquetas de punto) ----------
static int lineaP[m][m];  // recta por dos puntos
static VI rectas;         // todas las rectas

// ---------- orden actual ----------
static int rk[m], inv_[m];
static int tlo[32], thi[32];
static inline int mapear(int X) { return tlo[X & 31] | thi[X >> 5]; }

// ---------- tipos ----------
struct Etapa { int j; VI cl; };
struct Tipo {
    vector<Etapa> et;
    vector<int> Q2;          // resto tras borrar el centro de cada etapa
    vector<VI> cortes;       // cortes L de cada etapa (etiquetas de punto)
};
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
        const VI &c = T.cortes[s];
        int nc = 0;
        for (int L0 : c) {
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
static int lineaR[m][m];
static VI porR[m];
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
    for (int j = m - 1; j >= 0; j--) {  // centros de más liviano a más pesado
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
static int g_[m], usadoA;
static void autRec(int x) {
    if (x == m) { aut.push_back(VI(g_, g_ + m)); return; }
    for (int y = 0; y < m; y++) {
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

static long long rangoPerm(const int *s) {
    long long r = 0;
    for (int i = 0; i < m; i++) {
        int c = 0;
        for (int k = i + 1; k < m; k++) if (s[k] < s[i]) c++;
        r = r * (m - i) + c;
    }
    return r;
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "uso: partes parte salida rmin rmax [limite]\n"); return 1; }
    int partes = atoi(argv[1]), parte = atoi(argv[2]);
    string salida = argv[3];
    int rmin = atoi(argv[4]), rmax = atoi(argv[5]);
    limite = argc > 6 ? atoll(argv[6]) : 20000000LL;
    for (int B = 0; B < NS; B++)
        for (int A = 0; A < NS; A++) {
            int cb = 0, ca = 0, ok = 1;
            for (int k = 0; k < m; k++) { cb += B >> k & 1; ca += A >> k & 1; if (cb > ca) { ok = 0; break; } }
            DOM[B * NS + A] = ok;
        }
    FILE *f = fopen("catalogo_10.txt", "r");
    if (!f) { fprintf(stderr, "falta catalogo_10.txt\n"); return 1; }
    FILE *fo = fopen((salida + ".tipos").c_str(), "w");
    FILE *fb = fopen((salida + ".idx").c_str(), "wb");
    FILE *ff = fopen((salida + ".fallas").c_str(), "w");
    const long long F = 3628800;
    vector<unsigned char> marca(F);
    long long autf, k;
    int idx = -1;
    long long totReps = 0, totBusq = 0, totFallas = 0, totCort = 0, totTipos = 0, espacios = 0;
    while (fscanf(f, "%lld %lld", &autf, &k) == 2) {
        VI larg(k);
        for (int i = 0; i < k; i++) if (fscanf(f, "%d", &larg[i]) != 1) return 1;
        if (k == 1 && larg[0] == FULL) continue;  // rango 2
        idx++;
        if (idx % partes != parte) continue;
        int mayor = 2;
        for (int H : larg) mayor = max(mayor, __builtin_popcount(H));
        if (mayor < rmin || mayor > rmax) continue;
        auto t0 = chrono::steady_clock::now();
        espacios++;
        rectas = larg;
        for (int a = 0; a < m; a++)
            for (int b = a + 1; b < m; b++) {
                bool c = false;
                for (int H : larg) if ((H >> a & 1) && (H >> b & 1)) c = true;
                if (!c) rectas.push_back(1 << a | 1 << b);
            }
        for (int a = 0; a < m; a++)
            for (int b = 0; b < m; b++) {
                lineaP[a][b] = 0;
                if (a == b) continue;
                int c = 0;
                for (int H : rectas) if ((H >> a & 1) && (H >> b & 1)) { lineaP[a][b] = H; c++; }
                if (c != 1) { fprintf(stderr, "no es espacio lineal %d\n", idx); return 1; }
            }
        aut.clear(); usadoA = 0; autRec(0);
        if ((long long)aut.size() != autf) { fprintf(stderr, "aut distinto %d: %zu vs %lld\n", idx, aut.size(), autf); return 1; }
        fill(marca.begin(), marca.end(), 0);
        vector<Tipo> tipos;
        VI cache;  // índices de tipos, el primero es el más reciente en éxito
        const size_t CACHE = 96;
        vector<uint32_t> usos;
        long long reps = 0, busq = 0, fallas = 0, cort = 0;
        int s[m];
        for (int i = 0; i < m; i++) s[i] = i;
        do {
            long long r = rangoPerm(s);
            if (marca[r]) continue;
            for (auto &g : aut) {
                int t[m];
                for (int i = 0; i < m; i++) t[i] = g[s[i]];
                marca[rangoPerm(t)] = 1;
            }
            reps++;
            for (int i = 0; i < m; i++) { rk[s[i]] = i; inv_[i] = s[i]; }
            for (int x = 0; x < 32; x++) {
                int a = 0, b = 0;
                for (int bt = 0; bt < 5; bt++) if (x >> bt & 1) { a |= 1 << rk[bt]; b |= 1 << rk[bt + 5]; }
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
                for (int a = 0; a < m; a++) porR[a].clear();
                for (int H : rectas) {
                    int G = mapear(H);
                    for (int p = 0; p < m; p++) if (G >> p & 1) porR[p].push_back(G);
                }
                for (int a = 0; a < m; a++)
                    for (int b = 0; b < m; b++) lineaR[a][b] = a == b ? 0 : mapear(lineaP[inv_[a]][inv_[b]]);
                traza.clear(); memo.clear(); nodos = 0; cortado = false;
                vector<pair<int, int>> vacio;
                if (etapa(FULL, vacio, false)) {
                    Tipo T;
                    for (auto &e : traza) {
                        Etapa o; o.j = inv_[e.j];
                        for (int c : e.cl) {
                            int X = 0;
                            for (int q = 0; q < m; q++) if (c >> q & 1) X |= 1 << inv_[q];
                            o.cl.push_back(X);
                        }
                        T.et.push_back(o);
                    }
                    preparar(T);
                    if (!probar(T)) { fprintf(stderr, "tipo invalido\n"); return 1; }
                    tipos.push_back(T);
                    elegido = tipos.size() - 1;
                    cache.insert(cache.begin(), elegido);
                    if (cache.size() > CACHE) cache.pop_back();
                } else {
                    if (cortado) cort++; else fallas++;
                    fprintf(ff, "espacio %d orden", idx);
                    for (int i = 0; i < m; i++) fprintf(ff, " %d", s[i]);
                    fprintf(ff, " %s nodos %lld\n", cortado ? "cortada" : "exhaustiva", nodos);
                    fflush(ff);
                }
            }
            usos.push_back(elegido < 0 ? SIN_TIPO : (uint32_t)elegido);
        } while (next_permutation(s, s + m));
        if (reps * (long long)aut.size() != F) { fprintf(stderr, "orbitas mal\n"); return 1; }
        fprintf(fo, "espacio %d aut %zu reps %lld tipos %zu\n", idx, aut.size(), reps, tipos.size());
        for (auto &T : tipos) {
            fprintf(fo, "%zu", T.et.size());
            for (auto &e : T.et) {
                fprintf(fo, " %d %zu", e.j, e.cl.size());
                for (int c : e.cl) fprintf(fo, " %d", c);
            }
            fprintf(fo, "\n");
        }
        uint32_t hdr[2] = {(uint32_t)idx, (uint32_t)usos.size()};
        fwrite(hdr, 4, 2, fb);
        fwrite(usos.data(), 4, usos.size(), fb);
        double seg = chrono::duration<double>(chrono::steady_clock::now() - t0).count();
        fprintf(stderr, "espacio %d recta %d aut %zu reps %lld tipos %zu busquedas %lld fallas %lld cortadas %lld seg %.1f\n",
                idx, mayor, aut.size(), reps, tipos.size(), busq, fallas, cort, seg);
        totReps += reps; totBusq += busq; totFallas += fallas; totCort += cort; totTipos += tipos.size();
    }
    fclose(fo); fclose(fb); fclose(ff);
    printf("parte %d/%d recta %d..%d espacios %lld representantes %lld tipos %lld busquedas %lld fallas %lld cortadas %lld\n",
           parte, partes, rmin, rmax, espacios, totReps, totTipos, totBusq, totFallas, totCort);
    return 0;
}
