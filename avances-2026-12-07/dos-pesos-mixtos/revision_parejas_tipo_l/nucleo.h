// nucleo.h
// Núcleo de búsqueda del revisor de PAREJAS_TIPO_L.md.
// Fuente de las definiciones: TRES_PASOS_DOS_PAREJAS.md, §1.
// - Palabra: letras 0..L-1 y un emparejamiento parcial.
// - Disposición: orden total de los bloques.
// - Prefijo: unión de los primeros bloques.
// - Gale: X <= Y si, en todo umbral, X tiene a lo sumo tantas letras como Y.
// - Servir: (i) |V|=|P| y P <= V; (ii) |V|=|P|+1 y V <= P + letra nueva.
// - Transición: cada prefijo del origen tiene un servidor en el destino.
// El núcleo no usa ningún lema de las notas.
#ifndef NUCLEO_H
#define NUCLEO_H
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <vector>
#include <algorithm>
typedef unsigned long long u64;
typedef unsigned int u32;

// Vector de cuentas de un conjunto.
// El campo t-1 guarda la cantidad de letras >= t, con t de 1 a 12.
// Cada campo usa 5 bits. El bit alto de cada campo queda libre.
// El umbral 0 sobra: los conjuntos comparados tienen igual tamaño.
// El umbral 13 sobra con 14 letras: solo la letra nueva lo alcanza.
static u64 INC[16];
static u64 ALTO;
static const int MAXL = 14;

static void iniciaNucleo() {
  ALTO = 0;
  for (int t = 1; t <= 12; t++) ALTO |= (u64)16 << (5 * (t - 1));
  for (int z = 0; z < 16; z++) {
    u64 v = 0;
    for (int t = 1; t <= 12 && t <= z; t++) v |= (u64)1 << (5 * (t - 1));
    INC[z] = v;
  }
}

// Devuelve true si cada campo de a es menor o igual que el de b.
static inline bool cabe(u64 a, u64 b) { return (((b | ALTO) - a) & ALTO) == ALTO; }

struct Palabra {
  int L;            // cantidad de letras
  int npar;         // cantidad de parejas
  int par[8][2];    // parejas
};

struct Bloques {
  int L, nb;
  int bm[16];       // máscara del bloque
  int bs[16];       // tamaño: 1 o 2
  int la[16], lb[16]; // letras del bloque (iguales si es suelto)
  u64 bi[16];       // vector de cuentas del bloque
};

static void armaBloques(Bloques& d, const Palabra& w) {
  d.L = w.L;
  d.nb = 0;
  bool usada[16];
  for (int z = 0; z < 16; z++) usada[z] = false;
  for (int i = 0; i < w.npar; i++) {
    int a = w.par[i][0], b = w.par[i][1];
    d.bm[d.nb] = (1 << a) | (1 << b);
    d.bs[d.nb] = 2;
    d.la[d.nb] = a;
    d.lb[d.nb] = b;
    d.bi[d.nb] = INC[a] + INC[b];
    d.nb++;
    usada[a] = usada[b] = true;
  }
  for (int z = 0; z < w.L; z++)
    if (!usada[z]) {
      d.bm[d.nb] = 1 << z;
      d.bs[d.nb] = 1;
      d.la[d.nb] = d.lb[d.nb] = z;
      d.bi[d.nb] = INC[z];
      d.nb++;
    }
}

// Prefijos de una disposición origen, por tamaño.
struct Origen {
  bool es[18];      // es[s]: hay prefijo de s letras
  u64 cp[18];       // cuentas del prefijo de s letras
  u64 cg[18];       // cuentas del prefijo más la letra nueva
};

// Búsqueda de un paso: decide si el origen tiene continuación en el destino.
// El estado es el conjunto de letras ya puestas en el destino.
// El futuro depende solo de ese conjunto: guardamos los conjuntos muertos.
struct UnPaso {
  Bloques d;
  u64 incNueva;
  u32 sello[1 << MAXL];
  u32 gen;
  int orden[16];
  const Origen* o;
  u64 nodos;

  void prepara(const Palabra& w) {
    armaBloques(d, w);
    incNueva = INC[w.L - 1];
    memset(sello, 0, sizeof(sello));
    gen = 0;
    nodos = 0;
    for (int i = 0; i < d.nb; i++) orden[i] = i;
  }
  // Cambia la palabra destino sin borrar los sellos.
  // Vale porque cada búsqueda usa un número de generación nuevo.
  void cambia(const Palabra& w) {
    armaBloques(d, w);
    incNueva = INC[w.L - 1];
    for (int i = 0; i < d.nb; i++) orden[i] = i;
  }
  // Ordena los bloques del destino por el lugar de su primera letra en el origen.
  // lugar[z] es el lugar de la letra z en el origen. La letra nueva va al final.
  void ordena(const int* lugar) {
    int clave[16];
    int nueva = d.L - 1;
    for (int k = 0; k < d.nb; k++) {
      int ca = d.la[k] == nueva ? 99 : lugar[d.la[k]];
      int cb = d.lb[k] == nueva ? 99 : lugar[d.lb[k]];
      clave[k] = ca < cb ? ca : cb;
    }
    for (int i = 0; i < d.nb; i++) orden[i] = i;
    for (int i = 1; i < d.nb; i++) {
      int k = orden[i], j = i;
      while (j > 0 && clave[orden[j - 1]] > clave[k]) { orden[j] = orden[j - 1]; j--; }
      orden[j] = k;
    }
  }
  bool baja(int V, u64 cv, int t) {
    if (t == d.L) return true;
    if (sello[V] == gen) return false;
    nodos++;
    for (int i = 0; i < d.nb; i++) {
      int k = orden[i];
      if (V & d.bm[k]) continue;
      u64 cw = cv + d.bi[k];
      if (d.bs[k] == 1) {
        // El prefijo de t letras del origen: lo sirve V por (i) o V+z por (ii).
        if (o->es[t] && !cabe(o->cp[t], cv) && !cabe(cw, o->cg[t])) continue;
        if (baja(V | d.bm[k], cw, t + 1)) return true;
      } else {
        if (t + 2 > d.L) continue;
        // El destino no tiene prefijo de t+1 letras.
        // El prefijo de t letras del origen pide (i) con V.
        // El prefijo de t+1 letras del origen pide (ii) con V más la pareja.
        if (o->es[t] && !cabe(o->cp[t], cv)) continue;
        if (o->es[t + 1] && !cabe(cw, o->cg[t + 1])) continue;
        if (baja(V | d.bm[k], cw, t + 2)) return true;
      }
    }
    sello[V] = gen;
    return false;
  }
  bool existe(const Origen& org) {
    o = &org;
    gen++;
    if (gen == 0) { memset(sello, 0, sizeof(sello)); gen = 1; }
    return baja(0, 0, 0);
  }
};

// Búsqueda de dos pasos: C -> B -> E.
struct DosPasos {
  Bloques d1;       // bloques de W_{c-1}
  UnPaso p2;        // paso B -> E
  Origen o2;        // prefijos de B, armados al bajar
  u64 incN, incG;
  u32 sello[1 << MAXL];
  u32 gen;
  int orden[16];
  int lugarB[16];   // lugar de cada letra en B
  int ordB[16];     // bloques de B, en orden (para listar)
  int nordB;
  const Origen* o1;
  long ncont;       // continuaciones vistas en la última evaluación
  long tope;        // corte opcional de continuaciones (0: sin corte)
  u64 nodos, hojas;
  bool nPrimero;    // variante del orden de prueba: letra nueva al principio
  void (*alVer)(void*, const DosPasos&, bool);  // aviso opcional por cada B completa
  void* alVerCtx;

  void prepara(const Palabra& wB, const Palabra& wE) {
    armaBloques(d1, wB);
    p2.prepara(wE);
    incN = INC[wB.L - 1];
    incG = INC[wE.L - 1];
    memset(sello, 0, sizeof(sello));
    gen = 0;
    nodos = hojas = 0;
    tope = 0;
    nPrimero = false;
    alVer = 0;
    alVerCtx = 0;
    o2.es[0] = true;
    o2.cp[0] = 0;
    o2.cg[0] = incG;
  }
  // Cambia las dos palabras sin borrar los sellos.
  void cambia(const Palabra& wB, const Palabra& wE) {
    armaBloques(d1, wB);
    p2.cambia(wE);
    incN = INC[wB.L - 1];
    incG = INC[wE.L - 1];
    o2.es[0] = true;
    o2.cp[0] = 0;
    o2.cg[0] = incG;
  }
  void ordena(const int* lugarC) {
    int clave[16];
    int nueva = d1.L - 1;
    int cn = nPrimero ? -1 : 99;
    for (int k = 0; k < d1.nb; k++) {
      int ca = d1.la[k] == nueva ? cn : lugarC[d1.la[k]];
      int cb = d1.lb[k] == nueva ? cn : lugarC[d1.lb[k]];
      clave[k] = ca < cb ? ca : cb;
    }
    for (int i = 0; i < d1.nb; i++) orden[i] = i;
    for (int i = 1; i < d1.nb; i++) {
      int k = orden[i], j = i;
      while (j > 0 && clave[orden[j - 1]] > clave[k]) { orden[j] = orden[j - 1]; j--; }
      orden[j] = k;
    }
  }
  // Devuelve true si halla una B viva. Si todas==true, no corta y cuenta toda continuación.
  bool baja(int V, u64 cv, int t, int prof, bool todas, bool& alguna) {
    if (t == d1.L) {
      ncont++;
      hojas++;
      nordB = prof;
      p2.ordena(lugarB);
      bool viva = p2.existe(o2);
      if (alVer) alVer(alVerCtx, *this, viva);
      if (viva) alguna = true;
      return viva && !todas;
    }
    if (sello[V] == gen) return false;
    nodos++;
    long antes = ncont;
    for (int i = 0; i < d1.nb; i++) {
      int k = orden[i];
      if (V & d1.bm[k]) continue;
      u64 cw = cv + d1.bi[k];
      if (d1.bs[k] == 1) {
        if (o1->es[t] && !cabe(o1->cp[t], cv) && !cabe(cw, o1->cg[t])) continue;
        o2.es[t + 1] = true;
        o2.cp[t + 1] = cw;
        o2.cg[t + 1] = cw + incG;
        lugarB[d1.la[k]] = t;
        ordB[prof] = k;
        if (baja(V | d1.bm[k], cw, t + 1, prof + 1, todas, alguna)) return true;
      } else {
        if (t + 2 > d1.L) continue;
        if (o1->es[t] && !cabe(o1->cp[t], cv)) continue;
        if (o1->es[t + 1] && !cabe(cw, o1->cg[t + 1])) continue;
        o2.es[t + 1] = false;
        o2.es[t + 2] = true;
        o2.cp[t + 2] = cw;
        o2.cg[t + 2] = cw + incG;
        lugarB[d1.la[k]] = t;
        lugarB[d1.lb[k]] = t;
        ordB[prof] = k;
        if (baja(V | d1.bm[k], cw, t + 2, prof + 1, todas, alguna)) return true;
      }
      if (tope && ncont >= tope) return false;
    }
    if (ncont == antes) sello[V] = gen;
    return false;
  }
  // Evalúa C. Devuelve true si C tiene cadena.
  // ncont queda con las continuaciones vistas hasta hallar la cadena.
  // Si C no tiene cadena, ncont es la cantidad total de continuaciones.
  bool cadena(const Origen& org, const int* lugarC) {
    o1 = &org;
    ordena(lugarC);
    gen++;
    if (gen == 0) { memset(sello, 0, sizeof(sello)); gen = 1; }
    ncont = 0;
    bool alguna = false;
    return baja(0, 0, 0, 0, false, alguna);
  }
  // Recorre toda continuación. Devuelve true si alguna es viva. ncont es el total.
  bool cadenaTodas(const Origen& org, const int* lugarC) {
    o1 = &org;
    ordena(lugarC);
    gen++;
    if (gen == 0) { memset(sello, 0, sizeof(sello)); gen = 1; }
    ncont = 0;
    bool alguna = false;
    baja(0, 0, 0, 0, true, alguna);
    return alguna;
  }
};

// Una disposición, con sus prefijos.
struct Disp {
  int nb;
  int ord[16];      // bloque en cada lugar
  int posB[16];     // lugar (índice de bloque) de cada letra
  int posL[16];     // lugar (contando letras) de cada letra
  Origen o;         // prefijos por tamaño
};

// Recorre las disposiciones de una palabra.
// poda(d, i, k, usadas): se llama al poner el bloque k en el lugar i. Devuelve false para cortar.
// hoja(d): se llama con cada disposición completa.
template <class Poda, class Hoja>
static void recorreRec(const Bloques& bl, u64 incNueva, Disp& d, int i, int usadas, u64 cv, int t, Poda& poda, Hoja& hoja) {
  if (i == bl.nb) {
    hoja(d);
    return;
  }
  for (int k = 0; k < bl.nb; k++) {
    if (usadas & bl.bm[k]) continue;
    if (!poda(d, i, k, usadas)) continue;
    d.ord[i] = k;
    d.posB[bl.la[k]] = i;
    d.posB[bl.lb[k]] = i;
    d.posL[bl.la[k]] = t;
    d.posL[bl.lb[k]] = t;
    u64 cw = cv + bl.bi[k];
    int t2 = t + bl.bs[k];
    if (bl.bs[k] == 2) d.o.es[t + 1] = false;
    d.o.es[t2] = true;
    d.o.cp[t2] = cw;
    d.o.cg[t2] = cw + incNueva;
    recorreRec(bl, incNueva, d, i + 1, usadas | bl.bm[k], cw, t2, poda, hoja);
  }
}
template <class Poda, class Hoja>
static void recorre(const Bloques& bl, u64 incNueva, Disp& d, Poda poda, Hoja hoja) {
  d.nb = bl.nb;
  d.o.es[0] = true;
  d.o.cp[0] = 0;
  d.o.cg[0] = incNueva;
  recorreRec(bl, incNueva, d, 0, 0, 0, 0, poda, hoja);
}

static double segundos() { return (double)clock() / CLOCKS_PER_SEC; }

#endif
