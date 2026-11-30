/* Censo del Lema 8 para calendarios de 3 libres.
   Contrasta con control_orden.py en ≤6 cabezas y extiende el τ hasta 8.
   gcc -O3 -o censo3 censo3.c && ./censo3 MAXH [archivo-de-un-solo-orden]
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

#define NF 4
#define MAXP 16
enum { NPERM = 24 };

static int PERM[NPERM][NF];
static void genperm(void) {
    int a[NF];
    for (int i = 0; i < NF; i++) a[i] = i;
    int c[NF] = {0};
    int n = 0;
    memcpy(PERM[n++], a, sizeof a);
    for (int i = 0; i < NF; ) {
        if (c[i] < i) {
            int j = (i & 1) ? c[i] : 0;
            int tmp = a[j]; a[j] = a[i]; a[i] = tmp;
            memcpy(PERM[n++], a, sizeof a);
            c[i]++; i = 0;
        } else { c[i] = 0; i++; }
    }
}
/* pares en los que un libre es la mediana: índices en PERM */
static const int MED[3][2] = {{0, 5}, {2, 3}, {1, 4}};

typedef struct {
    int32_t sx[NF], sy[NF], tx[MAXP], ty[MAXP];
} Pt;

static int MAXH;
static FILE *dumpf;

static Pt pts[NPERM][MAXP];
static int alive[NPERM];
static int stepa[MAXP], stepb[MAXP];
static uint8_t cub[MAXP][MAXP];
static long long hist[NPERM + 1];
static long long vistos, sin_lema, sin_par;
static long long uno_tau_ok, uno_tau_malo;
static long long xy_ok, xy_falla;
static long long npares_hist[577];
static int survivor_count[NPERM];
static int xy_on;

static int lead_arr(const int32_t s[NF], const int32_t *t, int nt) {
    for (int i = NF - 1; i >= 0; i--)
        if (s[i]) return s[i] > 0 ? 1 : -1;
    for (int k = 0; k < nt; k++)
        if (t[k]) return t[k] > 0 ? 1 : -1;
    return 0;
}

static int lead_diff(const int32_t *as, const int32_t *bs,
                     const int32_t *at, const int32_t *bt, int nt) {
    for (int i = NF - 1; i >= 0; i--) {
        int32_t d = as[i] - bs[i];
        if (d) return d > 0 ? 1 : -1;
    }
    for (int k = 0; k < nt; k++) {
        int32_t d = at[k] - bt[k];
        if (d) return d > 0 ? 1 : -1;
    }
    return 0;
}

static int eq_pt_x(const Pt *a, const Pt *b, int np) {
    for (int i = 0; i < NF; i++) if (a->sx[i] != b->sx[i]) return 0;
    for (int k = 0; k < np; k++) if (a->tx[k] != b->tx[k]) return 0;
    return 1;
}

static int eq_pt_y(const Pt *a, const Pt *b, int np) {
    for (int i = 0; i < NF; i++) if (a->sy[i] != b->sy[i]) return 0;
    for (int k = 0; k < np; k++) if (a->ty[k] != b->ty[k]) return 0;
    return 1;
}

static int eq_dxy(const Pt *a, const Pt *b, int np) {
    for (int i = 0; i < NF; i++)
        if (a->sx[i] - a->sy[i] != b->sx[i] - b->sy[i]) return 0;
    for (int k = 0; k < np; k++)
        if (a->tx[k] - a->ty[k] != b->tx[k] - b->ty[k]) return 0;
    return 1;
}

static int choca(const Pt *nw, const Pt *old, int np) {
    for (int i = 0; i < np; i++)
        if (eq_pt_x(nw, &old[i], np + 1) || eq_pt_y(nw, &old[i], np + 1) ||
            eq_dxy(nw, &old[i], np + 1))
            return 1;
    return 0;
}

/* Escribe el ápice nuevo en *out. Devuelve 0 si el par de rayos es único. */
static int coloca(const Pt *P, const Pt *Q, int idx, Pt *out) {
    int32_t dxs[NF], dys[NF], dxs_m_dys[NF];
    int32_t dxt[MAXP], dyt[MAXP], dxt_m[MAXP];
    for (int i = 0; i < NF; i++) {
        dxs[i] = Q->sx[i] - P->sx[i];
        dys[i] = Q->sy[i] - P->sy[i];
        dxs_m_dys[i] = dxs[i] - dys[i];
    }
    for (int k = 0; k < idx; k++) {
        dxt[k] = Q->tx[k] - P->tx[k];
        dyt[k] = Q->ty[k] - P->ty[k];
        dxt_m[k] = dxt[k] - dyt[k];
    }
    int sgx = lead_arr(dxs, dxt, idx);
    int sgy = lead_arr(dys, dyt, idx);
    int sgd = lead_arr(dxs_m_dys, dxt_m, idx);
    if (sgx == 0 || sgy == 0 || sgd == 0) return -1;
    memset(out, 0, sizeof *out);
    if (sgx > 0 && sgy < 0) {
        for (int i = 0; i < NF; i++) { out->sx[i] = P->sx[i]; out->sy[i] = Q->sy[i]; }
        for (int k = 0; k < idx; k++) { out->tx[k] = P->tx[k]; out->ty[k] = Q->ty[k]; }
        out->tx[idx] = -1; out->ty[idx] = -1;
        return 0;
    }
    if (sgy > 0 && sgx < 0) {
        for (int i = 0; i < NF; i++) { out->sx[i] = Q->sx[i]; out->sy[i] = P->sy[i]; }
        for (int k = 0; k < idx; k++) { out->tx[k] = Q->tx[k]; out->ty[k] = P->ty[k]; }
        out->tx[idx] = -1; out->ty[idx] = -1;
        return 0;
    }
    if (sgy > 0 && sgx > 0 && sgd < 0) {
        for (int i = 0; i < NF; i++) { out->sx[i] = Q->sx[i]; out->sy[i] = P->sy[i] + dxs[i]; }
        for (int k = 0; k < idx; k++) { out->tx[k] = Q->tx[k]; out->ty[k] = P->ty[k] + dxt[k]; }
        out->tx[idx] = 1;
        return 0;
    }
    if (sgx > 0 && sgy > 0 && sgd > 0) {
        for (int i = 0; i < NF; i++)
            out->sx[i] = P->sx[i] - P->sy[i] + Q->sy[i], out->sy[i] = Q->sy[i];
        for (int k = 0; k < idx; k++)
            out->tx[k] = P->tx[k] - P->ty[k] + Q->ty[k], out->ty[k] = Q->ty[k];
        out->ty[idx] = 1;
        return 0;
    }
    if (sgx < 0 && sgd > 0) {
        for (int i = 0; i < NF; i++) {
            out->sx[i] = P->sx[i];
            out->sy[i] = Q->sy[i] + P->sx[i] - Q->sx[i];
        }
        for (int k = 0; k < idx; k++) {
            out->tx[k] = P->tx[k];
            out->ty[k] = Q->ty[k] + P->tx[k] - Q->tx[k];
        }
        out->tx[idx] = 1;
        return 0;
    }
    if (sgy < 0 && sgd < 0) {
        for (int i = 0; i < NF; i++) {
            out->sx[i] = Q->sx[i] - Q->sy[i] + P->sy[i];
            out->sy[i] = P->sy[i];
        }
        for (int k = 0; k < idx; k++) {
            out->tx[k] = Q->tx[k] - Q->ty[k] + P->ty[k];
            out->ty[k] = P->ty[k];
        }
        out->ty[idx] = 1;
        return 0;
    }
    return -1;
}

static int intended(int A, int B, int C, int np) {
    for (int h = 0; h < np; h++) {
        int a = stepa[h];
        if (a < 0) continue;
        int b = stepb[h];
        if ((a == A || a == B || a == C) && (b == A || b == B || b == C) &&
            (h == A || h == B || h == C))
            return 1;
    }
    return 0;
}

static int tau_bad(int pi, int np) {
    Pt *P = pts[pi];
    for (int A = 0; A < np; A++) {
        for (int B = 0; B < np; B++) {
            if (B == A) continue;
            for (int C = 0; C < np; C++) {
                if (C == A || C == B) continue;
                const Pt *pA = &P[A], *pB = &P[B], *pC = &P[C];
                int eq = 1;
                for (int i = 0; i < NF; i++)
                    if (pC->sx[i] - pC->sy[i] != pB->sx[i] - pA->sy[i]) { eq = 0; break; }
                if (!eq) continue;
                for (int k = 0; k < np; k++)
                    if (pC->tx[k] - pC->ty[k] != pB->tx[k] - pA->ty[k]) { eq = 0; break; }
                if (!eq) continue;
                if (intended(A, B, C, np)) continue;
                if (lead_diff(pA->sx, pB->sx, pA->tx, pB->tx, np) > 0 &&
                    lead_diff(pB->sy, pA->sy, pB->ty, pA->ty, np) > 0 &&
                    lead_diff(pA->sy, pC->sy, pA->ty, pC->ty, np) > 0)
                    return 1;
            }
        }
    }
    return 0;
}

static int lema_ok(int np) {
    for (int pi = 0; pi < NPERM; pi++) {
        if (!alive[pi]) continue;
        if (!tau_bad(pi, np)) return 1;
    }
    return 0;
}

/* Libre k-ésimo en x = B^{ax[k]}, y = -B^{ay[k]}. 1 si cumple el Lema 8'. */
static int construye(const int *ax, const int *ay, int np) {
    Pt loc[MAXP];
    int nf = 0;
    for (int i = 0; i < np; i++) {
        if (stepa[i] < 0) {
            memset(&loc[i], 0, sizeof loc[i]);
            loc[i].sx[ax[nf]] = 1;
            loc[i].sy[ay[nf]] = -1;
            nf++;
            if (choca(&loc[i], loc, i)) return 0;
        } else {
            Pt nw;
            if (coloca(&loc[stepa[i]], &loc[stepb[i]], i, &nw) || choca(&nw, loc, i))
                return 0;
            loc[i] = nw;
        }
    }
    Pt bak[MAXP];
    memcpy(bak, pts[0], sizeof bak);
    memcpy(pts[0], loc, sizeof loc);
    int malo = tau_bad(0, np);
    memcpy(pts[0], bak, sizeof bak);
    return !malo;
}

static int algun_par(int np) {
    int n = 0;
    for (int ia = 0; ia < NPERM; ia++)
        for (int ib = 0; ib < NPERM; ib++)
            if (construye(PERM[ia], PERM[ib], np))
                n++;
    if (n <= 576) npares_hist[n]++;
    return n > 0;
}

static void registrar(int np) {
    int malos = 0, vivo = -1, nv = 0;
    for (int pi = 0; pi < NPERM; pi++) {
        if (!alive[pi]) malos++;
        else { vivo = pi; nv++; }
    }
    hist[malos]++;
    vistos++;
    int par = 0;
    for (int k = 0; k < 3; k++)
        if (alive[MED[k][0]] && alive[MED[k][1]]) par = 1;
    if (!par) sin_par++;
    if (!lema_ok(np)) {
        sin_lema++;
        if (xy_on) {
            if (algun_par(np)) xy_ok++;
            else {
                xy_falla++;
                if (dumpf && xy_falla <= 20) {
                    fprintf(dumpf, "xy %d", np);
                    for (int i = 0; i < np; i++) {
                        if (stepa[i] < 0) fprintf(dumpf, " L");
                        else fprintf(dumpf, " C%d,%d", stepa[i], stepb[i]);
                    }
                    fprintf(dumpf, "\n");
                    fflush(dumpf);
                }
            }
        }
        if (dumpf && sin_lema <= 30 && !xy_on) {
            fprintf(dumpf, "sin %d", np);
            for (int i = 0; i < np; i++) {
                if (stepa[i] < 0) fprintf(dumpf, " L");
                else fprintf(dumpf, " C%d,%d", stepa[i], stepb[i]);
            }
            fprintf(dumpf, "\n");
            fflush(dumpf);
        }
    }
    if (malos == 5) {
        if (tau_bad(vivo, np)) uno_tau_malo++;
        else uno_tau_ok++;
        survivor_count[vivo]++;
        if (dumpf && uno_tau_ok + uno_tau_malo <= 5) {
            fprintf(dumpf, "%d %d", vivo, tau_bad(vivo, np));
            for (int i = 0; i < np; i++) {
                if (stepa[i] < 0) fprintf(dumpf, " L");
                else fprintf(dumpf, " C%d,%d", stepa[i], stepb[i]);
            }
            fprintf(dumpf, "\n");
        }
    }
    if (vistos % 2000000 == 0) {
        fprintf(stderr, "  %lld sistemas, sin lema %lld, %.1fs\n",
                vistos, sin_lema, (double)clock() / CLOCKS_PER_SEC);
        fflush(stderr);
    }
}

static void rec(int nf, int nh) {
    int np = nf + nh;
    if (nf == NF && nh >= 1) registrar(np);
    if (nf == NF && nh == MAXH) return;
    if (nf < NF) {
        int saved[NPERM];
        memcpy(saved, alive, sizeof saved);
        for (int pi = 0; pi < NPERM; pi++) {
            if (!alive[pi]) continue;
            Pt nw;
            memset(&nw, 0, sizeof nw);
            int e = PERM[pi][nf];
            nw.sx[e] = 1;
            nw.sy[e] = -1;
            if (choca(&nw, pts[pi], np)) alive[pi] = 0;
            else pts[pi][np] = nw;
        }
        stepa[np] = -1;
        rec(nf + 1, nh);
        memcpy(alive, saved, sizeof saved);
    }
    if (nh < MAXH && nf >= 2) {
        for (int a = 0; a < np; a++) {
            for (int b = a + 1; b < np; b++) {
                if (cub[a][b]) continue;
                int saved[NPERM];
                memcpy(saved, alive, sizeof saved);
                for (int pi = 0; pi < NPERM; pi++) {
                    if (!alive[pi]) continue;
                    Pt nw;
                    if (coloca(&pts[pi][a], &pts[pi][b], np, &nw) ||
                        choca(&nw, pts[pi], np))
                        alive[pi] = 0;
                    else
                        pts[pi][np] = nw;
                }
                cub[a][b] = cub[a][np] = cub[b][np] = 1;
                stepa[np] = a;
                stepb[np] = b;
                rec(nf, nh + 1);
                cub[a][b] = cub[a][np] = cub[b][np] = 0;
                memcpy(alive, saved, sizeof saved);
            }
        }
    }
}

/* Caso con posición general y τ malo, hallado por control_orden.py.
   El orden (0,1,2) debe dar tau_bad = 1. */
static int prueba_tau(void) {
    static const int tipo[] = {0,0,0, 1,1,1,1,1,1};
    static const int aa[] = {-1,-1,-1, 0,0,1,2,1,3};
    static const int bb[] = {-1,-1,-1, 1,2,4,3,6,5};
    int np = 9;
    for (int i = 0; i < np; i++) {
        stepa[i] = aa[i];
        stepb[i] = bb[i];
    }
    int pi = 0; /* PERM (0,1,2) */
    int nf = 0;
    for (int i = 0; i < np; i++) {
        if (!tipo[i]) {
            Pt nw; memset(&nw, 0, sizeof nw);
            int e = PERM[pi][nf++];
            nw.sx[e] = 1; nw.sy[e] = -1;
            pts[pi][i] = nw;
        } else {
            Pt nw;
            if (coloca(&pts[pi][aa[i]], &pts[pi][bb[i]], i, &nw)) return 2;
            pts[pi][i] = nw;
        }
    }
    return tau_bad(pi, np);
}

int main(int argc, char **argv) {
    if (argc >= 2 && strcmp(argv[1], "test") == 0) {
        int r = prueba_tau();
        printf("tau_bad %d\n", r);
        return r == 1 ? 0 : 1;
    }
    if (argc >= 2 && strcmp(argv[1], "pares") == 0) {
        static const int aa[] = {-1,-1,-1, 0,2,0,4,1,2,3,7,4};
        static const int bb[] = {-1,-1,-1, 1,3,2,5,6,7,8,9,10};
        int np = 12;
        for (int i = 0; i < np; i++) { stepa[i] = aa[i]; stepb[i] = bb[i]; }
        int buenos = 0;
        for (int ia = 0; ia < NPERM; ia++)
            for (int ib = 0; ib < NPERM; ib++) {
                int ok = construye(PERM[ia], PERM[ib], np);
                if (ok) {
                    buenos++;
                    printf("ok %d %d %d\n", ia, ib, ia == ib);
                }
            }
        printf("buenos %d\n", buenos);
        return 0;
    }
    if (argc < 2) {
        fprintf(stderr, "uso: %s MAXH [dump]\n", argv[0]);
        return 2;
    }
    MAXH = atoi(argv[1]);
    if (MAXH < 1 || MAXH > MAXP - NF) return 2;
    int argi = 2;
    if (argc > argi && strcmp(argv[argi], "xy") == 0) { xy_on = 1; argi++; }
    if (argc > argi) {
        dumpf = fopen(argv[argi], "w");
        if (!dumpf) { perror(argv[argi]); return 1; }
    }
    genperm();
    for (int i = 0; i < NPERM; i++) alive[i] = 1;
    clock_t t0 = clock();
    rec(0, 0);
    double sec = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("MAXH %d: sistemas %lld sin_lema %lld sin_par %lld uno_tau_ok %lld uno_tau_malo %lld xy_ok %lld xy_falla %lld t %.1fs\n",
           MAXH, vistos, sin_lema, sin_par, uno_tau_ok, uno_tau_malo, xy_ok, xy_falla, sec);
    printf("hist");
    for (int i = 0; i <= NPERM; i++) printf(" %lld", hist[i]);
    printf("\n");
    printf("sobreviviente");
    for (int i = 0; i < NPERM; i++) printf(" %d", survivor_count[i]);
    printf("\n");
    if (xy_on) {
        printf("npares");
        for (int i = 0; i <= 36; i++) if (npares_hist[i]) printf(" %d:%lld", i, npares_hist[i]);
        printf("\n");
    }
    if (dumpf) fclose(dumpf);
    return sin_lema ? 0 : 0;
}
