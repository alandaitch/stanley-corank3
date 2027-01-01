// revision_complementos.cpp
//
// Revisión independiente de COMPLEMENTOS_HIPOTESIS_U.md (23 de diciembre de 2026).
// Lo escribió el revisor desde las definiciones de las notas undécima a decimosexta.
// No usa programas de las notas ni del autor.
//
// Compilar: c++ -O2 -std=c++17 -o revision_complementos revision_complementos.cpp
//
// Órdenes.
//   ternas: recorre las 26 ternas por la regla de los modos.
//     Compara con la lista de la decimotercera. Da las clases y la imagen de las formas 1 a 7.
//   abstracto NMAX: recorre los datos abstractos con 3 <= N <= NMAX.
//     Un dato tiene N, las parejas de S y los huecos de Y.
//     Tiene además los modos que sirven a cada lugar de la frontera de S.
//     Comprueba la Proposición de la forma inversa en cada dato.
//   palabras KMAX: recorre toda palabra de rangos con k <= KMAX.
//     Decide «tiene continuación» con una búsqueda sobre el destino.
//     Comprueba el Corolario R y su tercera parte, en w y en su inversa.
//     Mira la continuación, las parejas partidas, «partible» y «caso mínimo».
//   pares KMAX [MOD]: recorre todo par (S,Y) por rangos con k <= KMAX.
//     Con MOD > 1, en k = KMAX toma una muestra cerrada bajo inversión.
//     Entra w si h(min(w, w^R)) es divisible por MOD. h es una mezcla fija.
//     Comprueba (S1), (S3), el Lema de las puntas, las formas y los esquemas.
//     Comprueba la cuenta K1 en las dos direcciones y su corolario.
//     Comprueba (R3) y «partible con la misma Y».
//
// Convenciones: undécima nota, §1; duodécima, §1.
// Rangos de las clases 0 a 4: 0, 2, 4, 6 y 8.
// Rangos de a, b, e, f y g: 1, 3, 5, 7 y 9.
// L_t(X) cuenta las letras de X con rango menor que t, con t = 1..9.
// Los nueve valores van en un entero de 64 bits, cinco bits por umbral.
// El bit alto de cada umbral es de guarda. Permite comparar los nueve juntos.

#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#include <string>
#include <map>
#include <set>
#include <array>
#include <unordered_map>
#include <functional>
#include <sys/resource.h>
using namespace std;
typedef uint64_t u64;

static u64 UV[10], HG;
static inline bool geq(u64 A, u64 B) { return (((A | HG) - B) & HG) == HG; }  // A_t >= B_t en todo t
static inline int lane(u64 A, int t) { return (int)((A >> (5 * (t - 1))) & 15); }
static void initVec() {
    HG = 0;
    for (int t = 1; t <= 9; t++) HG |= 1ULL << (5 * (t - 1) + 4);
    for (int r = 0; r <= 9; r++) {
        UV[r] = 0;
        for (int t = r + 1; t <= 9; t++) UV[r] |= 1ULL << (5 * (t - 1));
    }
}
static double cpu() {
    struct rusage u;
    getrusage(RUSAGE_SELF, &u);
    return u.ru_utime.tv_sec + u.ru_utime.tv_usec * 1e-6 + u.ru_stime.tv_sec + u.ru_stime.tv_usec * 1e-6;
}

static long long FALLAS = 0;
#define CHECK(cond, ...)                                              \
    do {                                                              \
        if (!(cond)) {                                                \
            FALLAS++;                                                 \
            if (FALLAS <= 30) {                                       \
                printf("FALLA linea %d: ", __LINE__);                 \
                printf(__VA_ARGS__);                                  \
                printf("\n");                                         \
            }                                                         \
        }                                                             \
    } while (0)

// ------------------------------------------------------------------------------------------
// Palabras de rangos. Lugares 1..N. ps[j] = 1 si una pareja ocupa los lugares j y j+1.
// Dentro de una pareja, el orden canónico es (menor, mayor).
// ------------------------------------------------------------------------------------------
struct Word {
    int N;
    int r[18];
    bool ps[18];
};

static u64 keyOf(const Word& w) {
    u64 k = (u64)w.N;
    for (int i = 1; i <= w.N; i++) k |= (u64)w.r[i] << (4 * i);
    for (int j = 1; j < w.N; j++)
        if (w.ps[j]) k |= 1ULL << (40 + j);
    return k;
}
static void fromKey(u64 k, Word& w) {
    w.N = (int)(k & 15);
    for (int j = 0; j < 18; j++) w.ps[j] = false;
    for (int i = 1; i <= w.N; i++) w.r[i] = (int)((k >> (4 * i)) & 15);
    for (int j = 1; j < w.N; j++) w.ps[j] = (k >> (40 + j)) & 1;
}
// La inversa: los bloques en el orden inverso (duodécima nota, §2).
static Word reverseW(const Word& w) {
    Word v;
    v.N = w.N;
    for (int j = 0; j < 18; j++) v.ps[j] = false;
    int pos = 0, i = w.N;
    while (i >= 1) {
        if (i >= 2 && w.ps[i - 1]) {
            v.r[pos + 1] = w.r[i - 1];
            v.r[pos + 2] = w.r[i];
            v.ps[pos + 1] = true;
            pos += 2;
            i -= 2;
        } else {
            v.r[pos + 1] = w.r[i];
            pos += 1;
            i -= 1;
        }
    }
    return v;
}
// Parte la pareja de los lugares j, j+1. o = 0: va primero r[j]; o = 1: va primero r[j+1].
static Word splitW(const Word& w, int j, int o) {
    Word v = w;
    v.ps[j] = false;
    if (o == 1) {
        v.r[j] = w.r[j + 1];
        v.r[j + 1] = w.r[j];
    }
    return v;
}
static bool looseAt(const Word& w, int i) { return !(w.ps[i]) && !(i >= 2 && w.ps[i - 1]); }
// Quita la letra suelta del lugar i.
static Word removeW(const Word& w, int i) {
    Word v;
    v.N = w.N - 1;
    for (int j = 0; j < 18; j++) v.ps[j] = false;
    int pos = 0;
    for (int a = 1; a <= w.N; a++) {
        if (a == i) continue;
        pos++;
        v.r[pos] = w.r[a];
        v.ps[pos] = (a < w.N) ? w.ps[a] : false;
    }
    return v;
}
static int numPairs(const Word& w) {
    int n = 0;
    for (int j = 1; j < w.N; j++) n += w.ps[j];
    return n;
}

// Genera toda palabra con las letras 1, 3, 5 y 7 una vez.
// c[0..4] cuenta las letras de más de rango 0, 2, 4, 6 y 8.
// Las parejas {1,3} y {5,7} no son parejas de S.
static void genRec(Word& w, int pos, int rem[10], int left, const function<void(const Word&)>& cb) {
    if (left == 0) {
        w.N = pos;
        w.ps[pos] = false;
        cb(w);
        return;
    }
    for (int r = 0; r <= 8; r++)
        if (rem[r] > 0) {
            rem[r]--;
            w.r[pos + 1] = r;
            w.ps[pos + 1] = false;
            genRec(w, pos + 1, rem, left - 1, cb);
            rem[r]++;
        }
    if (left >= 2)
        for (int r1 = 0; r1 <= 8; r1++)
            for (int r2 = r1; r2 <= 8; r2++) {
                if (r1 == 1 && r2 == 3) continue;
                if (r1 == 5 && r2 == 7) continue;
                if (r1 == r2) {
                    if (rem[r1] < 2) continue;
                } else if (rem[r1] < 1 || rem[r2] < 1)
                    continue;
                rem[r1]--;
                rem[r2]--;
                w.r[pos + 1] = r1;
                w.r[pos + 2] = r2;
                w.ps[pos + 1] = true;
                w.ps[pos + 2] = false;
                genRec(w, pos + 2, rem, left - 2, cb);
                w.ps[pos + 1] = false;
                rem[r1]++;
                rem[r2]++;
            }
}
static void genWords(const int c[5], const function<void(const Word&)>& cb) {
    int rem[10] = {0};
    for (int i = 0; i < 5; i++) rem[2 * i] = c[i];
    rem[1] = rem[3] = rem[5] = rem[7] = 1;
    int left = 4;
    for (int i = 0; i < 5; i++) left += c[i];
    Word w;
    w.N = 0;
    for (int j = 0; j < 18; j++) w.ps[j] = false;
    genRec(w, 0, rem, left, cb);
}
static void forMultisets(int k, const function<void(const int*)>& cb) {
    int c[5];
    for (c[0] = 0; c[0] <= k; c[0]++)
        for (c[1] = 0; c[0] + c[1] <= k; c[1]++)
            for (c[2] = 0; c[0] + c[1] + c[2] <= k; c[2]++)
                for (c[3] = 0; c[0] + c[1] + c[2] + c[3] <= k; c[3]++) {
                    c[4] = k - c[0] - c[1] - c[2] - c[3];
                    cb(c);
                }
}

// ------------------------------------------------------------------------------------------
// «Tiene continuación»: búsqueda sobre el destino, bloque por bloque, con memoria.
// El estado tiene las letras de Y ya puestas, por rango.
// Tiene además una marca: el lugar actual de S todavía pide el modo II.
// Reglas de la undécima nota, §1. Sea m un lugar de la frontera de S, con 1 <= m <= N-1.
// La regla (i) pide m en la frontera de Y y L(Y_m) <= L(S_m).
// La regla (ii) pide m+1 en la frontera de Y y L(Y_{m+1}) >= L(S_m).
// ------------------------------------------------------------------------------------------
static int gN;
static u64 gLS[20];
static bool gdS[20];
static int gc[5], grad[5], gu[5];
static uint8_t memoV[16384];
static uint32_t memoS[16384];
static uint32_t stampC = 0;

static bool dfs(int base, int fl, int size, u64 LY, int pf) {
    if (size == gN + 1) return true;
    int idx = (((base << 3) | fl) << 1) | pf;
    if (memoS[idx] == stampC) return memoV[idx];
    memoS[idx] = stampC;
    memoV[idx] = 0;
    for (int i = 0; i < 5; i++)
        if (gu[i] < gc[i]) {  // una letra de más, suelta
            u64 n = LY + UV[2 * i];
            if (pf && !geq(n, gLS[size])) continue;
            int np = size + 1, npf = 0;
            if (np <= gN - 1 && gdS[np]) npf = !geq(gLS[np], n);
            gu[i]++;
            bool ok = dfs(base + grad[i], fl, np, n, npf);
            gu[i]--;
            if (ok) {
                memoV[idx] = 1;
                return true;
            }
        }
    if (!(fl & 4)) {  // la letra nueva g
        u64 n = LY;
        if (!(pf && !geq(n, gLS[size]))) {
            int np = size + 1, npf = 0;
            if (np <= gN - 1 && gdS[np]) npf = !geq(gLS[np], n);
            if (dfs(base, fl | 4, np, n, npf)) {
                memoV[idx] = 1;
                return true;
            }
        }
    }
    if (!pf)
        for (int q = 0; q < 2; q++)
            if (!(fl & (1 << q))) {  // las parejas {a,b} y {e,f} del destino
                u64 n = LY + (q == 0 ? (UV[1] + UV[3]) : (UV[5] + UV[7]));
                int m = size + 1;
                if (m <= gN - 1 && gdS[m] && !geq(n, gLS[m])) continue;
                int np = size + 2, npf = 0;
                if (np <= gN - 1 && gdS[np]) npf = !geq(gLS[np], n);
                if (dfs(base, fl | (1 << q), np, n, npf)) {
                    memoV[idx] = 1;
                    return true;
                }
            }
    return false;
}
static bool contDP(const Word& w) {
    gN = w.N;
    gLS[0] = 0;
    for (int i = 1; i <= w.N; i++) gLS[i] = gLS[i - 1] + UV[w.r[i]];
    for (int m = 0; m <= w.N; m++) gdS[m] = true;
    for (int j = 1; j < w.N; j++)
        if (w.ps[j]) gdS[j] = false;
    for (int i = 0; i < 5; i++) gc[i] = 0;
    for (int i = 1; i <= w.N; i++)
        if (w.r[i] % 2 == 0) gc[w.r[i] / 2]++;
    int rad = 1;
    for (int i = 0; i < 5; i++) {
        grad[i] = rad;
        rad *= (gc[i] + 1);
        gu[i] = 0;
    }
    stampC++;
    return dfs(0, 0, 0, 0, 0);
}

// ------------------------------------------------------------------------------------------
// Datos de un par: frontera de S, parejas de S y huecos de Y.
// Tiene además los modos que sirven a cada lugar.
// M[m]: bit 1 = el modo I sirve a m; bit 2 = el modo II sirve a m.
// ------------------------------------------------------------------------------------------
struct Frame {
    int N, h1, h2;
    bool dS[20], ps[20], dY[20];
    uint8_t M[20];
};
struct Puntas {
    int a1, b1, a2, b2;
};
static Puntas puntas(const Frame& f) {  // decimotercera nota, §3
    Puntas P;
    P.a1 = f.dS[f.h1 - 1] ? f.h1 - 1 : f.h1 - 2;
    P.b1 = f.dS[f.h1] ? f.h1 : f.h1 + 1;
    P.a2 = f.dS[f.h2 - 1] ? f.h2 - 1 : f.h2 - 2;
    P.b2 = f.dS[f.h2] ? f.h2 : f.h2 + 1;
    return P;
}
static inline bool okAll(const Frame& f, int lo, int hi, int mode) {
    for (int m = lo; m <= hi; m++)
        if (f.dS[m] && !(f.M[m] & mode)) return false;
    return true;
}
static inline int prevS(const Frame& f, int p) {
    int m = p - 1;
    while (m >= 0 && !f.dS[m]) m--;
    return m;
}
static inline int nextS(const Frame& f, int q) {
    int m = q + 1;
    while (m <= f.N && !f.dS[m]) m++;
    return m;
}
static inline uint8_t swapM(uint8_t v) { return (uint8_t)(((v & 1) << 1) | ((v & 2) >> 1)); }

// Una forma: modos de los tramos inicial y final, centro y p o q.
// El centro va de 1 a 4: (c1) a (c4).
static inline int enc(int M0, int Mf, int kind, int par) { return ((M0 * 4 + Mf) * 8 + kind) * 32 + par; }
static inline void dec(int code, int& M0, int& Mf, int& kind, int& par) {
    par = code % 32;
    kind = (code / 32) % 8;
    Mf = (code / 256) % 4;
    M0 = code / 1024;
}
// Todas las formas (G1) a (G3) de la decimotercera nota, §4, con estos modos.
static void forms(const Frame& f, vector<int>& out) {
    out.clear();
    Puntas P = puntas(f);
    int ini[2], ni = 0, fin[2], nf = 0;
    for (int M = 1; M <= 2; M++) {
        if (okAll(f, 0, P.a1, M)) ini[ni++] = M;
        if (okAll(f, P.b2, f.N, M)) fin[nf++] = M;
    }
    if (!ni || !nf) return;
    int cen[64][2], nc = 0;
    if (okAll(f, P.b1, P.a2, 1)) { cen[nc][0] = 1; cen[nc][1] = 0; nc++; }
    if (okAll(f, P.b1, P.a2, 2)) { cen[nc][0] = 2; cen[nc][1] = 0; nc++; }
    for (int p = P.b1 + 1; p <= P.a2; p++)
        if (f.dS[p]) {
            int pp = prevS(f, p);
            if (pp >= P.b1 && okAll(f, P.b1, pp, 2) && okAll(f, p, P.a2, 1)) { cen[nc][0] = 3; cen[nc][1] = p; nc++; }
        }
    for (int q = P.b1; q < P.a2; q++)
        if (f.dS[q]) {
            int qq = nextS(f, q);
            if (qq <= P.a2 && okAll(f, P.b1, q, 1) && okAll(f, qq, P.a2, 2)) { cen[nc][0] = 4; cen[nc][1] = q; nc++; }
        }
    for (int a = 0; a < ni; a++)
        for (int b = 0; b < nf; b++)
            for (int c = 0; c < nc; c++) out.push_back(enc(ini[a], fin[b], cen[c][0], cen[c][1]));
    sort(out.begin(), out.end());
}
// La imagen que da la Proposición de la forma inversa.
static int mapForm(const Frame& f, int code, bool wrong = false) {
    int M0, Mf, kind, par;
    dec(code, M0, Mf, kind, par);
    int nk = kind, np = 0;
    if (kind == 1) nk = wrong ? 1 : 2;
    else if (kind == 2) nk = wrong ? 2 : 1;
    else if (kind == 3) np = f.N - prevS(f, par);  // p^R = N - p'
    else if (kind == 4) np = f.N - nextS(f, par);  // q^R = N - q'
    return enc(3 - Mf, 3 - M0, nk, np);
}
// El dato invertido según (S1): lugares m -> N-m, huecos h -> N+1-h, modos I <-> II.
static void invFrame(const Frame& f, Frame& g) {
    g.N = f.N;
    g.h1 = f.N + 1 - f.h2;
    g.h2 = f.N + 1 - f.h1;
    for (int j = 0; j < 20; j++) g.ps[j] = false;
    for (int m = 0; m <= f.N; m++) g.dS[m] = f.dS[f.N - m];
    for (int j = 1; j < f.N; j++)
        if (f.ps[j]) g.ps[f.N - j] = true;
    for (int m = 0; m <= f.N + 1; m++) g.dY[m] = f.dY[f.N + 1 - m];
    for (int m = 0; m <= f.N; m++) g.M[m] = f.dS[f.N - m] ? swapM(f.M[f.N - m]) : 0;
}
// Tipos de hueco (decimotercera nota, §5): H = 0, AI = 1, AII = 2, KP = 3.
// Centros: — = 0, V = 1, K1 = 2, W = 3, K3 = 4.
static const char* TN[4] = {"H", "AI", "AII", "KP"};
static const char* CN[5] = {"—", "V", "K1", "W", "K3"};
static int gapType(const Frame& f, int h, int mb, int ma, bool& okRow) {
    int al = 0;
    if (h <= f.N - 1 && f.ps[h]) al = 1;            // pareja de S en h y h+1
    else if (h - 1 >= 1 && f.ps[h - 1]) al = 2;     // pareja de S en h-1 y h
    okRow = true;
    if (al == 0) {
        if (!(mb == 1 && ma == 2)) okRow = false;
        return 0;
    }
    if (al == 1) {
        if (mb != 1) okRow = false;
        return ma == 1 ? 1 : 3;
    }
    if (ma != 2) okRow = false;
    return mb == 1 ? 3 : 2;
}
static int schemeOf(const Frame& f, int code, bool& okRows) {
    int M0, Mf, kind, par;
    dec(code, M0, Mf, kind, par);
    int first, last, cen;
    if (kind == 1) { first = 1; last = 1; cen = 0; }
    else if (kind == 2) { first = 2; last = 2; cen = 0; }
    else if (kind == 3) { first = 2; last = 1; cen = (par - prevS(f, par) == 1) ? 1 : 2; }
    else { first = 1; last = 2; cen = (nextS(f, par) - par == 1) ? 3 : 4; }
    bool o1, o2;
    int t1 = gapType(f, f.h1, M0, first, o1);
    int t2 = gapType(f, f.h2, last, Mf, o2);
    okRows = o1 && o2;
    return t1 * 100 + cen * 10 + t2;
}
static int barT(int t) { return t == 1 ? 2 : (t == 2 ? 1 : t); }
static int invScheme(int s) {
    int t1 = s / 100, c = (s / 10) % 10, t2 = s % 10;
    return barT(t2) * 100 + c * 10 + barT(t1);
}
static string schemeName(int s) {
    return string(TN[s / 100]) + "." + CN[(s / 10) % 10] + "." + TN[s % 10];
}
static int schemePairs(int s) {
    int t1 = s / 100, c = (s / 10) % 10, t2 = s % 10;
    return (t1 != 0) + (t2 != 0) + ((c == 2 || c == 4) ? 1 : 0);
}
// La lista de esquemas de la decimotercera nota, §5, copiada del texto.
static const char* LISTA13[26] = {
    "H.V.H",
    "AI.—.H", "KP.V.H", "AII.V.H", "H.V.AI", "H.V.KP", "H.—.AII", "H.K1.H",
    "AI.—.AI", "AI.—.KP", "AI.W.AII", "KP.V.AI", "KP.V.KP", "KP.—.AII", "AII.V.AI", "AII.V.KP", "AII.—.AII",
    "KP.K1.H", "AII.K1.H", "H.K1.AI", "H.K1.KP",
    "KP.K1.AI", "KP.K1.KP", "AII.K1.AI", "AII.K1.KP", "AI.K3.AII"};
static const int LISTA13_N[26] = {0, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3};
static map<string, int> LISTA;
static bool simetrico(const map<int, long long>& m);

// Tramos de una forma, (G4), cobertura de la frontera y juntas.
struct FormInfo {
    bool cover, g4, allJunta, juntaOk;
};
static FormInfo formChecks(const Frame& f, int code) {
    FormInfo R{true, true, true, true};
    int M0, Mf, kind, par;
    dec(code, M0, Mf, kind, par);
    Puntas P = puntas(f);
    vector<array<int, 3>> T;
    T.push_back({0, P.a1, M0});
    if (kind == 1) T.push_back({P.b1, P.a2, 1});
    else if (kind == 2) T.push_back({P.b1, P.a2, 2});
    else if (kind == 3) {
        int pp = prevS(f, par);
        T.push_back({P.b1, pp, 2});
        T.push_back({par, P.a2, 1});
    } else {
        int qq = nextS(f, par);
        T.push_back({P.b1, par, 1});
        T.push_back({qq, P.a2, 2});
    }
    T.push_back({P.b2, f.N, Mf});
    int tr[20];
    for (int m = 0; m <= f.N; m++) tr[m] = -1;
    for (int i = 0; i < (int)T.size(); i++)
        for (int m = T[i][0]; m <= T[i][1]; m++)
            if (f.dS[m]) {
                if (tr[m] != -1) R.cover = false;
                tr[m] = i;
            }
    for (int m = 0; m <= f.N; m++)
        if (f.dS[m] && tr[m] == -1) R.cover = false;
    auto pairPlace = [&](int pl) { return pl == f.h1 || pl == f.h1 + 1 || pl == f.h2 || pl == f.h2 + 1; };
    for (auto& t : T) {
        if (t[2] == 1) {
            for (int pl = t[0] + 1; pl <= t[1]; pl++)
                if (pairPlace(pl)) R.g4 = false;
        } else {
            for (int pl = t[0] + 2; pl <= t[1] + 1; pl++)
                if (pairPlace(pl)) R.g4 = false;
        }
    }
    for (int j = 1; j < f.N; j++)
        if (f.ps[j]) {
            if (tr[j - 1] == tr[j + 1]) {
                R.allJunta = false;
            } else {
                bool aligned = (j == f.h1 - 1 || j == f.h1 || j == f.h2 - 1 || j == f.h2);
                bool central = (kind == 3 && par - prevS(f, par) == 2 && j == par - 1) ||
                               (kind == 4 && nextS(f, par) - par == 2 && j == par + 1);
                if (!(aligned || central)) R.juntaOk = false;
            }
        }
    return R;
}
static bool sameFrame(const Frame& a, const Frame& b) {
    if (a.N != b.N || a.h1 != b.h1 || a.h2 != b.h2) return false;
    for (int m = 0; m <= a.N; m++)
        if (a.dS[m] != b.dS[m] || a.M[m] != b.M[m]) return false;
    for (int j = 1; j < a.N; j++)
        if (a.ps[j] != b.ps[j]) return false;
    for (int m = 0; m <= a.N + 1; m++)
        if (a.dY[m] != b.dY[m]) return false;
    return true;
}

// Comprobaciones comunes a un dato y su inverso. Devuelve la cantidad de formas.
struct Tally {
    long long forms = 0, formsAllJunta = 0, dataWithForm = 0, wrongMapMismatch = 0;
    map<int, long long> bySch, bySchJ;
};
static long long checkFrameInversion(const Frame& F, const Frame& G, Tally& T, int npairsS) {
    // (S3)
    Puntas P = puntas(F), PR = puntas(G);
    CHECK(PR.a1 == F.N - P.b2 && PR.b1 == F.N - P.a2 && PR.a2 == F.N - P.b1 && PR.b2 == F.N - P.a1, "(S3)");
    vector<int> Fo, Go, mapped, wrongm;
    forms(F, Fo);
    forms(G, Go);
    for (int c : Fo) mapped.push_back(mapForm(F, c));
    sort(mapped.begin(), mapped.end());
    CHECK(mapped == Go, "formas: la imagen no es el conjunto de formas del inverso (N=%d)", F.N);
    for (int c : Fo) wrongm.push_back(mapForm(F, c, true));
    sort(wrongm.begin(), wrongm.end());
    if (wrongm != Go) T.wrongMapMismatch++;
    if (!Fo.empty()) T.dataWithForm++;
    for (int c : Fo) {
        bool ok1, ok2;
        int s = schemeOf(F, c, ok1);
        int s2 = schemeOf(G, mapForm(F, c), ok2);
        CHECK(ok1 && ok2, "tabla de tipos: una combinación de pareja y modos fuera de la tabla");
        CHECK(s2 == invScheme(s), "esquema de la imagen %s, inverso esperado %s", schemeName(s2).c_str(),
              schemeName(invScheme(s)).c_str());
        int M0, Mf, kind, par;
        dec(c, M0, Mf, kind, par);
        if (kind == 4) {
            CHECK(P.b1 == F.h1 + 1 && P.a2 == F.h2 - 2, "(c4) sin sus igualdades");
        }
        if (kind == 1) CHECK(P.b1 == F.h1 + 1, "(c1) sin b1 = h1+1");
        if (kind == 2) CHECK(P.a2 == F.h2 - 2, "(c2) sin a2 = h2-2");
        FormInfo I = formChecks(F, c);
        CHECK(I.cover, "un lugar de la frontera de S fuera de los tramos");
        CHECK(I.g4, "(G4)");
        CHECK(I.juntaOk, "una junta que no es alineada ni central");
        T.forms++;
        T.bySch[s]++;
        if (I.allJunta) {
            T.formsAllJunta++;
            T.bySchJ[s]++;
            string nm = schemeName(s);
            CHECK(LISTA.count(nm) && LISTA[nm] == npairsS && schemePairs(s) == npairsS,
                  "toda pareja es junta, pero %s no está en la lista con %d parejas", nm.c_str(), npairsS);
        }
    }
    return (long long)Fo.size();
}

// ------------------------------------------------------------------------------------------
// Orden «ternas».
// ------------------------------------------------------------------------------------------
static void cmdTernas() {
    printf("== ternas: regla de los modos (decimotercera nota, §5)\n");
    // Modo anterior y modo posterior de cada tipo de hueco.
    int tb[4] = {1, 1, 2, 1}, ta[4] = {2, 1, 2, 2};  // H, AI, AII, KP
    // Centros: primer modo y último modo. El centro «—» tiene un solo modo.
    vector<int> ternas;
    for (int t1 = 0; t1 < 4; t1++)
        for (int t2 = 0; t2 < 4; t2++)
            for (int c = 0; c < 5; c++) {
                bool ok = false;
                if (c == 0) ok = (ta[t1] == tb[t2]);           // un solo modo en el centro
                if (c == 1 || c == 2) ok = (ta[t1] == 2 && tb[t2] == 1);
                if (c == 3 || c == 4) ok = (ta[t1] == 1 && tb[t2] == 2);
                if (ok) ternas.push_back(t1 * 100 + c * 10 + t2);
            }
    int porN[4] = {0, 0, 0, 0};
    set<string> gen;
    for (int s : ternas) {
        porN[schemePairs(s)]++;
        gen.insert(schemeName(s));
    }
    printf("ternas: %zu; con 0, 1, 2 y 3 parejas: %d, %d, %d, %d\n", ternas.size(), porN[0], porN[1], porN[2], porN[3]);
    set<string> lista;
    for (int i = 0; i < 26; i++) lista.insert(LISTA13[i]);
    CHECK(gen == lista, "la lista de la decimotercera no es la de la regla de los modos");
    bool cuentaOk = true;
    for (int s : ternas)
        if (LISTA[schemeName(s)] != schemePairs(s)) cuentaOk = false;
    CHECK(cuentaOk, "cantidad de parejas de un esquema");
    printf("lista de la decimotercera = ternas de la regla: %s\n", gen == lista ? "sí" : "no");
    // clases de inversión
    for (int n = 0; n <= 3; n++) {
        set<int> vistos;
        int clases = 0, propias = 0;
        string txt;
        for (int s : ternas)
            if (schemePairs(s) == n && !vistos.count(s)) {
                int r = invScheme(s);
                CHECK(schemePairs(r) == n, "la inversión cambia la cantidad de parejas");
                vistos.insert(s);
                vistos.insert(r);
                clases++;
                if (r == s) {
                    propias++;
                    txt += " [" + schemeName(s) + "]";
                } else
                    txt += " {" + schemeName(s) + ", " + schemeName(r) + "}";
            }
        printf("con %d parejas: %d clases, %d son su propio inverso:%s\n", n, clases, propias, txt.c_str());
    }
    // formas 1 a 7 de la duodécima (correspondencia de la decimotercera, §5)
    const char* F17[8] = {"", "AI.—.H", "H.—.AII", "H.V.AI", "AII.V.H", "KP.V.H", "H.V.KP", "H.K1.H"};
    map<string, int> num;
    for (int i = 1; i <= 7; i++) num[F17[i]] = i;
    printf("formas 1 a 7 de la duodécima pasan a:");
    for (int i = 1; i <= 7; i++) {
        int s = -1;
        for (int t : ternas)
            if (schemeName(t) == F17[i]) s = t;
        CHECK(s >= 0, "forma %d sin terna", i);
        printf(" %d", num[schemeName(invScheme(s))]);
    }
    printf("\n");
    // representantes de la decimotercera, §5, «Inversión»
    const char* REP2[8] = {"AI.—.AI", "AI.—.KP", "AI.W.AII", "KP.V.AI", "KP.V.KP", "AII.V.AI", "KP.K1.H", "AII.K1.H"};
    const char* REP3[4] = {"KP.K1.AI", "KP.K1.KP", "AII.K1.AI", "AI.K3.AII"};
    auto cubre = [&](const char** rep, int nr, int n) {
        set<string> cub;
        for (int i = 0; i < nr; i++) {
            int s = -1;
            for (int t : ternas)
                if (schemeName(t) == rep[i]) s = t;
            if (s < 0) return false;
            cub.insert(schemeName(s));
            cub.insert(schemeName(invScheme(s)));
        }
        int tot = 0;
        for (int t : ternas)
            if (schemePairs(t) == n) tot++;
        return (int)cub.size() == tot;
    };
    bool r2 = cubre(REP2, 8, 2), r3 = cubre(REP3, 4, 3);
    CHECK(r2 && r3, "representantes");
    printf("representantes con dos y con tres parejas cubren las clases: %s y %s\n", r2 ? "sí" : "no", r3 ? "sí" : "no");
}

// ------------------------------------------------------------------------------------------
// Orden «abstracto».
// ------------------------------------------------------------------------------------------
static void cmdAbstracto(int NMAX) {
    printf("== abstracto: datos con 3 <= N <= %d\n", NMAX);
    Tally T;
    long long datos = 0, datosUnModo = 0;
    for (int N = 3; N <= NMAX; N++) {
        long long dN = 0, fN = 0;
        double t0 = cpu();
        for (int mask = 0; mask < (1 << (N - 1)); mask++) {
            if (mask & (mask >> 1)) continue;  // parejas de S sin solaparse
            for (int h1 = 1; h1 <= N - 2; h1++)
                for (int h2 = h1 + 2; h2 <= N; h2++) {
                    Frame F;
                    F.N = N;
                    F.h1 = h1;
                    F.h2 = h2;
                    for (int j = 0; j < 20; j++) F.ps[j] = false;
                    for (int j = 1; j <= N - 1; j++) F.ps[j] = (mask >> (j - 1)) & 1;
                    for (int m = 0; m <= N; m++) F.dS[m] = !(m >= 1 && m <= N - 1 && F.ps[m]);
                    for (int m = 0; m <= N + 1; m++) F.dY[m] = (m != h1 && m != h2);
                    int npS = __builtin_popcount(mask);
                    // lugares libres: piden y admiten los dos modos
                    int libres[20], nl = 0;
                    bool okDato = true;
                    for (int m = 0; m <= N; m++) {
                        F.M[m] = 0;
                        if (!F.dS[m]) continue;
                        uint8_t perm = (F.dY[m] ? 1 : 0) | (F.dY[m + 1] ? 2 : 0);
                        if (m == 0) F.M[m] = 1 | (F.dY[1] ? 2 : 0);              // modos de las puntas
                        else if (m == N) F.M[m] = 2 | (F.dY[N] ? 1 : 0);
                        else if (perm == 3) libres[nl++] = m;
                        else if (perm == 0) okDato = false;
                        else F.M[m] = perm;
                    }
                    if (!okDato) continue;
                    int tot = 1;
                    for (int i = 0; i < nl; i++) tot *= 3;
                    datosUnModo += (1LL << nl);
                    for (int a = 0; a < tot; a++) {
                        int x = a;
                        for (int i = 0; i < nl; i++) {
                            F.M[libres[i]] = (uint8_t)(x % 3 + 1);
                            x /= 3;
                        }
                        Frame G;
                        invFrame(F, G);
                        // el dato invertido respeta las reglas de servir y las puntas
                        bool val = true;
                        for (int m = 0; m <= N; m++)
                            if (G.dS[m]) {
                                if ((G.M[m] & 1) && !G.dY[m]) val = false;
                                if ((G.M[m] & 2) && !G.dY[m + 1]) val = false;
                                if (m >= 1 && m <= N - 1 && !G.M[m]) val = false;
                            }
                        if (G.M[0] != (1 | (G.dY[1] ? 2 : 0)) || G.M[N] != (2 | (G.dY[N] ? 1 : 0))) val = false;
                        CHECK(val, "dato invertido no válido");
                        Frame GG;
                        invFrame(G, GG);
                        CHECK(sameFrame(GG, F), "la inversión de datos no es una involución");
                        long long nf = checkFrameInversion(F, G, T, npS);
                        dN++;
                        fN += nf;
                    }
                }
        }
        datos += dN;
        printf("N=%d: datos %lld, formas %lld, procesador %.1f s\n", N, dN, fN, cpu() - t0);
        fflush(stdout);
    }
    printf("datos: %lld (con un solo modo en cada lugar que pide: %lld); con alguna forma: %lld; formas: %lld\n", datos,
           datosUnModo, T.dataWithForm, T.forms);
    printf("formas con toda pareja en junta: %lld\n", T.formsAllJunta);
    printf("esquemas que aparecen: %zu; con toda pareja en junta: %zu\n", T.bySch.size(), T.bySchJ.size());
    bool simetria = simetrico(T.bySch);
    CHECK(simetria, "un esquema y su inverso con distinta cantidad de formas");
    printf("cada esquema tiene tantas formas como su inverso: %s\n", simetria ? "sí" : "no");
    printf("control negativo (sin cambiar (c1) por (c2)): datos donde la imagen difiere: %lld\n", T.wrongMapMismatch);
    for (auto& kv : T.bySch)
        printf("  %-10s %12lld formas, %12lld con toda pareja en junta\n", schemeName(kv.first).c_str(), kv.second,
               T.bySchJ.count(kv.first) ? T.bySchJ[kv.first] : 0LL);
}

// ------------------------------------------------------------------------------------------
// Orden «palabras».
// ------------------------------------------------------------------------------------------
static vector<u64> TAB[10];
static int lookupC(u64 key) {
    int N = (int)(key & 15);
    int k = N - 4;
    if (k < 0 || k > 9) return -1;
    auto& v = TAB[k];
    u64 x = key << 1;
    auto it = lower_bound(v.begin(), v.end(), x);
    if (it == v.end() || ((*it) >> 1) != key) return -1;
    return (int)((*it) & 1);
}
static void cmdPalabras(int KMAX) {
    printf("== palabras: toda palabra de rangos con k <= %d\n", KMAX);
    for (int k = 0; k <= KMAX; k++) {
        double t0 = cpu();
        TAB[k].clear();
        forMultisets(k, [&](const int* c) {
            genWords(c, [&](const Word& w) { TAB[k].push_back((keyOf(w) << 1) | (contDP(w) ? 1 : 0)); });
        });
        sort(TAB[k].begin(), TAB[k].end());
        for (size_t i = 1; i < TAB[k].size(); i++) CHECK((TAB[k][i] >> 1) != (TAB[k][i - 1] >> 1), "palabra repetida");
        printf("k=%d: %zu palabras decididas, procesador %.1f s\n", k, TAB[k].size(), cpu() - t0);
        fflush(stdout);
    }
    printf("| k | palabras | con continuación | por parejas 0/1/2/3/4: con continuación | una pareja, sin partible | "
           "mínimos sin parejas | con una | con dos o más | dos o más, con continuación y sin partible |\n");
    long long totPairs = 0, totTuplas = 0, totMin = 0, totWords = 0;
    for (int k = 0; k <= KMAX; k++) {
        double t0 = cpu();
        long long words = 0, cont = 0, contByP[6] = {0}, onePairNoPart = 0, min0 = 0, min1 = 0, min2 = 0, twoNoPart = 0;
        long long pairsSeen = 0, tuplas = 0, distinct = 0;
        for (u64 e : TAB[k]) {
            u64 key = e >> 1;
            int cw = (int)(e & 1);
            Word w;
            fromKey(key, w);
            words++;
            int np = numPairs(w);
            if (cw) {
                cont++;
                contByP[min(np, 5)]++;
            }
            Word wr = reverseW(w);
            CHECK(keyOf(reverseW(wr)) == key, "la inversa de la inversa");
            int cr = lookupC(keyOf(wr));
            CHECK(cr == cw, "Corolario R: continuación de w y de su inversa");
            // parejas de w, con su lugar en la inversa
            bool part = false;
            int both = 0;
            for (int j = 1; j < w.N; j++)
                if (w.ps[j]) {
                    pairsSeen++;
                    int jr = w.N - j;
                    CHECK(wr.ps[jr], "la pareja no está en N-j");
                    bool b[2];
                    for (int o = 0; o < 2; o++) {
                        Word s = splitW(w, j, o), sr = splitW(wr, jr, 1 - o);
                        tuplas++;
                        CHECK(keyOf(reverseW(s)) == keyOf(sr), "tupla: (w_uv)^R distinta de (w^R)_vu");
                        int c1 = lookupC(keyOf(s)), c2 = lookupC(keyOf(sr));
                        CHECK(c1 >= 0 && c2 >= 0, "palabra partida fuera de la tabla");
                        CHECK(c1 == c2, "w_uv y (w^R)_vu");
                        b[o] = c1;
                        if (c1) part = true;
                    }
                    if (b[0] && b[1]) both++;
                    if (w.r[j] != w.r[j + 1]) distinct++;
                }
            // parejas de la inversa, recorridas en la inversa
            bool partR = false;
            int bothR = 0;
            for (int j = 1; j < wr.N; j++)
                if (wr.ps[j]) {
                    bool b[2];
                    for (int o = 0; o < 2; o++) {
                        b[o] = lookupC(keyOf(splitW(wr, j, o))) == 1;
                        if (b[o]) partR = true;
                    }
                    if (b[0] && b[1]) bothR++;
                }
            CHECK(part == partR, "«partible» en w y en w^R");
            CHECK(both == bothR, "«partible en los dos órdenes» en w y en w^R");
            if (part) CHECK(cw == 1, "hecho simple: una pareja partible sin continuación");
            auto noRemoval = [&](const Word& x) {
                for (int i = 1; i <= x.N; i++)
                    if (looseAt(x, i) && x.r[i] % 2 == 0) {
                        int c = lookupC(keyOf(removeW(x, i)));
                        CHECK(c >= 0, "palabra reducida fuera de la tabla");
                        if (c == 1) return false;
                    }
                return true;
            };
            bool minW = cw && !part && noRemoval(w);
            bool minR = cr && !partR && noRemoval(wr);
            CHECK(minW == minR, "caso mínimo en w y en w^R");
            if (cw && np == 1 && !part) onePairNoPart++;
            if (cw && np >= 2 && !part) twoNoPart++;
            if (minW) {
                if (np == 0) min0++;
                else if (np == 1) min1++;
                else min2++;
            }
        }
        totPairs += pairsSeen;
        totTuplas += tuplas;
        totMin += min0 + min1 + min2;
        totWords += words;
        printf("| %d | %lld | %lld | %lld/%lld/%lld/%lld/%lld | %lld | %lld | %lld | %lld | %lld |\n", k, words, cont,
               contByP[0], contByP[1], contByP[2], contByP[3], contByP[4], onePairNoPart, min0, min1, min2, twoNoPart);
        printf("   k=%d: parejas miradas %lld (con letras de rango distinto %lld), tuplas comparadas %lld, procesador %.1f s\n",
               k, pairsSeen, distinct, tuplas, cpu() - t0);
        fflush(stdout);
    }
    printf("total: palabras %lld, parejas %lld, tuplas %lld, casos mínimos %lld\n", totWords, totPairs, totTuplas, totMin);
}

// ------------------------------------------------------------------------------------------
// Orden «pares».
// ------------------------------------------------------------------------------------------
struct YInfo {
    int nb;
    int blk[14];
    int eta[20];
    int h1, h2;
    bool dY[20];
    u64 LY[20];
};
static void genY(const int c[5], vector<YInfo>& Ys, vector<int>& rev) {
    Ys.clear();
    vector<int> b;
    for (int i = 0; i < 5; i++)
        for (int t = 0; t < c[i]; t++) b.push_back(2 * i);
    b.push_back(9);   // g
    b.push_back(10);  // pareja {a,b} = {1,3}
    b.push_back(11);  // pareja {e,f} = {5,7}
    sort(b.begin(), b.end());
    unordered_map<u64, int> idx;
    do {
        YInfo y;
        y.nb = (int)b.size();
        int pos = 0, hs[2], nh = 0;
        for (int t = 0; t < y.nb; t++) {
            y.blk[t] = b[t];
            if (b[t] == 10) { y.eta[pos + 1] = 1; y.eta[pos + 2] = 3; hs[nh++] = pos + 1; pos += 2; }
            else if (b[t] == 11) { y.eta[pos + 1] = 5; y.eta[pos + 2] = 7; hs[nh++] = pos + 1; pos += 2; }
            else { y.eta[pos + 1] = b[t]; pos += 1; }
        }
        y.h1 = hs[0];
        y.h2 = hs[1];
        for (int m = 0; m <= pos; m++) y.dY[m] = (m != y.h1 && m != y.h2);
        y.LY[0] = 0;
        for (int m = 1; m <= pos; m++) y.LY[m] = y.LY[m - 1] + UV[y.eta[m]];
        u64 code = 0;
        for (int t = 0; t < y.nb; t++) code = code * 16 + b[t];
        idx[code] = (int)Ys.size();
        Ys.push_back(y);
    } while (next_permutation(b.begin(), b.end()));
    rev.assign(Ys.size(), -1);
    for (size_t i = 0; i < Ys.size(); i++) {
        u64 code = 0;
        for (int t = Ys[i].nb - 1; t >= 0; t--) code = code * 16 + Ys[i].blk[t];
        rev[i] = idx[code];
    }
}
struct SInfo {
    int N;
    int r[20];
    bool ps[20], dS[20];
    u64 LS[20];
};
static void mkS(const Word& w, SInfo& s) {
    s.N = w.N;
    s.LS[0] = 0;
    for (int j = 0; j < 20; j++) s.ps[j] = false;
    for (int i = 1; i <= w.N; i++) {
        s.r[i] = w.r[i];
        s.LS[i] = s.LS[i - 1] + UV[w.r[i]];
    }
    for (int j = 1; j < w.N; j++) s.ps[j] = w.ps[j];
    for (int m = 0; m <= w.N; m++) s.dS[m] = !(m >= 1 && m <= w.N - 1 && w.ps[m]);
}
static inline void serving(const SInfo& s, const YInfo& y, uint8_t* M) {
    for (int m = 0; m <= s.N; m++) {
        if (!s.dS[m]) { M[m] = 0; continue; }
        uint8_t v = 0;
        if (y.dY[m] && geq(s.LS[m], y.LY[m])) v |= 1;
        if (y.dY[m + 1] && geq(y.LY[m + 1], s.LS[m])) v |= 2;
        M[m] = v;
    }
}
static inline bool contM(const SInfo& s, const uint8_t* M) {
    for (int m = 1; m <= s.N - 1; m++)
        if (s.dS[m] && !M[m]) return false;
    return true;
}
static bool contWith(const Word& w, const YInfo& y) {
    SInfo s;
    mkS(w, s);
    uint8_t M[20];
    serving(s, y, M);
    return contM(s, M);
}
static void mkFrame(const SInfo& s, const YInfo& y, const uint8_t* M, Frame& F) {
    F.N = s.N;
    F.h1 = y.h1;
    F.h2 = y.h2;
    for (int j = 0; j < 20; j++) F.ps[j] = false;
    for (int m = 0; m <= s.N; m++) {
        F.dS[m] = s.dS[m];
        F.M[m] = M[m];
    }
    for (int j = 1; j < s.N; j++) F.ps[j] = s.ps[j];
    for (int m = 0; m <= s.N + 1; m++) F.dY[m] = y.dY[m];
}

struct ParesStats {
    long long pares = 0, conCont = 0, formas = 0, s1 = 0;
    long long k1casos = 0, k1si = 0, k1I = 0, k1II = 0, k1neg = 0, k1negCasos = 0;
    long long corCasosLetra = 0, corCasosDist = 0, corFormas = 0;
    long long partMismaY = 0, partMismaYTodas = 0, cortes = 0;
    long long palabras = 0, dpDif = 0;
    long long r3formas = 0, k1otroY = 0, k1nadie = 0;
    Tally T;
};

static void procesarPalabra(const Word& w, const vector<YInfo>& Ys, const vector<int>& rev, int k, ParesStats& st) {
    SInfo S, SR;
    mkS(w, S);
    Word wr = reverseW(w);
    mkS(wr, SR);
    int N = w.N;
    int npS = numPairs(w);
    bool anyCont = false;
    st.palabras++;
    // S con cada pareja partida, en cada orden: ¿tiene continuación con algún destino?
    bool cs[20][2];
    bool partibleW = false;
    for (int j = 0; j < 20; j++) cs[j][0] = cs[j][1] = false;
    for (int j = 1; j < N; j++)
        if (w.ps[j])
            for (int o = 0; o < 2; o++) {
                cs[j][o] = contDP(splitW(w, j, o));
                if (cs[j][o]) partibleW = true;
            }
    uint8_t M[20], MR[20];
    for (size_t yi = 0; yi < Ys.size(); yi++) {
        const YInfo& Y = Ys[yi];
        const YInfo& YR = Ys[rev[yi]];
        serving(S, Y, M);
        serving(SR, YR, MR);
        st.pares++;
        // (S1), lugar por lugar, con (S^R,Y^R) armado al invertir los bloques
        for (int m = 0; m <= N; m++) {
            CHECK(S.dS[m] == SR.dS[N - m], "frontera de S^R");
            if (S.dS[m]) {
                st.s1++;
                CHECK(MR[N - m] == swapM(M[m]), "(S1) en el lugar %d", m);
            }
        }
        for (int m = 0; m <= N + 1; m++) CHECK(Y.dY[m] == YR.dY[N + 1 - m], "frontera de Y^R");
        bool c1 = contM(S, M), c2 = contM(SR, MR);
        CHECK(c1 == c2, "continuación de (S,Y) y de (S^R,Y^R)");
        // «partible con la misma Y» en todo destino, con k <= 2
        if (k <= 2 || c1)
            for (int j = 1; j < N; j++)
                if (w.ps[j])
                    for (int o = 0; o < 2; o++) {
                        Word s = splitW(w, j, o), sr = splitW(wr, N - j, 1 - o);
                        CHECK(keyOf(reverseW(s)) == keyOf(sr), "tupla");
                        bool a = contWith(s, Y), b = contWith(sr, YR);
                        CHECK(a == b, "Y continúa a S_uv si y solo si Y^R continúa a (S^R)_vu");
                        if (a) CHECK(c1, "hecho simple");
                        if (a) CHECK(cs[j][o], "la búsqueda con memoria no ve una continuación de S_uv");
                        if (c1) st.partMismaY++;
                        st.partMismaYTodas++;
                    }
        if (!c1) {
            // control negativo: sin «Y continúa a S», la cuenta K1 no alcanza
            for (int j = 1; j < N; j++)
                if (w.ps[j] && Y.dY[j] && Y.dY[j + 1]) {
                    int p = j + 1;
                    for (int o = 0; o < 2; o++) {
                        int u = w.r[j + o];
                        int x = Y.eta[p];
                        bool I = true, II = true;
                        for (int t = 1; t <= 9; t++) {
                            int E = lane(Y.LY[p - 1], t) - lane(S.LS[p - 2], t);
                            int iu = (u < t), ix = (x < t);
                            if (!(E <= iu)) I = false;
                            if (!(E + ix >= iu)) II = false;
                        }
                        st.k1negCasos++;
                        if ((I || II) && !contWith(splitW(w, j, o), Y)) st.k1neg++;
                    }
                }
            continue;
        }
        anyCont = true;
        st.conCont++;
        Frame F, G, Gabs;
        mkFrame(S, Y, M, F);
        mkFrame(SR, YR, MR, G);
        invFrame(F, Gabs);
        CHECK(sameFrame(G, Gabs), "el dato de (S^R,Y^R) no es el dato invertido de (S,Y)");
        // Lema de las puntas
        {
            Puntas P = puntas(F);
            CHECK(P.a1 == F.h1 - 1 ? (F.M[P.a1] & 1) : (F.M[P.a1] != 0), "Lema de las puntas, a1");
            CHECK(P.b1 == F.h1 ? (F.M[P.b1] & 2) : (F.M[P.b1] != 0), "Lema de las puntas, b1");
            CHECK(P.a2 == F.h2 - 1 ? (F.M[P.a2] & 1) : (F.M[P.a2] != 0), "Lema de las puntas, a2");
            CHECK(P.b2 == F.h2 ? (F.M[P.b2] & 2) : (F.M[P.b2] != 0), "Lema de las puntas, b2");
        }
        long long nf = checkFrameInversion(F, G, st.T, npS);
        st.formas += nf;
        vector<int> Fo;
        forms(F, Fo);
        set<pair<int, int>> distintos;
        for (int code : Fo) {
            int M0, Mf, kind, par;
            dec(code, M0, Mf, kind, par);
            int img = mapForm(F, code);
            int iM0, iMf, ikind, ipar;
            dec(img, iM0, iMf, ikind, ipar);
            bool okr;
            int s = schemeOf(F, code, okr);
            int t1 = s / 100, cen = (s / 10) % 10;
            // Cortes de hueco. H: letra del lugar h de S.
            // KP con la pareja en h: letra del lugar h+2 de Y.
            for (int g = 0; g < 2; g++) {
                int h = g == 0 ? F.h1 : F.h2;
                int tg = g == 0 ? t1 : s % 10;
                if (tg == 0) { CHECK(S.r[h] == SR.r[N + 1 - h], "corte de H"); st.cortes++; }
                if (tg == 3 && h <= N - 1 && S.ps[h]) {
                    CHECK(Y.eta[h + 2] == YR.eta[N - h], "corte de KP");
                    st.cortes++;
                }
            }
            // cortes de centro
            if (cen == 1) { CHECK(S.r[par] == SR.r[ipar], "corte de V"); st.cortes++; }
            if (cen == 2) { CHECK(Y.eta[par] == YR.eta[ipar], "corte de K1"); st.cortes++; }
            if (cen == 3 || cen == 4) {
                int qq = nextS(F, par);
                for (int pl = par + 1; pl <= qq + 1; pl++) CHECK(Y.eta[pl] == YR.eta[N + 2 - pl], "corte de W o K3");
                int iqq = nextS(G, ipar);
                CHECK(iqq - ipar == qq - par, "largo del corte de W o K3");
                if (cen == 3) CHECK(S.r[par + 1] == SR.r[ipar + 1], "letra de S del corte W");
                st.cortes++;
            }
            // Corolario de la cuenta K1
            if (cen == 2) {
                int p = par;
                CHECK(S.ps[p - 1], "K1 sin pareja central");
                CHECK(Y.dY[p - 1] && Y.dY[p], "K1: p-1 y p fuera de la frontera de Y");
                int x = Y.eta[p];
                for (int t = 1; t <= 9; t++)
                    CHECK(lane(Y.LY[p - 1], t) >= lane(S.LS[p - 2], t), "K1: E no es >= 0");
                st.corFormas++;
                // (R3) de la decimoquinta. Sin parejas partibles, las letras de Q_c pesan menos que x.
                if (!partibleW) {
                    CHECK(w.r[p - 1] < x && w.r[p] < x, "(R3)");
                    st.r3formas++;
                }
                for (int o = 0; o < 2; o++) {
                    int u = w.r[p - 1 + o];
                    if (u >= x) {
                        bool ok = contWith(splitW(w, p - 1, o), Y);
                        CHECK(ok, "Corolario de la cuenta K1");
                        st.corCasosLetra++;
                        distintos.insert({p, o});
                    }
                }
            }
        }
        st.corCasosDist += distintos.size();
        // Lema de la cuenta K1, en las dos direcciones
        for (int j = 1; j < N; j++)
            if (w.ps[j] && Y.dY[j] && Y.dY[j + 1]) {
                int p = j + 1;
                for (int o = 0; o < 2; o++) {
                    int u = w.r[j + o];
                    int x = Y.eta[p];
                    bool I = true, II = true;
                    for (int t = 1; t <= 9; t++) {
                        int E = lane(Y.LY[p - 1], t) - lane(S.LS[p - 2], t);
                        int iu = (u < t), ix = (x < t);
                        if (!(E <= iu)) I = false;
                        if (!(E + ix >= iu)) II = false;
                    }
                    bool direct = contWith(splitW(w, j, o), Y);
                    CHECK(direct == (I || II), "Lema de la cuenta K1: búsqueda directa y cuentas difieren");
                    CHECK(!direct || cs[j][o], "la búsqueda con memoria no ve la continuación de S'");
                    st.k1casos++;
                    if (direct) st.k1si++;
                    else if (cs[j][o]) st.k1otroY++;
                    else st.k1nadie++;
                    if (I) st.k1I++;
                    if (II) st.k1II++;
                }
            }
    }
    bool dp = contDP(w);
    if (dp != anyCont) st.dpDif++;
    CHECK(dp == anyCont, "la búsqueda con memoria y el recorrido de destinos difieren");
}

static inline u64 mix64(u64 x) {
    x += 0x9e3779b97f4a7c15ULL;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
    return x ^ (x >> 31);
}
// Igualdad de cada esquema con su inverso, en un conteo cerrado bajo inversión.
static bool simetrico(const map<int, long long>& m) {
    for (auto& kv : m) {
        auto it = m.find(invScheme(kv.first));
        long long v = (it == m.end()) ? 0 : it->second;
        if (v != kv.second) return false;
    }
    return true;
}

static void cmdPares(int KMAX, int MOD) {
    printf("== pares: todo (S,Y) por rangos con k <= %d%s\n", KMAX, MOD > 1 ? " (muestra en el último k)" : "");
    if (MOD > 1)
        printf("   en k=%d: las palabras w con h(min(w, w^R)) divisible por %d; la muestra es cerrada bajo inversión\n",
               KMAX, MOD);
    printf("| k | palabras | pares (S,Y) | con continuación | formas | casos K1 (pareja y orden) | la misma Y continúa | "
           "(K1-I) | (K1-II) | corolario K1: letras | corolario K1: distintos |\n");
    ParesStats tot;
    for (int k = 0; k <= KMAX; k++) {
        double t0 = cpu();
        ParesStats st;
        forMultisets(k, [&](const int* c) {
            vector<YInfo> Ys;
            vector<int> rev;
            genY(c, Ys, rev);
            genWords(c, [&](const Word& w) {
                if (k == KMAX && MOD > 1) {
                    u64 a = keyOf(w), b = keyOf(reverseW(w));
                    if (mix64(min(a, b)) % (u64)MOD != 0) return;
                }
                procesarPalabra(w, Ys, rev, k, st);
            });
        });
        bool simS = simetrico(st.T.bySch), simK = (st.k1I == st.k1II);
        CHECK(simS, "k=%d: un esquema y su inverso aparecen distinta cantidad de veces", k);
        CHECK(simK, "k=%d: (K1-I) y (K1-II) con distinta cantidad de casos", k);
        printf("| %d | %lld | %lld | %lld | %lld | %lld | %lld | %lld | %lld | %lld | %lld |\n", k, st.palabras, st.pares,
               st.conCont, st.formas, st.k1casos, st.k1si, st.k1I, st.k1II, st.corCasosLetra, st.corCasosDist);
        printf("   k=%d: lugares de (S1) %lld; «partible con la misma Y»: %lld casos con continuación, %lld en total; "
               "cortes comparados %lld; formas con K1 %lld; control negativo K1: %lld de %lld; procesador %.1f s\n",
               k, st.s1, st.partMismaY, st.partMismaYTodas, st.cortes, st.corFormas, st.k1neg, st.k1negCasos, cpu() - t0);
        printf("   k=%d: esquemas que aparecen %zu; con toda pareja en junta %zu; control negativo de la imagen: %lld pares\n",
               k, st.T.bySch.size(), st.T.bySchJ.size(), st.T.wrongMapMismatch);
        printf("   k=%d: cada esquema tantas veces como su inverso: %s; (K1-I) y (K1-II) con la misma cantidad: %s\n", k,
               simS ? "sí" : "no", simK ? "sí" : "no");
        printf("   k=%d: (R3) en %lld formas K1 de orígenes sin parejas partibles; fallan las dos cuentas K1 en %lld casos: "
               "otro destino continúa a S' en %lld, ninguno en %lld\n",
               k, st.r3formas, st.k1casos - st.k1si, st.k1otroY, st.k1nadie);
        fflush(stdout);
        tot.palabras += st.palabras;
        tot.pares += st.pares;
        tot.conCont += st.conCont;
        tot.formas += st.formas;
        tot.k1casos += st.k1casos;
        tot.k1si += st.k1si;
        tot.k1I += st.k1I;
        tot.k1II += st.k1II;
        tot.corCasosLetra += st.corCasosLetra;
        tot.corCasosDist += st.corCasosDist;
        for (auto& kv : st.T.bySch) tot.T.bySch[kv.first] += kv.second;
        for (auto& kv : st.T.bySchJ) tot.T.bySchJ[kv.first] += kv.second;
    }
    printf("total: palabras %lld, pares %lld, con continuación %lld, formas %lld\n", tot.palabras, tot.pares, tot.conCont,
           tot.formas);
    printf("total K1: casos %lld, la misma Y continúa %lld, (K1-I) %lld, (K1-II) %lld; corolario: %lld letras, %lld distintos\n",
           tot.k1casos, tot.k1si, tot.k1I, tot.k1II, tot.corCasosLetra, tot.corCasosDist);
    bool simetria = simetrico(tot.T.bySch);
    CHECK(simetria, "un esquema y su inverso aparecen distinta cantidad de veces");
    printf("esquemas que aparecen: %zu; con toda pareja en junta: %zu; cada esquema tantas veces como su inverso: %s\n",
           tot.T.bySch.size(), tot.T.bySchJ.size(), simetria ? "sí" : "no");
    for (auto& kv : tot.T.bySch)
        printf("  %-10s %12lld formas, %12lld con toda pareja en junta\n", schemeName(kv.first).c_str(), kv.second,
               tot.T.bySchJ.count(kv.first) ? tot.T.bySchJ[kv.first] : 0LL);
}

int main(int argc, char** argv) {
    initVec();
    for (int i = 0; i < 26; i++) LISTA[LISTA13[i]] = LISTA13_N[i];
    if (argc < 2) {
        fprintf(stderr, "uso: %s ternas | abstracto NMAX | palabras KMAX | pares KMAX [MOD]\n", argv[0]);
        return 2;
    }
    string cmd = argv[1];
    double t0 = cpu();
    if (cmd == "ternas") cmdTernas();
    else if (cmd == "abstracto") cmdAbstracto(atoi(argv[2]));
    else if (cmd == "palabras") cmdPalabras(atoi(argv[2]));
    else if (cmd == "pares") cmdPares(atoi(argv[2]), argc > 3 ? atoi(argv[3]) : 1);
    else {
        fprintf(stderr, "orden desconocida\n");
        return 2;
    }
    printf("FALLAS: %lld\n", FALLAS);
    printf("procesador de la orden: %.1f s\n", cpu() - t0);
    return FALLAS ? 1 : 0;
}
