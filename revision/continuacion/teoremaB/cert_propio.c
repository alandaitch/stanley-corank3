/* Certificado propio de la seccion 5.5, escrito desde el enunciado.
 * Recorre (H, k, B) como dice el texto y busca excepciones a (13).
 * P_B se calcula por busqueda binaria sobre C_k(v) = sum_h (v - hk)^+.
 * G se suma termino a termino, con corte temprano cuando supera U.
 * Uso: cert_propio [modo]
 *   modo 0: detener el recorrido en H cuando Q_H < 2 (lectura literal).
 *   modo 1: no detener; descartar solo ese H.
 * Uso extendido: cert_propio 1 kmax Bfijo Hmin Hmax  (Bfijo = 0 usa B < 3k)
 *   sondea fuera de la caja para controlar las eliminaciones analiticas.
 */
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;

static ll C2(ll x) { return x * (x - 1) / 2; }

/* C_k(v): minima suma de pares con k multiplicidades de suma v. */
static ll Ck(ll k, ll v) {
    ll a = v / k, r = v % k;
    return k * C2(a) + a * r;
}

/* P_B: mayor v con C_k(v) <= C(B,2). */
static ll PB(ll k, ll B) {
    ll T = C2(B), lo = 0, hi = 1;
    while (Ck(k, hi) <= T) hi *= 2;
    while (hi - lo > 1) {
        ll mid = (lo + hi) / 2;
        if (Ck(k, mid) <= T) lo = mid; else hi = mid;
    }
    return lo;
}

/* Devuelve 1 si G_k(t, Q) <= U. */
static int G_le(ll k, ll t, ll Q, ll U) {
    ll s = 0;
    for (ll h = 0; h < t; h++) {
        ll x = h * (Q + 1) - 1;
        if (x < 0) x = 0;
        ll term = k - x;
        if (term < 1) {
            /* el resto son unos */
            s += (t - h);
            return s <= U;
        }
        s += term;
        if (s > U) return 0;
    }
    return s <= U;
}

static ll mn(ll a, ll b) { return a < b ? a : b; }
static ll mx(ll a, ll b) { return a > b ? a : b; }

int main(int argc, char **argv) {
    int modo = argc > 1 ? atoi(argv[1]) : 0;
    ll KMAX = argc > 2 ? atoll(argv[2]) : 5100, BF = argc > 3 ? atoll(argv[3]) : -1;
    ll HMIN = argc > 4 ? atoll(argv[4]) : 2, HMAX = argc > 5 ? atoll(argv[5]) : 15;
    ll tern = 0, vivas = 0, exc = 0, fallaF = 0, fallaG = 0, fallaAmbas = 0;
    ll porH[64] = {0};
    ll maxk_viva = 0, maxB_viva = 0;
    ll Q[64];
    for (ll k = 1; k <= KMAX; k++) {
        ll Bmax = (BF < 0) ? ((k <= 1024) ? 3 * k - 1 : 101) : (BF == 0 ? 3 * k - 1 : BF);
        for (ll B = 1; B <= Bmax; B++) {
            ll P = PB(k, B);
            ll q0 = (B - 1) / 2;
            ll sumQ = 0; /* suma de Q_h para h < H */
            for (ll H = HMIN; H <= HMAX; H++) {
                tern++;
                for (ll h = 1; h <= H; h++) {
                    ll t = P - h * k;
                    ll v = (t >= 0) ? t / B : -1; /* floor para t >= 0 */
                    if (t < 0) v = -((-t + B - 1) / B);
                    Q[h] = mn(q0, v);
                }
                if (Q[H] < 2) {
                    if (modo == 0) break;
                    continue;
                }
                sumQ = 0;
                for (ll h = 1; h < H; h++) sumQ += Q[h];
                ll A0 = mn(mn(k - 3, B - 3), H + Q[1] + sumQ - 2);
                ll cs = mx(H + 3, B - A0);
                ll U = mn(mn((H + 1) * k, P - 2 * B), (A0 + 1) * B);
                if (U <= H * k) continue;
                vivas++;
                porH[H]++;
                if (k > maxk_viva) maxk_viva = k;
                if (B > maxB_viva) maxB_viva = B;
                int okF = (k + cs + 3 * C2(cs) <= U);
                int okG = G_le(k, cs + 1, Q[1], U);
                if (okF && okG) {
                    exc++;
                    if (exc <= 20)
                        printf("EXCEPCION H=%lld k=%lld B=%lld P=%lld A0=%lld c*=%lld U=%lld\n",
                               H, k, B, P, A0, cs, U);
                }
                if (!okF && !okG) fallaAmbas++;
                else if (!okF) fallaF++;
                else if (!okG) fallaG++;
            }
        }
    }
    printf("modo %d\n", modo);
    printf("ternas recorridas: %lld\n", tern);
    printf("ternas con U > Hk: %lld\n", vivas);
    for (int H = HMIN; H <= HMAX && H < 64; H++) printf("  H=%d: %lld\n", H, porH[H]);
    printf("fallan ambas: %lld | solo F: %lld | solo G: %lld\n", fallaAmbas, fallaF, fallaG);
    printf("k maximo con U > Hk: %lld | B maximo: %lld\n", maxk_viva, maxB_viva);
    printf("excepciones: %lld\n", exc);
    return exc != 0;
}
