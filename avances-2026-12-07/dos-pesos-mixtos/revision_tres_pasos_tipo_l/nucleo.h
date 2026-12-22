// nucleo.h -- nucleo del revisor de TRES_PASOS_TIPO_L.md.
// Escrito desde el texto de las notas. No usa ningun programa del autor
// ni de otros revisores.
//
// Modelo: las letras son enteros; mas chico es mas liviano. Un conjunto de
// letras es una mascara de bits. Una disposicion es una lista de bloques
// (letras sueltas o parejas). Sus prefijos son las uniones de los primeros
// bloques.
//
// Gale: X <= Y si, para todo umbral t, X tiene a lo sumo tantas letras >= t
// como Y. Servir, con letra nueva g (la mas pesada del destino):
//   (i)  |V| = |P|   y P <= V;
//   (ii) |V| = |P|+1 y V <= P + g.
// D -> E es una transicion si cada prefijo propio y no vacio de D tiene un
// servidor entre los prefijos de E. El vacio y el total se sirven solos.
#pragma once
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <vector>
#include <algorithm>

typedef uint32_t Mask;
static const Mask INV = 0xFFFFFFFFu;
static const int MAXL = 16;

static inline int pc(Mask x) { return __builtin_popcount(x); }

// X <= Y en el orden de Gale. Alcanza con mirar los umbrales que son letras de X.
static inline bool gale_le(Mask X, Mask Y) {
    Mask x = X;
    while (x) {
        int th = __builtin_ctz(x);
        if (pc(X >> th) > pc(Y >> th)) return false;
        x &= x - 1;
    }
    return true;
}

// Palabra: letras 0..n-1 y un emparejamiento parcial.
struct Word {
    int n, nb;
    Mask blk[MAXL];
    int bsz[MAXL];
    int partner[MAXL];
    int blockOf[MAXL];
};

static Word make_word(int n, const std::vector<std::pair<int, int>>& pairs) {
    Word w;
    w.n = n; w.nb = 0;
    for (int i = 0; i < MAXL; i++) { w.partner[i] = -1; w.blockOf[i] = -1; }
    for (auto& pr : pairs) {
        if (pr.first == pr.second || w.partner[pr.first] >= 0 || w.partner[pr.second] >= 0) {
            fprintf(stderr, "make_word: parejas no disjuntas\n"); exit(2);
        }
        w.partner[pr.first] = pr.second; w.partner[pr.second] = pr.first;
    }
    for (int i = 0; i < n; i++) {
        if (w.partner[i] < 0) { w.blk[w.nb] = 1u << i; w.bsz[w.nb] = 1; w.blockOf[i] = w.nb; w.nb++; }
        else if (i < w.partner[i]) {
            w.blk[w.nb] = (1u << i) | (1u << w.partner[i]); w.bsz[w.nb] = 2;
            w.blockOf[i] = w.nb; w.blockOf[w.partner[i]] = w.nb; w.nb++;
        }
    }
    return w;
}

// Prefijos de una lista de bloques: pre[t] = prefijo de t letras, o INV.
static inline void prefijos(const Mask* blk, int nb, int n, Mask* pre) {
    for (int t = 0; t <= n; t++) pre[t] = INV;
    Mask P = 0; pre[0] = 0;
    for (int i = 0; i < nb; i++) { P |= blk[i]; pre[pc(P)] = P; }
}

// Transicion directa: Dpre tiene m letras, Epre tiene m+1.
static inline bool transicion(const Mask* Dpre, int m, const Mask* Epre) {
    Mask g = 1u << m;
    for (int t = 1; t <= m - 1; t++) {
        Mask P = Dpre[t];
        if (P == INV) continue;
        if (Epre[t] != INV && gale_le(P, Epre[t])) continue;
        if (Epre[t + 1] != INV && gale_le(Epre[t + 1], P | g)) continue;
        return false;
    }
    return true;
}

// Un paso: de una disposicion D (m letras, prefijos Dpre) a la palabra W (m+1 letras).
// Arma E bloque por bloque. Al poner un bloque decide los prefijos de D que
// ya no pueden tener otro servidor.
struct Paso {
    int m; Mask g;
    const Mask* Dpre;
    const Word* W;
    int seq[MAXL]; int depth;
    std::vector<uint32_t> selloMuerto, selloSabe;
    std::vector<uint8_t> valor;
    uint32_t sello;
    long nodos;

    Paso() : sello(0), nodos(0) {}

    void prepara(const Mask* dpre, int m_, const Word* w) {
        m = m_; g = 1u << m; Dpre = dpre; W = w; depth = 0;
        size_t need = (size_t)1 << (m + 1);
        if (selloMuerto.size() < need) { selloMuerto.assign(need, 0); selloSabe.assign(need, 0); valor.assign(need, 0); sello = 0; }
        sello++;
        if (sello == 0) { std::fill(selloMuerto.begin(), selloMuerto.end(), 0); std::fill(selloSabe.begin(), selloSabe.end(), 0); sello = 1; }
    }

    // El bloque j se puede poner despues de V (s letras)? okI: el prefijo de D
    // de s letras ya esta servido por V con (i), o no hace falta.
    inline bool cabe(Mask V, int s, int j, bool okI) const {
        Mask V2 = V | W->blk[j];
        if (W->bsz[j] == 1) {
            if (!okI && !gale_le(V2, Dpre[s] | g)) return false;
        } else {
            if (!okI) return false;
            int t = s + 1;
            if (t <= m - 1 && Dpre[t] != INV && !gale_le(V2, Dpre[t] | g)) return false;
        }
        return true;
    }
    inline bool okI(Mask V, int s) const {
        if (s < 1 || s > m - 1 || Dpre[s] == INV) return true;
        return gale_le(Dpre[s], V);
    }

    // Hay alguna continuacion desde el estado V?
    bool completa(Mask V, int s) {
        if (s == m + 1) return true;
        if (selloSabe[V] == sello) return valor[V];
        nodos++;
        bool oki = okI(V, s);
        bool res = false;
        for (int j = 0; j < W->nb && !res; j++) {
            if (V & W->blk[j]) continue;
            if (!cabe(V, s, j, oki)) continue;
            if (completa(V | W->blk[j], s + W->bsz[j])) res = true;
        }
        selloSabe[V] = sello; valor[V] = res;
        return res;
    }
    bool existe() { return completa(0, 0); }

    // Recorre toda continuacion. hoja(seq, nb) devuelve true para cortar.
    template <class F> bool recorre(Mask V, int s, F&& hoja) {
        if (s == m + 1) return hoja((const int*)seq, depth);
        bool oki = okI(V, s);
        for (int j = 0; j < W->nb; j++) {
            if (V & W->blk[j]) continue;
            if (!cabe(V, s, j, oki)) continue;
            Mask V2 = V | W->blk[j]; int s2 = s + W->bsz[j];
            if (!completa(V2, s2)) continue;
            seq[depth++] = j;
            bool corta = recorre(V2, s2, hoja);
            depth--;
            if (corta) return true;
        }
        return false;
    }
    template <class F> bool todas(F&& hoja) { depth = 0; return recorre(0, 0, hoja); }
};

// Recorre toda disposicion de una palabra fija. f(blk, nb, pre).
template <class F> static void toda_disposicion(const Word& W, F&& f) {
    int idx[MAXL]; for (int i = 0; i < W.nb; i++) idx[i] = i;
    Mask blk[MAXL], pre[MAXL + 2];
    do {
        for (int i = 0; i < W.nb; i++) blk[i] = W.blk[idx[i]];
        prefijos(blk, W.nb, W.n, pre);
        f((const Mask*)blk, W.nb, (const Mask*)pre, (const int*)idx);
    } while (std::next_permutation(idx, idx + W.nb));
}

// Recorre toda disposicion de toda palabra de n letras (todo emparejamiento),
// o solo las disposiciones sin parejas. f(blk, nb, pre).
struct TodaD {
    int n; bool conParejas;
    Mask blk[MAXL], pre[MAXL + 2];
    int nb;
    template <class F> void rec(Mask P, int t, F& f) {
        if (t == n) { f((const Mask*)blk, nb, (const Mask*)pre); return; }
        Mask rem = ((1u << n) - 1) & ~P;
        for (Mask r = rem; r; r &= r - 1) {
            Mask b = r & (~r + 1);
            blk[nb++] = b; pre[t + 1] = P | b;
            rec(P | b, t + 1, f);
            nb--;
        }
        if (conParejas && t + 2 <= n) {
            for (Mask r = rem; r; r &= r - 1) {
                Mask a = r & (~r + 1);
                for (Mask r2 = r & (r - 1); r2; r2 &= r2 - 1) {
                    Mask b = r2 & (~r2 + 1);
                    blk[nb++] = a | b; pre[t + 1] = INV; pre[t + 2] = P | a | b;
                    rec(P | a | b, t + 2, f);
                    nb--;
                }
            }
        }
    }
    template <class F> void corre(int n_, bool conParejas_, F&& f) {
        n = n_; conParejas = conParejas_; nb = 0; pre[0] = 0;
        rec(0, 0, f);
    }
};

// Recorre hacia atras: toda D (de toda palabra de m letras, o sin parejas)
// con D -> C, para una C fija de prefijos Cpre (m+1 letras). f(blk, nb, pre).
struct Atras {
    int m; Mask g; const Mask* Cpre; bool conParejas;
    Mask blk[MAXL], pre[MAXL + 2];
    int nb;
    inline bool servido(Mask P, int t) const {
        if (t > m - 1) return true;
        if (Cpre[t] != INV && gale_le(P, Cpre[t])) return true;
        if (Cpre[t + 1] != INV && gale_le(Cpre[t + 1], P | g)) return true;
        return false;
    }
    template <class F> void rec(Mask P, int t, F& f) {
        if (t == m) { f((const Mask*)blk, nb, (const Mask*)pre); return; }
        Mask rem = ((1u << m) - 1) & ~P;
        for (Mask r = rem; r; r &= r - 1) {
            Mask b = r & (~r + 1);
            if (!servido(P | b, t + 1)) continue;
            blk[nb++] = b; pre[t + 1] = P | b;
            rec(P | b, t + 1, f);
            nb--;
        }
        if (conParejas && t + 2 <= m) {
            for (Mask r = rem; r; r &= r - 1) {
                Mask a = r & (~r + 1);
                for (Mask r2 = r & (r - 1); r2; r2 &= r2 - 1) {
                    Mask b = r2 & (~r2 + 1);
                    if (!servido(P | a | b, t + 2)) continue;
                    blk[nb++] = a | b; pre[t + 1] = INV; pre[t + 2] = P | a | b;
                    rec(P | a | b, t + 2, f);
                    nb--;
                }
            }
        }
    }
    template <class F> void corre(const Mask* cpre, int m_, bool conParejas_, F&& f) {
        Cpre = cpre; m = m_; g = 1u << m; conParejas = conParejas_; nb = 0; pre[0] = 0;
        rec(0, 0, f);
    }
};

// Lugar (indice de bloque) de cada letra.
static inline void lugares(const Mask* blk, int nb, int* pos) {
    for (int i = 0; i < nb; i++) for (Mask b = blk[i]; b; b &= b - 1) pos[__builtin_ctz(b)] = i;
}

// Marcas de una ventana de tipo L o de una instancia: p<h<r<s y dos parejas.
struct Marcas { int p, h, r, s; int a1, b1, a2, b2; };

static inline bool entre_estricto(int x, int a, int b) { return (a < x && x < b) || (b < x && x < a); }

// Regimen: r y s estan entre p y h (bloques estrictamente entre).
static inline bool en_regimen(const int* pos, const Marcas& M) {
    return entre_estricto(pos[M.r], pos[M.p], pos[M.h]) && entre_estricto(pos[M.s], pos[M.p], pos[M.h]);
}

// Lado de la pareja de bloque q: 0 separa, -1 izquierda (las letras de
// {p,h,r,s} fuera de Q son posteriores), +1 derecha.
static inline int lado_pareja(const int* pos, const Marcas& M, int q) {
    bool antes = false, despues = false;
    int L[4] = {M.p, M.h, M.r, M.s};
    for (int j = 0; j < 4; j++) {
        int x = pos[L[j]];
        if (x == q) continue;
        if (x < q) antes = true; else despues = true;
    }
    if (antes && despues) return 0;
    return despues ? -1 : +1;
}

// Las cinco salidas del §2 de la nota. Bits: 1=S1, 2=S2, 4=S3, 8=S4, 16=S5.
// libres: las letras especiales libres que se miran.
static inline int salidas(const int* pos, const Marcas& M, const int* libres, int nl) {
    int mask = 0;
    bool reg = en_regimen(pos, M);
    if (!reg) mask |= 1;
    int q[2] = {pos[M.b1], pos[M.b2]};
    int a[2] = {M.a1, M.a2};
    int lado[2] = {lado_pareja(pos, M, q[0]), lado_pareja(pos, M, q[1])};
    if (lado[0] == 0 || lado[1] == 0) mask |= 2;
    if (lado[0] != 0 && lado[1] != 0 && lado[0] == lado[1]) mask |= 4;
    for (int i = 0; i < 2; i++) {
        if (a[i] < M.r && lado[i] != 0) {
            for (int k = 0; k < nl; k++) {
                int x = pos[libres[k]];
                if (lado[i] == -1 ? (x < q[i]) : (x > q[i])) mask |= 8;
            }
        }
    }
    if (reg) {
        int pp = pos[M.p], pr = pos[M.r], ps = pos[M.s];
        int dr = pr > pp ? pr - pp : pp - pr, ds = ps > pp ? ps - pp : pp - ps;
        int rho = dr > ds ? pr : ps;
        for (int k = 0; k < nl; k++) if (entre_estricto(pos[libres[k]], pp, rho)) mask |= 16;
    }
    return mask;
}

// Salida de mas, del revisor (S6): una pareja con a_i > s no separa, y dos
// letras especiales libres estan de su lado de afuera. Niega (a3) del
// Teorema L2: con a > r' el lado de afuera admite una sola letra especial.
// La nota no la usa.
static inline bool salida6(const int* pos, const Marcas& M, const int* libres, int nl) {
    int q[2] = {pos[M.b1], pos[M.b2]};
    int a[2] = {M.a1, M.a2};
    for (int i = 0; i < 2; i++) {
        if (a[i] <= M.s) continue;
        int lado = lado_pareja(pos, M, q[i]);
        if (lado == 0) continue;
        int n = 0;
        for (int k = 0; k < nl; k++) { int x = pos[libres[k]]; if (lado == -1 ? (x < q[i]) : (x > q[i])) n++; }
        if (n >= 2) return true;
    }
    return false;
}

// Excepcion: toda letra z de D con a2 <= z <= b2 tiene su bloque
// estrictamente entre el de a1 y el de b1. nD = cantidad de letras de D.
static inline bool en_excepcion(const int* posD, int nD, const Marcas& M) {
    int pa = posD[M.a1], pb = posD[M.b1];
    for (int z = M.a2; z <= M.b2 && z < nD; z++)
        if (!entre_estricto(posD[z], pa, pb)) return false;
    return true;
}

static inline void imprime_disp(FILE* f, const Mask* blk, int nb) {
    for (int i = 0; i < nb; i++) {
        if (i) fputc(' ', f);
        if (pc(blk[i]) == 2) {
            int a = __builtin_ctz(blk[i]); int b = 31 - __builtin_clz(blk[i]);
            fprintf(f, "[%d %d]", a, b);
        } else fprintf(f, "%d", __builtin_ctz(blk[i]));
    }
}
