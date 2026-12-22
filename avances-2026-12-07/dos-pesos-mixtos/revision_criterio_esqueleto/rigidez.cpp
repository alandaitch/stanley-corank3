// rigidez.cpp -- revisor independiente: Lema de rigidez (CRITERIO_DEL_ESQUELETO, seccion 5).
// Toda transicion C -> B, con c dado, con todo emparejamiento en W_{c-2} y en W_{c-1},
// con {m,n} pareja de W_{c-1} (m=c-3, n=c-2) y m suelta en W_{c-2}.
// La transicion se decide con la definicion literal: todo prefijo de C contra todo prefijo de B.
// Uso: ./rigidez cmin cmax [mEmparejada]
//   mEmparejada=1: recorre ademas los W_{c-2} con m en una pareja (fuera de la hipotesis) y cuenta que pasa.
#include "rev.h"

static u32 lowMask(int k) { return (1u << k) - 1; }
struct BRec { u32 P[12]; int nP; int j; u32 Bjm1; int ord[12]; };

int main(int argc, char** argv) {
    int cmin = argc > 1 ? atoi(argv[1]) : 5, cmax = argc > 2 ? atoi(argv[2]) : 8;
    int alsoPaired = argc > 3 ? atoi(argv[3]) : 0;
    long grand = 0, grandBad = 0;
    for (int c = cmin; c <= cmax; c++) {
        int m = c - 3, n = c - 2;
        long ntrans = 0, cg = 0, ca = 0, cb = 0, bad = 0, notExactlyOne = 0;
        long ntransP = 0, badP = 0;   // con m emparejada abajo (fuera de la hipotesis)
        vector<Pairs> M2 = alsoPaired ? matchings(lowMask(c - 2), 99) : matchings(lowMask(c - 3), 99);   // m suelta: emparejamientos de 0..c-4
        vector<Pairs> M1base = matchings(lowMask(c - 3), 99);
        for (auto& p2 : M2) {
            Word WC(c - 2, p2);
            bool mPaired = WC.paired(m);
            for (auto& p1b : M1base) {
                Pairs p1 = p1b; p1.push_back({m, n});
                Word WB(c - 1, p1);
                vector<BRec> Bords;
                {
                    vector<int> ob(WB.nb()); for (int k = 0; k < WB.nb(); k++) ob[k] = k;
                    do {
                        BRec R; R.nP = 0; R.j = -1; R.Bjm1 = 0;
                        u32 mk = 0; int cnt = 0; R.P[R.nP++] = 0;
                        for (int k = 0; k < WB.nb(); k++) {
                            u32 b = WB.blk[ob[k]]; R.ord[k] = ob[k];
                            if ((b >> m) & 1) { R.j = cnt + 1; R.Bjm1 = mk; }
                            mk |= b; cnt += pc(b); R.P[R.nP++] = mk;
                        }
                        Bords.push_back(R);
                    } while (next_permutation(ob.begin(), ob.end()));
                }
                vector<int> oc(WC.nb()); for (int i = 0; i < WC.nb(); i++) oc[i] = i;
                do {
                    // datos de C: lugar de cada letra (contando letras desde 1), tamanos de prefijo, prefijo por tamano
                    u32 Cpref[24]; bool Csize[24]; for (int s = 0; s < 24; s++) { Cpref[s] = NONE; Csize[s] = false; }
                    int placeC[32]; int pairStartC[24]; for (int s = 0; s < 24; s++) pairStartC[s] = 0;
                    {
                        u32 mk = 0; int cnt = 0; Cpref[0] = 0; Csize[0] = true;
                        for (int k = 0; k < WC.nb(); k++) {
                            u32 b = WC.blk[oc[k]];
                            if (pc(b) == 2) pairStartC[cnt + 1] = 1;   // pareja en los lugares cnt+1 y cnt+2
                            for (u32 r = b; r; r &= r - 1) placeC[__builtin_ctz(r)] = cnt + 1;   // lugar del bloque: primer lugar
                            mk |= b; cnt += pc(b); Cpref[cnt] = mk; Csize[cnt] = true;
                        }
                    }
                    int i = placeC[m];   // m es suelta (salvo en el modo mEmparejada)
                    // prefijos de C en orden
                    u32 PC[24]; int nPC = 0;
                    { u32 mk = 0; PC[nPC++] = 0; for (int k = 0; k < WC.nb(); k++) { mk |= WC.blk[oc[k]]; PC[nPC++] = mk; } }
                    for (size_t bi = 0; bi < Bords.size(); bi++) {
                        const BRec& R = Bords[bi];
                        // transicion literal: cada prefijo de C tiene un servidor entre los prefijos de B
                        bool tr = true;
                        for (int a = 0; a < nPC && tr; a++) {
                            u32 P = PC[a]; bool okp = false;
                            for (int b2 = 0; b2 < R.nP && !okp; b2++) {
                                u32 V = R.P[b2];
                                if ((pc(V) == pc(P) && gale(P, V)) || (pc(V) == pc(P) + 1 && gale(V, P | (1u << n)))) okp = true;
                            }
                            if (!okp) tr = false;
                        }
                        if (!tr) continue;
                        int j = R.j; u32 Bjm1 = R.Bjm1;
                        const int* obp = R.ord;
                        bool hasJm1 = Csize[j - 1], hasJ = (j <= c - 2) && Csize[j];
                        bool caseG = hasJm1 && hasJ;
                        bool caseA = (j + 1 <= c - 2) && pairStartC[j];          // pareja de C en los lugares j y j+1
                        bool caseB = (j - 1 >= 1) && pairStartC[j - 1];          // pareja de C en los lugares j-1 y j
                        if (mPaired) {
                            ntransP++;
                            int k3 = (int)caseG + (int)caseA + (int)caseB;
                            bool ok = (k3 == 1);
                            if (ok && caseG) ok = (i == j) && (Cpref[j - 1] == Bjm1);
                            if (ok && caseA) ok = (i >= j + 2) && gale(Cpref[j - 1], Bjm1);
                            if (ok && caseB) ok = (i <= j - 2) && gale(Bjm1, Cpref[j] & ~(1u << m));
                            if (!ok) badP++;
                            continue;
                        }
                        ntrans++;
                        int k3 = (int)caseG + (int)caseA + (int)caseB;
                        if (k3 != 1) { notExactlyOne++; bad++; if (bad < 10) printf("NO UNO SOLO c=%d C=%s B=%s j=%d\n", c, dispStr(WC, oc.data()).c_str(), dispStr(WB, obp).c_str(), j); continue; }
                        bool ok = true;
                        if (caseG) { cg++; ok = (i == j) && (Cpref[j - 1] == Bjm1); }
                        else if (caseA) { ca++; ok = (i >= j + 2) && gale(Cpref[j - 1], Bjm1); }
                        else { cb++; ok = (i <= j - 2) && gale(Bjm1, Cpref[j] & ~(1u << m)); }
                        if (!ok) { bad++; if (bad < 10) printf("FALLA EL LEMA c=%d W2=%s W1=%s C=%s B=%s i=%d j=%d caso=%s\n", c, pairsStr(p2).c_str(), pairsStr(p1).c_str(), dispStr(WC, oc.data()).c_str(), dispStr(WB, obp).c_str(), i, j, caseG ? "g" : caseA ? "alfa" : "beta"); }
                    }
                } while (next_permutation(oc.begin(), oc.end()));
            }
        }
        printf("c=%d transiciones=%ld caso g=%ld alfa=%ld beta=%ld | sin caso unico=%ld | fallas del lema=%ld", c, ntrans, cg, ca, cb, notExactlyOne, bad);
        if (alsoPaired) printf(" | con m emparejada abajo: transiciones=%ld donde el enunciado falla=%ld", ntransP, badP);
        printf(" | cpu=%.1fs\n", cpuSec());
        fflush(stdout);
        grand += ntrans; grandBad += bad;
    }
    printf("total c=%d..%d: transiciones=%ld fallas=%ld cpu=%.1fs\n", cmin, cmax, grand, grandBad, cpuSec());
    return grandBad ? 1 : 0;
}
