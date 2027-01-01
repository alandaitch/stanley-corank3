// rev.cpp -- programas del revisor independiente para CRITERIO_DEL_ESQUELETO.md
// Uso: ./rev <modo> [argumentos]
#include "rev.h"

static u32 lowMask(int k) { return (k >= 32) ? 0xFFFFFFFFu : ((1u << k) - 1); }

// ------------------------------------------------------------------ predicados de la nota
// (T), (L), (F) del Teorema del esqueleto, con "entre" estricto por bloques.
static bool predTLF(const Window& w, const TypeInfo& ti, const int* pos) {
    if (ti.t == 'T') return between(pos, ti.r, ti.p, ti.h);
    if (ti.t == 'L') return between(pos, ti.r, ti.p, ti.h) && between(pos, ti.r2, ti.p, ti.h);
    if (ti.t == 'F') {
        int u, v, x, y; K1(w, u, v, x, y);
        int t = ti.tt;
        int uvmax = max(pos[u], pos[v]), uvmin = min(pos[u], pos[v]);
        int xymax = max(pos[x], pos[y]), xymin = min(pos[x], pos[y]);
        bool dir = (uvmax < xymin) && (xymax < pos[t]);
        bool inv = (uvmin > xymax) && (xymin > pos[t]);
        return dir || inv;
    }
    return false;
}

// ------------------------------------------------------------------ selftest
static u32 rngState = 12345;
static u32 rnd() { rngState ^= rngState << 13; rngState ^= rngState >> 17; rngState ^= rngState << 5; return rngState; }
static Pairs randomMatching(int m, int maxPairs) {
    vector<int> L(m); for (int i = 0; i < m; i++) L[i] = i;
    for (int i = m - 1; i > 0; i--) swap(L[i], L[rnd() % (i + 1)]);
    int k = rnd() % (maxPairs + 1);
    Pairs P;
    for (int i = 0; i + 1 < m && (int)P.size() < k; i += 2) P.push_back({min(L[i], L[i + 1]), max(L[i], L[i + 1])});
    sort(P.begin(), P.end());
    return P;
}
static int modeSelftest(int argc, char** argv) {
    int seed = argc > 2 ? atoi(argv[2]) : 1, nw = argc > 3 ? atoi(argv[3]) : 200, cmax = argc > 4 ? atoi(argv[4]) : 7;
    rngState = 2463534242u ^ (u32)(seed * 2654435761u); if (!rngState) rngState = 1;
    long nC = 0, bad = 0; long cls[3] = {0, 0, 0};
    Engine eng; Oracle orc;
    for (int it = 0; it < nw; it++) {
        int c = 3 + rnd() % (cmax - 2);
        Window w; w.c = c;
        w.p2 = randomMatching(c - 2, 3); w.p1 = randomMatching(c - 1, 3); w.p0 = randomMatching(c, 3);
        Word WC(c - 2, w.p2), WB(c - 1, w.p1), WE(c, w.p0);
        orc.init(WB, WE);
        vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
        do {
            int a = classify(WC, oc.data(), WB, orc, eng);
            int b = classifyBrute(WC, oc.data(), WB, WE);
            nC++; cls[b]++;
            if (a != b) { bad++; if (bad < 10) printf("DIFIERE c=%d W2=%s W1=%s W0=%s C=%s rapido=%d bruto=%d\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), a, b); }
        } while (next_permutation(oc.begin(), oc.end()));
    }
    printf("selftest seed=%d ventanas=%d cmax=%d disposiciones=%ld cadena=%ld falla=%ld sincont=%ld diferencias=%ld cpu=%.1fs\n", seed, nw, cmax, nC, cls[0], cls[1], cls[2], bad, cpuSec());
    return bad ? 1 : 0;
}

// dump: imprime la clase de toda C de una ventana, para comparar con bruto.py
static Pairs parsePairs(const char* s) {
    Pairs P; if (!strcmp(s, "-")) return P;
    const char* q = s;
    while (*q) { int a, b, n = 0; if (sscanf(q, "%d,%d%n", &a, &b, &n) != 2) { fprintf(stderr, "parejas mal escritas\n"); exit(1); } P.push_back({a, b}); q += n; if (*q == ';') q++; }
    return P;
}
static int modeDump(int argc, char** argv) {
    if (argc < 6) { fprintf(stderr, "dump c p2 p1 p0 (parejas a,b;c,d o -)\n"); return 1; }
    Window w; w.c = atoi(argv[2]); w.p2 = parsePairs(argv[3]); w.p1 = parsePairs(argv[4]); w.p0 = parsePairs(argv[5]);
    Word WC(w.c - 2, w.p2), WB(w.c - 1, w.p1), WE(w.c, w.p0);
    Engine eng; Oracle orc; orc.init(WB, WE);
    vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
    string out;
    do { out += char('0' + classify(WC, oc.data(), WB, orc, eng)); } while (next_permutation(oc.begin(), oc.end()));
    printf("%s\n", out.c_str());
    return 0;
}

// ------------------------------------------------------------------ parte a: esqueletos
// Todo esqueleto con (K1) y (K2), c de 7 a 10, toda disposicion.
static int modeA(int argc, char** argv) {
    int cmin = argc > 2 ? atoi(argv[2]) : 7, cmax = argc > 3 ? atoi(argv[3]) : 10;
    long totalOther = 0, totalOtherWin = 0, mism = 0;
    Engine eng; Oracle orc;
    for (int c = cmin; c <= cmax; c++) {
        long nwin = 0; long wt[256] = {0};
        long closedT[3] = {0}, closedL[3] = {0}, closedF[3] = {0}, closedO[3] = {0};   // por clase
        long dispT = 0, dispL = 0, dispF = 0, dispO = 0;
        vector<long> perWinClosedF;
        double t0 = cpuSec();
        for (int y = 3; y <= c - 4; y++) for (int x = 2; x < y; x++) for (int v = 1; v < x; v++) for (int u = 0; u < v; u++) {
            vector<Pairs> M1 = matchingsExact(lowMask(c - 1), 2);
            for (auto& p1 : M1) {
                Window w; w.c = c; w.p0 = {{u, v}, {x, y}}; w.p1 = p1;
                if (!K2(w, y)) continue;
                if (specialMask(w) != lowMask(c - 2)) continue;   // toda letra de 0 a c-3 es especial
                TypeInfo ti = windowType(w);
                nwin++; wt[(int)ti.t]++;
                Word WC(c - 2, w.p2), WB(c - 1, w.p1), WE(c, w.p0);
                orc.init(WB, WE);
                vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
                int pos[32]; long closedHere = 0;
                do {
                    int cls = classify(WC, oc.data(), WB, orc, eng);
                    blockPos(WC, oc.data(), pos);
                    bool pred = predTLF(w, ti, pos);
                    bool closed = cls != 0;
                    if (closed != pred) { mism++; if (mism < 20) printf("NO COINCIDE c=%d W1=%s W0=%s tipo=%c C=%s clase=%d pred=%d\n", c, pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), ti.t, dispStr(WC, oc.data()).c_str(), cls, (int)pred); }
                    if (ti.t == 'T') { dispT++; closedT[cls]++; }
                    else if (ti.t == 'L') { dispL++; closedL[cls]++; }
                    else if (ti.t == 'F') { dispF++; closedF[cls]++; }
                    else { dispO++; closedO[cls]++; }
                    if (closed) closedHere++;
                } while (next_permutation(oc.begin(), oc.end()));
                if (ti.t == 'F') perWinClosedF.push_back(closedHere);
                if (ti.t != 'O') printf("  c=%d tipo %c: W%d=%s W%d=%s cerradas=%ld\n", c, ti.t, c - 1, pairsStr(w.p1).c_str(), c, pairsStr(w.p0).c_str(), closedHere);
            }
        }
        totalOther += dispO; totalOtherWin += wt[(int)'O'];
        printf("c=%d ventanas=%ld T=%ld L=%ld F=%ld otro=%ld | disp T=%ld L=%ld F=%ld otro=%ld\n", c, nwin, wt[(int)'T'], wt[(int)'L'], wt[(int)'F'], wt[(int)'O'], dispT, dispL, dispF, dispO);
        printf("     tipo T: cadena=%ld falla=%ld sincont=%ld\n", closedT[0], closedT[1], closedT[2]);
        printf("     tipo L: cadena=%ld falla=%ld sincont=%ld\n", closedL[0], closedL[1], closedL[2]);
        printf("     tipo F: cadena=%ld falla=%ld sincont=%ld\n", closedF[0], closedF[1], closedF[2]);
        printf("     otro  : cadena=%ld falla=%ld sincont=%ld\n", closedO[0], closedO[1], closedO[2]);
        printf("     cpu=%.1fs\n", cpuSec() - t0);
        fflush(stdout);
    }
    printf("ventanas de otro tipo=%ld disposiciones=%ld; diferencias con (T),(L),(F)=%ld; cpu total=%.1fs\n", totalOtherWin, totalOther, mism, cpuSec());
    return mism ? 1 : 0;
}

// ------------------------------------------------------------------ parte b: T+
// Esqueleto de tipo T con una letra agregada justo arriba de r. Casos finales c=9 y c=10.
static int modeB(int, char**) {
    Engine eng; Oracle orc; long mism = 0;
    for (int c = 9; c <= 10; c++) {
        long nwin = 0, nd = 0, ncl[3] = {0};
        int z = c - 3;
        for (int y = 3; y <= c - 4; y++) for (int x = 2; x < y; x++) for (int v = 1; v < x; v++) for (int u = 0; u < v; u++) {
            vector<Pairs> M1 = matchingsExact(lowMask(c - 1), 2);
            for (auto& p1 : M1) {
                Window w; w.c = c; w.p0 = {{u, v}, {x, y}}; w.p1 = p1;
                if (!K2(w, y)) continue;
                if (specialMask(w) != lowMask(c - 3)) continue;   // especiales: 0..c-4; z=c-3 no es especial
                TypeInfo ti = windowType(w);
                if (ti.t != 'T') continue;
                if (ti.r != c - 4) { printf("r inesperada\n"); return 1; }
                nwin++;
                Word WC(c - 2, w.p2), WB(c - 1, w.p1), WE(c, w.p0);
                orc.init(WB, WE);
                vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
                int pos[32];
                do {
                    int cls = classify(WC, oc.data(), WB, orc, eng);
                    blockPos(WC, oc.data(), pos);
                    bool pred = between(pos, ti.r, ti.p, ti.h) && between(pos, z, ti.p, ti.h);
                    nd++; ncl[cls]++;
                    if ((cls != 0) != pred) { mism++; if (mism < 20) printf("NO COINCIDE c=%d W1=%s W0=%s C=%s clase=%d pred=%d\n", c, pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), cls, (int)pred); }
                } while (next_permutation(oc.begin(), oc.end()));
                printf("  c=%d W%d=%s W%d=%s\n", c, c - 1, pairsStr(w.p1).c_str(), c, pairsStr(w.p0).c_str());
            }
        }
        printf("T+ c=%d ventanas=%ld disposiciones=%ld cadena=%ld falla=%ld sincont=%ld cerradas=%ld\n", c, nwin, nd, ncl[0], ncl[1], ncl[2], ncl[1] + ncl[2]);
    }
    printf("T+ diferencias=%ld cpu=%.1fs\n", mism, cpuSec());
    return mism ? 1 : 0;
}

// ------------------------------------------------------------------ parte c: F+
// Esqueleto de tipo F (c=7) mas una letra z de cada rango: c=8.
static int modeC(int, char**) {
    Engine eng; Oracle orc; int c = 8;
    for (int y = 3; y <= c - 4; y++) for (int x = 2; x < y; x++) for (int v = 1; v < x; v++) for (int u = 0; u < v; u++) {
        vector<Pairs> M1 = matchingsExact(lowMask(c - 1), 2);
        for (auto& p1 : M1) {
            Window w; w.c = c; w.p0 = {{u, v}, {x, y}}; w.p1 = p1;
            if (!K2(w, y)) continue;
            TypeInfo ti = windowType(w);
            if (ti.t != 'F') continue;
            u32 nonsp = lowMask(c - 2) & ~specialMask(w);
            if (pc(nonsp) != 1) continue;
            int z = __builtin_ctz(nonsp), t = ti.tt;
            const char* rango = z < u ? "z<u" : z < v ? "u<z<v" : z < x ? "v<z<x" : z < y ? "x<z<y" : z < t ? "y<z<t" : "z>t";
            Word WC(c - 2, w.p2), WB(c - 1, w.p1), WE(c, w.p0);
            orc.init(WB, WE);
            vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
            long ncl[3] = {0}; long predBad = 0; int pos[32];
            do {
                int cls = classify(WC, oc.data(), WB, orc, eng); ncl[cls]++;
                blockPos(WC, oc.data(), pos);
                if (cls != 0 && !predTLF(w, ti, pos)) predBad++;
            } while (next_permutation(oc.begin(), oc.end()));
            printf("F+ c=8 %-6s z=%d W7=%s W8=%s : disposiciones=%ld cadena=%ld falla=%ld sincont=%ld; cerradas sin (F)=%ld\n", rango, z, pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), ncl[0] + ncl[1] + ncl[2], ncl[0], ncl[1], ncl[2], predBad);
        }
    }
    printf("cpu=%.1fs\n", cpuSec());
    return 0;
}

// ------------------------------------------------------------------ parte e: anfitriona, casos finales
struct HostCounts { long win = 0, winWithDisp = 0, withH = 0, withHchain = 0, withHfail = 0, withHnocont = 0, noHchain = 0, noHfail = 0, noHnocont = 0; };
// Evalua (Halfa) o (Hbeta) en una C con m entre p y h.
static bool hostHyp(const Word& WC, const int* oc, const int* pos, int p, int h, int m) {
    int e1 = pos[p] < pos[m] ? p : h;   // e' : anterior a m
    int e2 = pos[p] < pos[m] ? h : p;   // e  : posterior a m
    for (int k = 0; k < WC.nb(); k++) if (pc(WC.blk[oc[k]]) == 2) {
        if (k < pos[m] && k <= pos[e1]) return true;   // (Halfa)
        if (k > pos[m] && k >= pos[e2]) return true;   // (Hbeta)
    }
    return false;
}
static int modeE(int argc, char** argv) {
    if (argc < 3) { fprintf(stderr, "e c [resto modulo]\n"); return 1; }
    int c = atoi(argv[2]); int res = argc > 4 ? atoi(argv[3]) : 0, mod = argc > 4 ? atoi(argv[4]) : 1;
    int m = c - 3, n = c - 2;
    HostCounts hc; Engine eng; Oracle orc; long widx = 0; long viol = 0;
    for (int y = 3; y <= c - 4; y++) for (int x = 2; x < y; x++) for (int v = 1; v < x; v++) for (int u = 0; u < v; u++)
        for (int h = 1; h <= c - 4; h++) for (int p = 0; p < h; p++) {
            if (h <= y) continue;                       // (K2): {p,h} tiene una letra mas pesada que y
            for (int b = 1; b <= c - 4; b++) for (int a = 0; a < b; a++) {
                u32 cover = (1u << u) | (1u << v) | (1u << x) | (1u << y) | (1u << p) | (1u << h) | (1u << a) | (1u << b);
                if (cover != lowMask(c - 3)) continue;  // toda letra de 0 a c-4 es especial o es de {a,b}
                long myidx = widx++;
                if (myidx % mod != res) continue;
                Window w; w.c = c; w.p0 = {{u, v}, {x, y}}; w.p1 = {{p, h}, {m, n}}; w.p2 = {{a, b}};
                int uu, vv, xx, yy; if (!K1(w, uu, vv, xx, yy) || !K2(w, yy)) { printf("ventana sin K1/K2\n"); return 1; }
                hc.win++;
                Word WC(c - 2, w.p2), WB(c - 1, w.p1), WE(c, w.p0);
                orc.init(WB, WE);
                vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
                int pos[32]; bool any = false;
                do {
                    blockPos(WC, oc.data(), pos);
                    if (!between(pos, m, p, h)) continue;
                    any = true;
                    int cls = classify(WC, oc.data(), WB, orc, eng);
                    bool H = hostHyp(WC, oc.data(), pos, p, h, m);
                    if (H) {
                        hc.withH++;
                        if (cls == 0) hc.withHchain++; else { if (cls == 1) hc.withHfail++; else hc.withHnocont++; viol++; if (viol < 20) printf("VIOLA c=%d W2=%s W1=%s W0=%s C=%s clase=%d\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), cls); }
                    } else {
                        if (cls == 0) hc.noHchain++; else if (cls == 1) { hc.noHfail++; if (hc.noHfail < 20) printf("FALLA sin H c=%d W2=%s W1=%s W0=%s C=%s\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str()); }
                        else hc.noHnocont++;
                    }
                } while (next_permutation(oc.begin(), oc.end()));
                if (any) hc.winWithDisp++;
            }
        }
    printf("anfitriona c=%d parte %d/%d: ventanas=%ld (con alguna disposicion=%ld) de %ld | con H=%ld (cadena=%ld falla=%ld sincont=%ld) | sin H: cadena=%ld falla=%ld sincont=%ld | violaciones=%ld cpu=%.1fs\n",
           c, res, mod, hc.win, hc.winWithDisp, widx, hc.withH, hc.withHchain, hc.withHfail, hc.withHnocont, hc.noHchain, hc.noHfail, hc.noHnocont, viol, cpuSec());
    return viol ? 1 : 0;
}

// ------------------------------------------------------------------ parte f: ventanas generales con (K1) y (K2)
struct GenStats {
    long windows = 0, disp = 0, cls[3] = {0, 0, 0};
    long winType[256] = {0};
    long closedByType[256] = {0}, failByType[256] = {0};
    long vSkel = 0, vTplus = 0, vFplus = 0, vHost = 0, vC17 = 0;
    long hostCases = 0, c17Cases = 0, tplusCases = 0, fplusCases = 0;
    long tightFail = 0, tightClosed = 0, tightWin = 0;
    long pWin = 0, pHostCases = 0, pHostViol = 0, pClosed = 0, pC17Viol = 0, pFail = 0;   // apretadas con m emparejada abajo
};
static void checkWindow(const Window& w, GenStats& st, Engine& eng, Oracle& orc, bool printFails) {
    int c = w.c, m = c - 3, n = c - 2;
    int u, v, x, y;
    if (!K1(w, u, v, x, y) || !K2(w, y)) { fprintf(stderr, "checkWindow: falta (K1) o (K2)\n"); exit(1); }
    TypeInfo ti = windowType(w);
    Word WC(c - 2, w.p2), WB(c - 1, w.p1), WE(c, w.p0);
    bool tight = false; int tp = -1, th = -1;
    for (int k = 0; k < 2; k++) if (min(w.p1[k].first, w.p1[k].second) == m && max(w.p1[k].first, w.p1[k].second) == n) { tight = true; tp = w.p1[1 - k].first; th = w.p1[1 - k].second; }
    bool mloose = !WC.paired(m);
    st.windows++; st.winType[(int)ti.t]++;
    if (tight && mloose) st.tightWin++;
    if (tight && !mloose) st.pWin++;
    orc.init(WB, WE);
    vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
    int pos[32];
    do {
        int cls = classify(WC, oc.data(), WB, orc, eng);
        blockPos(WC, oc.data(), pos);
        bool closed = cls != 0;
        st.disp++; st.cls[cls]++;
        if (closed) st.closedByType[(int)ti.t]++;
        if (cls == 1) { st.failByType[(int)ti.t]++; if (printFails) printf("FALLA c=%d tipo=%c W2=%s W1=%s W0=%s C=%s\n", c, ti.t, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str()); }
        // Teorema del esqueleto
        if (closed && !predTLF(w, ti, pos)) { st.vSkel++; if (st.vSkel < 10) printf("VIOLA ESQUELETO c=%d tipo=%c W2=%s W1=%s W0=%s C=%s clase=%d\n", c, ti.t, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), cls); }
        // T+
        if (ti.t == 'T' && closed) {
            st.tplusCases++;
            for (int z = ti.r + 1; z <= c - 3; z++) if (!between(pos, z, ti.p, ti.h)) { st.vTplus++; if (st.vTplus < 10) printf("VIOLA T+ c=%d W2=%s W1=%s W0=%s C=%s z=%d clase=%d\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), z, cls); break; }
        }
        // F+
        if (ti.t == 'F' && closed) {
            st.fplusCases++;
            if (!(u == 0 && v == 1 && ti.tt == c - 3)) { st.vFplus++; if (st.vFplus < 10) printf("VIOLA F+ c=%d W2=%s W1=%s W0=%s C=%s clase=%d\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), cls); }
        }
        if (tight && !mloose) {
            // fuera de la hipotesis "m suelta en W_{c-2}": lectura literal de los enunciados del §6
            if (cls == 1) st.pFail++;
            if (between(pos, m, tp, th) && hostHyp(WC, oc.data(), pos, tp, th, m)) {
                st.pHostCases++;
                if (closed) { st.pHostViol++; if (st.pHostViol < 4) printf("  (m emparejada) anfitriona no vale: c=%d W2=%s W1=%s W0=%s C=%s clase=%d\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), cls); }
            }
            if (closed) {
                st.pClosed++;
                bool ok = between(pos, m, tp, th) && !WC.paired(tp) && !WC.paired(th);
                if (ok) for (int k = 0; k < WC.nb(); k++) if (pc(WC.blk[oc[k]]) == 2) {
                    int lo = min(pos[tp], pos[th]), hi = max(pos[tp], pos[th]);
                    if (!(lo < k && k < hi)) ok = false;
                }
                if (!ok) { st.pC17Viol++; if (st.pC17Viol < 4) printf("  (m emparejada) C17 no vale: c=%d W2=%s W1=%s W0=%s C=%s clase=%d\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), cls); }
            }
        }
        if (tight && mloose) {
            if (closed) st.tightClosed++;
            if (cls == 1) st.tightFail++;
            // Teorema de la anfitriona
            if (between(pos, m, tp, th) && hostHyp(WC, oc.data(), pos, tp, th, m)) {
                st.hostCases++;
                if (closed) { st.vHost++; if (st.vHost < 10) printf("VIOLA ANFITRIONA c=%d W2=%s W1=%s W0=%s C=%s clase=%d\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), cls); }
            }
            // Consecuencia 17
            if (closed) {
                st.c17Cases++;
                bool ok = between(pos, m, tp, th) && !WC.paired(tp) && !WC.paired(th);
                if (ok) for (int k = 0; k < WC.nb(); k++) if (pc(WC.blk[oc[k]]) == 2) {
                    int lo = min(pos[tp], pos[th]), hi = max(pos[tp], pos[th]);
                    if (!(lo < k && k < hi)) ok = false;
                }
                if (!ok) { st.vC17++; if (st.vC17 < 10) printf("VIOLA C17 c=%d W2=%s W1=%s W0=%s C=%s clase=%d\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), cls); }
            }
        }
    } while (next_permutation(oc.begin(), oc.end()));
}
static void printGen(const char* tag, const GenStats& st) {
    printf("%s ventanas=%ld (T=%ld L=%ld F=%ld otro=%ld) disposiciones=%ld cadena=%ld falla=%ld sincont=%ld\n", tag, st.windows, st.winType[(int)'T'], st.winType[(int)'L'], st.winType[(int)'F'], st.winType[(int)'O'], st.disp, st.cls[0], st.cls[1], st.cls[2]);
    printf("   cerradas por tipo: T=%ld L=%ld F=%ld otro=%ld | fallas por tipo: T=%ld L=%ld F=%ld otro=%ld\n", st.closedByType[(int)'T'], st.closedByType[(int)'L'], st.closedByType[(int)'F'], st.closedByType[(int)'O'], st.failByType[(int)'T'], st.failByType[(int)'L'], st.failByType[(int)'F'], st.failByType[(int)'O']);
    printf("   violaciones: esqueleto=%ld T+=%ld (de %ld cerradas T) F+=%ld (de %ld cerradas F) anfitriona=%ld (de %ld casos) C17=%ld (de %ld cerradas apretadas)\n", st.vSkel, st.vTplus, st.tplusCases, st.vFplus, st.fplusCases, st.vHost, st.hostCases, st.vC17, st.c17Cases);
    printf("   apretadas con m suelta: ventanas=%ld cerradas=%ld fallas=%ld | cpu=%.1fs\n", st.tightWin, st.tightClosed, st.tightFail, cpuSec());
    printf("   apretadas con m EMPAREJADA abajo (fuera de hipotesis): ventanas=%ld casos anfitriona=%ld sin cadena=%ld | cerradas=%ld sin la forma de C17=%ld | fallas=%ld\n", st.pWin, st.pHostCases, st.pHostViol, st.pClosed, st.pC17Viol, st.pFail);
    fflush(stdout);
}
// f full c kmin kmax [res mod]: toda ventana con (K1),(K2) y entre kmin y kmax parejas en W_{c-2}.
static int modeFfull(int argc, char** argv) {
    if (argc < 5) { fprintf(stderr, "ffull c kmin kmax [res mod] [soloApretadas]\n"); return 1; }
    int c = atoi(argv[2]), kmin = atoi(argv[3]), kmax = atoi(argv[4]);
    int res = argc > 6 ? atoi(argv[5]) : 0, mod = argc > 6 ? atoi(argv[6]) : 1;
    int onlyTight = argc > 7 ? atoi(argv[7]) : 0;
    const char* tipos = argc > 8 ? argv[8] : "TLFO";
    GenStats st; Engine eng; Oracle orc; long widx = 0;
    vector<Pairs> M2 = matchings(lowMask(c - 2), kmax);
    vector<Pairs> M1 = matchingsExact(lowMask(c - 1), 2);
    for (int y = 3; y <= c - 4; y++) for (int x = 2; x < y; x++) for (int v = 1; v < x; v++) for (int u = 0; u < v; u++)
        for (auto& p1 : M1) {
            Window w; w.c = c; w.p0 = {{u, v}, {x, y}}; w.p1 = p1;
            if (!K2(w, y)) continue;
            if (onlyTight) { bool t = false; for (auto& p : p1) if (p.first == c - 3 && p.second == c - 2) t = true; if (!t) continue; }
            { TypeInfo ti0 = windowType(w); if (!strchr(tipos, ti0.t)) continue; }
            for (auto& p2 : M2) {
                if ((int)p2.size() < kmin) continue;
                long my = widx++;
                if (my % mod != res) continue;
                w.p2 = p2;
                checkWindow(w, st, eng, orc, false);
            }
        }
    char tag[160]; snprintf(tag, sizeof tag, "ffull c=%d parejas abajo %d..%d parte %d/%d%s tipos=%s:", c, kmin, kmax, res, mod, onlyTight ? " (solo apretadas)" : "", tipos);
    printGen(tag, st);
    return (st.vSkel || st.vTplus || st.vFplus || st.vHost || st.vC17) ? 1 : 0;
}
// f sample c N seed [soloApretadas]: ventanas al azar con (K1),(K2).
static int modeFsample(int argc, char** argv) {
    if (argc < 5) { fprintf(stderr, "fsample c N seed [soloApretadas] [minParejasAbajo]\n"); return 1; }
    int c = atoi(argv[2]); long N = atol(argv[3]); int seed = atoi(argv[4]);
    int onlyTight = argc > 5 ? atoi(argv[5]) : 0; int kmin = argc > 6 ? atoi(argv[6]) : 0;
    rngState = 88172645u ^ (u32)(seed * 2654435761u); if (!rngState) rngState = 1;
    GenStats st; Engine eng; Oracle orc;
    vector<Pairs> M2 = matchings(lowMask(c - 2), 99);
    vector<Pairs> M1 = matchingsExact(lowMask(c - 1), 2);
    vector<Pairs> M2f; for (auto& p2 : M2) if ((int)p2.size() >= kmin) M2f.push_back(p2);
    long done = 0, tries = 0;
    while (done < N && tries < N * 100000) {
        tries++;
        // cima al azar
        int L[4]; { vector<int> pool; for (int i = 0; i <= c - 4; i++) pool.push_back(i); for (int i = 0; i < 4; i++) { int j = i + rnd() % (pool.size() - i); swap(pool[i], pool[j]); L[i] = pool[i]; } sort(L, L + 4); }
        Window w; w.c = c; w.p0 = {{L[0], L[1]}, {L[2], L[3]}};
        w.p1 = M1[rnd() % M1.size()];
        if (!K2(w, L[3])) continue;
        if (onlyTight) { bool t = false; for (auto& p : w.p1) if (p.first == c - 3 && p.second == c - 2) t = true; if (!t) continue; }
        w.p2 = M2f[rnd() % M2f.size()];
        checkWindow(w, st, eng, orc, false);
        done++;
    }
    char tag[128]; snprintf(tag, sizeof tag, "fsample c=%d N=%ld seed=%d%s minParejas=%d:", c, N, seed, onlyTight ? " (solo apretadas)" : "", kmin);
    printGen(tag, st);
    return (st.vSkel || st.vTplus || st.vFplus || st.vHost || st.vC17) ? 1 : 0;
}

// ------------------------------------------------------------------ parte g: sistemas de ternas, ventanas apretadas
// Las parejas de W_k son las ternas {a,b,k}. Dos ternas comparten a lo sumo un punto.
static bool tripleOK(const Window& w) {
    vector<u32> T;
    for (auto& p : w.p2) T.push_back((1u << p.first) | (1u << p.second) | (1u << (w.c - 2)));
    for (auto& p : w.p1) T.push_back((1u << p.first) | (1u << p.second) | (1u << (w.c - 1)));
    for (auto& p : w.p0) T.push_back((1u << p.first) | (1u << p.second) | (1u << w.c));
    for (size_t i = 0; i < T.size(); i++) for (size_t j = i + 1; j < T.size(); j++) if (pc(T[i] & T[j]) > 1) return false;
    return true;
}
// g c kmax modo: modo 0 = con (K1),(K2); modo 1 = W_c con exactamente dos parejas cualesquiera.
static int modeG(int argc, char** argv) {
    if (argc < 5) { fprintf(stderr, "g c kmax modo\n"); return 1; }
    int c = atoi(argv[2]), kmax = atoi(argv[3]), modo = atoi(argv[4]);
    int m = c - 3, n = c - 2;
    Engine eng; Oracle orc;
    long nwin = 0, nd = 0, cls[3] = {0}; long byPairs[8][3]; memset(byPairs, 0, sizeof byPairs);
    vector<Pairs> M2 = matchings(lowMask(c - 2), kmax);
    vector<Pairs> M0 = matchingsExact(lowMask(c), 2);
    vector<Pairs> M1all = matchings(lowMask(c - 1), 99);
    for (auto& p0 : M0) for (auto& p1 : M1all) {
        bool t = false; for (auto& p : p1) if (p.first == m && p.second == n) t = true;
        if (!t) continue;
        Window w; w.c = c; w.p0 = p0; w.p1 = p1;
        if (modo == 0) { int u, v, x, y; if (!K1(w, u, v, x, y) || !K2(w, y)) continue; }
        Word WB(c - 1, w.p1), WE(c, w.p0);
        bool oracleReady = false;
        for (auto& p2 : M2) {
            w.p2 = p2;
            if (!tripleOK(w)) continue;
            if (!oracleReady) { orc.init(WB, WE); oracleReady = true; }
            Word WC(c - 2, w.p2);
            nwin++;
            vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
            do {
                int k = classify(WC, oc.data(), WB, orc, eng);
                nd++; cls[k]++; byPairs[min((int)p2.size(), 7)][k]++;
                if (k == 1 && cls[1] < 20) printf("FALLA apretada c=%d W2=%s W1=%s W0=%s C=%s\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str());
            } while (next_permutation(oc.begin(), oc.end()));
        }
    }
    printf("g c=%d kmax=%d modo=%d: ventanas apretadas de sistemas de ternas=%ld disposiciones=%ld cadena=%ld falla=%ld sincont=%ld cpu=%.1fs\n", c, kmax, modo, nwin, nd, cls[0], cls[1], cls[2], cpuSec());
    for (int k = 0; k <= min(kmax, 7); k++) printf("   con %d parejas abajo: cadena=%ld falla=%ld sincont=%ld\n", k, byPairs[k][0], byPairs[k][1], byPairs[k][2]);
    return 0;
}


// ------------------------------------------------------------------ parte r: Proposicion R, prueba directa
static inline u32 dropLetter(u32 mask, int z) { u32 low = mask & ((1u << z) - 1); u32 high = mask >> (z + 1); return low | (high << z); }
static Pairs dropPairs(const Pairs& P, int z) { Pairs Q; for (auto p : P) { if (p.first > z) p.first--; if (p.second > z) p.second--; Q.push_back(p); } return Q; }
static int classifySeq(const Word& WC, const vector<u32>& seq, const Word& WB, Oracle& orc, Engine& eng) {
    vector<int> ord;
    for (u32 b : seq) { int f = -1; for (int k = 0; k < WC.nb(); k++) if (WC.blk[k] == b) f = k; if (f < 0) { fprintf(stderr, "bloque ausente\n"); exit(1); } ord.push_back(f); }
    if ((int)ord.size() != WC.nb()) { fprintf(stderr, "disposicion incompleta\n"); exit(1); }
    return classify(WC, ord.data(), WB, orc, eng);
}
// (H): sea y la mas pesada de las cuatro letras de las parejas de W_c y x su companera.
// Si y=g, x es suelta en W_{c-1}. Si y<=n, {x,y} no es una pareja de W_{c-1}.
static bool hypH(const Window& w) {
    int y = -1, x = -1;
    for (auto& p : w.p0) { int a = min(p.first, p.second), b = max(p.first, p.second); if (b > y) { y = b; x = a; } }
    if (y == w.c - 1) { for (auto& p : w.p1) if (p.first == x || p.second == x) return false; return true; }
    for (auto& p : w.p1) if (min(p.first, p.second) == x && max(p.first, p.second) == y) return false;
    return true;
}
// r c modo: modo 0 = toda ventana con exactamente dos parejas en W_c; modo 1 = solo con (K1).
static int modeR(int argc, char** argv) {
    if (argc < 4) { fprintf(stderr, "r c modo\n"); return 1; }
    int c = atoi(argv[2]), modo = atoi(argv[3]);
    Engine eng, eng2; Oracle orc;
    long nwin = 0, nd = 0, ncls[3] = {0}, opsSplit = 0, opsDrop = 0, badSplit = 0, badDrop = 0;
    long failByP1[8] = {0}, failH = 0, failHnoK = 0, failNoH = 0; long failHbyP1[8] = {0};
    vector<Pairs> M0 = matchingsExact((1u << c) - 1, 2), M1 = matchings((1u << (c - 1)) - 1, 99), M2 = matchings((1u << (c - 2)) - 1, 99);
    for (auto& p0 : M0) for (auto& p1 : M1) {
        Window w; w.c = c; w.p0 = p0; w.p1 = p1;
        int u, v, x, y; bool k1 = K1(w, u, v, x, y);
        if (modo == 1 && !k1) continue;
        bool k2 = k1 && K2(w, y);
        bool H = hypH(w);
        Word WB(c - 1, p1), WE(c, p0);
        orc.init(WB, WE);
        // ventanas sin cada letra z<=c-3 suelta en W_{c-1} y W_c
        u32 used10 = 0; for (auto& p : p1) used10 |= (1u << p.first) | (1u << p.second); for (auto& p : p0) used10 |= (1u << p.first) | (1u << p.second);
        vector<Word> WBm(c), WEm(c); vector<Oracle> orcm(c); vector<char> ready(c, 0);
        for (auto& p2 : M2) {
            w.p2 = p2; Word WC(c - 2, p2); nwin++;
            vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
            do {
                int cls = classify(WC, oc.data(), WB, orc, eng);
                nd++; ncls[cls]++;
                if (cls == 1) {
                    failByP1[min((int)p1.size(), 7)]++;
                    if (H) { failH++; failHbyP1[min((int)p1.size(), 7)]++; if (!(k1 && k2)) { failHnoK++; if (failHnoK < 10) printf("FALLA con (H) sin (K1)/(K2): c=%d W2=%s W1=%s W0=%s C=%s\n", c, pairsStr(p2).c_str(), pairsStr(p1).c_str(), pairsStr(p0).c_str(), dispStr(WC, oc.data()).c_str()); } }
                    else failNoH++;
                }
                if (cls == 0) continue;
                // C es cerrada. Operacion 1: partir una pareja, en los dos ordenes.
                vector<u32> seq; for (int k = 0; k < WC.nb(); k++) seq.push_back(WC.blk[oc[k]]);
                for (size_t k = 0; k < seq.size(); k++) if (pc(seq[k]) == 2) {
                    int a = __builtin_ctz(seq[k]), b = 31 - __builtin_clz(seq[k]);
                    Pairs q2; for (auto& p : p2) if (!(min(p.first, p.second) == a && max(p.first, p.second) == b)) q2.push_back(p);
                    Word WC2(c - 2, q2);
                    for (int o = 0; o < 2; o++) {
                        vector<u32> s2(seq.begin(), seq.begin() + k);
                        s2.push_back(1u << (o ? b : a)); s2.push_back(1u << (o ? a : b));
                        s2.insert(s2.end(), seq.begin() + k + 1, seq.end());
                        int cl2 = classifySeq(WC2, s2, WB, orc, eng2);
                        opsSplit++;
                        if (cl2 == 0) { badSplit++; if (badSplit < 10) printf("PARTIR NO CONSERVA: c=%d W2=%s W1=%s W0=%s C=%s\n", c, pairsStr(p2).c_str(), pairsStr(p1).c_str(), pairsStr(p0).c_str(), dispStr(WC, oc.data()).c_str()); }
                    }
                }
                // Operacion 2: quitar una letra generica.
                for (int z = 0; z <= c - 3; z++) {
                    if ((used10 >> z) & 1) continue;
                    if (WC.paired(z)) continue;
                    if (!ready[z]) { WBm[z] = Word(c - 2, dropPairs(p1, z)); WEm[z] = Word(c - 1, dropPairs(p0, z)); orcm[z].init(WBm[z], WEm[z]); ready[z] = 1; }
                    Word WCm(c - 3, dropPairs(p2, z));
                    vector<u32> s2; for (u32 b : seq) if (b != (1u << z)) s2.push_back(dropLetter(b, z));
                    int cl2 = classifySeq(WCm, s2, WBm[z], orcm[z], eng2);
                    opsDrop++;
                    if (cl2 == 0) { badDrop++; if (badDrop < 10) printf("QUITAR NO CONSERVA: c=%d W2=%s W1=%s W0=%s C=%s z=%d\n", c, pairsStr(p2).c_str(), pairsStr(p1).c_str(), pairsStr(p0).c_str(), dispStr(WC, oc.data()).c_str(), z); }
                }
            } while (next_permutation(oc.begin(), oc.end()));
        }
    }
    printf("r c=%d modo=%d: ventanas=%ld disposiciones=%ld cadena=%ld falla=%ld sincont=%ld | partir: %ld pruebas, %ld malas | quitar: %ld pruebas, %ld malas | cpu=%.1fs\n", c, modo, nwin, nd, ncls[0], ncls[1], ncls[2], opsSplit, badSplit, opsDrop, badDrop, cpuSec());
    printf("   fallas por cantidad de parejas en W_{c-1}: 0:%ld 1:%ld 2:%ld 3:%ld 4+:%ld | con (H): %ld (por parejas 0:%ld 1:%ld 2:%ld 3:%ld) | con (H) y sin (K1)+(K2): %ld | sin (H): %ld\n", failByP1[0], failByP1[1], failByP1[2], failByP1[3], failByP1[4] + failByP1[5] + failByP1[6] + failByP1[7], failH, failHbyP1[0], failHbyP1[1], failHbyP1[2], failHbyP1[3], failHnoK, failNoH);
    return (badSplit || badDrop) ? 1 : 0;
}

// ------------------------------------------------------------------ exploracion del §7: forma de las continuaciones muertas y "ordenar Z"
// zeta c kmin kmax ternas: ventanas apretadas con (K1),(K2), m suelta, entre kmin y kmax parejas abajo.
// ternas=1: solo ventanas de sistemas de ternas.
static int modeZeta(int argc, char** argv) {
    if (argc < 6) { fprintf(stderr, "zeta c kmin kmax ternas\n"); return 1; }
    int c = atoi(argv[2]), kmin = atoi(argv[3]), kmax = atoi(argv[4]), ternas = atoi(argv[5]);
    int m = c - 3, n = c - 2;
    Engine eng; Oracle orc;
    long nwin = 0, nC = 0, nCcont = 0, nDeadA = 0, nDeadB = 0, nDeadG = 0, formBadA = 0, formBadB = 0, nAliveA = 0, nAliveB = 0;
    long sortFailPairs = 0, sortOKPairs = 0, cV1 = 0, cV2 = 0, cV1H = 0, cV2H = 0, cV1cls[3] = {0}, cV2cls[3] = {0};
    long sortFailPairsB = 0, sortOKPairsB = 0, cV1b = 0, cV2b = 0;
    long cAny1 = 0, cAny2 = 0, cAny1H = 0, cAny2H = 0;
    vector<Pairs> M2 = matchings((1u << (c - 3)) - 1, kmax);     // m suelta: emparejamientos de 0..c-4
    int cimaLibre = argc > 6 ? atoi(argv[6]) : 0;
    vector<Pairs> M0z;
    if (cimaLibre) M0z = matchingsExact((1u << c) - 1, 2);
    else { for (int y = 3; y <= c - 4; y++) for (int x = 2; x < y; x++) for (int v = 1; v < x; v++) for (int u = 0; u < v; u++) M0z.push_back({{u, v}, {x, y}}); }
    for (auto& p0z : M0z)
        for (int h = 1; h <= c - 4; h++) for (int p = 0; p < h; p++) {
            Window w; w.c = c; w.p0 = p0z; w.p1 = {{p, h}, {m, n}};
            if (!cimaLibre) { int u, v, x, y; if (!K1(w, u, v, x, y) || !K2(w, y)) continue; }
            Word WB(c - 1, w.p1), WE(c, w.p0);
            bool init = false;
            for (auto& p2 : M2) {
                if ((int)p2.size() < kmin) continue;
                w.p2 = p2;
                if (ternas && !tripleOK(w)) continue;
                if (!init) { orc.init(WB, WE); init = true; }
                Word WC(c - 2, p2); nwin++;
                vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
                int pos[32];
                do {
                    blockPos(WC, oc.data(), pos);
                    if (!between(pos, m, p, h)) continue;
                    nC++;
                    eng.setup(WC, oc.data(), WB);
                    if (!eng.exists(0, 0)) continue;
                    nCcont++;
                    // lugares de C
                    int pairStart[24]; for (int s = 0; s < 24; s++) pairStart[s] = 0;
                    { int cnt = 0; for (int k = 0; k < WC.nb(); k++) { u32 b = WC.blk[oc[k]]; if (pc(b) == 2) pairStart[cnt + 1] = 1; cnt += pc(b); } }
                    long deadA = 0, okA = 0, failA = 0, deadB = 0, okB = 0, failB = 0; bool anyAlive = false;
                    int ob[16];
                    eng.enumerate(0, 0, 0, ob, [&](const int* o) {
                        bool al = orc.alive(o);
                        if (al) anyAlive = true;
                        // lugar j de [m n], posiciones de bloque de [m n] y [p h]
                        int cnt = 0, j = -1, kmn = -1, kph = -1;
                        for (int k = 0; k < WB.nb(); k++) { u32 b = WB.blk[o[k]]; if ((b >> m) & 1) { j = cnt + 1; kmn = k; } if ((b >> p) & 1) kph = k; cnt += pc(b); }
                        bool isA = (j + 1 <= c - 2) && pairStart[j], isB = (j - 1 >= 1) && pairStart[j - 1];
                        if (!al) {
                            if (isA) {
                                nDeadA++; deadA++;
                                if (!(kmn < kph)) formBadA++;
                                else {
                                    // ordenar Z (bloques entre [m n] y [p h]) de mayor a menor
                                    int o2[16]; for (int k = 0; k < WB.nb(); k++) o2[k] = o[k];
                                    sort(o2 + kmn + 1, o2 + kph, [&](int a, int b) { return WB.blk[a] > WB.blk[b]; });
                                    bool good = transLit(WC, oc.data(), WB, o2) && orc.alive(o2);
                                    if (good) { okA++; sortOKPairs++; } else { failA++; sortFailPairs++; }
                                }
                            } else if (isB) {
                                nDeadB++; deadB++;
                                if (!(kph < kmn)) formBadB++;
                                else {
                                    // forma invertida: Z entre [p h] y [m n], de menor a mayor
                                    int o2[16]; for (int k = 0; k < WB.nb(); k++) o2[k] = o[k];
                                    sort(o2 + kph + 1, o2 + kmn, [&](int a, int b) { return WB.blk[a] < WB.blk[b]; });
                                    bool good = transLit(WC, oc.data(), WB, o2) && orc.alive(o2);
                                    if (good) { okB++; sortOKPairsB++; } else { failB++; sortFailPairsB++; }
                                }
                            } else nDeadG++;
                        } else { if (isA) nAliveA++; else if (isB) nAliveB++; }
                        return false;
                    });
                    bool H = hostHyp(WC, oc.data(), pos, p, h, m);
                    int cls = anyAlive ? 0 : 1;
                    if (deadA > 0 && okA == 0) { cV1++; cV1cls[cls]++; if (H) cV1H++; }
                    if (failA > 0) { cV2++; cV2cls[cls]++; if (H) cV2H++; }
                    if (deadB > 0 && okB == 0) cV1b++;
                    if (failB > 0) cV2b++;
                    if ((deadA > 0 && okA == 0) || (deadB > 0 && okB == 0)) { cAny1++; if (H) cAny1H++; }
                    if (failA > 0 || failB > 0) { cAny2++; if (H) cAny2H++; }
                } while (next_permutation(oc.begin(), oc.end()));
            }
        }
    printf("zeta c=%d parejas abajo %d..%d ternas=%d cimaLibre=%d: ventanas=%ld C con m entre p y h=%ld, con continuacion=%ld\n", c, kmin, kmax, ternas, cimaLibre, nwin, nC, nCcont);
    printf("   continuaciones muertas: caso alfa=%ld (con [m n] despues de [p h]: %ld), caso beta=%ld (con [m n] antes de [p h]: %ld), caso g=%ld | vivas: alfa=%ld beta=%ld\n", nDeadA, formBadA, nDeadB, formBadB, nDeadG, nAliveA, nAliveB);
    printf("   ordenar Z en alfa: pares (C,B) que dan viva=%ld, que no=%ld | C con alguna muerta alfa y ninguna arreglada=%ld (con H=%ld; cadena=%ld falla=%ld) | C con alguna no arreglada=%ld (con H=%ld; cadena=%ld falla=%ld)\n", sortOKPairs, sortFailPairs, cV1, cV1H, cV1cls[0], cV1cls[1], cV2, cV2H, cV2cls[0], cV2cls[1]);
    printf("   ordenar Z en beta (invertido): pares que dan viva=%ld, que no=%ld | C sin ninguna arreglada=%ld | C con alguna no arreglada=%ld\n", sortOKPairsB, sortFailPairsB, cV1b, cV2b);
    printf("   alfa o beta: C sin ninguna arreglada en algun caso=%ld (con H=%ld) | C con alguna no arreglada=%ld (con H=%ld) | cpu=%.1fs\n", cAny1, cAny1H, cAny2, cAny2H, cpuSec());
    return 0;
}

// tightfull c kmin kmax res mod: ventanas apretadas con (K1),(K2) y m suelta en W_{c-2}; solo C con m entre p y h.
static int modeTightFull(int argc, char** argv) {
    if (argc < 7) { fprintf(stderr, "tightfull c kmin kmax res mod\n"); return 1; }
    int c = atoi(argv[2]), kmin = atoi(argv[3]), kmax = atoi(argv[4]), res = atoi(argv[5]), mod = atoi(argv[6]);
    int m = c - 3, n = c - 2;
    Engine eng; Oracle orc; long widx = 0;
    long nwin = 0, nC = 0, cls[3] = {0}, hostCases = 0, hostViol = 0, c17Viol = 0, closed = 0;
    long byK[8][3]; memset(byK, 0, sizeof byK);
    vector<Pairs> M2 = matchings((1u << (c - 3)) - 1, kmax);
    for (int y = 3; y <= c - 4; y++) for (int x = 2; x < y; x++) for (int v = 1; v < x; v++) for (int u = 0; u < v; u++)
        for (int h = 1; h <= c - 4; h++) for (int p = 0; p < h; p++) {
            if (h <= y) continue;
            long my = widx++;
            if (my % mod != res) continue;
            Window w; w.c = c; w.p0 = {{u, v}, {x, y}}; w.p1 = {{p, h}, {m, n}};
            Word WB(c - 1, w.p1), WE(c, w.p0);
            orc.init(WB, WE);
            for (auto& p2 : M2) {
                if ((int)p2.size() < kmin) continue;
                w.p2 = p2; Word WC(c - 2, p2); nwin++;
                vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
                int pos[32];
                do {
                    blockPos(WC, oc.data(), pos);
                    if (!between(pos, m, p, h)) continue;
                    nC++;
                    int k = classify(WC, oc.data(), WB, orc, eng);
                    cls[k]++; byK[min((int)p2.size(), 7)][k]++;
                    bool H = hostHyp(WC, oc.data(), pos, p, h, m);
                    if (H) { hostCases++; if (k != 0) { hostViol++; if (hostViol < 10) printf("VIOLA ANFITRIONA c=%d W2=%s W1=%s W0=%s C=%s clase=%d\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), k); } }
                    if (k == 1) printf("FALLA APRETADA c=%d W2=%s W1=%s W0=%s C=%s\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str());
                    if (k != 0) {
                        closed++;
                        bool ok = !WC.paired(p) && !WC.paired(h);
                        if (ok) for (int q = 0; q < WC.nb(); q++) if (pc(WC.blk[oc[q]]) == 2) { int lo = min(pos[p], pos[h]), hi = max(pos[p], pos[h]); if (!(lo < q && q < hi)) ok = false; }
                        if (!ok) { c17Viol++; if (c17Viol < 10) printf("VIOLA C17 c=%d W2=%s W1=%s W0=%s C=%s clase=%d\n", c, pairsStr(w.p2).c_str(), pairsStr(w.p1).c_str(), pairsStr(w.p0).c_str(), dispStr(WC, oc.data()).c_str(), k); }
                    }
                } while (next_permutation(oc.begin(), oc.end()));
            }
        }
    printf("tightfull c=%d parejas abajo %d..%d parte %d/%d: pares (W_{c-1},W_c)=%ld ventanas=%ld C con m entre p y h=%ld cadena=%ld falla=%ld sincont=%ld | casos anfitriona=%ld violaciones=%ld | cerradas=%ld sin la forma de C17=%ld | cpu=%.1fs\n", c, kmin, kmax, res, mod, widx, nwin, nC, cls[0], cls[1], cls[2], hostCases, hostViol, closed, c17Viol, cpuSec());
    for (int k = 0; k <= min(kmax, 7); k++) if (byK[k][0] + byK[k][1] + byK[k][2]) printf("   con %d parejas abajo: cadena=%ld falla=%ld sincont=%ld\n", k, byK[k][0], byK[k][1], byK[k][2]);
    return (hostViol || c17Viol) ? 1 : 0;
}

int main(int argc, char** argv) {
    if (argc < 2) { fprintf(stderr, "modos: selftest dump a b c e ffull fsample g\n"); return 1; }
    string mode = argv[1];
    if (mode == "selftest") return modeSelftest(argc, argv);
    if (mode == "dump") return modeDump(argc, argv);
    if (mode == "a") return modeA(argc, argv);
    if (mode == "b") return modeB(argc, argv);
    if (mode == "c") return modeC(argc, argv);
    if (mode == "e") return modeE(argc, argv);
    if (mode == "ffull") return modeFfull(argc, argv);
    if (mode == "fsample") return modeFsample(argc, argv);
    if (mode == "g") return modeG(argc, argv);
    if (mode == "r") return modeR(argc, argv);
    if (mode == "zeta") return modeZeta(argc, argv);
    if (mode == "tightfull") return modeTightFull(argc, argv);
    fprintf(stderr, "modo desconocido\n");
    return 1;
}
