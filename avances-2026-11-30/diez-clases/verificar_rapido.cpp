// Versión rápida de verificar_aplazados.cpp (copia de revision/continuacion/nueve-completo/verificar.cpp).
// Mismos controles y misma salida. Cambios solo de rendimiento, marcados RAPIDO:
//  - codigo() sin memoria dinámica;
//  - los controles del tipo que no dependen del orden se hacen una vez por tipo;
//  - la dominancia usa los mismos conteos de prefijos, sin memoria dinámica;
//  - la forma canónica reutiliza un arreglo en lugar de crear un vector por permutación.
// Conserva el PARCHE de las órbitas aplazadas. Compilar con -DIDX32.
// Verificador final, escrito aparte del buscador.
// No usa código del buscador ni del repositorio.
// Controles:
//  1. Cada entrada del catálogo es un espacio lineal de rango 3.
//  2. Las entradas son dos a dos no isomorfas (forma canónica por fuerza bruta).
//  3. La suma de m!/|Aut| iguala el conteo directo de espacios etiquetados.
//  4. Cada orden total cae en la órbita de un representante con tipo verificado.
//  5. Cada tipo cumple la definición de pila y la dominancia, con conteos de prefijos.
// También exporta muestras (espacio, orden, tipo trasladado) para el control numérico.
// Uso: ./verificar m prefijo_cert partes_cert partes_verif parte_verif muestras archivo|- [min max]
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <random>
#include <set>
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

static int m;
static vector<char> esRecta;  // esRecta[mascara]

static int bits(int x) { int c = 0; while (x) { c += x & 1; x >>= 1; } return c; }

// ---------- conteo directo de espacios etiquetados ----------
// Agrega los puntos 0,1,...; cada punto nuevo extiende rectas viejas disjuntas.
static long long cuentaEtiq[16];
static void contarRec(int k, vector<int> &R, int objetivo) {
    // R: rectas sobre los puntos 0..k-1
    if (k == objetivo - 1) {
        // contar conjuntos de rectas disjuntas: cada uno da un espacio de 'objetivo' puntos
        // se excluye el espacio de una sola recta (rango 2)
        long long tot = 0;
        vector<int> pila;
        // recursión sobre índices
        struct C {
            static long long go(const vector<int> &R, size_t i, int uni) {
                if (i == R.size()) return 1;
                long long r = go(R, i + 1, uni);
                if (!(R[i] & uni)) r += go(R, i + 1, uni | R[i]);
                return r;
            }
        };
        tot = C::go(R, 0, 0);
        // el espacio colineal aparece si R es una sola recta con todos los puntos y se extiende
        bool una = (R.size() == 1 && R[0] == (1 << k) - 1);
        if (una) tot -= 1;  // extender esa recta da la recta trivial
        cuentaEtiq[objetivo] += tot;
        return;
    }
    // extender con el punto k
    struct E {
        static void go(vector<int> &R, size_t i, int uni, vector<int> &sel, int k, int objetivo) {
            if (i == R.size()) {
                vector<int> N;
                int cub = 0;
                set<int> s(sel.begin(), sel.end());
                for (int H : R) { if (s.count(H)) { N.push_back(H | 1 << k); cub |= H; } else N.push_back(H); }
                for (int x = 0; x < k; x++) if (!(cub >> x & 1)) N.push_back(1 << x | 1 << k);
                contarRec(k + 1, N, objetivo);
                return;
            }
            go(R, i + 1, uni, sel, k, objetivo);
            if (!(R[i] & uni)) {
                sel.push_back(R[i]);
                go(R, i + 1, uni | R[i], sel, k, objetivo);
                sel.pop_back();
            }
        }
    };
    vector<int> sel;
    E::go(R, 0, 0, sel, k, objetivo);
}

// ---------- utilidades de permutaciones ----------
static long long codigoP(const int *s) {
    // RAPIDO: índice lexicográfico de la permutación, con una máscara de usados
    long long r = 0;
    int usado = 0;
    for (int i = 0; i < m; i++) {
        int c = __builtin_popcount(~usado & ((1 << s[i]) - 1));
        usado |= 1 << s[i];
        r = r * (m - i) + c;
    }
    return r;
}
static long long codigo(const vector<int> &s) { return codigoP(s.data()); }

struct Etapa { int j; vector<int> cl; };

// Dominancia directa: B dominado por A según rangos rk.
static bool dominado(int B, int A, const vector<int> &orden) {
    int cb = 0, ca = 0;
    for (int i = 0; i < m; i++) {
        int p = orden[i];
        cb += B >> p & 1;
        ca += A >> p & 1;
        if (cb > ca) return false;
    }
    return true;
}

static vector<int> todasRectas;
static vector<char> tabRango3;  // tabRango3[Q] = Q tiene rango 3
static int tabRecta[16][16];     // recta por a y b
static bool rango3Lento(int Q) {
    if (bits(Q) < 3) return false;
    for (int H : todasRectas) if ((Q & ~H) == 0) return false;
    return true;
}
static void prepararTablas() {
    tabRango3.assign(1 << m, 0);
    for (int Q = 0; Q < (1 << m); Q++) tabRango3[Q] = rango3Lento(Q);
    for (int x = 0; x < m; x++)
        for (int y = 0; y < m; y++) {
            tabRecta[x][y] = -1;
            if (x == y) continue;
            int c = 0;
            for (int H : todasRectas) if ((H >> x & 1) && (H >> y & 1)) { tabRecta[x][y] = H; c++; }
            if (c != 1) tabRecta[x][y] = -2;
        }
}
static bool rango3(int Q) { return tabRango3[Q]; }
static int rectaDe(int a, int b) { return tabRecta[a][b]; }

// Verifica un tipo de pila para un orden (orden[i] = punto de rango i).
static string verificarTipo(const vector<Etapa> &T, const vector<int> &orden) {
    int Q = (1 << m) - 1;
    vector<pair<int, int>> prev;
    for (size_t s = 0; s < T.size(); s++) {
        int j = T[s].j;
        if (j < 0 || j >= m || !(Q >> j & 1)) return "centro fuera";
        if (!rango3(Q)) return "etapa sin rango 3";
        int R = Q & ~(1 << j);
        int union_ = 0;
        for (int c : T[s].cl) {
            if (c == 0 || (c & union_) || (c & ~R)) return "clases mal";
            union_ |= c;
        }
        if (union_ != R) return "clases no cubren";
        // misma clase si y solo si misma recta por j
        for (int x = 0; x < m; x++)
            for (int y = x + 1; y < m; y++) {
                if (!(R >> x & 1) || !(R >> y & 1)) continue;
                bool misma = false;
                for (int c : T[s].cl) if ((c >> x & 1) && (c >> y & 1)) misma = true;
                bool col = rectaDe(j, x) == rectaDe(j, y);
                if (misma != col) return "clase distinta de recta";
            }
        if (T[s].cl.size() < 2) return "menos de dos clases";
        vector<pair<int, int>> cur;
        int L = 0;
        for (size_t i = 0; i + 1 < T[s].cl.size(); i++) {
            L |= T[s].cl[i];
            cur.push_back({L, R & ~L});
        }
        if (s > 0)
            for (auto &c : cur) {
                bool ok = false;
                for (auto &p : prev)
                    if (dominado(c.first, p.first, orden) && dominado(c.second, p.second, orden)) { ok = true; break; }
                if (!ok) return "dominancia";
            }
        prev = cur;
        Q = R;
    }
    if (bits(Q) < 2 || rango3(Q)) return "resto no colineal";
    return "";
}

// RAPIDO: parte del control que no depende del orden. Mismos controles que verificarTipo.
static const char *verificarEstatico(const vector<Etapa> &T) {
    int Q = (1 << m) - 1;
    for (size_t s = 0; s < T.size(); s++) {
        int j = T[s].j;
        if (j < 0 || j >= m || !(Q >> j & 1)) return "centro fuera";
        if (!rango3(Q)) return "etapa sin rango 3";
        int R = Q & ~(1 << j);
        int union_ = 0;
        for (int c : T[s].cl) {
            if (c == 0 || (c & union_) || (c & ~R)) return "clases mal";
            union_ |= c;
        }
        if (union_ != R) return "clases no cubren";
        for (int x = 0; x < m; x++)
            for (int y = x + 1; y < m; y++) {
                if (!(R >> x & 1) || !(R >> y & 1)) continue;
                bool misma = false;
                for (int c : T[s].cl) if ((c >> x & 1) && (c >> y & 1)) misma = true;
                bool col = rectaDe(j, x) == rectaDe(j, y);
                if (misma != col) return "clase distinta de recta";
            }
        if (T[s].cl.size() < 2) return "menos de dos clases";
        Q = R;
    }
    if (bits(Q) < 2 || rango3(Q)) return "resto no colineal";
    return nullptr;
}

// RAPIDO: dominancia directa con conteos de prefijos (igual que dominado), sin memoria dinámica.
static bool dominadoP(int B, int A, const int *orden) {
    int cb = 0, ca = 0;
    for (int i = 0; i < m; i++) {
        int p = orden[i];
        cb += B >> p & 1;
        ca += A >> p & 1;
        if (cb > ca) return false;
    }
    return true;
}
static bool verificarDominancia(const vector<Etapa> &T, const int *orden) {
    int pL[32], pU[32], cL[32], cU[32], np = 0;
    int Q = (1 << m) - 1;
    for (size_t s = 0; s < T.size(); s++) {
        int R = Q & ~(1 << T[s].j);
        int nc = 0, L = 0;
        for (size_t i = 0; i + 1 < T[s].cl.size(); i++) {
            L |= T[s].cl[i];
            cL[nc] = L;
            cU[nc] = R & ~L;
            nc++;
        }
        if (s > 0)
            for (int c = 0; c < nc; c++) {
                bool ok = false;
                for (int p = 0; p < np; p++)
                    if (dominadoP(cL[c], pL[p], orden) && dominadoP(cU[c], pU[p], orden)) { ok = true; break; }
                if (!ok) return false;
            }
        for (int c = 0; c < nc; c++) { pL[c] = cL[c]; pU[c] = cU[c]; }
        np = nc;
        Q = R;
    }
    return true;
}

int main(int argc, char **argv) {
    m = atoi(argv[1]);
    string pref = argv[2];
    int nparts = atoi(argv[3]);
    int vpartes = atoi(argv[4]), vparte = atoi(argv[5]);
    int muestras = atoi(argv[6]);
    FILE *fm = string(argv[7]) != "-" ? fopen(argv[7], "w") : nullptr;
    int filtroMin = argc > 8 ? atoi(argv[8]) : 0;
    int filtroMax = argc > 9 ? atoi(argv[9]) : 99;
    bool filtroActivo = argc > 8;
    mt19937_64 rng(12345 + m);

    // tipos e índices de todas las partes
    map<int, vector<vector<Etapa>>> tipos;
    map<int, vector<IDXT>> usos;
    for (int p = 0; p < nparts; p++) {
        string base = nparts == 1 ? pref : pref + "_p" + to_string(p);
        FILE *ft = fopen((base + ".tipos").c_str(), "r");
        FILE *fi = fopen((base + ".idx").c_str(), "rb");
        if (!ft || !fi) { fprintf(stderr, "falta %s\n", base.c_str()); return 1; }
        char w[32];
        int id;
        size_t aut, nt;
        long long reps;
        while (fscanf(ft, "%31s %d %*s %zu %*s %lld %*s %zu", w, &id, &aut, &reps, &nt) == 5) {
            vector<vector<Etapa>> L(nt);
            for (size_t t = 0; t < nt; t++) {
                int ns;
                fscanf(ft, "%d", &ns);
                L[t].resize(ns);
                for (int s = 0; s < ns; s++) {
                    int d;
                    fscanf(ft, "%d %d", &L[t][s].j, &d);
                    L[t][s].cl.resize(d);
                    for (int i = 0; i < d; i++) fscanf(ft, "%d", &L[t][s].cl[i]);
                }
            }
            tipos[id] = L;
        }
        uint32_t hdr[2];
        while (fread(hdr, 4, 2, fi) == 2) {
            vector<IDXT> u(hdr[1]);
            if (fread(u.data(), sizeof(IDXT), hdr[1], fi) != hdr[1]) { fprintf(stderr, "idx corto\n"); return 1; }
            usos[hdr[0]] = u;
        }
        fclose(ft);
        fclose(fi);
    }

    // conteo directo de etiquetados de rango 3
    {
        vector<int> R;
        if (m >= 3 && !filtroActivo) {
            R.push_back(3);  // dos puntos, una recta
            contarRec(2, R, m);
        }
    }

    char nom[64];
    snprintf(nom, sizeof nom, "catalogo_%d.txt", m);
    FILE *f = fopen(nom, "r");
    long long F = 1;
    for (int i = 2; i <= m; i++) F *= i;
    long long a, k;
    int idx = -1;
    long long sumaEtiq = 0, ordenes = 0, repsOK = 0, repsMal = 0, repsSin = 0, espacios = 0, espaciosFiltro = 0;
    set<vector<int>> formas;
    map<string, long long> errores;
    while (fscanf(f, "%lld %lld", &a, &k) == 2) {
        vector<int> larg(k);
        for (int i = 0; i < k; i++) fscanf(f, "%d", &larg[i]);
        if (k == 1 && larg[0] == (1 << m) - 1) continue;
        idx++;
        espacios++;
        // rectas: largas y pares no cubiertos
        todasRectas = larg;
        for (int x = 0; x < m; x++)
            for (int y = x + 1; y < m; y++) {
                int c = 0;
                for (int H : larg) if ((H >> x & 1) && (H >> y & 1)) c++;
                if (c > 1) { errores["par en dos rectas"]++; }
                if (c == 0) todasRectas.push_back(1 << x | 1 << y);
            }
        for (int H : larg) if (bits(H) < 3) errores["recta larga corta"]++;
        esRecta.assign(1 << m, 0);
        for (int H : todasRectas) esRecta[H] = 1;
        prepararTablas();
        if (!rango3((1 << m) - 1)) errores["catalogo sin rango 3"]++;
        int mayor = 2;
        for (int H : larg) mayor = max(mayor, bits(H));
        // con filtro solo se controlan los espacios del filtro
        if (filtroActivo && (mayor < filtroMin || mayor > filtroMax || idx % vpartes != vparte)) continue;
        // automorfismos y forma canónica por fuerza bruta
        vector<vector<int>> aut;
        vector<int> mejor;
        {
            vector<int> s(m);
            for (int i = 0; i < m; i++) s[i] = i;
            // RAPIDO: imagen en un arreglo fijo; misma comparación lexicográfica que vector
            vector<int> img(larg.size());
            bool hayMejor = false;
            do {
                bool esAut = true;
                for (size_t q = 0; q < larg.size(); q++) {
                    int H = larg[q], G = 0;
                    for (int p = 0; p < m; p++) if (H >> p & 1) G |= 1 << s[p];
                    img[q] = G;
                    if (!esRecta[G]) esAut = false;
                }
                if (esAut) aut.push_back(s);
                sort(img.begin(), img.end());
                if (!hayMejor || img < mejor) { mejor = img; hayMejor = true; }
            } while (next_permutation(s.begin(), s.end()));
        }
        if (larg.empty()) { mejor.clear(); }
        if (!formas.insert(mejor).second) errores["espacios isomorfos repetidos"]++;
        if (F % (long long)aut.size()) errores["aut no divide"]++;
        sumaEtiq += F / aut.size();
        if (mayor < filtroMin || mayor > filtroMax) continue;
        if (idx % vpartes != vparte) continue;
        espaciosFiltro++;
        if (!tipos.count(idx) || !usos.count(idx)) { errores["espacio sin certificado"]++; continue; }
        auto &TL = tipos[idx];
        auto &U = usos[idx];
        vector<char> cubierto(F, 0);
        size_t pos = 0;
        vector<signed char> estado(TL.size(), -1);  // RAPIDO: -1 sin controlar, 0 mal, 1 bien
        vector<string> motivo(TL.size());
        vector<int> s(m);
        for (int i = 0; i < m; i++) s[i] = i;
        vector<pair<vector<int>, vector<Etapa>>> paraMuestra;
        do {
            ordenes++;
            long long c = codigo(s);
            if (cubierto[c]) continue;
            if (pos >= U.size()) { errores["faltan indices"]++; repsSin++; continue; }
            IDXT t = U[pos++];
            if (t == SIN_TIPO) {
                // PARCHE (diez-clases): la órbita queda aplazada para el verificador de conos.
                // Se marca toda la órbita, como hace el buscador, y se lista el representante.
                repsSin++;
                printf("APLAZADO espacio %d orden", idx);
                for (int p : s) printf(" %d", p);
                printf("\n");
                for (auto &g : aut) {
                    vector<int> gs(m);
                    for (int i = 0; i < m; i++) gs[i] = g[s[i]];
                    cubierto[codigo(gs)] = 1;
                }
                continue;
            }
            if (t >= TL.size()) { errores["indice fuera"]++; repsMal++; continue; }
            if (estado[t] < 0) {  // RAPIDO: controles estáticos, una vez por tipo
                const char *e0 = verificarEstatico(TL[t]);
                estado[t] = e0 ? 0 : 1;
                if (e0) motivo[t] = e0;
            }
            if (!estado[t]) { errores[motivo[t]]++; repsMal++; continue; }
            if (!verificarDominancia(TL[t], s.data())) { errores["dominancia"]++; repsMal++; continue; }
            repsOK++;
            for (auto &g : aut) {
                int gs[16];
                for (int i = 0; i < m; i++) gs[i] = g[s[i]];
                cubierto[codigoP(gs)] = 1;
            }
            if (muestras && (rng() % 1000) < 1000ULL * muestras / max<long long>(1, U.size()) + 1 && (int)paraMuestra.size() < muestras) {
                // trasladar el tipo por un automorfismo al azar
                auto &g = aut[rng() % aut.size()];
                vector<int> gs(m);
                for (int i = 0; i < m; i++) gs[i] = g[s[i]];
                vector<Etapa> gT = TL[t];
                for (auto &st : gT) {
                    st.j = g[st.j];
                    for (auto &cl : st.cl) {
                        int X = 0;
                        for (int p = 0; p < m; p++) if (cl >> p & 1) X |= 1 << g[p];
                        cl = X;
                    }
                }
                string e2 = verificarTipo(gT, gs);
                if (!e2.empty()) errores["traslado: " + e2]++;
                paraMuestra.push_back({gs, gT});
            }
        } while (next_permutation(s.begin(), s.end()));
        if (pos != U.size()) errores["indices sobrantes"]++;
        for (long long c = 0; c < F; c++) if (!cubierto[c]) { errores["orden sin cubrir"]++; }
        if (fm)
            for (auto &pm : paraMuestra) {
                fprintf(fm, "%d %d |", m, idx);
                for (int H : todasRectas) if (bits(H) >= 3) fprintf(fm, " %d", H);
                fprintf(fm, " | orden");
                for (int p : pm.first) fprintf(fm, " %d", p);
                fprintf(fm, " | tipo");
                for (auto &st : pm.second) {
                    fprintf(fm, " %d:", st.j);
                    for (size_t i = 0; i < st.cl.size(); i++) fprintf(fm, "%s%d", i ? "," : "", st.cl[i]);
                }
                fprintf(fm, "\n");
            }
    }
    printf("m %d espacios %lld no_isomorfos %zu suma_m!/aut %lld conteo_directo %lld coincide %s\n", m, espacios,
           formas.size(), sumaEtiq, cuentaEtiq[m], sumaEtiq == cuentaEtiq[m] ? "si" : "NO");
    printf("m %d espacios_controlados %lld ordenes_cubiertos %lld representantes_ok %lld mal %lld sin_decidir %lld\n", m,
           espaciosFiltro, ordenes, repsOK, repsMal, repsSin);
    for (auto &e : errores) printf("ERROR %s: %lld\n", e.first.c_str(), e.second);
    if (errores.empty()) printf("m %d sin errores\n", m);
    if (fm) fclose(fm);
    return 0;
}
