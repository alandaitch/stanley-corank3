// ventana.h -- ventanas reales de tipo L con (K1) y (K2) y dos parejas en W_{c-2}.
// Escrito desde el texto de las notas.
//
// W_c:     letras 0..c-1, parejas {u,v},{x,y}, u<v<x<y.
// W_{c-1}: letras 0..c-2, parejas {p,h},{r,s}, p<h<r<s<=c-3, y<h. La letra c-2 es suelta.
// W_{c-2}: letras 0..c-3, parejas {a1,b1},{a2,b2}, a_i<b_i, b1<b2.
// W_{c-3}: cualquier palabra con las letras 0..c-4.
// C es cerrada si ninguna continuacion B (en W_{c-1}) tiene continuacion E (en W_c).
// D tiene cadena si tiene una continuacion C que no es cerrada.
#pragma once
#include "nucleo.h"

struct Ventana {
    int c; int u, v, x, y; Marcas M;
    bool pesosA() const {
        return M.b1 > M.s && M.b2 > M.s && (M.a1 < M.r || M.a1 > M.s) && (M.a2 < M.r || M.a2 > M.s);
    }
    bool sep() const { return M.b1 < M.a2; }
    int genericas() const {
        int g = 0;
        for (int z = 0; z <= c - 3; z++) {
            if (z == u || z == v || z == x || z == y || z == M.p || z == M.h || z == M.r || z == M.s) continue;
            if (z == M.a1 || z == M.b1 || z == M.a2 || z == M.b2) continue;
            g++;
        }
        return g;
    }
    void texto(char* buf) const {
        snprintf(buf, 200, "c=%d Wc={%d,%d},{%d,%d} Wc-1={%d,%d},{%d,%d} Wc-2={%d,%d},{%d,%d}", c, u, v, x, y, M.p, M.h, M.r, M.s, M.a1, M.b1, M.a2, M.b2);
    }
};

// Toda ventana de tipo L con (K1) y (K2) y exactamente dos parejas en W_{c-2}.
// f(ventana, indiceDeArriba). El indice de arriba numera los pares (W_c, W_{c-1}).
template <class F> static void toda_ventana(int c, F&& f) {
    int top = c - 3; int arriba = 0;
    for (int u = 0; u <= top; u++) for (int v = u + 1; v <= top; v++) for (int x = v + 1; x <= top; x++) for (int y = x + 1; y <= top; y++)
        for (int h = y + 1; h <= top; h++) for (int r = h + 1; r <= top; r++) for (int s = r + 1; s <= top; s++)
            for (int p = 0; p < h; p++) {
                for (int b1 = 0; b1 <= top; b1++) for (int b2 = b1 + 1; b2 <= top; b2++)
                    for (int a1 = 0; a1 < b1; a1++) for (int a2 = 0; a2 < b2; a2++) {
                        if (a1 == a2 || a2 == b1 || a1 == b2) continue;
                        Ventana V; V.c = c; V.u = u; V.v = v; V.x = x; V.y = y; V.M = {p, h, r, s, a1, b1, a2, b2};
                        f(V, arriba);
                    }
                arriba++;
            }
}

struct Motor {
    Ventana V;
    Word Wc, Wb, Wa;
    Paso pasoDC, pasoCB, pasoBE;
    std::vector<uint64_t> ck; std::vector<uint8_t> cv; uint64_t cmask;
    std::vector<uint64_t> K;        // cerradas: secuencia de bloques de Wa, 4 bits por lugar
    int libres[4]; int nl;
    long evalViva, evalCadena;

    Motor() : evalViva(0), evalCadena(0) { ck.assign(1 << 18, 0); cv.assign(1 << 18, 0); cmask = (1 << 18) - 1; }

    static inline uint64_t codigo(const int* seq, int d) {
        uint64_t k = 0; for (int i = 0; i < d; i++) k = (k << 4) | (uint64_t)seq[i];
        return k;
    }

    // Fija W_c y W_{c-1}. Borra la memoria de vivas.
    void pon_arriba(const Ventana& v) {
        V = v;
        Wc = make_word(v.c, {{v.u, v.v}, {v.x, v.y}});
        Wb = make_word(v.c - 1, {{v.M.p, v.M.h}, {v.M.r, v.M.s}});
        std::fill(ck.begin(), ck.end(), 0);
    }
    // Fija W_{c-2}. Calcula las letras especiales libres.
    void pon_abajo(const Ventana& v) {
        V = v;
        Wa = make_word(v.c - 2, {{v.M.a1, v.M.b1}, {v.M.a2, v.M.b2}});
        nl = 0;
        int cima[4] = {v.u, v.v, v.x, v.y};
        for (int i = 0; i < 4; i++) {
            int z = cima[i];
            if (z == v.M.p || z == v.M.a1 || z == v.M.b1 || z == v.M.a2 || z == v.M.b2) continue;
            libres[nl++] = z;
        }
        K.clear();
    }

    // B (secuencia de bloques de Wb) es viva?
    bool viva(const int* seq, int d) {
        uint64_t key = codigo(seq, d) + 1;
        uint64_t slot = (key * 0x9E3779B97F4A7C15ull >> 40) & cmask;
        if (ck[slot] == key) return cv[slot];
        Mask blk[MAXL], pre[MAXL + 2];
        for (int i = 0; i < d; i++) blk[i] = Wb.blk[seq[i]];
        prefijos(blk, d, V.c - 1, pre);
        pasoBE.prepara(pre, V.c - 1, &Wc);
        bool r = pasoBE.existe();
        evalViva++;
        ck[slot] = key; cv[slot] = r;
        return r;
    }

    // C (prefijos) tiene cadena C -> B -> E?
    bool tiene_cadena(const Mask* cpre) {
        evalCadena++;
        pasoCB.prepara(cpre, V.c - 2, &Wb);
        return pasoCB.todas([&](const int* seq, int d) { return viva(seq, d); });
    }

    // C (prefijos) tiene alguna continuacion B, viva o no?
    bool tiene_continuacion(const Mask* cpre) {
        pasoCB.prepara(cpre, V.c - 2, &Wb);
        return pasoCB.existe();
    }

    // Junta las cerradas: toda disposicion de W_{c-2}, sin filtro.
    void junta_cerradas() {
        K.clear();
        toda_disposicion(Wa, [&](const Mask*, int nb, const Mask* pre, const int* idx) {
            if (!tiene_cadena(pre)) K.push_back(codigo(idx, nb));
        });
        std::sort(K.begin(), K.end());
    }
    inline bool es_cerrada(const int* seq, int d) const {
        return std::binary_search(K.begin(), K.end(), codigo(seq, d));
    }
    // Decodifica una cerrada a bloques.
    void bloques_de(uint64_t code, Mask* blk) const {
        for (int i = Wa.nb - 1; i >= 0; i--) { blk[i] = Wa.blk[code & 15]; code >>= 4; }
    }
    // Salidas (S1..S5) de una C dada por su secuencia de bloques de Wa.
    int salidas_de(const int* seq, int d) const {
        int pos[MAXL];
        for (int i = 0; i < d; i++) for (Mask b = Wa.blk[seq[i]]; b; b &= b - 1) pos[__builtin_ctz(b)] = i;
        return salidas(pos, V.M, libres, nl);
    }
    // La salida (S6) del revisor.
    bool salida6_de(const int* seq, int d) const {
        int pos[MAXL];
        for (int i = 0; i < d; i++) for (Mask b = Wa.blk[seq[i]]; b; b &= b - 1) pos[__builtin_ctz(b)] = i;
        return salida6(pos, V.M, libres, nl);
    }
};
