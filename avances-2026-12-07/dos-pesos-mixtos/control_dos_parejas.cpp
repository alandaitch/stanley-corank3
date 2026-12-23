// control_dos_parejas.cpp
// Control de la nota DOS_PAREJAS.md. Ningún humano revisó este programa.
//
// Recorre orígenes por rangos. Especiales: 1, 3, 5, 7. Letras de más: 0, 2, 4, 6, 8. Letra nueva: 9.
// Para cada origen con exactamente dos parejas y con continuación:
//   1. Compara las formas simples de (M1), (M2), (M1') y (M2') con las directas.
//   2. Comprueba el Lema Id: arma el destino identidad y lo prueba contra el origen sin parejas.
//   3. Recorre las formas del caso que queda y sigue los pasos de la prueba del Teorema D.
//      Cada paso se comprueba con una búsqueda directa o con un destino armado.
//   4. Comprueba el Teorema D directo: busca una pareja partible en el origen.
//
// Uso:
//   control_dos_parejas exh K [PARTE PARTES]    todos los orígenes con K letras de más
//   control_dos_parejas fam K [PARTE PARTES]    letras de más de rangos 0 y 2 solamente
//   control_dos_parejas azar K CASOS SEMILLA NMIN
// Con la variable de entorno SOLO00, mira solo orígenes con una pareja {0,0}.
// Compilar: c++ -O2 -std=c++17 -o control_dos_parejas control_dos_parejas.cpp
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

static bool SOLO00 = false;
static long long o2 = 0, nId = 0, fId = 0, nCmp = 0, fCmp = 0, nF = 0, fallos = 0;
static int impF = 0;
static const int ESP[10] = {0, 4, 3, 3, 2, 2, 1, 1, 0, 0};   // especiales de rango >= t
static void fallo(const char *que, const Cont *c) {
    fallos++;
    if (impF < 20) { impF++; printf("FALLA: %s\n", que); pintaS(); if (c) pintaY(c->y, c->h1, c->h2, "    Y ="); }
}
// Letras de rango >= t en los lugares x..y de S.
static int sd(int x, int y, int t) { int n = 0; for (int m = x; m <= y; m++) n += (rs[m] >= t); return n; }
// Formas simples, para la pareja en (p-1,p).
static bool M0s(int p) { return sd(p + 1, N, 1) > 0; }
static bool M1s(int p) { for (int t = 1; t <= 5; t++) if (sd(p - 1, N, t) <= ESP[t] - 2) return false; return true; }
static bool M2s(int p) { int a5 = 0, a7 = 0; for (int m = 1; m <= p; m++) { a5 += (rs[m] <= 5); a7 += (rs[m] <= 7); } return a5 >= 1 && a7 >= 2; }
static bool M0p(int p) { return sd(1, p - 2, 1) > 0; }
static bool M1ps(int p) { for (int t = 1; t <= 5; t++) if (sd(1, p, t) <= ESP[t] - 2) return false; return true; }
static bool M2ps(int p) { int a5 = 0, a7 = 0; for (int m = p - 1; m <= N; m++) { a5 += (rs[m] <= 5); a7 += (rs[m] <= 7); } return a5 >= 1 && a7 >= 2; }
// (M1') y (M2') directas. Pide (M0'), que da p >= 3.
static bool M1pd(int p, bool &m2) {
    int tau = N - p; vector<int> v = sueltas(); bool m1 = true; m2 = true;
    for (int t = 1; t <= 9; t++) {
        int w = 0; for (int q = 0; q < tau && q < (int)v.size(); q++) w += (v[q] < t);
        if (w > cs[N][t] - cs[p][t]) m1 = false;
        if (w + (5 < t) + (7 < t) > cs[N][t] - cs[p - 2][t]) m2 = false;
    }
    return m1;
}
// Lema Id: ¿a y b están antes que e y f, o al revés?
static bool idAplica(int &al, int &ep) {
    int pos[10] = {0};
    for (int m = 1; m <= N; m++) if (rs[m] % 2 == 1) pos[rs[m]] = m;
    al = min(pos[1], pos[3]); ep = min(pos[5], pos[7]);
    return max(pos[1], pos[3]) < ep || max(pos[5], pos[7]) < al;
}
static void idDestino(int al, int ep, int *y, int &g1, int &g2) {
    int q = 1; g1 = g2 = 0;
    for (int m = 1; m <= N; m++) {
        int r = rs[m];
        if (r == 1 || r == 3) { if (m == al) { g1 = q; y[q++] = 1; y[q++] = 3; } continue; }
        if (r == 5 || r == 7) { if (m == ep) { g2 = q; y[q++] = 5; y[q++] = 7; } continue; }
        y[q++] = r;
    }
    y[q++] = 9;
}
static long long sinPart = 0;
static void mira() {
    nj = 0;
    for (int j = 1; j <= N - 1; j++) if (iniS[j]) { part[nj] = -1; js[nj++] = j; }
    if (nj != 2) return;
    bool z[2];
    for (int i = 0; i < 2; i++) z[i] = (rs[js[i]] == 0 && rs[js[i] + 1] == 0);
    if (SOLO00 && !z[0] && !z[1]) return;
    todas();
    if (lista.empty()) return;
    vector<Cont> Ls = lista;
    prepara();
    o2++;
    // 1. Formas simples contra formas directas.
    for (int i = 0; i < 2; i++) {
        int p = js[i] + 1; bool m2, m1;
        if (M0s(p)) { m1 = M1(p, m2); nCmp++; if (m1 != M1s(p) || m2 != M2s(p)) { fCmp++; fallo("formas simples de (M1), (M2)", NULL); } }
        if (M0p(p)) { m1 = M1pd(p, m2); nCmp++; if (m1 != M1ps(p) || m2 != M2ps(p)) { fCmp++; fallo("formas simples de (M1'), (M2')", NULL); } }
    }
    // 2. Lema Id.
    int al, ep; bool id = idAplica(al, ep);
    if (id) {
        int y[24], g1, g2; idDestino(al, ep, y, g1, g2);
        nId++;
        iniS[js[0]] = iniS[js[1]] = 0;
        bool bien = continua(y, g1, g2);
        iniS[js[0]] = iniS[js[1]] = 1;
        if (!bien) { fId++; fallo("Lema Id", NULL); }
    }
    // 3. Formas del caso que queda.
    for (const Cont &c : Ls) {
        int h1 = c.h1, h2 = c.h2;
        if (c.y[h2] != 1) continue;
        int cyy[24][10];
        for (int t = 1; t <= 9; t++) cyy[0][t] = 0;
        for (int m = 1; m <= N + 1; m++) for (int t = 1; t <= 9; t++) cyy[m][t] = cyy[m - 1][t] + (c.y[m] < t);
        for (int i = 0; i < 2; i++) {
            int j = js[i], p = j + 1, j1 = js[1 - i];
            if (!(j1 == h1 - 1 || j1 == h1)) continue;
            int b1 = (j1 == h1) ? h1 + 1 : h1;
            if (!(b1 <= p - 2 && p <= h2 - 1)) continue;
            if (!c.sI[p]) continue;
            bool a1 = true;
            for (int m = b1; m <= p - 2; m++) if (pide[m] && !c.sII[m]) a1 = false;
            if (!a1) continue;
            nF++;
            bool m2, m1 = M1(p, m2), m2p, m1p = M1pd(p, m2p);
            if (!M0s(p) || !m2) fallo("(M0) o (M2) de la pareja central", &c);
            if (!M0p(p) || !m2p) fallo("(M0') o (M2') de la pareja central", &c);
            if (m1) { tabla["1. vale (M1): Lema M"]++; if (!partible(1 - i)) fallo("Lema M", &c); continue; }
            if (m1p) { tabla["2. vale (M1'): Lema M'"]++; if (!partible(1 - i)) fallo("Lema M'", &c); continue; }
            if (!(rs[p - 1] == 0 && rs[p] == 0)) { fallo("la pareja central no es {0,0}", &c); continue; }
            int nzA = 0, espA = 0, nzT = 0, espT = 0;
            for (int m = 1; m <= p - 2; m++) { nzA += (rs[m] > 0); espA += (rs[m] % 2); }
            for (int m = p + 1; m <= N; m++) { nzT += (rs[m] > 0); espT += (rs[m] % 2); }
            bool alfa = (nzA == 2 && espA == 2), beta = (nzT == 2 && espT == 2);
            if (!alfa && !beta) { fallo("ni (alfa) ni (beta)", &c); continue; }
            iniS[j] = 0; bool k1 = continua(c.y, h1, h2); iniS[j] = 1;
            if (alfa) {
                tabla["3. (alfa): E <= 1"]++;
                bool e1 = true;
                for (int t = 1; t <= 9; t++) if (cyy[p - 1][t] - cs[p - 2][t] > 1) e1 = false;
                if (!e1 || !k1) fallo("(alfa)", &c);
                continue;
            }
            if (id) { tabla["4. (beta), Lema Id"]++; if (!partible(0) || !partible(1)) fallo("(beta), Lema Id", &c); continue; }
            if (k1) { tabla["5. (beta), cuenta K1"]++; continue; }
            // Quedan (d*) y (e*).
            vector<int> nz;
            for (int m = p + 1; m <= N + 1; m++) if (c.y[m] != 0 && c.y[m] != 1 && c.y[m] != 3) nz.push_back(c.y[m]);
            bool forma_de = (nz.size() == 1 && nz[0] == 2);
            bool hay1 = false, hay3 = false;
            for (int m = 1; m <= p - 2; m++) { if (rs[m] == 1) hay1 = true; if (rs[m] != 0 && rs[m] != 1 && rs[m] != 2 && rs[m] != 5 && rs[m] != 7) forma_de = false; }
            for (int m = p + 1; m <= N; m++) if (rs[m] == 3) hay3 = true;
            if (!forma_de || !hay1 || !hay3) { fallo("no es (d*) ni (e*)", &c); continue; }
            int p1 = j1 + 1; bool m2q, m1q = M0s(p1) && M1(p1, m2q);
            bool mq = m1q && m2q;
            if (mq != (sd(j1, p - 2, 1) > 0)) fallo("criterio de (M1) para la pareja alineada", &c);
            if (mq) { tabla["6. (d*), (e*): Lema M con la pareja alineada"]++; if (!partible(i)) fallo("Lema M con la pareja alineada", &c); continue; }
            tabla["7. (d*), (e*): cambio de g por z'"]++;
            if (!(rs[j1] == 0 && rs[j1 + 1] == 0 && j1 == h1 - 1)) { fallo("la pareja alineada no es {0,0} en (h1-1,h1)", &c); continue; }
            int y[24]; bool hay9 = false;
            for (int m = 1; m <= p; m++) { y[m] = c.y[m]; if (y[m] == 9) { y[m] = 2; hay9 = true; } }
            int cc = N; while (cc > p && rs[cc] == 0) cc--;
            if (!hay9 || cc < p + 2) { fallo("el cambio no se puede armar", &c); continue; }
            int q = p + 1; y[q++] = 9; while (q <= cc - 1) y[q++] = 0;
            y[cc] = 1; y[cc + 1] = 3; for (q = cc + 2; q <= N + 1; q++) y[q] = 0;
            vector<int> u(y + 1, y + N + 2), w(c.y + 1, c.y + N + 2);
            sort(u.begin(), u.end()); sort(w.begin(), w.end());
            iniS[j] = 0; bool bien = (u == w) && continua(y, h1, cc); iniS[j] = 1;
            if (!bien) fallo("el destino del cambio no continua", &c);
        }
    }
    prepara();
    // 4. Teorema D, directo: alguna de las dos parejas es partible.
    if (!partible(0) && !partible(1)) { sinPart++; fallo("Teorema D directo: ninguna pareja es partible", NULL); }
}
static void informe() {
    printf("origenes con dos parejas y continuacion: %lld\n", o2);
    printf("comparaciones de formas simples: %lld; distintas: %lld\n", nCmp, fCmp);
    printf("Lema Id: casos %lld; fallas %lld\n", nId, fId);
    printf("formas del caso que queda: %lld\n", nF);
    for (auto &p : tabla) printf("paso %s: %lld\n", p.first.c_str(), p.second);
    printf("origenes sin pareja partible: %lld\n", sinPart);
    printf("fallas en total: %lld\n", fallos);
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
    SOLO00 = getenv("SOLO00") != NULL;
    int K = atoi(argv[2]);
    N = 4 + K;
    for (int m = 0; m < 20; m++) iniS[m] = 0;
    int tope = (orden == "fam") ? 1 : 4;
    if (orden == "exh" || orden == "fam") {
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
            while (i >= 0 && mas[i] == tope) i--;
            if (i < 0) break;
            int v = mas[i] + 1;
            for (int x = i; x < K; x++) mas[x] = v;
        }
        printf("%s, letras de mas %d, parte %d de %d\n", orden == "fam" ? "familia de rangos 0 y 2" : "exhaustivo", K, parte, partes);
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
