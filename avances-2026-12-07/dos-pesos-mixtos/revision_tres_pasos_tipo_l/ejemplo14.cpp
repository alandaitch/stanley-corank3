// ejemplo14.cpp -- el ejemplo agregado durante la revision (c = 14).
//
// Afirmacion a comprobar:
//   W_14: {0,1},{2,3}.  W_13: {3,4},{5,6}.  W_12: {4,7},{8,9}.  W_11: sin parejas.
//   D = 1 10 0 2 4 5 8 9 6 3 7 esta en la excepcion, tiene exactamente seis
//   continuaciones C, y ninguna de las seis tiene continuacion B.
//
// Tres comprobaciones:
//   1. la ventana es de la nota: tipo L, (K1), (K2), pesos de (a), separadas;
//   2. las continuaciones de D entre las 3 628 800 disposiciones de W_12;
//   3. las continuaciones B de cada C entre las 39 916 800 disposiciones de W_13.
// Cada cuenta se hace con el nucleo (busqueda) y con la definicion literal.
// La fuerza bruta literal recorre toda disposicion del destino, sin poda.
//
// Uso: ejemplo14
#include "ventana.h"
#include "literal.h"
#include <string>

// Fuerza bruta literal entera. Recorre toda disposicion E de los bloques del
// destino, bloque por bloque, sin poda. En cada nodo tiene el prefijo V de E,
// ordenado. Marca los prefijos propios y no vacios de D que V sirve:
//   (i)  |V| = |P| y P <= V;   (ii) |V| = |P|+1 y V <= P + g.
// Gale por componentes, sobre listas ordenadas. En cada hoja cuenta la
// disposicion. Es continuacion si todo prefijo de D quedo marcado.
struct LitTodo {
    int nb; int bl[MAXL][2]; int bsz[MAXL];
    int g;
    int nP; int P[MAXL][MAXL]; int Psz[MAXL]; int porTam[MAXL + 2];
    unsigned todos;
    long hojas, conts;
    std::vector<std::vector<int>> halladas;
    int seq[MAXL]; bool usado[MAXL];

    void pon_destino(const LDisp& bloques) {
        nb = (int)bloques.size(); g = -1;
        for (int j = 0; j < nb; j++) {
            bsz[j] = (int)bloques[j].size();
            for (int k = 0; k < bsz[j]; k++) { bl[j][k] = bloques[j][k]; g = std::max(g, bloques[j][k]); }
        }
    }
    void pon_origen(const LDisp& D) {
        nP = 0; for (int t = 0; t < MAXL + 2; t++) porTam[t] = -1;
        std::vector<int> cur;
        for (size_t i = 0; i + 1 < D.size(); i++) {
            for (int x : D[i]) cur.push_back(x);
            std::vector<int> s = cur; std::sort(s.begin(), s.end());
            Psz[nP] = (int)s.size();
            for (size_t k = 0; k < s.size(); k++) P[nP][k] = s[k];
            porTam[s.size()] = nP; nP++;
        }
        todos = (1u << nP) - 1;
    }
    void baja(const int* V, int s, unsigned marcados, int prof) {
        if (prof == nb) {
            hojas++;
            if (marcados == todos) { conts++; if (halladas.size() < 1000) halladas.push_back(std::vector<int>(seq, seq + nb)); }
            return;
        }
        for (int j = 0; j < nb; j++) {
            if (usado[j]) continue;
            int V2[MAXL]; int s2 = s;
            for (int i = 0; i < s; i++) V2[i] = V[i];
            for (int k = 0; k < bsz[j]; k++) {
                int x = bl[j][k]; int i = s2;
                while (i > 0 && V2[i - 1] > x) { V2[i] = V2[i - 1]; i--; }
                V2[i] = x; s2++;
            }
            unsigned m2 = marcados;
            if (prof + 1 < nb) {            // V2 es un prefijo propio y no vacio de E
                int q = porTam[s2];         // (i)
                if (q >= 0) {
                    bool ok = true;
                    for (int i = 0; i < s2; i++) if (P[q][i] > V2[i]) { ok = false; break; }
                    if (ok) m2 |= 1u << q;
                }
                q = s2 >= 2 ? porTam[s2 - 1] : -1;      // (ii): P + g ordenado es P seguido de g
                if (q >= 0) {
                    bool ok = true;
                    for (int i = 0; i < s2 - 1; i++) if (V2[i] > P[q][i]) { ok = false; break; }
                    if (ok && V2[s2 - 1] > g) ok = false;
                    if (ok) m2 |= 1u << q;
                }
            }
            usado[j] = true; seq[prof] = j;
            baja(V2, s2, m2, prof + 1);
            usado[j] = false;
        }
    }
    void corre() {
        hojas = 0; conts = 0; halladas.clear();
        for (int j = 0; j < MAXL; j++) usado[j] = false;
        int V[MAXL]; baja(V, 0, 0, 0);
    }
};

static LDisp bloques_de_palabra(const Word& W) {
    LDisp out;
    for (int j = 0; j < W.nb; j++) { LBloque b; for (Mask x = W.blk[j]; x; x &= x - 1) b.push_back(__builtin_ctz(x)); out.push_back(b); }
    return out;
}
static std::string texto(const LDisp& E) {
    std::string s;
    for (auto& b : E) { char t[24]; if (b.size() == 2) snprintf(t, 24, "[%d %d] ", b[0], b[1]); else snprintf(t, 24, "%d ", b[0]); s += t; }
    return s;
}

int main() {
    const int c = 14;
    Ventana V; V.c = c; V.u = 0; V.v = 1; V.x = 2; V.y = 3; V.M = {3, 4, 5, 6, 4, 7, 8, 9};
    const Marcas& M = V.M;
    std::vector<int> Dl = {1, 10, 0, 2, 4, 5, 8, 9, 6, 3, 7};
    int m = c - 3;                  // letras de D: 0..10; letra nueva n' = 11

    // --- 1. la ventana ---
    printf("1. La ventana\n");
    bool k1 = V.u < V.v && V.v < V.x && V.x < V.y && V.y <= c - 4;
    bool tipoL = M.p < M.h && M.h < M.r && M.r < M.s && M.s <= c - 3;      // c-2 queda suelta en W_13
    bool k2 = V.y < M.h && V.y < M.s;                                      // cada pareja de W_13 tiene una letra mas pesada que y
    bool dosParejas = M.a1 < M.b1 && M.a2 < M.b2 && M.b1 < M.b2 && M.a1 != M.a2 && M.a1 != M.b2 && M.a2 != M.b1 && M.b2 <= c - 3;
    bool enLista = false; long nvent = 0;
    toda_ventana(c, [&](const Ventana& W, int) {
        nvent++;
        if (W.u == V.u && W.v == V.v && W.x == V.x && W.y == V.y && W.M.p == M.p && W.M.h == M.h && W.M.r == M.r && W.M.s == M.s &&
            W.M.a1 == M.a1 && W.M.b1 == M.b1 && W.M.a2 == M.a2 && W.M.b2 == M.b2) enLista = true;
    });
    bool permut = (int)Dl.size() == m;
    { std::vector<int> o = Dl; std::sort(o.begin(), o.end()); for (int i = 0; i < m && permut; i++) if (o[i] != i) permut = false; }
    int posD[MAXL]; for (int i = 0; i < m; i++) posD[Dl[i]] = i;
    bool exc = en_excepcion(posD, m, M);
    bool excLit = true;             // la misma cuenta, escrita de nuevo
    for (int z = M.a2; z <= M.b2; z++) {
        int pz = -1, pa = -1, pb = -1;
        for (int i = 0; i < m; i++) { if (Dl[i] == z) pz = i; if (Dl[i] == M.a1) pa = i; if (Dl[i] == M.b1) pb = i; }
        if (pz < 0) continue;
        if (!((pa < pz && pz < pb) || (pb < pz && pz < pa))) excLit = false;
    }
    printf("   (K1) %d | tipo L %d | (K2) %d | dos parejas en W_12 %d | pesos de (a) %d | separadas %d\n", k1, tipoL, k2, dosParejas, V.pesosA(), V.sep());
    printf("   ventanas de tipo L con dos parejas en W_12, c=14: %ld; la del ejemplo esta en la lista: %d\n", nvent, enLista);
    printf("   letras genericas de W_12: %d; b2 <= c-5: %d\n", V.genericas(), M.b2 <= c - 5);
    printf("   D es una permutacion de 0..10: %d | D esta en la excepcion: %d (segunda cuenta: %d)\n", permut, exc, excLit);
    bool ok1 = k1 && tipoL && k2 && dosParejas && V.pesosA() && V.sep() && enLista && permut && exc && excLit;

    // --- 2. continuaciones de D en W_12 ---
    printf("2. Continuaciones de D en W_12\n");
    Word W12 = make_word(12, {{M.a1, M.b1}, {M.a2, M.b2}});
    Word W13 = make_word(13, {{M.p, M.h}, {M.r, M.s}});
    Mask dblk[MAXL], dpre[MAXL + 2];
    for (int i = 0; i < m; i++) dblk[i] = 1u << Dl[i];
    prefijos(dblk, m, m, dpre);
    Paso paso;
    std::vector<LDisp> porNucleo;
    paso.prepara(dpre, m, &W12);
    paso.todas([&](const int* seq, int d) {
        LDisp E; for (int i = 0; i < d; i++) { LBloque b; for (Mask x = W12.blk[seq[i]]; x; x &= x - 1) b.push_back(__builtin_ctz(x)); E.push_back(b); }
        porNucleo.push_back(E); return false;
    });
    LDisp DL; for (int x : Dl) DL.push_back({x});
    LDisp b12 = bloques_de_palabra(W12);
    std::vector<LDisp> porLiteral; long vistas12 = 0;
    lit_toda(b12, [&](const LDisp& E) { vistas12++; if (lit_transicion(DL, E)) porLiteral.push_back(E); });
    LitTodo lt; lt.pon_destino(b12); lt.pon_origen(DL); lt.corre();
    std::vector<std::string> a, b, e, esperadas;
    for (auto& E : porNucleo) a.push_back(texto(E));
    for (auto& E : porLiteral) b.push_back(texto(E));
    for (auto& s : lt.halladas) { LDisp E; for (int j : s) E.push_back(b12[j]); e.push_back(texto(E)); }
    { int xyz[3] = {6, 10, 11};
      do { char t[80]; snprintf(t, 80, "1 [8 9] 0 2 3 5 %d %d %d [4 7] ", xyz[0], xyz[1], xyz[2]); esperadas.push_back(t); } while (std::next_permutation(xyz, xyz + 3)); }
    std::sort(a.begin(), a.end()); std::sort(b.begin(), b.end()); std::sort(e.begin(), e.end()); std::sort(esperadas.begin(), esperadas.end());
    printf("   nucleo: %zu continuaciones\n", a.size());
    printf("   literal (literal.h, toda disposicion): %ld disposiciones vistas, %zu continuaciones\n", vistas12, b.size());
    printf("   literal entera sin poda: %ld disposiciones vistas, %ld continuaciones\n", lt.hojas, lt.conts);
    for (auto& s : b) printf("      %s\n", s.c_str());
    bool ok2 = a == b && b == e && b == esperadas && vistas12 == 3628800 && lt.hojas == 3628800;
    printf("   las tres listas coinciden con las seis del pedido: %d\n", ok2);

    // --- 3. continuaciones B de cada C en W_13 ---
    printf("3. Continuaciones B de cada C en W_13\n");
    LDisp b13 = bloques_de_palabra(W13);
    Motor mo; mo.pon_arriba(V); mo.pon_abajo(V);
    bool ok3 = true;
    for (auto& C : porLiteral) {
        Mask cb[MAXL], cpre[MAXL + 2]; int nb = (int)C.size();
        for (int i = 0; i < nb; i++) { cb[i] = 0; for (int x : C[i]) cb[i] |= 1u << x; }
        prefijos(cb, nb, c - 2, cpre);
        paso.prepara(cpre, c - 2, &W13);
        long porN = 0; paso.todas([&](const int*, int) { porN++; return false; });
        bool existe = paso.existe();
        bool cadena = mo.tiene_cadena(cpre);
        LitTodo l3; l3.pon_destino(b13); l3.pon_origen(C); l3.corre();
        printf("   C = %s: nucleo %ld continuaciones (existe %d, cadena %d); literal entera: %ld disposiciones vistas, %ld continuaciones\n",
               texto(C).c_str(), porN, existe, cadena, l3.hojas, l3.conts);
        if (porN != 0 || existe || cadena || l3.conts != 0 || l3.hojas != 39916800) ok3 = false;
    }

    // --- control: la fuerza bruta entera halla continuaciones cuando las hay ---
    printf("Control de la fuerza bruta entera\n");
    {   // la primera disposicion de W_12 (orden de bloques) con continuacion en W_13
        LDisp Cc; long porN = 0; bool hallada = false;
        toda_disposicion(W12, [&](const Mask* blk, int nb, const Mask* pre, const int*) {
            if (hallada) return;
            paso.prepara(pre, c - 2, &W13);
            if (!paso.existe()) return;
            hallada = true;
            paso.todas([&](const int*, int) { porN++; return false; });
            for (int i = 0; i < nb; i++) { LBloque bq; for (Mask x = blk[i]; x; x &= x - 1) bq.push_back(__builtin_ctz(x)); Cc.push_back(bq); }
        });
        LitTodo l3; l3.pon_destino(b13); l3.pon_origen(Cc); l3.corre();
        printf("   C' = %s: nucleo %ld continuaciones; literal entera: %ld disposiciones vistas, %ld continuaciones\n", texto(Cc).c_str(), porN, l3.hojas, l3.conts);
        if (porN != l3.conts || porN == 0) ok3 = false;
    }

    // --- la D en la ventana: clase segun el programa de ventanas ---
    mo.junta_cerradas();
    long enK = 0;
    for (auto& C : porLiteral) {
        int seq[MAXL]; int nb = (int)C.size();
        for (int i = 0; i < nb; i++) { Mask bm = 0; for (int x : C[i]) bm |= 1u << x; for (int j = 0; j < mo.Wa.nb; j++) if (mo.Wa.blk[j] == bm) seq[i] = j; }
        if (mo.es_cerrada(seq, nb)) enK++;
    }
    printf("Cerradas de la ventana (toda disposicion de W_12 evaluada): %zu; de las seis continuaciones, cerradas: %ld\n", mo.K.size(), enK);
    printf("RESULTADO: ventana valida %d | seis continuaciones y no otras %d | ninguna tiene continuacion B %d\n", ok1, ok2, ok3);
    printf(ok1 && ok2 && ok3 && enK == 6 ? "EL EJEMPLO VALE: D esta en la excepcion, tiene continuacion y no tiene cadena\n" : "EL EJEMPLO NO VALE COMO ESTA ESCRITO\n");
    return 0;
}
