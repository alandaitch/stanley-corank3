// Estructuras mínimas de un esquema del paso abstracto, con una pareja en el origen.
// Programa de la nota UNA_PAREJA.md. Ningún humano revisó este programa.
//
// Uso: ./estructuras_minimas ESQUEMA SALIDA [TOPE [PARTE PARTES]]
//      ./estructuras_minimas une ESQUEMA SALIDA ARCHIVO...
//   ESQUEMA: N (sin parejas, control con el Teorema U0), 1, 3, 5 o 7.
//   SALIDA: archivo donde escribe una estructura mínima por renglón.
//   TOPE: cambia el tope de los segmentos sin caja. Sirve de control. Con 0 deja el tope del esquema.
//   PARTE PARTES: recorre solo una parte de las instancias. La orden «une» junta las partes.
//
// Un esquema tiene K segmentos y K juntas. La junta k sigue al segmento k.
// Phi_k es el vector L(parte de S) - L(parte de Y) antes de la junta k. Psi_k es el vector después.
// El programa recorre los rangos 0..8. Guarda las alturas de Phi_1..Phi_K en el umbral t.
// Por cada estado guarda un frente de Pareto de multiplicidades.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <map>
#include <unordered_map>
#include <vector>

typedef std::array<unsigned char, 20> Tupla;      // multiplicidad por rango de más y por segmento

// scut: letras de S en la junta (0, 1, o 2 = la pareja Q). ypar: la junta lleva una pareja de Y.
// ysuelta: la junta lleva una letra suelta de Y. antes, despues: +1 pide >= 0, -1 pide <= 0, 0 no pide.
struct Junta { int scut, ypar, ysuelta, antes, despues; };
struct Esquema { const char* clave; const char* nombre; int K; Junta j[4]; int tope[4]; };

static const Esquema ESQUEMAS[] = {
    {"N", "H.V.H, sin parejas", 4, {{1, 1, 0, +1, -1}, {1, 0, 0, -1, +1}, {1, 1, 0, +1, -1}, {0, 0, 0, 0, 0}}, {99, 99, 99, 99}},
    {"1", "AI.H", 3, {{2, 1, 0, +1, +1}, {1, 1, 0, +1, -1}, {0, 0, 0, 0, 0}, {0, 0, 0, 0, 0}}, {2, 99, 99, 99}},
    {"3", "H.V.AI", 4, {{1, 1, 0, +1, -1}, {1, 0, 0, -1, +1}, {2, 1, 0, +1, +1}, {0, 0, 1, 0, 0}}, {99, 99, 2, 99}},
    {"5", "KP.V.H", 4, {{2, 1, 1, +1, -1}, {1, 0, 0, -1, +1}, {1, 1, 0, +1, -1}, {0, 0, 0, 0, 0}}, {99, 99, 99, 99}},
    {"7", "H.K1.H", 4, {{1, 1, 0, +1, -1}, {2, 0, 1, -1, +1}, {1, 1, 0, +1, -1}, {0, 0, 0, 0, 0}}, {99, 99, 99, 99}},
};

struct Estado { int h[4]; unsigned lug; std::vector<Tupla> frente; };

static const Esquema* E;
static int K, TOPE[4];
static int sc[4][2], nsc[4], yl[4], orden;
static int cd[4][10];                           // cd[k][t] = L_t(letras de S de la junta k) - L_t(letras de Y de la junta k)
static long n_inst = 0, n_fact = 0, n_fin = 0, n_gen = 0;
static int PARTE = 0, PARTES = 1;
static std::map<unsigned long long, std::vector<Tupla>> global;

static bool domina(const Tupla& u, const Tupla& v) {
    for (int i = 0; i < 20; i++) if (u[i] > v[i]) return false;
    return true;
}
static void agrega(std::vector<Tupla>& f, const Tupla& m) {
    for (const Tupla& u : f) if (domina(u, m)) return;
    size_t w = 0;
    for (size_t i = 0; i < f.size(); i++) if (!domina(m, f[i])) f[w++] = f[i];
    f.resize(w);
    f.push_back(m);
}

static void limites(int k, int t, int& lo, int& hi) {
    lo = -1000; hi = 1000;
    const Junta& J = E->j[k];
    if (J.antes > 0) lo = std::max(lo, 0);
    if (J.antes < 0) hi = std::min(hi, 0);
    if (J.despues > 0) lo = std::max(lo, -cd[k][t]);
    if (J.despues < 0) hi = std::min(hi, -cd[k][t]);
    if (k == K - 1) { lo = std::max(lo, -cd[k][t]); hi = std::min(hi, -cd[k][t]); }   // Psi_K = 0
}

static std::vector<Estado>* g_sig;
static std::unordered_map<unsigned, int>* g_idx;
static const Estado* g_e;
static int g_t, g_r, g_n[4], g_d[4];

static std::vector<Tupla>& destino(const int* n, unsigned lug) {
    unsigned c = lug;
    for (int k = 0; k < K; k++) {
        if (n[k] < -6 || n[k] > 25) { fprintf(stderr, "altura fuera de rango\n"); exit(1); }
        c = c * 32 + (unsigned)(n[k] + 6);
    }
    auto it = g_idx->find(c);
    if (it != g_idx->end()) return (*g_sig)[it->second].frente;
    (*g_idx)[c] = (int)g_sig->size();
    g_sig->emplace_back();
    Estado& s = g_sig->back();
    for (int k = 0; k < 4; k++) s.h[k] = k < K ? n[k] : 0;
    s.lug = lug;
    return s.frente;
}

static void rec_de_mas(int k, int prev) {
    if (k == K) {
        std::vector<Tupla>& f = destino(g_n, g_e->lug);
        for (const Tupla& m0 : g_e->frente) {
            Tupla m = m0;
            for (int i = 0; i < K; i++) m[g_r * K + i] = (unsigned char)std::max(g_d[i], 0);
            agrega(f, m);
        }
        return;
    }
    int lo, hi;
    limites(k, g_t, lo, hi);
    if (TOPE[k] < 99) hi = std::min(hi, g_e->h[k] + prev + TOPE[k]);
    if (lo < -100 || hi > 100) { fprintf(stderr, "segmento %d sin cota\n", k + 1); exit(1); }
    for (int n = lo; n <= hi; n++) {
        g_n[k] = n;
        g_d[k] = n - g_e->h[k] - prev;
        rec_de_mas(k + 1, (n - g_e->h[k]) + cd[k][g_t] - cd[k][g_t - 1]);
    }
}

static void instancia() {
    n_inst++;
    int par = 0;
    for (int k = 0; k < K; k++) {
        const Junta& J = E->j[k];
        int base = -1;
        if (J.ypar) { base = ((par ^ orden) == 0) ? 1 : 5; par++; }
        for (int t = 0; t <= 9; t++) {
            int v = 0;
            for (int i = 0; i < nsc[k]; i++) v += (sc[k][i] < t);
            if (base >= 0) v -= (base < t) + (base + 2 < t);
            if (J.ysuelta) v -= (yl[k] < t);
            cd[k][t] = v;
        }
    }
    std::vector<Estado> act(1);
    memset(act[0].h, 0, sizeof act[0].h);
    act[0].lug = 0;
    act[0].frente.push_back(Tupla{});
    for (int rho = 0; rho <= 8 && !act.empty(); rho++) {
        int t = rho + 1;
        std::vector<Estado> sig;
        std::unordered_map<unsigned, int> idx;
        g_sig = &sig; g_idx = &idx; g_t = t;
        for (const Estado& e : act) {
            if (rho % 2 == 0) {
                g_e = &e; g_r = rho / 2;
                rec_de_mas(0, 0);
            } else {
                int es = (rho - 1) / 2;
                bool en_corte = false;
                for (int k = 0; k < K; k++) for (int i = 0; i < nsc[k]; i++) if (sc[k][i] == rho) en_corte = true;
                for (int s = (en_corte ? -1 : 0); s < (en_corte ? 0 : K); s++) {
                    int n[4] = {0, 0, 0, 0}, prev = 0;
                    bool ok = true;
                    for (int k = 0; k < K && ok; k++) {
                        int lo, hi;
                        limites(k, t, lo, hi);
                        int v = e.h[k] + (k == s ? 1 : 0) + prev;
                        if (v < lo || v > hi) ok = false;
                        n[k] = v;
                        prev = (v - e.h[k]) + cd[k][t] - cd[k][t - 1];
                    }
                    if (!ok) continue;
                    unsigned lug = e.lug | ((unsigned)(s + 1) << (3 * es));
                    std::vector<Tupla>& f = destino(n, lug);
                    for (const Tupla& m : e.frente) agrega(f, m);
                }
            }
        }
        act.swap(sig);
    }
    bool alguna = false;
    for (const Estado& e : act) {
        bool ok = true;                              // salto en el rango 9: cada segmento tiene la letra nueva, o no
        for (int k = 0; k < K; k++) {
            int dl = e.h[k] - (k ? e.h[k - 1] + cd[k - 1][9] : 0);
            if (dl != 0 && dl != 1) ok = false;
        }
        if (!ok) continue;
        unsigned long long key = e.lug;
        for (int k = 0; k < K; k++) for (int i = 0; i < nsc[k]; i++) key = key * 16 + (unsigned)sc[k][i];
        std::vector<Tupla>& f = global[key];
        for (const Tupla& m : e.frente) { agrega(f, m); n_fin++; }
        alguna = true;
    }
    if (alguna) n_fact++;
}

static void genera(int k) {
    if (k == K) {
        int visto[10] = {0};
        for (int q = 0; q < K; q++) for (int i = 0; i < nsc[q]; i++) if (sc[q][i] % 2 == 1 && visto[sc[q][i]]++) return;
        if ((n_gen++) % PARTES == PARTE) instancia();
        return;
    }
    const Junta& J = E->j[k];
    static const int SUELTAS[6] = {0, 2, 4, 6, 8, 9};
    for (int y = 0; y < (J.ysuelta ? 6 : 1); y++) {
        yl[k] = J.ysuelta ? SUELTAS[y] : -1;
        if (J.scut == 0) { nsc[k] = 0; genera(k + 1); }
        else if (J.scut == 1) { nsc[k] = 1; for (int c = 0; c <= 8; c++) { sc[k][0] = c; genera(k + 1); } }
        else {
            nsc[k] = 2;
            for (int q1 = 0; q1 <= 8; q1++) for (int q2 = q1; q2 <= 8; q2++) {
                if (q1 == q2 && q1 % 2 == 1) continue;
                if ((q1 == 1 && q2 == 3) || (q1 == 5 && q2 == 7)) continue;      // no son parejas de S
                sc[k][0] = q1; sc[k][1] = q2;
                genera(k + 1);
            }
        }
    }
}

static void lee(const char* archivo) {
    FILE* f = fopen(archivo, "r");
    if (!f) { fprintf(stderr, "no abre %s\n", archivo); exit(1); }
    char linea[512];
    while (fgets(linea, sizeof linea, f)) {
        Tupla m{};
        unsigned lug = 0;
        unsigned long long cortes = 0;
        int k = -1;
        for (char* p = linea; *p; p++) {
            if (*p == '[') {
                k++;
                for (p++; *p != ']'; p++) {
                    int d = *p - '0';
                    if (d % 2 == 0) m[(d / 2) * K + k]++;
                    else lug |= (unsigned)(k + 1) << (3 * ((d - 1) / 2));
                }
            } else if (*p == 'c') { cortes = cortes * 16 + (unsigned)(p[1] - '0'); p++; }
            else if (*p == 'Q') { cortes = (cortes * 16 + (unsigned)(p[1] - '0')) * 16 + (unsigned)(p[2] - '0'); p += 2; }
        }
        unsigned long long key = lug;
        int letras = 0;
        for (int q = 0; q < K; q++) letras += E->j[q].scut;
        for (int i = 0; i < letras; i++) key *= 16;
        agrega(global[key + cortes], m);
        n_fin++;
    }
    fclose(f);
}

static void escribe(const char* salida) {
    FILE* f = fopen(salida, "w");
    long total = 0, por_k[32] = {0};
    int kmax = 0;
    for (auto& kv : global) {
        unsigned long long key = kv.first;
        int cortes[4][2];
        for (int k = K - 1; k >= 0; k--) {
            int n = E->j[k].scut;
            for (int i = n - 1; i >= 0; i--) { cortes[k][i] = (int)(key % 16); key /= 16; }
        }
        unsigned lug = (unsigned)key;
        for (const Tupla& m : kv.second) {
            int kk = 0;
            for (int k = 0; k < K; k++) {
                std::vector<int> seg;
                for (int r = 0; r < 5; r++) for (int x = 0; x < m[r * K + k]; x++) seg.push_back(2 * r);
                for (int es = 0; es < 4; es++) if ((int)((lug >> (3 * es)) & 7) == k + 1) seg.push_back(2 * es + 1);
                std::sort(seg.begin(), seg.end());
                fputc('[', f);
                for (int x : seg) { fputc('0' + x, f); kk += (x % 2 == 0); }
                fputc(']', f);
                int n = E->j[k].scut;
                if (n == 1) { fprintf(f, " c%d", cortes[k][0]); kk += (cortes[k][0] % 2 == 0); }
                if (n == 2) { fprintf(f, " Q%d%d", cortes[k][0], cortes[k][1]); kk += (cortes[k][0] % 2 == 0) + (cortes[k][1] % 2 == 0); }
                fputc(k == K - 1 ? '\n' : ' ', f);
            }
            total++; por_k[kk]++; if (kk > kmax) kmax = kk;
        }
    }
    fclose(f);
    printf("estructuras minimas %ld; por letras de mas:", total);
    for (int k = 0; k <= kmax; k++) printf(" %d:%ld", k, por_k[k]);
    printf("\n");
}

int main(int argc, char** argv) {
    bool une = argc >= 5 && !strcmp(argv[1], "une");
    if (argc < 3) { fprintf(stderr, "uso: estructuras_minimas ESQUEMA SALIDA [TOPE [PARTE PARTES]] | une ESQUEMA SALIDA ARCHIVO...\n"); return 1; }
    const char* clave = une ? argv[2] : argv[1];
    E = nullptr;
    for (const Esquema& x : ESQUEMAS) if (!strcmp(x.clave, clave)) E = &x;
    if (!E) { fprintf(stderr, "esquema desconocido\n"); return 1; }
    K = E->K;
    for (int k = 0; k < 4; k++) TOPE[k] = E->tope[k];
    if (une) {
        for (int a = 4; a < argc; a++) lee(argv[a]);
        printf("esquema %s (%s); union de %d archivos; renglones leidos %ld\n", E->clave, E->nombre, argc - 4, n_fin);
        escribe(argv[3]);
        return 0;
    }
    if (argc > 3 && atoi(argv[3]) > 0) for (int k = 0; k < 4; k++) if (TOPE[k] < 99) TOPE[k] = atoi(argv[3]);
    if (argc > 5) { PARTE = atoi(argv[4]); PARTES = atoi(argv[5]); }
    for (orden = 0; orden < 2; orden++) genera(0);
    printf("esquema %s (%s); topes", E->clave, E->nombre);
    for (int k = 0; k < K; k++) { if (TOPE[k] < 99) printf(" %d", TOPE[k]); else printf(" -"); }
    if (PARTES > 1) printf("; parte %d de %d", PARTE, PARTES);
    printf("\ninstancias %ld; con datos %ld; datos finales %ld\n", n_inst, n_fact, n_fin);
    escribe(argv[2]);
    return 0;
}
