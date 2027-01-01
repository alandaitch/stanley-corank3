// control_recorrido_w.cpp. Recorrido reducido de la Pregunta W: RECORRIDO_REDUCIDO_W.md, §3.
// Claude Opus (Anthropic), a pedido de Alan Daitch. Ningún humano revisó este programa.
//
// Qué hace. Lee cerradas finales F con dos parejas. Toma las que tienen p anterior a h.
// Inserta en cada F exactamente G letras genéricas. Genera las disposiciones C' que contienen
// una palabra mínima que usa las G genéricas. Cada C' sale una sola vez por cada F.
// Una palabra mínima es una de las 298 con a anterior a b. En la ventana, a, b, e, f son p, h, r, r'.
//
// Compilar: c++ -O2 -std=c++17 -o control_recorrido_w control_recorrido_w.cpp
// Uso:      ./control_recorrido_w LISTA G MODO [MOD RES] [sep] [p PALABRAS]
//   LISTA     archivo de cerradas finales. Cómo armarlo: recorrido_w_datos/LEEME.md.
//   G         cantidad de letras genéricas, de 1 a 4. La cima final más G es a lo sumo 17.
//   MODO c    cuenta las candidatas. No decide nada.
//   MODO d    decide si cada candidata tiene continuación y si tiene cadena.
//   MODO x    control. Recorre toda inserción de G genéricas, con todo peso y en todo lugar.
//             Compara «tiene continuación» con «contiene una palabra mínima».
//   MOD RES   toma las cerradas finales con índice RES módulo MOD.
//   sep       solo ventanas con las parejas de W_{c-2} separadas: b1 < a2.
//   PALABRAS  archivo de palabras mínimas. Sin esta opción: recorrido_w_datos/palabras_298.txt.
//
// En los programas, r' se llama rr.
#include "control_recorrido_w_nucleo.h"
#include <functional>
#include <map>
#include <string>
#include <unordered_set>

// ---------------------------------------------------------------- palabras mínimas

// Bloque de una palabra. 0 a 4: letra de más de esa clase. 10, 11, 12, 13: a, b, e, f. b = -1: letra suelta.
struct Bloque { int a, b; };
struct Minima { int k; std::vector<Bloque> t; std::string texto; };
static std::vector<Minima> minimas;

static int codigo(char ch) {
  switch (ch) { case 'a': return 10; case 'b': return 11; case 'e': return 12; case 'f': return 13; }
  return ch - '0';
}

static bool leeMinimas(const char* ruta) {
  FILE* arch = fopen(ruta, "r");
  if (!arch) return false;
  char linea[200];
  while (fgets(linea, sizeof linea, arch)) {
    if (linea[0] < '1' || linea[0] > '4') continue;
    Minima w;
    w.k = linea[0] - '0';
    w.texto = linea + 2;
    while (!w.texto.empty() && (w.texto.back() == '\n' || w.texto.back() == ' ')) w.texto.pop_back();
    bool dentro = false;
    Bloque t{-1, -1};
    for (char ch : w.texto) {
      if (ch == ' ') continue;
      if (ch == '[') { dentro = true; t = {-1, -1}; continue; }
      if (ch == ']') { dentro = false; w.t.push_back(t); continue; }
      int z = codigo(ch);
      if (!dentro) w.t.push_back({z, -1});
      else if (t.a < 0) t.a = z;
      else t.b = z;
    }
    minimas.push_back(w);
  }
  fclose(arch);
  return true;
}

// ---------------------------------------------------------------- disposiciones

// Una cerrada final, como la escribe revision_parejas_tipo_l/tipo_l.cpp con la opción d.
struct Final { int c, u, v, x, y, p, h, r, rr, npar, par[8][2]; std::vector<int> sec; };

// Una disposición con sus datos de lectura. rol: las letras p, h, r, rr.
struct Lectura { int L, nb, bl[20][2], bs[20], cls[20], rol[4]; bool gen[20]; };

// Una letra genérica. q: cuántos bloques de F tiene antes. w: cuántas letras de F son más livianas.
// r: su orden de peso entre las genéricas con el mismo w.
struct Generica { int q, w, r; };

static DosPasos* dos;
static UnPaso* uno;

// Arma F con las genéricas g, en orden de lugar. Deja las tres palabras de la ventana.
static void arma(const Final& F, const std::vector<std::vector<int>>& bloques, const std::vector<Generica>& g,
                 Lectura& E, Palabra& wC, Palabra& wB, Palabra& wE) {
  int L0 = F.c - 2, n = (int)g.size(), mapa[20];
  E.L = L0 + n;
  std::vector<int> letra(n);
  for (int z = 0; z < L0; z++) {
    mapa[z] = z;
    for (auto& x : g) if (x.w <= z) mapa[z]++;
  }
  for (int i = 0; i < n; i++) {
    letra[i] = g[i].w;
    for (int j = 0; j < n; j++)
      if (j != i && (g[j].w < g[i].w || (g[j].w == g[i].w && g[j].r < g[i].r))) letra[i]++;
  }
  for (int z = 0; z < 20; z++) E.gen[z] = false;
  E.nb = 0;
  auto pon = [&](int a, int b) { E.bl[E.nb][0] = a; E.bl[E.nb][1] = b; E.bs[E.nb] = a == b ? 1 : 2; E.nb++; };
  int gi = 0, nb = (int)bloques.size();
  for (int q = 0; q <= nb; q++) {
    while (gi < n && g[gi].q == q) { pon(letra[gi], letra[gi]); E.gen[letra[gi]] = true; gi++; }
    if (q < nb) pon(mapa[bloques[q][0]], mapa[bloques[q].back()]);
  }
  int p = mapa[F.p], h = mapa[F.h], r = mapa[F.r], rr = mapa[F.rr];
  E.rol[0] = p; E.rol[1] = h; E.rol[2] = r; E.rol[3] = rr;
  for (int z = 0; z < E.L; z++) E.cls[z] = (z > p) + (z > h) + (z > r) + (z > rr);
  wC.L = E.L; wC.npar = 2;
  for (int i = 0; i < 2; i++) { wC.par[i][0] = mapa[F.par[i][0]]; wC.par[i][1] = mapa[F.par[i][1]]; }
  wB.L = E.L + 1; wB.npar = 2;
  wB.par[0][0] = p; wB.par[0][1] = h; wB.par[1][0] = r; wB.par[1][1] = rr;
  wE.L = E.L + 2; wE.npar = 2;
  wE.par[0][0] = mapa[F.u]; wE.par[0][1] = mapa[F.v]; wE.par[1][0] = mapa[F.x]; wE.par[1][1] = mapa[F.y];
}

static long maxCont = 0;

// 0: sin continuación. 1: con continuación y sin cadena, o sea una falla. 2: con cadena.
static int decide(const Lectura& E, const Palabra& wB, const Palabra& wE) {
  Origen o;
  int lugar[20], t = 0;
  cuentas_t cv = 0, nueva = INC[E.L];
  o.es[0] = true; o.cp[0] = 0; o.cg[0] = nueva;
  for (int i = 0; i < E.nb; i++) {
    for (int s = 0; s < E.bs[i]; s++) { lugar[E.bl[i][s]] = t; cv += INC[E.bl[i][s]]; }
    if (E.bs[i] == 2) o.es[t + 1] = false;
    t += E.bs[i];
    o.es[t] = true; o.cp[t] = cv; o.cg[t] = cv + nueva;
  }
  uno->cambia(wB);
  uno->ordena(lugar);
  if (!uno->existe(o)) return 0;
  dos->cambia(wB, wE);
  bool cadena = dos->cadena(o, lugar);
  maxCont = std::max(maxCont, dos->ncont);
  return cadena ? 2 : 1;
}

// ---------------------------------------------------------------- «contiene una palabra mínima»

// ¿La letra z de E puede ser la letra t de la palabra?
static bool casa(const Lectura& E, int z, int t) {
  if (t >= 10) return E.rol[t - 10] == z;
  for (int i = 0; i < 4; i++) if (E.rol[i] == z) return false;
  return E.cls[z] == t;
}
static bool casaPareja(const Lectura& E, int b, const Bloque& t) {
  int x = E.bl[b][0], y = E.bl[b][1];
  return E.bs[b] == 2 && ((casa(E, x, t.a) && casa(E, y, t.b)) || (casa(E, y, t.a) && casa(E, x, t.b)));
}

// Busca los bloques i, i+1, ... de w desde el bloque bmin de E. usada: letra ya tomada de bmin, o -1.
// Una pareja de E partida puede dar dos letras sueltas seguidas de w, en cualquier orden.
// faltan: cuántas letras genéricas hay que usar todavía.
static bool busca(const Lectura& E, const Minima& w, size_t i, int bmin, int usada, int faltan) {
  if (i == w.t.size()) return faltan <= 0;
  const Bloque& t = w.t[i];
  for (int b = bmin; b < E.nb; b++) {
    bool abierto = b == bmin && usada >= 0;
    if (t.b >= 0) {
      if (!abierto && casaPareja(E, b, t) && busca(E, w, i + 1, b + 1, -1, faltan)) return true;
      continue;
    }
    for (int s = 0; s < E.bs[b]; s++) {
      int z = E.bl[b][s];
      if ((abierto && usada == z) || !casa(E, z, t.a)) continue;
      int f2 = faltan - (E.gen[z] ? 1 : 0);
      bool sigue = E.bs[b] == 2 && !abierto;
      if (busca(E, w, i + 1, sigue ? b : b + 1, sigue ? z : -1, f2)) return true;
    }
  }
  return false;
}
static bool contiene(const Lectura& E, int genericas) {
  for (auto& w : minimas) if (busca(E, w, 0, 0, -1, genericas)) return true;
  return false;
}

// ---------------------------------------------------------------- recorrido

static int G;
static char modo;
static long nFinales = 0, nCand = 0, nInser = 0, nCont = 0, nSin = 0, nCadena = 0, nFalla = 0, nDif = 0;
static std::map<std::string, long> porPalabra;

// Pone la genérica i con hueco de peso w en todo orden entre las anteriores del mismo hueco. Llama a sigue.
template <class Sigue>
static void rangos(std::vector<Generica>& v, int i, int w, Sigue sigue) {
  int iguales = 0, viejo[8];
  for (int j = 0; j < i; j++) { viejo[j] = v[j].r; if (v[j].w == w) iguales++; }
  v[i].w = w;
  for (int r = 0; r <= iguales; r++) {
    for (int j = 0; j < i; j++) v[j].r = (v[j].w == w && viejo[j] >= r) ? viejo[j] + 1 : viejo[j];
    v[i].r = r;
    sigue();
  }
  for (int j = 0; j < i; j++) v[j].r = viejo[j];
}

// Modo x: toda inserción.
static void todaInsercion(const Final& F, const std::vector<std::vector<int>>& bloques) {
  int nb = (int)bloques.size(), L0 = F.c - 2;
  std::vector<Generica> v(G);
  std::function<void(int)> pesos = [&](int i) {
    if (i == G) {
      Lectura E; Palabra wC, wB, wE;
      arma(F, bloques, v, E, wC, wB, wE);
      nInser++;
      int d = decide(E, wB, wE);
      if ((d > 0) != contiene(E, 0)) nDif++;
      if (contiene(E, G)) nCand++;
      if (d > 0) nCont++;
      if (d == 1) nFalla++;
      return;
    }
    for (int w = 0; w <= L0; w++) rangos(v, i, w, [&]() { pesos(i + 1); });
  };
  std::function<void(int)> lugares = [&](int i) {
    if (i == G) { pesos(0); return; }
    for (int q = i ? v[i - 1].q : 0; q <= nb; q++) { v[i].q = q; lugares(i + 1); }
  };
  lugares(0);
}

// Modos c y d: solo las C' con una palabra mínima que usa las G genéricas.
static void genera(const Final& F, const std::vector<std::vector<int>>& bloques, const char* renglon) {
  int nb = (int)bloques.size(), L0 = F.c - 2;
  Lectura E; Palabra wC, wB, wE;
  arma(F, bloques, {}, E, wC, wB, wE);
  static std::unordered_set<unsigned long long> vistas;
  vistas.clear();
  // Huecos de peso de cada clase.
  const int wlo[5] = {0, F.p + 1, F.h + 1, F.r + 1, F.rr + 1}, whi[5] = {F.p, F.h, F.r, F.rr, L0};
  struct Tramo { int lo, hi, cls; };       // lugares posibles de una genérica, y su clase
  std::vector<Tramo> tr;
  std::vector<Generica> v(G);
  const Minima* w = nullptr;

  std::function<void(int)> coloca = [&](int i) {
    if (i == G) {
      unsigned long long clave = 0;
      for (auto& x : v) clave = clave << 10 | (unsigned long long)(x.q << 6 | x.w << 2 | x.r);
      if (!vistas.insert(clave).second) return;
      nCand++;
      porPalabra[w->texto]++;
      if (modo != 'd') return;
      Lectura E2; Palabra a, b, e;
      arma(F, bloques, v, E2, a, b, e);
      int d = decide(E2, b, e);
      if (d == 0) { nSin++; return; }
      nCont++;
      if (d == 2) nCadena++;
      else { nFalla++; printf("FALLA con %d genericas, cima %d. Sale de: %s", G, F.c + G, renglon); }
      return;
    }
    for (int q = std::max(tr[i].lo, i ? v[i - 1].q : 0); q <= tr[i].hi; q++)
      for (int x = wlo[tr[i].cls]; x <= whi[tr[i].cls]; x++) { v[i].q = q; rangos(v, i, x, [&]() { coloca(i + 1); }); }
  };

  // Elige, bloque por bloque de la palabra, si es una genérica nueva o letras de F.
  // sueltas: cuántas genéricas del final de tr no tienen todavía un bloque de F detrás.
  std::function<void(size_t, int, int, int)> elige = [&](size_t i, int bmin, int usada, int sueltas) {
    int n = (int)tr.size();
    if (i == w->t.size()) {
      if (n != G) return;
      for (int j = n - sueltas; j < n; j++) tr[j].hi = nb;
      coloca(0);
      return;
    }
    const Bloque& t = w->t[i];
    if (t.b < 0 && t.a < 10 && n < G) {
      int desde = usada >= 0 ? bmin + 1 : bmin;
      tr.push_back({desde, nb, t.a});
      elige(i + 1, desde, -1, sueltas + 1);
      tr.pop_back();
    }
    for (int b = bmin; b < nb; b++) {
      bool abierto = b == bmin && usada >= 0;
      auto pasa = [&](int bs, int us) {
        auto copia = tr;
        for (int j = n - sueltas; j < n; j++) tr[j].hi = b;
        elige(i + 1, bs, us, 0);
        tr = copia;
      };
      if (t.b >= 0) { if (!abierto && casaPareja(E, b, t)) pasa(b + 1, -1); continue; }
      for (int s = 0; s < E.bs[b]; s++) {
        int z = E.bl[b][s];
        if ((abierto && usada == z) || !casa(E, z, t.a)) continue;
        if (E.bs[b] == 2 && !abierto) pasa(b, z);
        else pasa(b + 1, -1);
      }
    }
  };
  for (auto& m : minimas) if (m.k >= G) { w = &m; tr.clear(); elige(0, 0, -1, 0); }
}

static bool leeFinal(const char* l, Final& F) {
  int pos = 7, le = 0;
  if (strncmp(l, "CERRADA", 7)) return false;
  if (sscanf(l + pos, "%d %d %d %d %d %d %d %d %d %d%n", &F.c, &F.u, &F.v, &F.x, &F.y, &F.p, &F.h, &F.r, &F.rr, &F.npar, &le) != 10) return false;
  pos += le;
  if (F.npar != 2) return false;
  for (int i = 0; i < 2; i++) { if (sscanf(l + pos, "%d %d%n", &F.par[i][0], &F.par[i][1], &le) != 2) return false; pos += le; }
  while (l[pos] && l[pos] != ':') pos++;
  if (!l[pos]) return false;
  pos++;
  int z;
  F.sec.clear();
  while (sscanf(l + pos, "%d%n", &z, &le) == 1) { F.sec.push_back(z); pos += le; }
  return (int)F.sec.size() == F.c - 2;
}

int main(int argc, char** argv) {
  const char* uso = "uso: ./control_recorrido_w LISTA G c|d|x [MOD RES] [sep] [p PALABRAS]\n";
  if (argc < 4) { printf("%s", uso); return 2; }
  G = atoi(argv[2]);
  modo = argv[3][0];
  int mod = 1, res = 0;
  bool sep = false;
  const char* palabras = "recorrido_w_datos/palabras_298.txt";
  for (int i = 4; i < argc; i++) {
    if (!strcmp(argv[i], "sep")) sep = true;
    else if (!strcmp(argv[i], "p") && i + 1 < argc) palabras = argv[++i];
    else if (i + 1 < argc && atoi(argv[i]) > 0) { mod = atoi(argv[i]); res = atoi(argv[++i]); }
    else { printf("%s", uso); return 2; }
  }
  if (G < 1 || G > 4 || !strchr("cdx", modo)) { printf("%s", uso); return 2; }
  if (!leeMinimas(palabras)) { printf("no puedo abrir %s\n", palabras); return 2; }
  if (minimas.size() != 298) { printf("la lista de palabras tiene %zu, no 298\n", minimas.size()); return 2; }
  FILE* arch = fopen(argv[1], "r");
  if (!arch) { printf("no puedo abrir %s\n", argv[1]); return 2; }
  iniciaNucleo();
  dos = new DosPasos(); uno = new UnPaso();
  Palabra w0; w0.L = 2; w0.npar = 0;
  dos->prepara(w0, w0); uno->prepara(w0);

  char l[512];
  long indice = 0;
  int cima = 0;
  while (fgets(l, sizeof l, arch)) {
    Final F;
    if (!leeFinal(l, F)) { printf("renglon mal formado: %s", l); return 2; }
    cima = F.c;
    if (F.c + G > 17) { printf("cima fuera de rango\n"); return 2; }
    int ip = 0, ih = 0;
    for (int i = 0; i < (int)F.sec.size(); i++) { if (F.sec[i] == F.p) ip = i; if (F.sec[i] == F.h) ih = i; }
    if (ip > ih) continue;                 // el otro lado sale por la inversión
    if (sep) {
      int pesada = F.par[0][1] > F.par[1][1] ? 0 : 1;
      if (F.par[1 - pesada][1] > F.par[pesada][0]) continue;
    }
    if (indice++ % mod != res) continue;
    nFinales++;
    std::vector<std::vector<int>> bloques;
    for (size_t i = 0; i < F.sec.size(); i++) {
      int y = F.sec[i];
      bool pareja = false;
      if (i + 1 < F.sec.size())
        for (auto* q : {F.par[0], F.par[1]})
          if ((q[0] == y && q[1] == F.sec[i + 1]) || (q[1] == y && q[0] == F.sec[i + 1])) pareja = true;
      if (pareja) { bloques.push_back({y, F.sec[i + 1]}); i++; }
      else bloques.push_back({y});
    }
    if (modo == 'x') todaInsercion(F, bloques);
    else genera(F, bloques, l);
  }
  fclose(arch);

  printf("recorrido_w modo=%c c_final=%d g=%d c=%d reparto=%d/%d%s: finales %ld; candidatas %ld",
         modo, cima, G, cima + G, res, mod, sep ? " separadas" : "", nFinales, nCand);
  if (modo == 'x') printf("; inserciones %ld; con continuacion %ld; diferencias %ld; fallas %ld", nInser, nCont, nDif, nFalla);
  if (modo == 'd') printf("; con continuacion %ld; sin continuacion %ld; con cadena %ld; FALLAS %ld; maximo de continuaciones vistas %ld", nCont, nSin, nCadena, nFalla, maxCont);
  printf("; segundos %.2f\n", segundos());
  if (modo != 'x') {
    std::vector<std::pair<long, std::string>> orden;
    for (auto& x : porPalabra) orden.push_back({x.second, x.first});
    std::sort(orden.rbegin(), orden.rend());
    printf("  palabras que aportan: %zu;", orden.size());
    for (size_t i = 0; i < orden.size() && i < 8; i++) printf(" %s=%ld;", orden[i].second.c_str(), orden[i].first);
    printf("\n");
  }
  return nFalla || nSin || nDif ? 1 : 0;
}
