// formas.hpp
// Predicados de la nota revisada, escritos desde su texto:
// rodeada, pareja liviana, pareja con letra pesada y la forma de la Proposicion N.
#pragma once
#include "motor.hpp"

// Datos de una disposicion B frente a una cima separada u < v < x < y.
struct Vista {
    int nb;
    const Mask* bl;
    int u, v, x, y;
    Mask pesadas;    // letras de B mayores que y
    Mask intervalo;  // letras de B entre x e y
    int pos[MAXL + 2];   // bloque de cada letra
};

static inline Vista vista(const Mask* bl, int nb, int m, const Cima& c) {
    Vista w;
    w.nb = nb; w.bl = bl;
    w.u = c.u; w.v = c.v; w.x = c.x; w.y = c.y;
    w.pesadas = 0; w.intervalo = 0;
    for (int z = 0; z < m; z++) {
        if (z > c.y) w.pesadas |= bit(z);
        if (z >= c.x && z <= c.y) w.intervalo |= bit(z);
    }
    for (int z = 0; z <= MAXL + 1; z++) w.pos[z] = -1;
    for (int i = 0; i < nb; i++)
        for (int z = 0; z < m; z++)
            if (bl[i] >> z & 1) w.pos[z] = i;
    return w;
}

// Rodeada: un bloque con una letra pesada esta antes de todo bloque con una
// letra del intervalo, y otro esta despues de todos.
static inline bool rodeada(const Vista& w) {
    int primero = -1, ultimo = -1;
    for (int i = 0; i < w.nb; i++)
        if (w.bl[i] & w.intervalo) { if (primero < 0) primero = i; ultimo = i; }
    if (primero < 0) return false;
    bool antes = false, despues = false;
    for (int i = 0; i < primero; i++) if (w.bl[i] & w.pesadas) antes = true;
    for (int i = ultimo + 1; i < w.nb; i++) if (w.bl[i] & w.pesadas) despues = true;
    return antes && despues;
}

// Pareja liviana: sus dos letras son menores que x.
static inline bool es_liviana(Mask b, int x) { return pc(b) == 2 && (b >> x) == 0; }
// Pareja con letra pesada: alguna letra mayor que y.
static inline bool con_pesada(Mask b, int y) { return pc(b) == 2 && (b >> (y + 1)) != 0; }

// Puntos de la Proposicion N. B tiene exactamente dos parejas.
struct FormaN {
    bool p1, p2, p3, p4a, p4b;
    bool todo() const { return p1 && p2 && p3 && p4a && p4b; }
};

static inline FormaN forma_N(const Vista& w, int m) {
    FormaN f;
    int ip[2], np = 0;
    for (int i = 0; i < w.nb; i++) if (pc(w.bl[i]) == 2) { if (np < 2) ip[np] = i; np++; }
    // np debe ser 2
    int a = ip[0], b = ip[1];
    // 1. Toda letra suelta z con u <= z <= y esta entre los dos bloques pareja.
    f.p1 = true;
    for (int i = 0; i < w.nb; i++) {
        if (pc(w.bl[i]) != 1) continue;
        int z = __builtin_ctz(w.bl[i]);
        if (z >= w.u && z <= w.y && !(a < i && i < b)) f.p1 = false;
    }
    // 2. x e y son sueltas. Entre ellas solo hay letras sueltas que no son de la cima.
    int px = w.pos[w.x], py = w.pos[w.y];
    f.p2 = pc(w.bl[px]) == 1 && pc(w.bl[py]) == 1;
    if (f.p2) {
        int lo = std::min(px, py), hi = std::max(px, py);
        Mask cima = bit(w.u) | bit(w.v) | bit(w.x) | bit(w.y);
        for (int i = lo + 1; i < hi; i++)
            if (pc(w.bl[i]) != 1 || (w.bl[i] & cima)) f.p2 = false;
    }
    // 3. Una de u, v esta antes de x y de y. La otra esta despues de las dos.
    int pu = w.pos[w.u], pv = w.pos[w.v];
    int lo = std::min(px, py), hi = std::max(px, py);
    f.p3 = (pu < lo && pv > hi) || (pv < lo && pu > hi);
    // 4a. Ninguna pareja tiene una letra w con x <= w <= y.
    f.p4a = !((w.bl[a] | w.bl[b]) & w.intervalo);
    // 4b. La pareja del lado de u no tiene ninguna letra w con u < w < v.
    //     Es el primer bloque pareja si u esta antes de x. Si no, es el ultimo.
    int lado = (pu < px) ? a : b;
    Mask entre = 0;
    for (int z = w.u + 1; z < w.v; z++) entre |= bit(z);
    f.p4b = !(w.bl[lado] & entre);
    return f;
}
