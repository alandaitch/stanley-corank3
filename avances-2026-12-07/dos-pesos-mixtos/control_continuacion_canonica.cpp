// Control de la nota CONTINUACION_CANONICA.md. Ningún humano revisó este programa.
// Paso abstracto por rangos. Especiales 1, 3, 5, 7. Letras de más 0, 2, 4, 6, 8. Letra nueva 9, suelta en Y.
// El origen S tiene bloques de una o dos letras. {1,3} y {5,7} no son parejas de S.
// El destino Y tiene las parejas {1,3} y {5,7}, y el resto suelto.
//
// Comprueba tres cosas. «Partible» se decide con una búsqueda directa, sin usar los lemas.
// 1. Lema M. Para cada origen y cada pareja en (p-1,p) con (M0), (M1) y (M2): arma el destino canónico,
//    comprueba que continúa a S y a S con el bloque D partido, y que toda otra pareja es partible.
// 2. Lema A. Para cada continuación con {1,3} en el segundo hueco y cada pareja en (p-1,p) con (A1) y (A2):
//    arma el destino con {1,3} en (p,p+1), comprueba que continúa a S y que toda pareja anterior a p-1 es partible.
// 3. Situaciones R, con dos parejas: {1,3} en el segundo hueco; una pareja alineada con el primer hueco;
//    la otra en (p-1,p), entre los huecos, con II(p-2) e I(p). Cuenta qué criterios valen:
//    M = (M1); A = (A2); K = la pareja central se parte con la misma Y; Q = la alineada se parte con la misma Y.
//
// Uso: ./control_continuacion_canonica exh K [PARTE PARTES]      todos los orígenes con K letras de más
//      ./control_continuacion_canonica azar K CASOS SEMILLA NMIN  orígenes al azar con NMIN parejas o más
// Compilar: c++ -O2 -std=c++17 -o control_continuacion_canonica control_continuacion_canonica.cpp
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <map>
#include <random>
#include <string>
#include <vector>
using namespace std;

static int N;                 // letras de S
static int rs[20];            // rangos de S, lugares 1..N
static char iniS[20];         // iniS[m] = 1: una pareja de S ocupa los lugares m y m+1
static int cs[20][10];        // cs[m][t] = letras de rango menor que t en S_m
static char pide[20];
static int dispo[10];         // letras sueltas de Y sin poner, por rango
static char usada[2];         // parejas de Y ya puestas
static int ys[24];
static char finY[24];         // finY[e] = 1: un bloque de Y termina en el lugar e
static int cy[24][10];
static int hueco[2], primera; // lugares de las parejas de Y; primera = 0 si {1,3} va antes
static int nh;

struct Cont { int h1, h2, primera; char sI[20], sII[20]; int y[24]; };
static vector<Cont> lista;
static bool solo_existe, hallado;

static void prepara() {
    for (int t = 1; t <= 9; t++) cs[0][t] = 0;
    for (int m = 1; m <= N; m++)
        for (int t = 1; t <= 9; t++) cs[m][t] = cs[m - 1][t] + (rs[m] < t);
    for (int m = 0; m <= N; m++) pide[m] = (m >= 1 && m <= N - 1 && !iniS[m]);
    for (int r = 0; r <= 9; r++) dispo[r] = 0;
    for (int m = 1; m <= N; m++) if (rs[m] % 2 == 0) dispo[rs[m]]++;
    dispo[9] = 1;
    usada[0] = usada[1] = 0;
    nh = 0;
    finY[0] = 1;
    for (int t = 1; t <= 9; t++) cy[0][t] = 0;
}

static bool okI(int m) {
    if (!finY[m]) return false;
    for (int t = 1; t <= 9; t++) if (cy[m][t] > cs[m][t]) return false;
    return true;
}

static bool okII(int m) {
    if (!finY[m + 1]) return false;
    for (int t = 1; t <= 9; t++) if (cy[m + 1][t] < cs[m][t]) return false;
    return true;
}

// e: lugares de Y ya puestos, con un bloque que termina en e. verif: los lugares hasta verif están servidos.
static void rec(int e, int verif) {
    if (hallado && solo_existe) return;
    for (int m = verif + 1; m <= e - 1; m++)
        if (pide[m] && !okI(m) && !okII(m)) return;
    if (e == N + 1) {
        hallado = true;
        if (solo_existe) return;
        Cont c;
        c.h1 = hueco[0]; c.h2 = hueco[1]; c.primera = primera;
        for (int m = 0; m <= N; m++) {
            c.sI[m] = !iniS[m] && okI(m);
            c.sII[m] = !iniS[m] && okII(m);
        }
        for (int m = 1; m <= N + 1; m++) c.y[m] = ys[m];
        lista.push_back(c);
        return;
    }
    int v = e - 1 > verif ? e - 1 : verif;
    for (int r = 0; r <= 9; r++) {
        if (r % 2 == 1 && r != 9) continue;
        if (!dispo[r]) continue;
        dispo[r]--;
        ys[e + 1] = r; finY[e + 1] = 1;
        for (int t = 1; t <= 9; t++) cy[e + 1][t] = cy[e][t] + (r < t);
        rec(e + 1, v);
        dispo[r]++;
    }
    if (e + 2 <= N + 1)
        for (int p = 0; p < 2; p++) {
            if (usada[p]) continue;
            usada[p] = 1;
            int x = p == 0 ? 1 : 5, y = x + 2;
            ys[e + 1] = x; ys[e + 2] = y; finY[e + 1] = 0; finY[e + 2] = 1;
            for (int t = 1; t <= 9; t++) {
                cy[e + 1][t] = cy[e][t] + (x < t);
                cy[e + 2][t] = cy[e + 1][t] + (y < t);
            }
            if (nh == 0) primera = p;
            hueco[nh++] = e + 1;
            rec(e + 2, v);
            nh--;
            usada[p] = 0;
        }
}

static bool tiene_continuacion() {
    prepara();
    solo_existe = true; hallado = false;
    rec(0, 0);
    return hallado;
}

static void todas() {
    prepara();
    solo_existe = false; hallado = false;
    lista.clear();
    rec(0, 0);
}

static bool todoI(const Cont &c, int x, int y) { for (int m = x; m <= y; m++) if (!c.sI[m]) return false; return true; }
static bool todoII(const Cont &c, int x, int y) { for (int m = x; m <= y; m++) if (!c.sII[m]) return false; return true; }

// Devuelve el nombre del esquema si la continuación está en una forma de la lista. Si no, la cadena vacía.
static string forma(const Cont &c) {
    int h1 = c.h1, h2 = c.h2, al1 = 0, al2 = 0, centrales = 0, jc = 0;
    for (int j = 1; j <= N - 1; j++) {
        if (!iniS[j]) continue;
        if (j == h1) al1 = 1;
        else if (j == h1 - 1) al1 = 2;
        else if (j == h2) al2 = 1;
        else if (j == h2 - 1) al2 = 2;
        else if (j >= h1 + 1 && j <= h2 - 2) { centrales++; jc = j; }
        else return "";
    }
    if (centrales > 1) return "";
    int a1 = al1 == 2 ? h1 - 2 : h1 - 1, b1 = al1 == 1 ? h1 + 1 : h1;
    int a2 = al2 == 2 ? h2 - 2 : h2 - 1, b2 = al2 == 1 ? h2 + 1 : h2;
    bool iniI = todoI(c, 0, a1), iniII = a1 >= 1 && todoII(c, 0, a1);
    if (!iniI && !iniII) return "";
    bool finI = todoI(c, b2, N), finII = todoII(c, b2, N);
    if (!finI && !finII) return "";
    string centro = "";
    int modoL = 0, modoR = 0;   // 1 = I, 2 = II
    bool aiaii = al1 == 1 && al2 == 2;
    if (!centrales) {
        if (todoI(c, b1, a2)) { centro = "-"; modoL = modoR = 1; }
        else if (todoII(c, b1, a2)) { centro = "-"; modoL = modoR = 2; }
        else {
            for (int p = b1 + 1; p <= a2 && centro == ""; p++)
                if (todoII(c, b1, p - 1) && todoI(c, p, a2)) { centro = "V"; modoL = 2; modoR = 1; }
            if (centro == "" && aiaii)
                for (int q = b1; q < a2 && centro == ""; q++)
                    if (todoI(c, b1, q) && todoII(c, q + 1, a2)) { centro = "W"; modoL = 1; modoR = 2; }
        }
    } else {
        if (todoII(c, b1, jc - 1) && todoI(c, jc + 1, a2)) { centro = "K1"; modoL = 2; modoR = 1; }
        else if (aiaii && todoI(c, b1, jc - 1) && todoII(c, jc + 1, a2)) { centro = "K3"; modoL = 1; modoR = 2; }
    }
    if (centro == "") return "";
    string t1 = al1 == 0 ? "H" : al1 == 1 ? (modoL == 1 ? "AI" : "KP") : (iniI ? "KP" : "AII");
    string t2 = al2 == 0 ? "H" : al2 == 1 ? (finII ? "KP" : "AI") : (modoR == 1 ? "KP" : "AII");
    return t1 + "." + centro + "." + t2;
}


// ---- Comprobación directa de un destino dado, para el origen que está en rs e iniS ----
// y[1..N+1], huecos g1 < g2. Devuelve true si cada lugar que pide queda servido.
static bool continua(const int *y, int g1, int g2) {
    int c[24][10];
    for (int t = 1; t <= 9; t++) c[0][t] = 0;
    for (int m = 1; m <= N + 1; m++) for (int t = 1; t <= 9; t++) c[m][t] = c[m - 1][t] + (y[m] < t);
    int a[24][10];
    for (int t = 1; t <= 9; t++) a[0][t] = 0;
    for (int m = 1; m <= N; m++) for (int t = 1; t <= 9; t++) a[m][t] = a[m - 1][t] + (rs[m] < t);
    for (int m = 1; m <= N - 1; m++) {
        if (iniS[m]) continue;
        bool uno = (m != g1 && m != g2), dos = (m + 1 != g1 && m + 1 != g2);
        for (int t = 1; t <= 9; t++) { if (c[m][t] > a[m][t]) uno = false; if (c[m + 1][t] < a[m][t]) dos = false; }
        if (!uno && !dos) return false;
    }
    return true;
}

static long long nM = 0, fM_cont = 0, fM_part = 0, nA = 0, fA_cont = 0, fA_part = 0;
static long long nR = 0, escapan = 0, conDos = 0;
static int impresos = 0, MAXIMP = 6;
static int js[8], nj, part[8];
static map<string, long long> tabla;

static void pintaS() {
    printf("  S =");
    for (int m = 1; m <= N; m++) {
        if (iniS[m]) { printf(" {%d,%d}", rs[m], rs[m + 1]); m++; }
        else printf(" %d", rs[m]);
    }
    printf("\n");
}
static void pintaY(const int *y, int g1, int g2, const char *pre) {
    printf("%s", pre);
    for (int m = 1; m <= N + 1; m++) {
        if (m == g1 || m == g2) { printf(" {%d,%d}", y[m], y[m + 1]); m++; }
        else printf(" %d", y[m]);
    }
    printf("\n");
}
// Letras sueltas de un destino (letras de más y 9), de la más pesada a la más liviana.
static vector<int> sueltas() {
    vector<int> v; v.push_back(9);
    for (int m = 1; m <= N; m++) if (rs[m] % 2 == 0) v.push_back(rs[m]);
    sort(v.begin(), v.end()); reverse(v.begin(), v.end());
    return v;
}
// (M1) y (M2) para la pareja en (p-1,p). W* = las p-2 letras sueltas más pesadas.
static bool M1(int p, bool &m2) {
    vector<int> v = sueltas();
    bool m1 = true; m2 = true;
    for (int t = 1; t <= 9; t++) {
        int w = 0; for (int i = 0; i < p - 2 && i < (int)v.size(); i++) w += (v[i] < t);
        if (w > cs[p - 2][t]) m1 = false;
        if (w + (5 < t) + (7 < t) > cs[p][t]) m2 = false;
    }
    return m1;
}
// Destino canónico del Lema M. cc = último lugar del bloque D. Devuelve false si falla (M0).
static bool canonico(int p, int *y, int &g1, int &g2, int &cc) {
    int m = N; cc = -1;
    while (m >= 1) {
        if (m >= 2 && iniS[m - 1]) {
            if (rs[m] == 0 && rs[m - 1] == 0) { m -= 2; continue; }
            cc = m; break;
        }
        if (rs[m] == 0) { m--; continue; }
        cc = m; break;
    }
    if (cc <= p) return false;                 // (M0): hay una letra de rango >= 1 después de p
    vector<int> v = sueltas();
    int q = 0, pos = 1;
    for (; pos <= p - 2; pos++) y[pos] = v[q++];
    y[p - 1] = 5; y[p] = 7; g1 = p - 1;
    for (pos = p + 1; pos <= cc - 1; pos++) y[pos] = v[q++];
    y[cc] = 1; y[cc + 1] = 3; g2 = cc;
    for (pos = cc + 2; pos <= N + 1; pos++) { if (v[q] != 0) return false; y[pos] = v[q++]; }
    return true;
}
static bool partible(int i) {
    if (part[i] >= 0) return part[i];
    int j = js[i]; bool p;
    iniS[j] = 0; p = tiene_continuacion();
    if (!p) { swap(rs[j], rs[j + 1]); p = tiene_continuacion(); swap(rs[j], rs[j + 1]); }
    iniS[j] = 1; prepara();
    return part[i] = p;
}
static void falla(const char *que, int p, const int *y, int g1, int g2) {
    if (impresos >= MAXIMP) return;
    impresos++;
    printf("FALLA %s, p = %d\n", que, p); pintaS(); pintaY(y, g1, g2, "    Y =");
}

static void mira() {
    nj = 0;
    for (int j = 1; j <= N - 1; j++) if (iniS[j]) { part[nj] = -1; js[nj++] = j; }
    if (nj < 1) return;
    prepara();
    // 1. Lema M.
    for (int i = 0; i < nj; i++) {
        int p = js[i] + 1; bool m2;
        if (!M1(p, m2) || !m2) continue;
        int y[24], g1, g2, cc;
        if (!canonico(p, y, g1, g2, cc)) continue;
        nM++;
        bool bien = continua(y, g1, g2);
        if (bien && iniS[cc - 1]) {             // D es una pareja: se parte con una letra de rango >= 1 en segundo lugar
            int j = cc - 1; bool cambio = (rs[cc] == 0);
            iniS[j] = 0; if (cambio) swap(rs[j], rs[j + 1]);
            bien = continua(y, g1, g2);
            if (cambio) swap(rs[j], rs[j + 1]); iniS[j] = 1;
        }
        if (!bien) { fM_cont++; falla("M (continua)", p, y, g1, g2); continue; }
        for (int i2 = 0; i2 < nj; i2++) if (i2 != i && !partible(i2)) { fM_part++; falla("M (partible)", p, y, g1, g2); }
    }
    todas();
    if (lista.empty()) return;
    vector<Cont> Ls = lista;
    prepara();
    if (nj == 2) conDos++;
    for (const Cont &c : Ls) {
        int h1 = c.h1, h2 = c.h2;
        if (c.y[h2] != 1) continue;
        int cyy[24][10];
        for (int t = 1; t <= 9; t++) cyy[0][t] = 0;
        for (int m = 1; m <= N + 1; m++) for (int t = 1; t <= 9; t++) cyy[m][t] = cyy[m - 1][t] + (c.y[m] < t);
        // 2. Lema A.
        for (int i = 0; i < nj; i++) {
            int p = js[i] + 1, ru = rs[p - 1], rv = rs[p];
            if (!(h1 + 2 <= p && p <= h2)) continue;
            if (!c.sII[p - 2]) continue;                                   // (A1), en el lugar p-2
            bool a2 = true;
            for (int m = h1 + 1; m <= p - 2; m++) if (pide[m] && !c.sII[m]) a2 = false;
            if (!a2) continue;                                             // (A1), en los demás lugares
            bool a3 = true;
            for (int t = 1; t <= 9; t++) if (cyy[p - 1][t] - cs[p - 2][t] + (1 < t) + (3 < t) < (ru < t) + (rv < t)) a3 = false;
            if (!a3) continue;                                             // (A2)
            nA++;
            int y[24]; vector<int> resto;
            for (int m = 1; m <= p - 1; m++) y[m] = c.y[m];
            for (int m = p; m <= N + 1; m++) if (m != h2 && m != h2 + 1) resto.push_back(c.y[m]);
            sort(resto.begin(), resto.end());
            y[p] = 1; y[p + 1] = 3;
            for (size_t q = 0; q < resto.size(); q++) y[p + 2 + q] = resto[q];
            if (!continua(y, h1, p)) { fA_cont++; falla("A (continua)", p, y, h1, p); continue; }
            for (int i2 = 0; i2 < nj; i2++) if (js[i2] + 1 <= p - 2 && !partible(i2)) { fA_part++; falla("A (partible)", p, y, h1, p); }
        }
        // 3. Situaciones R.
        if (nj != 2) continue;
        for (int i = 0; i < 2; i++) {
            int j = js[i], p = j + 1, j1 = js[1 - i];
            if (!(j1 == h1 - 1 || j1 == h1)) continue;
            int b1 = (j1 == h1) ? h1 + 1 : h1;
            if (!(b1 <= p - 2 && p <= h2 - 1)) continue;
            if (!c.sII[p - 2] || !c.sI[p]) continue;
            nR++;
            int ru = rs[p - 1], rv = rs[p], x = c.y[p];
            bool m2, m1 = M1(p, m2);
            bool a3 = true, k1 = false, q1 = false;
            for (int t = 1; t <= 9; t++) if (cyy[p - 1][t] - cs[p - 2][t] + (1 < t) + (3 < t) < (ru < t) + (rv < t)) a3 = false;
            for (int o = 0; o < 2; o++) {
                iniS[j] = 0; if (o) swap(rs[j], rs[j + 1]);
                if (continua(c.y, h1, h2)) k1 = true;
                if (o) swap(rs[j], rs[j + 1]); iniS[j] = 1;
                iniS[j1] = 0; if (o) swap(rs[j1], rs[j1 + 1]);
                if (continua(c.y, h1, h2)) q1 = true;
                if (o) swap(rs[j1], rs[j1 + 1]); iniS[j1] = 1;
            }
            (void)x;
            string key = string(m1 ? "M" : "-") + (a3 ? "A" : "-") + (k1 ? "K" : "-") + (q1 ? "Q" : "-") + (m2 ? "" : " sin (M2)");
            tabla[key]++;
            if (!m1 && !a3 && !k1 && !q1) {
                escapan++;
                if (impresos < MAXIMP) {
                    impresos++;
                    printf("ESCAPA, p = %d; partibles: %d %d\n", p, (int)partible(0), (int)partible(1)); pintaS(); pintaY(c.y, h1, h2, "    Y =");
                }
            }
        }
    }
    prepara();
}
static void informe() {
    printf("Lema M: casos %lld; fallas de continuacion %lld; fallas de partible %lld\n", nM, fM_cont, fM_part);
    printf("Lema A: casos %lld; fallas de continuacion %lld; fallas de partible %lld\n", nA, fA_cont, fA_part);
    printf("origenes con dos parejas y continuacion: %lld\n", conDos);
    printf("situaciones R: %lld; escapan: %lld\n", nR, escapan);
    for (auto &p : tabla) printf("tabla: %s: %lld\n", p.first.c_str(), p.second);
}

static void parejas(int j, int nmin, int puestas) {
    if (j >= N) {
        if (puestas >= nmin) mira();
        return;
    }
    parejas(j + 1, nmin, puestas);
    int a = rs[j], b = rs[j + 1];
    if (a <= b && !(a == 1 && b == 3) && !(a == 5 && b == 7)) {
        iniS[j] = 1;
        parejas(j + 2, nmin, puestas + 1);
        iniS[j] = 0;
    }
}

int main(int argc, char **argv) {
    if (argc < 3) return 1;
        string orden = argv[1];
    int K = atoi(argv[2]);
    N = 4 + K;
    for (int m = 0; m < 20; m++) iniS[m] = 0;
    if (orden == "exh") {
        int parte = argc > 4 ? atoi(argv[3]) : 0, partes = argc > 4 ? atoi(argv[4]) : 1;
        long long num = 0;
        vector<int> mas(K, 0);
        while (true) {
            vector<int> w = {1, 3, 5, 7};
            for (int x : mas) w.push_back(2 * x);
            sort(w.begin(), w.end());
            do {
                if (num++ % partes != parte) continue;
                for (int m = 1; m <= N; m++) rs[m] = w[m - 1];
                parejas(1, 0, 0);
            } while (next_permutation(w.begin(), w.end()));
            int i = K - 1;
            while (i >= 0 && mas[i] == 4) i--;
            if (i < 0) break;
            int v = mas[i] + 1;
            for (int x = i; x < K; x++) mas[x] = v;
        }
        printf("exhaustivo, letras de mas %d, parte %d de %d\n", K, parte, partes);
    } else {
        long long casos = atoll(argv[3]);
        mt19937 gen(atoi(argv[4]));
        int nmin = atoi(argv[5]);
        for (long long c = 0; c < casos; c++) {
            vector<int> w = {1, 3, 5, 7};
            for (int x = 0; x < K; x++) w.push_back(2 * (int)(gen() % 5));
            shuffle(w.begin(), w.end(), gen);
            for (int m = 1; m <= N; m++) rs[m] = w[m - 1];
            for (int m = 0; m < 20; m++) iniS[m] = 0;
            // Parejas al azar, de izquierda a derecha.
            int n = 0;
            for (int j = 1; j <= N - 1; j++) {
                int a = rs[j], b = rs[j + 1];
                bool vedada = (min(a, b) == 1 && max(a, b) == 3) || (min(a, b) == 5 && max(a, b) == 7);
                if (!vedada && gen() % 3 != 0) { iniS[j] = 1; n++; j++; }
            }
            if (n < nmin) continue;
            mira();
        }
        printf("al azar, letras de mas %d, casos %lld, semilla %s, parejas minimas %d\n", K, casos, argv[4], nmin);
    }
    informe();
    return 0;
}
