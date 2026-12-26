// nucleo.h -- revisor independiente de TIPO_T.md (22 de diciembre de 2026).
// Escrito desde el texto de las notas. No usa ningun programa del autor.
//
// Modelo (TRES_PASOS_DOS_PAREJAS, seccion 1; DOS_PASOS_PAREJA_ALTA, seccion 1):
//  - Palabra W_m: letras 0..m-1 y un emparejamiento parcial. Bloques: parejas y sueltas.
//  - Disposicion: orden total de los bloques. Prefijos: uniones de los primeros bloques.
//  - Gale: X <= Y si N_t(X) <= N_t(Y) para todo umbral t. N_t cuenta letras >= t.
//  - Servir, con letra nueva g: V sirve a P si (i) |V|=|P| y P <= V,
//    o (ii) |V|=|P|+1 y V <= P+g.
//  - Transicion D -> E: cada prefijo de D tiene un servidor entre los prefijos de E.
//  - Cadena: C -> B -> E. Cerrada: sin cadena. Falla: cerrada con continuacion.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <vector>
#include <algorithm>
#include <string>
#include <utility>
#include <ctime>
using namespace std;
typedef uint32_t u32;
typedef uint64_t u64;
typedef vector<pair<int,int>> Parejas;
static const u32 NADA = 0xFFFFFFFFu;

static inline int pc(u32 x) { return __builtin_popcount(x); }

// Gale literal: todos los umbrales.
static inline bool galeLit(u32 X, u32 Y) {
    for (int t = 0; t < 32; t++) if (pc(X >> t) > pc(Y >> t)) return false;
    return true;
}
// Gale rapido: N_t(X) solo sube en las letras de X. Alcanza con mirar esos umbrales.
static inline bool gale(u32 X, u32 Y) {
    int cnt = 0;
    while (X) {
        int b = 31 - __builtin_clz(X);
        cnt++;
        if (pc(Y >> b) < cnt) return false;
        X ^= (1u << b);
    }
    return true;
}

struct Palabra {
    int m = 0;          // letras 0..m-1
    int nb = 0;         // cantidad de bloques
    u32 blk[20];        // mascara de cada bloque: primero las parejas, despues las sueltas en orden
    int bloqueDe[20];   // bloque de cada letra
    Parejas par;
    Palabra() {}
    Palabra(int m_, const Parejas& ps) { arma(m_, ps); }
    void arma(int m_, const Parejas& ps) {
        m = m_; nb = 0; par = ps;
        u32 usado = 0;
        for (auto& p : ps) {
            if (p.first == p.second || p.first < 0 || p.second < 0 || p.first >= m || p.second >= m) { fprintf(stderr, "pareja mala\n"); exit(1); }
            u32 b = (1u << p.first) | (1u << p.second);
            if (usado & b) { fprintf(stderr, "parejas no disjuntas\n"); exit(1); }
            usado |= b;
            bloqueDe[p.first] = nb; bloqueDe[p.second] = nb;
            blk[nb++] = b;
        }
        for (int i = 0; i < m; i++) if (!((usado >> i) & 1)) { bloqueDe[i] = nb; blk[nb++] = 1u << i; }
    }
    bool emparejada(int letra) const { return pc(blk[bloqueDe[letra]]) == 2; }
};

// Mascaras de prefijo por tamano: PM[s] = prefijo de s letras, o NADA si s no es tamano de prefijo.
static inline void prefijos(const Palabra& W, const int* ord, u32* PM) {
    for (int s = 0; s <= W.m; s++) PM[s] = NADA;
    u32 mk = 0; PM[0] = 0;
    for (int k = 0; k < W.nb; k++) { mk |= W.blk[ord[k]]; PM[pc(mk)] = mk; }
}

// Transicion literal: todo prefijo de D contra todo prefijo de E. Letra nueva g = D.m.
static bool transLit(const Palabra& D, const int* od, const Palabra& E, const int* oe) {
    int g = D.m;
    vector<u32> PD{0}, PE{0};
    u32 mk = 0;
    for (int k = 0; k < D.nb; k++) { mk |= D.blk[od[k]]; PD.push_back(mk); }
    mk = 0;
    for (int k = 0; k < E.nb; k++) { mk |= E.blk[oe[k]]; PE.push_back(mk); }
    for (u32 P : PD) {
        bool ok = false;
        for (u32 V : PE) {
            if (pc(V) == pc(P) && galeLit(P, V)) { ok = true; break; }
            if (pc(V) == pc(P) + 1 && galeLit(V, P | (1u << g))) { ok = true; break; }
        }
        if (!ok) return false;
    }
    return true;
}

// ---- Un paso: continuaciones de una disposicion vieja fija ----
// El prefijo viejo de s letras tiene servidor de s letras (i) o de s+1 letras (ii).
// Al pasar del prefijo nuevo de s letras al de s2 letras quedan decididos el prefijo viejo
// de s letras y, si s2 = s+2, el de s+1 letras. La condicion mira solo los dos prefijos nuevos.
// Por eso "se puede completar" depende solo del conjunto de bloques nuevos ya puestos.
struct Paso {
    const Palabra* N = nullptr; u32 G = 0; u32 DP[24]; int nb = 0; u32 lleno = 0;
    int orden[20];           // orden en que se prueban los bloques nuevos (no cambia el resultado)
    int8_t memo[1 << 13];
    void prepara(const u32* DPviejo, int mViejo, const Palabra& Wnuevo) {
        N = &Wnuevo; G = 1u << mViejo; nb = Wnuevo.nb; lleno = (1u << nb) - 1;
        if (Wnuevo.m != mViejo + 1 || nb > 13) { fprintf(stderr, "prepara mala\n"); exit(1); }
        for (int s = 0; s <= mViejo; s++) DP[s] = DPviejo[s];
        DP[mViejo + 1] = NADA; DP[mViejo + 2] = NADA;
        memset(memo, -1, (size_t)1 << nb);
        // orden de preferencia: los bloques nuevos en el orden de las letras viejas
        int k = 0; u32 puestos = 0, prev = 0;
        for (int s = 1; s <= mViejo; s++) if (DP[s] != NADA) {
            for (u32 m = DP[s] & ~prev; m; m &= m - 1) { int b = N->bloqueDe[__builtin_ctz(m)]; if (!((puestos >> b) & 1)) { puestos |= 1u << b; orden[k++] = b; } }
            prev = DP[s];
        }
        for (int b = 0; b < nb; b++) if (!((puestos >> b) & 1)) orden[k++] = b;
    }
    // Condicion literal de un paso del prefijo nuevo mask al prefijo nuevo mask2.
    inline bool arista(u32 mask, u32 mask2) const {
        int s = pc(mask), s2 = pc(mask2);
        if (DP[s] != NADA) {
            if (!(gale(DP[s], mask) || (s2 == s + 1 && gale(mask2, DP[s] | G)))) return false;
        }
        if (s2 == s + 2 && DP[s + 1] != NADA) {
            if (!gale(mask2, DP[s + 1] | G)) return false;
        }
        return true;
    }
    // Lo mismo, con la parte (i) ya calculada: okI = (DP[s] no existe) o DP[s] <= mask.
    inline bool okI(u32 mask) const { int s = pc(mask); return DP[s] == NADA || gale(DP[s], mask); }
    inline bool aristaR(bool oki, int s, u32 bm, u32 mask2) const {
        if (bm & (bm - 1)) {                       // bloque pareja: s2 = s+2
            if (!oki) return false;
            return DP[s + 1] == NADA || gale(mask2, DP[s + 1] | G);
        }
        return oki || gale(mask2, DP[s] | G);      // bloque suelto: s2 = s+1
    }
    // Letras sueltas que se pueden agregar a V sin romper V+e <= Y: son las e < limite(V, Y).
    // Sea holgura(t) = N_t(Y) - N_t(V). V+e <= Y equivale a: holgura >= 0 siempre, y holgura(t) >= 1 si t <= e.
    static inline int limite(u32 V, u32 Y) {
        u32 todo = V | Y;
        if (!todo) return 0;
        int tope = 31 - __builtin_clz(todo);
        int lim = tope + 1;
        for (int t = tope; t >= 0; t--) { int h = pc(Y >> t) - pc(V >> t); if (h < 0) return 0; if (h == 0) lim = t; }
        return lim;
    }
    bool existe(u32 S, u32 mask) {
        if (S == lleno) return true;
        if (memo[S] >= 0) return memo[S];
        int s = pc(mask); bool oki = okI(mask);
        int lim = oki ? 32 : limite(mask, DP[s] | G);
        for (int i = 0; i < nb; i++) { int b = orden[i]; if ((S >> b) & 1) continue;
            u32 bm = N->blk[b], mask2 = mask | bm;
            if (bm & (bm - 1)) { if (!oki) continue; if (DP[s + 1] != NADA && !gale(mask2, DP[s + 1] | G)) continue; }
            else if (__builtin_ctz(bm) >= lim) continue;
            if (existe(S | (1u << b), mask2)) { memo[S] = 1; return true; }
        }
        memo[S] = 0; return false;
    }
    // Recorre toda continuacion. f devuelve true para cortar.
    template <class F> bool recorre(u32 S, u32 mask, int prof, int* ord, F&& f) {
        if (S == lleno) return f((const int*)ord);
        int s = pc(mask); bool oki = okI(mask);
        int lim = oki ? 32 : limite(mask, DP[s] | G);
        for (int i = 0; i < nb; i++) { int b = orden[i]; if ((S >> b) & 1) continue;
            u32 bm = N->blk[b], mask2 = mask | bm;
            if (bm & (bm - 1)) { if (!oki) continue; if (DP[s + 1] != NADA && !gale(mask2, DP[s + 1] | G)) continue; }
            else if (__builtin_ctz(bm) >= lim) continue;
            if (existe(S | (1u << b), mask2)) {
                ord[prof] = b;
                if (recorre(S | (1u << b), mask2, prof + 1, ord, f)) return true;
            }
        }
        return false;
    }
};

// ---- Dos pasos juntos: busca C -> B -> E armando B y E a la vez ----
// Estado: (bloques de B puestos, bloques de E puestos). El prefijo de E es el servidor elegido
// para el prefijo de B. Los servidores de prefijos encajados estan encajados solos, por tamano.
// "Se puede completar" depende solo del estado: memoria de estados muertos.
struct CadenaSimple {
    Paso cb;                 // C -> B
    const Palabra* WB = nullptr; const Palabra* WE = nullptr;
    u32 GE = 0; int nbB = 0, nbE = 0; u32 llenoB = 0;
    vector<u64> muerto; vector<u32> tocados;
    long estados = 0;
    void fija(const Palabra& wb, const Palabra& we) {
        WB = &wb; WE = &we; GE = 1u << wb.m; nbB = wb.nb; nbE = we.nb; llenoB = (1u << nbB) - 1;
        if (we.m != wb.m + 1) { fprintf(stderr, "fija mala\n"); exit(1); }
        size_t bits = (size_t)1 << (nbB + nbE);
        muerto.assign((bits + 63) / 64, 0); tocados.clear();
    }
    inline bool estaMuerto(u32 idx) const { return (muerto[idx >> 6] >> (idx & 63)) & 1; }
    inline void mata(u32 idx) { muerto[idx >> 6] |= (u64)1 << (idx & 63); tocados.push_back(idx >> 6); }
    bool junta(u32 SB, u32 P, u32 SE, u32 V) {
        if (SB == llenoB) return true;
        u32 idx = (SB << nbE) | SE;
        if (estaMuerto(idx)) return false;
        estados++;
        for (int b = 0; b < nbB; b++) if (!((SB >> b) & 1)) {
            u32 P2 = P | WB->blk[b];
            u32 SB2 = SB | (1u << b);
            if (!cb.arista(P, P2)) continue;
            if (!cb.existe(SB2, P2)) continue;
            if (SB2 == llenoB) return true;    // el total de E sirve al total de B por (ii)
            if (ext(SB2, P2, pc(P2), SE, V, 0)) return true;
        }
        mata(idx);
        return false;
    }
    // Extiende el prefijo de E hasta un servidor de P2: t letras por (i) o t+1 por (ii).
    bool ext(u32 SB2, u32 P2, int t, u32 SE, u32 V, int desde) {
        int v = pc(V);
        if (v == t) { if (gale(P2, V) && junta(SB2, P2, SE, V)) return true; }
        else if (v == t + 1) { return gale(V, P2 | GE) && junta(SB2, P2, SE, V); }
        for (int b = desde; b < nbE; b++) if (!((SE >> b) & 1)) {
            u32 V2 = V | WE->blk[b];
            if (pc(V2) > t + 1) continue;
            if (ext(SB2, P2, t, SE | (1u << b), V2, b + 1)) return true;
        }
        return false;
    }
    // DPc: prefijos de C por tamano. Devuelve: 0 = con cadena; 1 = con continuacion y sin cadena; 2 = sin continuacion.
    int clase(const u32* DPc, int mC) {
        cb.prepara(DPc, mC, *WB);
        if (!cb.existe(0, 0)) return 2;
        for (u32 w : tocados) muerto[w] = 0;
        tocados.clear();
        return junta(0, 0, 0, 0) ? 0 : 1;
    }
};

// ---- La busqueda de cadena, afinada ----
// Es exacta como la simple. Primero prueba hasta K continuaciones, una por una (dos niveles).
// Si ninguna es viva y quedan mas, corre la busqueda conjunta, que es exhaustiva.
// La busqueda conjunta prueba B en el orden de C y E en el orden de B, y corta extensiones
// de E que ya no pueden servir (condiciones necesarias y monotonas).
struct Cadena {
    Paso cb;                 // C -> B
    Paso be;                 // B -> E, para el camino rapido
    const Palabra* WB = nullptr; const Palabra* WE = nullptr;
    u32 GE = 0; int nbB = 0, nbE = 0; u32 llenoB = 0;
    vector<u64> muerto; vector<u32> tocados;
    long estados = 0, rapidas = 0, lentas = 0, probadas = 0;
    int K = 6;
    void fija(const Palabra& wb, const Palabra& we) {
        WB = &wb; WE = &we; GE = 1u << wb.m; nbB = wb.nb; nbE = we.nb; llenoB = (1u << nbB) - 1;
        if (we.m != wb.m + 1) { fprintf(stderr, "fija mala\n"); exit(1); }
        size_t bits = (size_t)1 << (nbB + nbE);
        muerto.assign((bits + 63) / 64, 0); tocados.clear();
    }
    inline bool estaMuerto(u32 idx) const { return (muerto[idx >> 6] >> (idx & 63)) & 1; }
    inline void mata(u32 idx) { muerto[idx >> 6] |= (u64)1 << (idx & 63); tocados.push_back(idx >> 6); }
    // N_t(X) <= N_t(Y) + k para todo t.
    static inline bool galeMas(u32 X, u32 Y, int k) {
        int cnt = 0;
        while (X) { int b = 31 - __builtin_clz(X); cnt++; if (pc(Y >> b) + k < cnt) return false; X ^= (1u << b); }
        return true;
    }
    bool junta(u32 SB, u32 P, u32 SE, u32 V) {
        if (SB == llenoB) return true;
        u32 idx = (SB << nbE) | SE;
        if (estaMuerto(idx)) return false;
        estados++;
        int s = pc(P); bool oki = cb.okI(P);
        for (int ib = 0; ib < nbB; ib++) { int b = cb.orden[ib]; if ((SB >> b) & 1) continue;
            u32 bm = WB->blk[b], P2 = P | bm;
            u32 SB2 = SB | (1u << b);
            if (!cb.aristaR(oki, s, bm, P2)) continue;
            if (!cb.existe(SB2, P2)) continue;
            if (SB2 == llenoB) return true;    // el total de E sirve al total de B por (ii)
            // orden de los bloques de E: primero los que traen letras de P2 que faltan en V
            int oe[20]; int no = 0; u32 faltan = P2 & ~V;
            for (int e = 0; e < nbE; e++) if (!((SE >> e) & 1) && (WE->blk[e] & faltan)) oe[no++] = e;
            for (int e = 0; e < nbE; e++) if (!((SE >> e) & 1) && !(WE->blk[e] & faltan)) oe[no++] = e;
            if (ext(SB2, P2, pc(P2), SE, V, oe, no, 0)) return true;
        }
        mata(idx);
        return false;
    }
    // Extiende el prefijo de E hasta un servidor de P2: t letras por (i) o t+1 por (ii).
    bool ext(u32 SB2, u32 P2, int t, u32 SE, u32 V, const int* oe, int no, int desde) {
        int v = pc(V);
        if (v == t + 1) return gale(V, P2 | GE) && junta(SB2, P2, SE, V);
        bool puedeII = gale(V, P2 | GE);                 // necesaria para llegar a (ii)
        if (v == t) {
            if (gale(P2, V) && junta(SB2, P2, SE, V)) return true;
            if (!puedeII) return false;
        } else {
            bool puedeI = galeMas(P2, V, t - v);         // necesaria para llegar a (i)
            if (!puedeI && !puedeII) return false;
        }
        for (int i = desde; i < no; i++) { int b = oe[i];
            u32 V2 = V | WE->blk[b];
            if (pc(V2) > t + 1) continue;
            if (ext(SB2, P2, t, SE | (1u << b), V2, oe, no, i + 1)) return true;
        }
        return false;
    }
    bool viva(const int* ob) {
        u32 DPb[24]; prefijos(*WB, ob, DPb);
        be.prepara(DPb, WB->m, *WE);
        return be.existe(0, 0);
    }
    // DPc: prefijos de C por tamano. Devuelve: 0 = con cadena; 1 = con continuacion y sin cadena; 2 = sin continuacion.
    int clase(const u32* DPc, int mC) {
        cb.prepara(DPc, mC, *WB);
        if (!cb.existe(0, 0)) return 2;
        // camino rapido: hasta K continuaciones
        int ob[20]; int n = 0; bool hay = false;
        cb.recorre(0, 0, 0, ob, [&](const int* o) { n++; if (viva(o)) { hay = true; return true; } return n >= K; });
        probadas += n;
        if (hay) { rapidas++; return 0; }
        if (n < K) { rapidas++; return 1; }      // se recorrio toda continuacion y ninguna es viva
        lentas++;
        for (u32 w : tocados) muerto[w] = 0;
        tocados.clear();
        return junta(0, 0, 0, 0) ? 0 : 1;
    }
};

// ---- Dos niveles, para cruzar: recorre toda continuacion B y mira si es viva ----
struct DosNiveles {
    Paso cb, be;
    int clase(const Palabra& WC, const int* ordC, const Palabra& WB, const Palabra& WE, long* ncont = nullptr) {
        u32 DPc[24]; prefijos(WC, ordC, DPc);
        cb.prepara(DPc, WC.m, WB);
        if (!cb.existe(0, 0)) return 2;
        int ord[20]; long cnt = 0;
        bool viva = cb.recorre(0, 0, 0, ord, [&](const int* ob) {
            cnt++;
            u32 DPb[24]; prefijos(WB, ob, DPb);
            be.prepara(DPb, WB.m, WE);
            return be.existe(0, 0);
        });
        if (ncont) *ncont = cnt;
        return viva ? 0 : 1;
    }
};

// ---- Fuerza bruta literal: toda B y toda E ----
static int claseBruta(const Palabra& WC, const int* ordC, const Palabra& WB, const Palabra& WE) {
    vector<int> ob(WB.nb), oe(WE.nb);
    for (int i = 0; i < WB.nb; i++) ob[i] = i;
    bool cont = false;
    do {
        if (!transLit(WC, ordC, WB, ob.data())) continue;
        cont = true;
        for (int i = 0; i < WE.nb; i++) oe[i] = i;
        do {
            if (transLit(WB, ob.data(), WE, oe.data())) return 0;
        } while (next_permutation(oe.begin(), oe.end()));
    } while (next_permutation(ob.begin(), ob.end()));
    return cont ? 1 : 2;
}

// ---- emparejamientos parciales de un conjunto de letras ----
static void emparejaRec(u32 libres, int maxPar, Parejas& cur, vector<Parejas>& out) {
    if (libres == 0) { out.push_back(cur); return; }
    int a = __builtin_ctz(libres);
    u32 resto = libres & ~(1u << a);
    emparejaRec(resto, maxPar, cur, out);            // a suelta
    if ((int)cur.size() < maxPar) {
        for (u32 r = resto; r; r &= r - 1) {
            int b = __builtin_ctz(r);
            cur.push_back({a, b});
            emparejaRec(resto & ~(1u << b), maxPar, cur, out);
            cur.pop_back();
        }
    }
}
// Todos los emparejamientos de las letras de la mascara, con minPar..maxPar parejas.
static vector<Parejas> emparejamientos(u32 letras, int minPar, int maxPar) {
    vector<Parejas> todo, res; Parejas cur;
    emparejaRec(letras, maxPar, cur, todo);
    for (auto& P : todo) if ((int)P.size() >= minPar) res.push_back(P);
    return res;
}

static string parejasTxt(const Parejas& P) {
    if (P.empty()) return "-";
    string s;
    for (auto& p : P) { char buf[32]; snprintf(buf, sizeof buf, "{%d,%d}", p.first, p.second); s += buf; }
    return s;
}
static string dispTxt(const Palabra& W, const int* ord) {
    string s;
    for (int k = 0; k < W.nb; k++) {
        u32 b = W.blk[ord[k]];
        if (k) s += " ";
        if (pc(b) == 2) { s += "["; bool f = true; for (u32 r = b; r; r &= r - 1) { if (!f) s += " "; f = false; s += to_string(__builtin_ctz(r)); } s += "]"; }
        else s += to_string(__builtin_ctz(b));
    }
    return s;
}
static double seg() { return (double)clock() / CLOCKS_PER_SEC; }
