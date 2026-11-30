/* Buscador ultrarrápido de arreglos tropicales vía Lema N (nervio + SOS Möbius transform).
   Evalúa K_A - K_N en O(m^2 + m * 2^m), independiente de la masa total n!
   Compilar: gcc -O3 -pthread -o busca_nervio busca_nervio.c
*/
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <pthread.h>

#define MAXM 11
#define MAXN 256

/* 7 rectas de Fano en {0..6} */
static const int FANO_L[7][3] = {
    {0,1,3}, {1,2,4}, {2,3,5}, {3,4,6}, {4,5,0}, {5,6,1}, {6,0,2}
};

/* RNG rápido xoshiro256** / splitmix64 */
typedef struct { uint64_t s[4]; } Rng;
static inline uint64_t rotl(uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t rng_next(Rng *r) {
    uint64_t res = rotl(r->s[1] * 5, 7) * 9;
    uint64_t t = r->s[1] << 17;
    r->s[2] ^= r->s[0]; r->s[3] ^= r->s[1]; r->s[1] ^= r->s[2]; r->s[0] ^= r->s[3];
    r->s[2] ^= t; r->s[3] = rotl(r->s[3], 45);
    return res;
}
static void rng_seed(Rng *r, uint64_t seed) {
    for (int i = 0; i < 4; i++) {
        seed += 0x9e3779b97f4a7c15ULL;
        uint64_t z = seed;
        z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
        z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
        r->s[i] = z ^ (z >> 31);
    }
}
static inline int rng_int(Rng *r, int n) { return (int)(rng_next(r) % (uint64_t)n); }
static inline double rng_dbl(Rng *r) { return (rng_next(r) >> 11) * (1.0 / 9007199254740992.0); }

/* Evalúa L1(K_A - K_N) vía Lema N y transformada de Möbius SOS en O(m^2 + m * 2^m).
   Observación: por el Lema (*) de TEOREMA_NL, todo conjunto S en C(A) es subconjunto de mask(v)
   para algún vértice v (ápice o cruce transversal de dos rectas). */
static int eval_nerve(int m, const int *x, const int *y, const int *w,
                      int n_tot, const int *tgt) {
    int masks[MAXM + MAXM * (MAXM - 1) / 2];
    int nm = 0;

    /* 1. Ápices */
    for (int i = 0; i < m; i++) {
        int vx = x[i], vy = y[i];
        int msk = 0;
        for (int p = 0; p < m; p++) {
            int a = vx - x[p], b = vy - y[p], c = 0;
            int mx = a > b ? a : b; if (c > mx) mx = c;
            int cnt = (a == mx) + (b == mx) + (c == mx);
            if (cnt >= 2) msk |= (1 << p);
        }
        masks[nm++] = msk;
    }

    /* 2. Cruces transversales */
    for (int i = 0; i < m; i++) {
        int xi = x[i], yi = y[i];
        for (int j = i + 1; j < m; j++) {
            int dx = x[j] - xi, dy = y[j] - yi;
            if (dx == 0 || dy == 0 || dx == dy) continue;
            int vx, vy;
            if (dx > 0 && dy < 0) { vx = xi; vy = y[j]; }
            else if (dx < 0 && dy > 0) { vx = x[j]; vy = yi; }
            else if (dx > 0 && dy > 0 && dx < dy) { vx = x[j]; vy = yi + dx; }
            else if (dx > 0 && dy > 0 && dx > dy) { vx = xi - yi + y[j]; vy = y[j]; }
            else if (dx < 0 && dx > dy) { vx = xi; vy = y[j] - dx; }
            else { vx = x[j] - y[j] + yi; vy = yi; }
            int msk = 0;
            for (int p = 0; p < m; p++) {
                int a = vx - x[p], b = vy - y[p], c = 0;
                int mx = a > b ? a : b; if (c > mx) mx = c;
                int cnt = (a == mx) + (b == mx) + (c == mx);
                if (cnt >= 2) msk |= (1 << p);
            }
            masks[nm++] = msk;
        }
    }

    /* 3. Construir indicador de C(A) sobre 0..(2^m - 1): downward closure de masks[] */
    int N = 1 << m;
    int8_t inC[1 << MAXM];
    memset(inC, 0, N);
    for (int k = 0; k < nm; k++) inC[masks[k]] = 1;
    /* Downward closure SOS: para cada bit b, si S in C entonces S \ {b} in C */
    for (int b = 0; b < m; b++) {
        int bit = 1 << b;
        for (int s = 0; s < N; s++) {
            if (!(s & bit) && inC[s | bit]) inC[s] = 1;
        }
    }
    inC[0] = 0; /* Q = vacío no entra en Phi_A */

    /* 4. Inversión de Möbius por supersets:
       Phi_A(Q) = sum_{S >= Q} (-1)^{|S \ Q|} inC[S]
       = para cada bit b: f[Q] -= f[Q | bit] si !(Q & bit) */
    int16_t phi[1 << MAXM];
    for (int s = 0; s < N; s++) phi[s] = inC[s];
    for (int b = 0; b < m; b++) {
        int bit = 1 << b;
        for (int s = 0; s < N; s++) {
            if (!(s & bit)) phi[s] -= phi[s | bit];
        }
    }

    /* 5. Sumar por masa b(Q) */
    int mass[1 << MAXM];
    mass[0] = 0;
    int cm[MAXN];
    memset(cm, 0, (n_tot + 1) * sizeof(int));
    int sum_phi = 0;
    for (int s = 1; s < N; s++) {
        int lsb = __builtin_ctz(s);
        mass[s] = mass[s ^ (1 << lsb)] + w[lsb];
        if (phi[s]) {
            cm[mass[s]] += phi[s];
            sum_phi += phi[s];
        }
    }
    /* K_A(y) = 1 - sum_{m=1}^{n-1} cm[m] y^{n-m} - (1 - sum_phi) y^n
       Si cm[n] != 0 (todas las rectas concurren), beta = 0 y K_A = 0.
       Target tgt[m] tiene el coeficiente deseado de cm[m] para 1 <= m <= n,
       y tgt[0] tiene sum_phi deseado (= 1 - beta = -7 para Fano). */
    int dist = abs(sum_phi - tgt[0]);
    for (int ms = 1; ms <= n_tot; ms++) {
        dist += abs(cm[ms] - tgt[ms]);
    }
    return dist;
}

static void build_fano_target(const int a[7], int *n_out, int *tgt) {
    int n = 0;
    for (int i = 0; i < 7; i++) n += a[i];
    *n_out = n;
    memset(tgt, 0, (n + 1) * sizeof(int));
    for (int l = 0; l < 7; l++) {
        int ms = a[FANO_L[l][0]] + a[FANO_L[l][1]] + a[FANO_L[l][2]];
        tgt[ms] += 1;
    }
    for (int i = 0; i < 7; i++) tgt[a[i]] -= 2;
    tgt[0] = -7; /* sum_phi = 7 - 14 = -7, o sea beta = 8 */
}

/* Verificación sobre arr1 y arr2 de fano-generico */
static void self_test(void) {
    int a1[7] = {1,2,3,4,5,6,7};
    /* Verificar qué asignación de Fano usó fano-generico:
       en arr1 las masas de rectas eran 14,14,14,14,12,10,8!
       Wait: para (1,2,3,4,5,6,7) con FANO_L estándar: {0,1,3}=7, {1,2,4}=10,...
       Probemos con arr2: masas de rectas 10,20,23,29,29,31,32! */
    int a2_map[7] = {7, 17, 3, 2, 5, 11, 13};
    /* En arr2: {0,1,3}=7+17+5=29, {0,4,6}=7+2+11=20, {2,3,4}=3+5+2=10, {1,2,6}=17+3+11=31,
       {0,2,5}=7+3+13=23, {1,4,5}=17+2+13=32, {3,5,6}=5+13+11=29.
       Mapeo a FANO_L {0,1,3},{1,2,4},{2,3,5},{3,4,6},{4,5,0},{5,6,1},{6,0,2}:
       p0=7, p1=17, p3=5 -> {0,1,3}=29;
       {4,5,0}=20 -> p4+p5=13 -> p4=2, p5=11;
       {6,0,2}=23 -> p6+p2=16 -> p6=13, p2=3;
       Check: {1,2,4}=17+3+2=22 != 31. Swap p4=11, p5=2:
       {1,2,4}=17+3+11=31! {2,3,5}=3+5+2=10! {3,4,6}=5+11+13=29! {5,6,1}=2+13+17=32! */
    int a2[7] = {7, 17, 3, 5, 11, 2, 13};
    int n2, tgt2[MAXN];
    build_fano_target(a2, &n2, tgt2);
    int x2[8] = {49, 34, 2, 49, 5, 15, 15, 31};
    int y2[8] = {78, 55, 43, 71, 45, 56, 55, 72};
    int w2[8] = {7, 17, 3, 5, 2, 2, 11, 11};
    int d2 = eval_nerve(8, x2, y2, w2, n2, tgt2);
    printf("self_test arr2 (Fano primes): dist = %d (esperado 0)\n", d2);
    if (d2 != 0) exit(1);
}

typedef struct {
    int tid;
    int m;
    int fix_w;
    int init_w[MAXM];
    int n_tot;
    int tgt[MAXN];
    int box;
    double seconds;
    int best_d;
    int best_x[MAXM], best_y[MAXM], best_w[MAXM];
    long long evals;
} Job;

static volatile int global_found = 0;

static void *worker(void *arg) {
    Job *jb = (Job *)arg;
    Rng rng;
    rng_seed(&rng, 0x123456789abcdefULL ^ ((uint64_t)jb->tid * 999983ULL) ^ (uint64_t)time(NULL));
    int m = jb->m, B = jb->box, n_tot = jb->n_tot;
    int x[MAXM], y[MAXM], w[MAXM];
    jb->best_d = 999999;
    jb->evals = 0;

    struct timespec ts0, ts1;
    clock_gettime(CLOCK_MONOTONIC, &ts0);
    int restarts = 0;
    while (!global_found) {
        if ((restarts & 3) == 0) {
            clock_gettime(CLOCK_MONOTONIC, &ts1);
            double el = (ts1.tv_sec - ts0.tv_sec) + 1e-9 * (ts1.tv_nsec - ts0.tv_nsec);
            if (el >= jb->seconds) break;
        }
        restarts++;
        /* Inicializar */
        for (int i = 0; i < m; i++) {
            x[i] = rng_int(&rng, 2 * B + 1) - B;
            y[i] = rng_int(&rng, 2 * B + 1) - B;
            w[i] = jb->init_w[i];
        }
        /* Si pesos libres, perturbar un poco en la mitad de los reinicios */
        if (!jb->fix_w && (restarts & 1)) {
            for (int k = 0; k < 4; k++) {
                int i = rng_int(&rng, m), j = rng_int(&rng, m);
                if (i != j && w[i] > 1) {
                    int d = 1 + rng_int(&rng, w[i] - 1);
                    w[i] -= d; w[j] += d;
                }
            }
        }
        int cur = eval_nerve(m, x, y, w, n_tot, jb->tgt);
        jb->evals++;
        if (cur < jb->best_d) {
            jb->best_d = cur;
            memcpy(jb->best_x, x, m * sizeof(int));
            memcpy(jb->best_y, y, m * sizeof(int));
            memcpy(jb->best_w, w, m * sizeof(int));
            if (cur == 0) { global_found = 1; break; }
        }

        double T0 = 2.5, T1 = 0.08;
        int steps = 150000;
        for (int st = 0; st < steps && !global_found; st++) {
            double frac = (double)st / steps;
            double T = T0 * pow(T1 / T0, frac);
            int mv = rng_int(&rng, jb->fix_w ? 10 : 12);
            int i = rng_int(&rng, m);
            int ox = x[i], oy = y[i], j = 0, owi = w[i], owj = 0;
            int changed_w = 0;

            if (mv < 3) {
                /* Mover ápice al azar (pequeño o mediano) */
                int r = (mv == 0) ? 1 : (mv == 1 ? 3 : B);
                x[i] += rng_int(&rng, 2 * r + 1) - r;
                y[i] += rng_int(&rng, 2 * r + 1) - r;
            } else if (mv < 6) {
                /* Alinear una coordenada (solape de rayo) con otra recta j! */
                j = rng_int(&rng, m - 1); if (j >= i) j++;
                int dir = rng_int(&rng, 3);
                int off = rng_int(&rng, 2 * B + 1) - B;
                if (dir == 0) { y[i] = y[j]; x[i] = x[j] + off; }
                else if (dir == 1) { x[i] = x[j]; y[i] = y[j] + off; }
                else { x[i] = x[j] + off; y[i] = y[j] + off; }
            } else if (mv < 8) {
                /* Deslizar a lo largo de un rayo (preservando solapes!) */
                int dir = rng_int(&rng, 3);
                int off = rng_int(&rng, 11) - 5;
                if (dir == 0) x[i] += off;
                else if (dir == 1) y[i] += off;
                else { x[i] += off; y[i] += off; }
            } else if (mv < 10) {
                /* Forzar concurrencia de i en el cruce de j y k! */
                j = rng_int(&rng, m - 1); if (j >= i) j++;
                int k = rng_int(&rng, m - 2);
                if (k >= (i < j ? i : j)) k++;
                if (k >= (i < j ? j : i)) k++;
                int dx = x[k] - x[j], dy = y[k] - y[j];
                if (dx != 0 && dy != 0 && dx != dy) {
                    int vx, vy;
                    if (dx > 0 && dy < 0) { vx = x[j]; vy = y[k]; }
                    else if (dx < 0 && dy > 0) { vx = x[k]; vy = y[j]; }
                    else if (dx > 0 && dy > 0 && dx < dy) { vx = x[k]; vy = y[j] + dx; }
                    else if (dx > 0 && dy > 0 && dx > dy) { vx = x[j] - y[j] + y[k]; vy = y[k]; }
                    else if (dx < 0 && dx > dy) { vx = x[j]; vy = y[k] - dx; }
                    else { vx = x[k] - y[k] + y[j]; vy = y[j]; }
                    int dir = rng_int(&rng, 3);
                    int t = rng_int(&rng, B / 2 + 1);
                    if (dir == 0) { x[i] = vx + t; y[i] = vy; }
                    else if (dir == 1) { x[i] = vx; y[i] = vy + t; }
                    else { x[i] = vx - t; y[i] = vy - t; }
                }
            } else if (mv == 10) {
                /* Intercambiar pesos de dos rectas */
                j = rng_int(&rng, m - 1); if (j >= i) j++;
                owj = w[j];
                w[i] = owj; w[j] = owi;
                changed_w = 1;
            } else {
                /* Transferir peso entre dos rectas */
                j = rng_int(&rng, m - 1); if (j >= i) j++;
                owj = w[j];
                if (w[i] > 1) {
                    int d = (rng_int(&rng, 2) == 0) ? 1 : (1 + rng_int(&rng, w[i] - 1));
                    w[i] -= d; w[j] += d;
                    changed_w = 1;
                }
            }
            if (x[i] < -2 * B) x[i] = -2 * B;
            if (x[i] > 2 * B) x[i] = 2 * B;
            if (y[i] < -2 * B) y[i] = -2 * B;
            if (y[i] > 2 * B) y[i] = 2 * B;

            int nw = eval_nerve(m, x, y, w, n_tot, jb->tgt);
            jb->evals++;
            int delta = nw - cur;
            if (delta <= 0 || rng_dbl(&rng) < exp(-(double)delta / T)) {
                cur = nw;
                if (cur < jb->best_d) {
                    jb->best_d = cur;
                    memcpy(jb->best_x, x, m * sizeof(int));
                    memcpy(jb->best_y, y, m * sizeof(int));
                    memcpy(jb->best_w, w, m * sizeof(int));
                    if (cur == 0) { global_found = 1; break; }
                }
            } else {
                x[i] = ox; y[i] = oy;
                if (changed_w) { w[i] = owi; w[j] = owj; }
            }
        }
    }
    return NULL;
}

int main(int argc, char **argv) {
    self_test();
    if (argc < 5) {
        fprintf(stderr, "uso: %s obj(2p|odd|norel|primes) fix_w(0|1) seconds threads w0 w1 ...\n", argv[0]);
        return 2;
    }
    int a[7];
    if (strcmp(argv[1], "2p") == 0) {
        int tmp[7] = {1, 2, 4, 8, 16, 32, 64}; memcpy(a, tmp, sizeof a);
    } else if (strcmp(argv[1], "odd") == 0) {
        int tmp[7] = {1, 3, 5, 7, 9, 11, 13}; memcpy(a, tmp, sizeof a);
    } else if (strcmp(argv[1], "norel") == 0) {
        int tmp[7] = {1, 4, 6, 24, 44, 52, 60}; memcpy(a, tmp, sizeof a);
    } else if (strcmp(argv[1], "primes") == 0) {
        int tmp[7] = {7, 17, 3, 5, 11, 2, 13}; memcpy(a, tmp, sizeof a);
    } else return 2;

    int fix_w = atoi(argv[2]);
    double secs = atof(argv[3]);
    int nthr = atoi(argv[4]);
    int m = argc - 5;
    if (m < 7 || m > MAXM) { fprintf(stderr, "m=%d fuera de rango\n", m); return 2; }

    int n_tot, tgt[MAXN];
    build_fano_target(a, &n_tot, tgt);

    int init_w[MAXM] = {0};
    int sumw = 0;
    for (int i = 0; i < m; i++) { init_w[i] = atoi(argv[5 + i]); sumw += init_w[i]; }
    if (sumw != n_tot) { fprintf(stderr, "sumw %d != n_tot %d\n", sumw, n_tot); return 2; }

    pthread_t th[16];
    Job jobs[16];
    for (int t = 0; t < nthr; t++) {
        jobs[t].tid = t;
        jobs[t].m = m;
        jobs[t].fix_w = fix_w;
        memcpy(jobs[t].init_w, init_w, sizeof init_w);
        jobs[t].n_tot = n_tot;
        memcpy(jobs[t].tgt, tgt, sizeof tgt);
        jobs[t].box = 12 + (t % 3) * 8;
        jobs[t].seconds = secs;
        pthread_create(&th[t], NULL, worker, &jobs[t]);
    }
    int best = 999999, bi = 0;
    long long tot_ev = 0;
    for (int t = 0; t < nthr; t++) {
        pthread_join(th[t], NULL);
        tot_ev += jobs[t].evals;
        if (jobs[t].best_d < best) { best = jobs[t].best_d; bi = t; }
    }
    printf("obj=%s m=%d fix_w=%d evals=%lld best_d=%d\n", argv[1], m, fix_w, tot_ev, best);
    printf("  arr = [");
    for (int i = 0; i < m; i++) {
        printf("(%d,%d,%d)%s", jobs[bi].best_x[i], jobs[bi].best_y[i], jobs[bi].best_w[i],
               i + 1 < m ? ", " : "]\n");
    }
    return best == 0 ? 0 : 1;
}
