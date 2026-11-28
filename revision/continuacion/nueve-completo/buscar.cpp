// Buscador de tipos de pila anidados por dominancia.
// Entrada: catalogo_<m>.txt propio. Recorre cada espacio de rango 3.
// Recorre los órdenes totales salvo automorfismo.
// Representante: el orden lexicográficamente menor de su órbita.
// Para cada representante busca un tipo de pila anidado por dominancia.
// Salida por espacio: tabla de tipos y un índice de tipo por representante.
// Uso: ./buscar m partes parte salida [filtro_recta_minima]
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <string>
#include <vector>
using namespace std;
// Ancho del índice de tipo. Por defecto 16 bits; -DIDX32 usa 32 bits.
#ifdef IDX32
typedef uint32_t IDXT;
#else
typedef uint16_t IDXT;
#endif
static const IDXT SIN_TIPO = (IDXT)-1;
typedef vector<int> VI;

static int m, NS;
static vector<unsigned char> DOM;  // DOM[B*NS+A] = B dominado por A (etiquetas = rangos)
static inline bool dom(int B, int A) { return DOM[(size_t)B * NS + A]; }

struct Etapa { int j; VI cl; };       // centro y clases ordenadas (máscaras)
typedef vector<Etapa> Tipo;

// ---------- estado del espacio actual ----------
static VI rectas;                      // todas las rectas, etiquetas originales
static int rk[16];                     // rk[p] = rango del punto p
static VI rectasR;                     // rectas en etiquetas de rango
static VI porR[16];                    // rectas por cada punto, en rangos

static int mapear(int X) {
    int Y = 0;
    for (int p = 0; p < m; p++) if (X >> p & 1) Y |= 1 << rk[p];
    return Y;
}

static bool colineal(int Q) {
    for (int H : rectasR) if (!(Q & ~H)) return true;
    return false;
}

// Búsqueda en etiquetas de rango.
static vector<Etapa> traza;
static long long nodos;
static bool etapa(int Q, const vector<pair<int, int>> &prev, bool hayprev);

static bool ordenar(int Q2, const VI &cl, int usados, int bajo, int k, VI &orden,
                    vector<pair<int, int>> &cortes, const vector<pair<int, int>> &prev, bool hayprev, bool ultimo, int j) {
    int d = cl.size();
    if (k == d - 1) {
        // la última clase cierra el orden
        for (int i = 0; i < d; i++) if (!(usados >> i & 1)) orden.push_back(i);
        Etapa e;
        e.j = j;
        for (int i : orden) e.cl.push_back(cl[i]);
        traza.push_back(e);
        bool ok = ultimo ? true : etapa(Q2, cortes, true);
        if (!ok) traza.pop_back();
        orden.pop_back();
        return ok;
    }
    for (int i = 0; i < d; i++) {
        if (usados >> i & 1) continue;
        int L = bajo | cl[i];
        int U = Q2 ^ L;
        nodos++;
        if (hayprev) {
            bool ok = false;
            for (auto &pr : prev) if (dom(L, pr.first) && dom(U, pr.second)) { ok = true; break; }
            if (!ok) continue;
        }
        orden.push_back(i);
        cortes.push_back({L, U});
        if (ordenar(Q2, cl, usados | 1 << i, L, k + 1, orden, cortes, prev, hayprev, ultimo, j)) return true;
        cortes.pop_back();
        orden.pop_back();
    }
    return false;
}

static bool etapa(int Q, const vector<pair<int, int>> &prev, bool hayprev) {
    // centros de más liviano a más pesado
    for (int j = m - 1; j >= 0; j--) {
        if (!(Q >> j & 1)) continue;
        int Q2 = Q ^ (1 << j);
        VI cl;
        for (int H : porR[j]) if (H & Q2) cl.push_back(H & Q2);
        bool ultimo = colineal(Q2);
        VI orden;
        vector<pair<int, int>> cortes;
        if (ordenar(Q2, cl, 0, 0, 0, orden, cortes, prev, hayprev, ultimo, j)) return true;
    }
    return false;
}

// Comprueba un tipo (etiquetas originales) bajo el orden actual.
static bool probar(const Tipo &T) {
    vector<pair<int, int>> prev, cur;
    int Q = (1 << m) - 1;
    for (size_t s = 0; s < T.size(); s++) {
        int Q2 = Q ^ (1 << T[s].j);
        int Q2r = mapear(Q2);
        cur.clear();
        int L = 0;
        for (size_t i = 0; i + 1 < T[s].cl.size(); i++) {
            L |= mapear(T[s].cl[i]);
            int U = Q2r ^ L;
            if (s > 0) {
                bool ok = false;
                for (auto &pr : prev) if (dom(L, pr.first) && dom(U, pr.second)) { ok = true; break; }
                if (!ok) return false;
            }
            cur.push_back({L, U});
        }
        prev.swap(cur);
        Q = Q2;
    }
    return true;
}

static long long fact(int k) { long long f = 1; for (int i = 2; i <= k; i++) f *= i; return f; }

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
    m = atoi(argv[1]);
    int partes = atoi(argv[2]), parte = atoi(argv[3]);
    string salida = argv[4];
    int filtro = argc > 5 ? atoi(argv[5]) : 0;  // tamaño mínimo de la recta mayor
    int filtroMax = argc > 6 ? atoi(argv[6]) : 99;
    NS = 1 << m;
    DOM.assign((size_t)NS * NS, 0);
    for (int B = 0; B < NS; B++)
        for (int A = 0; A < NS; A++) {
            int cb = 0, ca = 0, ok = 1;
            for (int k = 0; k < m; k++) {
                cb += B >> k & 1;
                ca += A >> k & 1;
                if (cb > ca) { ok = 0; break; }
            }
            DOM[(size_t)B * NS + A] = ok;
        }
    char nom[256];
    snprintf(nom, sizeof nom, "catalogo_%d.txt", m);
    FILE *f = fopen(nom, "r");
    FILE *fo = fopen((salida + ".tipos").c_str(), "w");
    FILE *fb = fopen((salida + ".idx").c_str(), "wb");
    long long F = fact(m);
    vector<unsigned char> marca(F);
    long long aut_, k;
    int idx = -1;
    long long totReps = 0, totFallas = 0, totBusq = 0;
    while (fscanf(f, "%lld %lld", &aut_, &k) == 2) {
        VI larg(k);
        for (int i = 0; i < k; i++) fscanf(f, "%d", &larg[i]);
        if (k == 1 && larg[0] == (1 << m) - 1) continue;  // rango 2
        idx++;
        if (idx % partes != parte) continue;
        int mayor = 2;
        for (int H : larg) mayor = max(mayor, __builtin_popcount(H));
        if (mayor < filtro || mayor > filtroMax) continue;
        // todas las rectas
        rectas = larg;
        for (int a = 0; a < m; a++)
            for (int b = a + 1; b < m; b++) {
                bool c = false;
                for (int H : larg) if ((H >> a & 1) && (H >> b & 1)) c = true;
                if (!c) rectas.push_back(1 << a | 1 << b);
            }
        vector<int> rs = rectas;
        sort(rs.begin(), rs.end());
        // automorfismos por fuerza bruta
        vector<VI> aut;
        {
            int s[16];
            for (int i = 0; i < m; i++) s[i] = i;
            do {
                bool ok = true;
                VI img;
                for (int H : rectas) {
                    int G = 0;
                    for (int p = 0; p < m; p++) if (H >> p & 1) G |= 1 << s[p];
                    img.push_back(G);
                }
                sort(img.begin(), img.end());
                if (img == rs) aut.push_back(VI(s, s + m));
            } while (next_permutation(s, s + m));
        }
        if ((long long)aut.size() != aut_) { fprintf(stderr, "aut distinto %d\n", idx); return 1; }
        fill(marca.begin(), marca.end(), 0);
        vector<Tipo> tipos;
        vector<IDXT> usos;
        long long reps = 0, fallas = 0, busq = 0;
        int s[16];
        for (int i = 0; i < m; i++) s[i] = i;
        do {
            long long r = rangoPerm(s);
            if (marca[r]) continue;
            // representante: marcar la órbita
            for (auto &g : aut) {
                int t[16];
                for (int i = 0; i < m; i++) t[i] = g[s[i]];
                marca[rangoPerm(t)] = 1;
            }
            reps++;
            for (int i = 0; i < m; i++) rk[s[i]] = i;
            int elegido = -1;
            for (size_t ti = 0; ti < tipos.size() && ti < 40; ti++) {
                size_t u = tipos.size() - 1 - ti;  // los más recientes primero
                if (probar(tipos[u])) { elegido = u; break; }
            }
            if (elegido < 0) {
                for (int i = 0; i < 16; i++) porR[i].clear();
                rectasR.clear();
                for (int H : rectas) {
                    int G = mapear(H);
                    rectasR.push_back(G);
                    for (int p = 0; p < m; p++) if (G >> p & 1) porR[p].push_back(G);
                }
                traza.clear();
                busq++;
                vector<pair<int, int>> vacio;
                if (etapa((1 << m) - 1, vacio, false)) {
                    int inv[16];
                    for (int p = 0; p < m; p++) inv[rk[p]] = p;
                    Tipo T;
                    for (auto &e : traza) {
                        Etapa o;
                        o.j = inv[e.j];
                        for (int c : e.cl) {
                            int X = 0;
                            for (int q = 0; q < m; q++) if (c >> q & 1) X |= 1 << inv[q];
                            o.cl.push_back(X);
                        }
                        T.push_back(o);
                    }
                    if (!probar(T)) { fprintf(stderr, "tipo invalido\n"); return 1; }
                    tipos.push_back(T);
                    elegido = tipos.size() - 1;
                } else {
                    fallas++;
                    printf("FALLA espacio %d orden", idx);
                    for (int i = 0; i < m; i++) printf(" %d", s[i]);
                    printf("\n");
                    fflush(stdout);
                }
            }
            IDXT v = elegido < 0 ? SIN_TIPO : (IDXT)elegido;
            if (elegido >= (long long)SIN_TIPO) { fprintf(stderr, "demasiados tipos\n"); return 1; }
            usos.push_back(v);
        } while (next_permutation(s, s + m));
        if (reps * (long long)aut.size() != F) { fprintf(stderr, "orbitas mal\n"); return 1; }
        fprintf(fo, "espacio %d aut %zu reps %lld tipos %zu\n", idx, aut.size(), reps, tipos.size());
        for (auto &T : tipos) {
            fprintf(fo, "%zu", T.size());
            for (auto &e : T) {
                fprintf(fo, " %d %zu", e.j, e.cl.size());
                for (int c : e.cl) fprintf(fo, " %d", c);
            }
            fprintf(fo, "\n");
        }
        uint32_t hdr[2] = {(uint32_t)idx, (uint32_t)usos.size()};
        fwrite(hdr, 4, 2, fb);
        fwrite(usos.data(), sizeof(IDXT), usos.size(), fb);
        totReps += reps;
        totFallas += fallas;
        totBusq += busq;
        fprintf(stderr, "espacio %d aut %zu reps %lld tipos %zu busquedas %lld fallas %lld\n", idx, aut.size(), reps, tipos.size(), busq, fallas);
    }
    fclose(fo);
    fclose(fb);
    printf("m %d parte %d/%d representantes %lld busquedas %lld fallas %lld\n", m, parte, partes, totReps, totBusq, totFallas);
    return 0;
}
