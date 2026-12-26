// control_lg1.cpp: control de LG1_ALINEACION.md.
// 23 de diciembre de 2026. Claude Opus 5.5 (Anthropic), a pedido de Alan Daitch.
// Versión del 24 de diciembre: aplica la revisión independiente. Ningún humano revisó este programa.
//
// Modelo: orden por peso puro, ternas y pila de un lado (DOMINANCIA_DE_UN_LADO.md, §3).
// Las letras son rangos de peso. Con c fijo: n = c-2 y z = c-1.
//   W_{c-2}: letras 0..n-1; parejas d, de las ternas {x,y,n}.
//   W_{c-1}: letras 0..n; una sola pareja nu = {a,b}, de la terna {a,b,z}.
//   W_c:     letras 0..n+1; parejas mu, de las ternas {u,v,c}; z queda suelta.
//   W'_c:    W_c sin z: letras 0..n y parejas mu.
// Las palabras son compatibles: dos de esas ternas comparten a lo sumo un punto.
// Instancia: palabras compatibles y una disposición D de W_{c-2}, con la hipótesis.
// Hipótesis: D -> E' para alguna disposición E' de W'_c.
//
// Uso:
//   ./control_lg1 autoprueba   primitivas contra la definición literal; partes con c<=7 rehechas en modo literal.
//   ./control_lg1 datos        todas las partes con c<=8, y los ejemplos.
//   ./control_lg1 nueve [k]    la tabla de LG1 con c=9 y |mu|>=2, también sin la hipótesis.
//                              Con k>1 recorre una de cada k cimas mu: es una muestra para medir.
//   ./control_lg1 dos [c]      el contraejemplo de las dos sueltas, en forma literal.
//                              Después, la parte H con c. Sin c, usa c=9.
//   ./control_lg1 parte X c    una sola parte (A a H) con un solo c. Con un quinto argumento, en modo literal.
//   ./control_lg1 ejemplos     solo los ejemplos.
// Partes: A LG1, Corolario AL, Pregunta AL' y cobertura; B Lema de alineación completo; C a lo sumo una
// pareja en W_c; D Lema de la jugada; E vecinas y genéricas; F quitar una letra suelta; G z en una punta;
// H la Pregunta de las dos sueltas.
// Es determinista. Usa un solo hilo.
// Compilar: clang++ -O2 -std=c++17 -o control_lg1 control_lg1.cpp
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <map>
#include <string>
#include <utility>
#include <vector>
using namespace std;
typedef long long ll;
typedef vector<pair<int, int>> Pares;  // emparejamiento: parejas (x,y) con x<y

static int pc(int x) { return __builtin_popcount(x); }
static int maxLetra(int X) { return 31 - __builtin_clz(X); }  // X no vacío
static int sinMax(int X) { return X & ~(1 << maxLetra(X)); }  // X^-: X sin su letra más pesada

// ======================= 1. Orden de Gale =======================
// X ⪯ Y: con cada umbral t, Y tiene al menos tantas letras >= t como X.
// Es el orden del puente, §3.
static vector<unsigned char> GALE;
static void preparaGale() {
  GALE.assign(1 << 20, 0);
  for (int X = 0; X < 1024; X++)
    for (int Y = 0; Y < 1024; Y++) {
      bool b = true;
      for (int t = 0; t < 10 && b; t++)
        if (pc(X >> t) > pc(Y >> t)) b = false;
      GALE[X << 10 | Y] = b;
    }
}
static inline bool gale(int X, int Y) { return GALE[X << 10 | Y]; }
// Definición literal, sobre listas de letras.
static bool galeLiteral(const int* X, int nx, const int* Y, int ny) {
  for (int t = 0; t < 16; t++) {
    int cx = 0, cy = 0;
    for (int i = 0; i < nx; i++)
      if (X[i] >= t) cx++;
    for (int i = 0; i < ny; i++)
      if (Y[i] >= t) cy++;
    if (cx > cy) return false;
  }
  return true;
}
static int aLista(int X, int* v) {
  int k = 0;
  for (int x = 0; x < 16; x++)
    if (X >> x & 1) v[k++] = x;
  return k;
}
static bool LITERAL = false;  // modo literal: sin tablas ni búsqueda por máscaras
static bool galeM(int X, int Y) {
  if (!LITERAL) return gale(X, Y);
  int a[16], b[16];
  int na = aLista(X, a), nb = aLista(Y, b);
  return galeLiteral(a, na, b, nb);
}

// ======================= 2. Disposiciones =======================
// m: cantidad de letras; blk: bloques en orden; pre[k]: prefijo de k letras, o -1.
struct Disp {
  int m, nb;
  int blk[10];
  int pre[12];
};
static void fija(Disp& d) {
  for (int k = 0; k < 12; k++) d.pre[k] = -1;
  int a = 0;
  d.pre[0] = 0;
  for (int i = 0; i < d.nb; i++) {
    a |= d.blk[i];
    d.pre[pc(a)] = a;
  }
  d.m = pc(a);
}
static Disp deBloques(const vector<int>& b) {
  Disp d;
  d.nb = (int)b.size();
  for (int i = 0; i < d.nb; i++) d.blk[i] = b[i];
  fija(d);
  return d;
}
static string txt(const Disp& d) {
  string s;
  for (int i = 0; i < d.nb; i++) {
    if (i) s += ' ';
    bool par = pc(d.blk[i]) == 2, prim = true;
    if (par) s += '[';
    for (int x = 0; x < 16; x++)
      if (d.blk[i] >> x & 1) {
        if (!prim) s += ' ';
        s += char('0' + x);
        prim = false;
      }
    if (par) s += ']';
  }
  return s;
}
static string txtSet(int X) {
  string s = "{";
  for (int x = 0; x < 16; x++)
    if (X >> x & 1) {
      if (s.size() > 1) s += ',';
      s += char('0' + x);
    }
  return s + "}";
}
// Lee "3 0 1 [2 4]".
static Disp lee(const char* s) {
  vector<int> b;
  int cur = 0;
  bool dentro = false;
  for (const char* p = s; *p; p++) {
    if (*p == '[') {
      dentro = true;
      cur = 0;
    } else if (*p == ']') {
      dentro = false;
      b.push_back(cur);
    } else if (*p >= '0' && *p <= '9') {
      if (dentro) cur |= 1 << (*p - '0');
      else b.push_back(1 << (*p - '0'));
    }
  }
  return deBloques(b);
}
// Lee "01 25 46".
static Pares leePares(const char* s) {
  Pares r;
  for (const char* p = s; *p; p++)
    if (*p >= '0' && *p <= '9') {
      int x = *p - '0', y = p[1] - '0';
      r.push_back({min(x, y), max(x, y)});
      p++;
    }
  return r;
}
static string txtPares(const Pares& p) {
  string s;
  for (auto& q : p) {
    if (!s.empty()) s += ' ';
    s += char('0' + q.first);
    s += char('0' + q.second);
  }
  return s.empty() ? "-" : s;
}

// Palabra: conjunto de letras y emparejamiento. bl: bloques ordenados como números.
struct Palabra {
  int letras;
  Pares par;
  vector<int> bl;
};
static Palabra palabra(int letras, const Pares& p) {
  Palabra w;
  w.letras = letras;
  w.par = p;
  int u = 0;
  for (auto& q : p) {
    int b = (1 << q.first) | (1 << q.second);
    w.bl.push_back(b);
    u |= b;
  }
  for (int x = 0; x < 16; x++)
    if ((letras & ~u) >> x & 1) w.bl.push_back(1 << x);
  sort(w.bl.begin(), w.bl.end());
  return w;
}
// Bloques en forma literal: se recorre cada letra y se busca su compañera.
static vector<int> bloquesLiterales(const Palabra& w) {
  vector<int> bl;
  for (int x = 0; x < 16; x++)
    if (w.letras >> x & 1) {
      int comp = -1;
      for (auto& q : w.par) {
        if (q.first == x) comp = q.second;
        if (q.second == x) comp = q.first;
      }
      if (comp < 0) bl.push_back(1 << x);
      else if (comp > x) bl.push_back((1 << x) | (1 << comp));
    }
  return bl;
}
// Recorrido literal: se elige el bloque de cada lugar. f devuelve true para parar.
template <class F>
static bool recorreLiteral(const vector<int>& bl, vector<int>& cur, vector<char>& usado, F& f) {
  if (cur.size() == bl.size()) return f(deBloques(cur));
  for (size_t i = 0; i < bl.size(); i++)
    if (!usado[i]) {
      usado[i] = 1;
      cur.push_back(bl[i]);
      bool parar = recorreLiteral(bl, cur, usado, f);
      cur.pop_back();
      usado[i] = 0;
      if (parar) return true;
    }
  return false;
}
static vector<Disp> disposiciones(const Palabra& w) {
  vector<Disp> r;
  if (!LITERAL) {
    vector<int> b = w.bl;
    do r.push_back(deBloques(b));
    while (next_permutation(b.begin(), b.end()));
    return r;
  }
  vector<int> bl = bloquesLiterales(w), cur;
  vector<char> us(bl.size(), 0);
  auto f = [&](const Disp& d) {
    r.push_back(d);
    return false;
  };
  recorreLiteral(bl, cur, us, f);
  return r;
}
static bool esDe(const Disp& d, const Palabra& w) {
  vector<int> b(d.blk, d.blk + d.nb);
  sort(b.begin(), b.end());
  return b == w.bl;
}
static vector<Pares> emparejamientos(int letras) {
  vector<Pares> r;
  Pares cur;
  struct R {
    static void f(int resto, Pares& cur, vector<Pares>& r) {
      if (!resto) {
        r.push_back(cur);
        return;
      }
      int x = __builtin_ctz(resto), sin = resto & ~(1 << x);
      f(sin, cur, r);
      for (int y = x + 1; y < 16; y++)
        if (sin >> y & 1) {
          cur.push_back({x, y});
          f(sin & ~(1 << y), cur, r);
          cur.pop_back();
        }
    }
  };
  R::f(letras, cur, r);
  return r;
}

// ======================= 3. Transición y continuación =======================
// A -> B, con letra nueva g. Cada prefijo P de A tiene un servidor V en B.
//   Servidor por (i): |V| = |P| y P ⪯ V.
//   Servidor por (ii): |V| = |P|+1 y V ⪯ P ∪ {g}.
static bool trLiteral(const Disp& A, const Disp& B, int g) {
  int P[17], np = 0;
  for (int j = 0; j <= A.nb; j++) {
    if (j > 0)
      for (int x = 0; x < 16; x++)
        if (A.blk[j - 1] >> x & 1) P[np++] = x;
    int Pg[17];
    for (int i = 0; i < np; i++) Pg[i] = P[i];
    Pg[np] = g;
    bool sirve = false;
    int V[17], nv = 0;
    for (int t = 0; t <= B.nb && !sirve; t++) {
      if (t > 0)
        for (int x = 0; x < 16; x++)
          if (B.blk[t - 1] >> x & 1) V[nv++] = x;
      if (nv == np && galeLiteral(P, np, V, nv)) sirve = true;
      if (nv == np + 1 && galeLiteral(V, nv, Pg, np + 1)) sirve = true;
    }
    if (!sirve) return false;
  }
  return true;
}
// Rápida: el prefijo vacío y el total siempre tienen servidor; se omiten.
static bool trRapida(const Disp& A, const Disp& B, int g) {
  for (int k = 1; k < A.m; k++) {
    int P = A.pre[k];
    if (P < 0) continue;
    if (B.pre[k] >= 0 && gale(P, B.pre[k])) continue;
    if (B.pre[k + 1] >= 0 && gale(B.pre[k + 1], P | (1 << g))) continue;
    return false;
  }
  return true;
}
static long long CUENTA_TR = 0;
static bool tr(const Disp& A, const Disp& B, int g) {
  CUENTA_TR++;
  return LITERAL ? trLiteral(A, B, g) : trRapida(A, B, g);
}
// Búsqueda por máscaras de una disposición nueva B con A -> B. Estado X: unión de los bloques puestos.
// Al poner un bloque se revisan los prefijos viejos de tamaño |X|.
// Si el bloque es pareja, se revisan también los de tamaño |X|+1.
// Parte de X0 (ya revisado) y termina en obj. camino: bloques puestos después de X0.
static int VISTO[1 << 10], PADRE[1 << 10], SELLO = 0, COLA[12][1 << 10];
static bool buscaRapida(const Disp& A, int g, const vector<int>& bl, int X0, int obj, vector<int>* camino) {
  SELLO++;
  int nc[12] = {0};
  int s0 = pc(X0), sObj = pc(obj);
  COLA[s0][nc[s0]++] = X0;
  VISTO[X0] = SELLO;
  if (X0 == obj) {
    if (camino) camino->clear();
    return true;
  }
  for (int s = s0; s < sObj; s++)
    for (int qi = 0; qi < nc[s]; qi++) {
      int X = COLA[s][qi];
      int P = A.pre[s];
      bool porI = P < 0 || gale(P, X);
      for (int b : bl) {
        if (X & b) continue;
        int Y = X | b;
        if ((Y & ~obj) || VISTO[Y] == SELLO) continue;
        bool ok;
        if (pc(b) == 1) ok = porI || gale(Y, P | (1 << g));
        else {
          int P1 = A.pre[s + 1];
          ok = porI && (P1 < 0 || gale(Y, P1 | (1 << g)));
        }
        if (!ok) continue;
        VISTO[Y] = SELLO;
        PADRE[Y] = X;
        if (Y == obj) {
          if (camino) {
            camino->clear();
            for (int W = Y; W != X0; W = PADRE[W]) camino->push_back(W ^ PADRE[W]);
            reverse(camino->begin(), camino->end());
          }
          return true;
        }
        COLA[pc(Y)][nc[pc(Y)]++] = Y;
      }
    }
  return false;
}
// ¿A tiene continuación en w, con letra nueva g? Si sal no es nulo, deja una.
static bool continua(const Disp& A, int g, const Palabra& w, Disp* sal = nullptr) {
  if (LITERAL) {
    vector<int> bl = bloquesLiterales(w), cur;
    vector<char> us(bl.size(), 0);
    bool hay = false;
    auto f = [&](const Disp& B) {
      if (!trLiteral(A, B, g)) return false;
      hay = true;
      if (sal) *sal = B;
      return true;
    };
    recorreLiteral(bl, cur, us, f);
    return hay;
  }
  vector<int> cam;
  if (!buscaRapida(A, g, w.bl, 0, w.letras, sal ? &cam : nullptr)) return false;
  if (sal) *sal = deBloques(cam);
  return true;
}
// Continuación con el bloque z primero (lugar 0) o último (lugar 1). La letra nueva es z.
static bool continuaPunta(const Disp& A, int z, const Palabra& w, int lugar) {
  if (LITERAL) {
    vector<int> bl = bloquesLiterales(w), cur;
    vector<char> us(bl.size(), 0);
    bool hay = false;
    auto f = [&](const Disp& B) {
      int pos = lugar == 0 ? 0 : B.nb - 1;
      if (B.blk[pos] != (1 << z) || !trLiteral(A, B, z)) return false;
      hay = true;
      return true;
    };
    recorreLiteral(bl, cur, us, f);
    return hay;
  }
  if (lugar == 0) return buscaRapida(A, z, w.bl, 1 << z, w.letras, nullptr);
  vector<int> bl;
  for (int b : w.bl)
    if (b != (1 << z)) bl.push_back(b);
  return buscaRapida(A, z, bl, 0, w.letras & ~(1 << z), nullptr);  // z al final siempre cierra
}
// Un servidor de P en B: primero por (i), si no por (ii). -1 si no hay.
static int servidor(int P, const Disp& B, int g) {
  int k = pc(P);
  if (B.pre[k] >= 0 && galeM(P, B.pre[k])) return B.pre[k];
  if (B.pre[k + 1] >= 0 && galeM(B.pre[k + 1], P | (1 << g))) return B.pre[k + 1];
  return -1;
}

// ======================= 4. Operaciones con disposiciones =======================
// Quita la letra x. Si x estaba en pareja, la compañera queda suelta en ese lugar.
static Disp quita(const Disp& d, int x) {
  vector<int> b;
  for (int i = 0; i < d.nb; i++) {
    int y = d.blk[i] & ~(1 << x);
    if (y) b.push_back(y);
  }
  return deBloques(b);
}
static Disp invierte(const Disp& d) {
  vector<int> b(d.blk, d.blk + d.nb);
  reverse(b.begin(), b.end());
  return deBloques(b);
}
// Pone el bloque {x} justo después del prefijo Q.
static Disp insertaTras(const Disp& d, int Q, int x) {
  vector<int> b;
  int a = 0;
  bool puesto = false;
  if (Q == 0) {
    b.push_back(1 << x);
    puesto = true;
  }
  for (int i = 0; i < d.nb; i++) {
    b.push_back(d.blk[i]);
    a |= d.blk[i];
    if (!puesto && a == Q) {
      b.push_back(1 << x);
      puesto = true;
    }
  }
  if (!puesto) {
    fprintf(stderr, "insertaTras: %s no es prefijo de %s\n", txtSet(Q).c_str(), txt(d).c_str());
    exit(1);
  }
  return deBloques(b);
}
// Letras en el orden de los bloques; dentro de una pareja, la más liviana primero.
static vector<int> listaDe(const Disp& d) {
  vector<int> L;
  for (int i = 0; i < d.nb; i++)
    for (int x = 0; x < 16; x++)
      if (d.blk[i] >> x & 1) L.push_back(x);
  return L;
}
// Construcción del Hecho 8 (puente, §6). B: disposición vieja; g: letra nueva;
// par: a lo sumo una pareja de la palabra nueva. Solo los casos sin pareja, {x,g} e {x,y} con y<g.
static Disp hecho8(const Disp& B, int g, const Pares& par) {
  vector<int> L = listaDe(B), bl;  // L: B partida
  if (par.empty()) {
    for (int x : L) bl.push_back(1 << x);
    bl.push_back(1 << g);
  } else if (par[0].first == g || par[0].second == g) {
    int x = par[0].first == g ? par[0].second : par[0].first;
    for (int y : L) bl.push_back(y == x ? (1 << x) | (1 << g) : 1 << y);
  } else {
    int u = par[0].first, v = par[0].second;
    int pu = int(find(L.begin(), L.end(), u) - L.begin()), pv = int(find(L.begin(), L.end(), v) - L.begin());
    int x = pu < pv ? u : v, y = pu < pv ? v : u;
    if (y > g) {
      fprintf(stderr, "hecho8: caso y>g no usado\n");
      exit(1);
    }
    for (int w : L) {
      if (w == y) continue;
      bl.push_back(w == x ? (1 << x) | (1 << y) : 1 << w);
    }
    bl.push_back(1 << g);
  }
  return deBloques(bl);
}

// ======================= 5. Lema de alineación =======================
// M: disposición de W_{c-1}; h: letra de M. D2 = M sin h. R: letras anteriores a h en M,
// más la compañera si h está en pareja. Un prefijo Y de D2 es tardío si contiene a R.
// Condición sobre E0, disposición de W'_c. Sea Y un prefijo de D2, salvo el total.
// Algún prefijo V de E0 cumple Y ▷ V. Hay dos formas de Y ▷ V.
//   (i) |V| = |Y| e Y ⪯ V.
//   (ii) |V| = |Y|+1 y V^- ⪯ Y. Si Y es tardío, pide además max V <= h.
// Qs: los V posibles para R; si R es el total de D2, Q es E0 entera.
static bool cumpleAyB(const Disp& D2, int R, int h, const Disp& E0, vector<int>* Qs) {
  if (Qs) Qs->clear();
  for (int k = 0; k < D2.m; k++) {
    int Y = D2.pre[k];
    if (Y < 0) continue;
    bool tardio = (Y & R) == R, hay = false;
    int V1 = E0.pre[k], V2 = E0.pre[k + 1];
    if (V1 >= 0 && galeM(Y, V1)) {
      hay = true;
      if (Y == R && Qs) Qs->push_back(V1);
    }
    if (V2 >= 0 && galeM(sinMax(V2), Y) && (!tardio || maxLetra(V2) <= h)) {
      hay = true;
      if (Y == R && Qs) Qs->push_back(V2);
    }
    if (!hay) return false;
  }
  if (R == D2.pre[D2.m] && Qs) Qs->push_back(E0.pre[E0.m]);
  return true;
}
// Búsqueda por máscaras de una E0 con la condición.
static bool buscaAlineada(const Disp& D2, int R, int h, const vector<int>& bl, int obj, vector<int>* camino) {
  SELLO++;
  int nc[12] = {0}, sObj = pc(obj), mt = D2.m;
  COLA[0][nc[0]++] = 0;
  VISTO[0] = SELLO;
  for (int s = 0; s < sObj; s++)
    for (int qi = 0; qi < nc[s]; qi++) {
      int X = COLA[s][qi];
      int Y = s < mt ? D2.pre[s] : -1;
      bool tar = Y >= 0 && (Y & R) == R;
      bool porI = Y < 0 || gale(Y, X);
      for (int b : bl) {
        if (X & b) continue;
        int V = X | b;
        if (VISTO[V] == SELLO) continue;
        bool ok;
        if (pc(b) == 1) ok = porI || (gale(sinMax(V), Y) && (!tar || maxLetra(V) <= h));
        else {
          int Y1 = s + 1 < mt ? D2.pre[s + 1] : -1;
          bool tar1 = Y1 >= 0 && (Y1 & R) == R;
          ok = porI && (Y1 < 0 || (gale(sinMax(V), Y1) && (!tar1 || maxLetra(V) <= h)));
        }
        if (!ok) continue;
        VISTO[V] = SELLO;
        PADRE[V] = X;
        if (V == obj) {
          camino->clear();
          for (int W = V; W != 0; W = PADRE[W]) camino->push_back(W ^ PADRE[W]);
          reverse(camino->begin(), camino->end());
          return true;
        }
        COLA[pc(V)][nc[pc(V)]++] = V;
      }
    }
  return false;
}
static void partesLema(const Disp& M, int h, Disp& D2, int& R) {
  D2 = quita(M, h);
  R = 0;
  for (int i = 0; i < M.nb; i++) {
    if (M.blk[i] >> h & 1) {
      R |= M.blk[i] & ~(1 << h);
      break;
    }
    R |= M.blk[i];
  }
}
// ¿Hay E0 con la condición? Si hay, arma E = E0 con z justo después de Q.
static bool alinea(const Disp& M, int h, const Palabra& Wp, int z, Disp* E) {
  Disp D2, E0;
  int R;
  partesLema(M, h, D2, R);
  bool hay = false;
  if (LITERAL) {
    vector<int> bl = bloquesLiterales(Wp), cur;
    vector<char> us(bl.size(), 0);
    auto f = [&](const Disp& B) {
      if (!cumpleAyB(D2, R, h, B, nullptr)) return false;
      E0 = B;
      hay = true;
      return true;
    };
    recorreLiteral(bl, cur, us, f);
  } else {
    vector<int> cam;
    hay = buscaAlineada(D2, R, h, Wp.bl, Wp.letras, &cam);
    if (hay) E0 = deBloques(cam);
  }
  if (!hay) return false;
  vector<int> Qs;
  if (!cumpleAyB(D2, R, h, E0, &Qs) || Qs.empty()) {
    fprintf(stderr, "alinea: la E0 hallada no cumple la condicion\n");
    exit(1);
  }
  if (E) *E = insertaTras(E0, Qs[0], z);
  return true;
}

// ======================= 6. Palabras compatibles =======================
// Ternas {x,y,n} (d), {a,b,n+1} (nu) y {u,v,n+2} (mu). Dos ternas comparten a lo sumo un punto.
// Con a<0 se omite nu.
static bool compatibles(int n, const Pares& d, int a, int b, const Pares& mu) {
  vector<array<int, 3>> T;
  for (auto& p : d) T.push_back({p.first, p.second, n});
  if (a >= 0) T.push_back({a, b, n + 1});
  for (auto& p : mu) T.push_back({p.first, p.second, n + 2});
  for (size_t i = 0; i < T.size(); i++)
    for (size_t j = i + 1; j < T.size(); j++) {
      int comun = 0;
      for (int x : T[i])
        for (int y : T[j])
          if (x == y) comun++;
      if (comun > 1) return false;
    }
  return true;
}
static int letrasDePares(const Pares& p) {
  int u = 0;
  for (auto& q : p) u |= (1 << q.first) | (1 << q.second);
  return u;
}
static bool tienePar(const Pares& p, int a, int b) {
  for (auto& q : p)
    if (q.first == a && q.second == b) return true;
  return false;
}

// ======================= 7. Informes =======================
struct Linea {
  string rotulo;
  vector<pair<string, ll>> c;
};
typedef vector<Linea> Informe;
static void imprime(const Informe& I) {
  for (auto& L : I) {
    printf("%s:", L.rotulo.c_str());
    for (auto& p : L.c) printf(" %s=%lld", p.first.c_str(), p.second);
    printf("\n");
  }
}
static bool iguales(const Informe& A, const Informe& B) {
  if (A.size() != B.size()) return false;
  for (size_t i = 0; i < A.size(); i++)
    if (A[i].rotulo != B[i].rotulo || A[i].c != B[i].c) return false;
  return true;
}
static vector<string> EJEMPLOS;  // se imprimen solo en modo rápido
static bool GUARDA_EJEMPLOS = false;
static void ejemplo(const string& s, int tope, int& cuenta) {
  if (GUARDA_EJEMPLOS && cuenta < tope) EJEMPLOS.push_back(s);
  cuenta++;
}
static string instTxt(int c, const Pares& d, int a, int b, const Pares& mu, const Disp& D) {
  char buf[256];
  if (a < 0) snprintf(buf, sizeof buf, "c=%d d=%s mu=%s D=%s", c, txtPares(d).c_str(), txtPares(mu).c_str(), txt(D).c_str());
  else snprintf(buf, sizeof buf, "c=%d d=%s nu=%d%d mu=%s D=%s", c, txtPares(d).c_str(), a, b, txtPares(mu).c_str(), txt(D).c_str());
  return buf;
}

// ======================= 8. Parte A: LG1, Corolario AL, Pregunta AL' y cobertura =======================
// Para cada instancia: ¿hay cadena D->M->E (LG1)? ¿hay M con D->M y M sin n con continuación en W'_c (AL, h=n)?
// Corolario AL: toda M con esa condición tiene continuación en W_c.
// Con c<=8, el lema con h=n se aplica a toda M. Cada E que da se comprueba.
// Cobertura de las instancias sin AL. Primero se mira h en {a,b}. Después, otra h.
// Al final, D invertida: primero h en {n,a,b}, después otra h.
// Con otra h se anotan todas las h que sirven, y la menor.
// Cada E de la cobertura se comprueba. Su cantidad depende del orden: no se informa.
// Con sinHip, cuenta también las D sin la hipótesis y las que no tienen cadena.
static Informe parteA(int c, int mmin, int mmax, int paso, bool sinHip) {
  int n = c - 2, z = c - 1, L2 = (1 << n) - 1, L1 = (1 << (n + 1)) - 1, L = (1 << (n + 2)) - 1;
  ll pal[5] = {0}, dis[5] = {0}, ins[5] = {0}, sLG1[5] = {0}, sAL[5] = {0}, iSub[5] = {0}, sSub[5] = {0};
  ll dsh[5] = {0}, shF[5] = {0};
  ll conAL = 0, violCor = 0, cheqN = 0, violN = 0, violC = 0, difN = 0, mN = 0;
  ll fNab = 0, rOtra = 0, rInv = 0, rInvOtra = 0, rNada = 0, invSinHip = 0, sinN1 = 0;
  map<int, ll> porNu, porH;
  int exAL = 0, exOtra = 0, exInv = 0, exSH = 0;
  auto mus = emparejamientos(L1), ds = emparejamientos(L2);
  int idx = -1;
  for (auto& mu : mus) {
    int k = (int)mu.size();
    if (k < mmin || k > mmax) continue;
    idx++;
    if (paso > 1 && idx % paso) continue;
    Palabra Wp = palabra(L1, mu), W = palabra(L, mu);
    for (int a = 0; a <= n; a++)
      for (int b = a + 1; b <= n; b++) {
        if (tienePar(mu, a, b)) continue;
        Pares nu = {{a, b}};
        bool sub = a != n - 1 && b != n - 1;
        vector<Disp> Ms = disposiciones(palabra(L1, nu));
        int NM = (int)Ms.size();
        vector<signed char> alN(NM), contW(NM, -1);
        vector<int> buenas;
        for (int i = 0; i < NM; i++) {
          alN[i] = continua(quita(Ms[i], n), n, Wp);
          if (alN[i]) {
            buenas.push_back(i);
            conAL++;
            contW[i] = continua(Ms[i], z, W);
            if (!contW[i]) violCor++;
          }
        }
        vector<array<signed char, 10>> memo(NM);
        for (auto& x : memo) x.fill(-1);
        // cob: la llamada es de la cobertura. Cada par (M,h) se calcula una vez.
        auto alin = [&](int i, int h, bool cob) -> bool {
          if (memo[i][h] < 0) {
            Disp E;
            bool r = alinea(Ms[i], h, Wp, z, &E);
            if (r) {
              if (!cob) cheqN++;
              if (!tr(Ms[i], E, z)) (cob ? violC : violN)++;
            }
            memo[i][h] = r;
          }
          return memo[i][h];
        };
        // LG1 para una D cualquiera: primero las M de AL, después todas.
        auto cadena = [&](const Disp& D) -> bool {
          for (int j : buenas)
            if (contW[j] == 1 && tr(D, Ms[j], n)) return true;
          for (int i = 0; i < NM; i++)
            if (tr(D, Ms[i], n)) {
              if (contW[i] < 0) contW[i] = continua(Ms[i], z, W);
              if (contW[i]) return true;
            }
          return false;
        };
        if (c <= 8)  // caso h=n: la condición del lema es la del Corolario AL
          for (int i = 0; i < NM; i++) {
            mN++;
            if (alin(i, n, false) != (alN[i] == 1)) difN++;
          }
        for (auto& d : ds) {
          if (!compatibles(n, d, a, b, mu)) continue;
          pal[k]++;
          for (auto& D : disposiciones(palabra(L2, d))) {
            dis[k]++;
            if (!continua(D, n, Wp)) {
              if (sinHip) {
                dsh[k]++;
                if (!cadena(D)) {
                  shF[k]++;
                  ejemplo("sin la hipotesis y sin cadena: " + instTxt(c, d, a, b, mu, D), 2, exSH);
                }
              }
              continue;
            }
            ins[k]++;
            if (sub) iSub[k]++;
            int hall = -1;
            for (size_t j = 0; j < buenas.size(); j++)
              if (tr(D, Ms[buenas[j]], n)) {
                hall = buenas[j];
                if (j > 0) swap(buenas[j], buenas[j / 2]);
                break;
              }
            bool lg1 = hall >= 0 && contW[hall] == 1;
            if (!lg1) {
              for (int i = 0; i < NM && !lg1; i++)
                if (tr(D, Ms[i], n)) {
                  if (contW[i] < 0) contW[i] = continua(Ms[i], z, W);
                  if (contW[i]) lg1 = true;
                }
              if (!lg1) sLG1[k]++;
            }
            if (hall >= 0) continue;
            sAL[k]++;
            porNu[a * 10 + b]++;
            if (sub) sSub[k]++;
            if (sub) sinN1++;
            ejemplo("sin AL (h=n): " + instTxt(c, d, a, b, mu, D), 2, exAL);
            // cobertura con h en {a,b}
            bool cub = false;
            for (int i = 0; i < NM && !cub; i++)
              if (tr(D, Ms[i], n) && (alin(i, a, true) || alin(i, b, true))) cub = true;
            if (cub) continue;
            fNab++;
            // otra h: todas las h fuera de {n,a,b} que sirven con alguna M
            int sirven = 0;
            for (int i = 0; i < NM; i++)
              if (tr(D, Ms[i], n))
                for (int h = 0; h <= n; h++)
                  if (h != n && h != a && h != b && !(sirven >> h & 1) && alin(i, h, true)) sirven |= 1 << h;
            if (sirven) {
              rOtra++;
              int hmin = __builtin_ctz(sirven), ih = -1;
              porH[hmin]++;
              for (int i = 0; i < NM && ih < 0; i++)
                if (tr(D, Ms[i], n) && alin(i, hmin, true)) ih = i;
              string hs;
              for (int h = 0; h <= n; h++)
                if (sirven >> h & 1) hs += (hs.empty() ? "" : ",") + to_string(h);
              ejemplo("alineada con otra h: " + instTxt(c, d, a, b, mu, D) + "; h que sirven: " + hs + "; con h=" + to_string(hmin) + " sirve M=" + txt(Ms[ih]), 2, exOtra);
              continue;
            }
            Disp Dr = invierte(D);
            if (!continua(Dr, n, Wp)) invSinHip++;
            bool ok = false;
            for (int i = 0; i < NM && !ok; i++)
              if (tr(Dr, Ms[i], n) && (alN[i] || alin(i, a, true) || alin(i, b, true))) ok = true;
            if (ok) {
              rInv++;
              ejemplo("alineada con D invertida y h en {n,a,b}: " + instTxt(c, d, a, b, mu, D), 2, exInv);
              continue;
            }
            for (int i = 0; i < NM && !ok; i++)
              if (tr(Dr, Ms[i], n))
                for (int h = 0; h <= n && !ok; h++)
                  if (alin(i, h, true)) ok = true;
            if (ok) rInvOtra++;
            else rNada++;
          }
        }
      }
  }
  Informe I;
  for (int k = 0; k < 5; k++) {
    if (!pal[k]) continue;
    char r[64];
    snprintf(r, sizeof r, "A c=%d |mu|=%d", c, k);
    I.push_back({r, {{"palabras", pal[k]}, {"disposiciones_D", dis[k]}, {"instancias", ins[k]}, {"sin_LG1", sLG1[k]}, {"sin_AL_h=n", sAL[k]}, {"instancias_subcaso", iSub[k]}, {"sin_AL_en_subcaso", sSub[k]}}});
  }
  if (sinHip)
    for (int k = 0; k < 5; k++) {
      if (!pal[k]) continue;
      char r[64];
      snprintf(r, sizeof r, "A c=%d |mu|=%d sin la hipotesis", c, k);
      I.push_back({r, {{"disposiciones_D", dsh[k]}, {"sin_LG1", shF[k]}}});
    }
  char r[64];
  snprintf(r, sizeof r, "A c=%d control", c);
  I.push_back({r, {{"M_con_AL", conAL}, {"M_con_AL_sin_continuacion", violCor}, {"M_comparadas_h=n", mN}, {"diferencias_h=n", difN}, {"E_del_lema_con_h=n", cheqN}, {"violaciones_con_h=n", violN}, {"violaciones_en_la_cobertura", violC}}});
  string nus;
  for (auto& p : porNu) {
    char b[32];
    snprintf(b, sizeof b, "%s%02d:%lld", nus.empty() ? "" : ",", p.first, p.second);
    nus += b;
  }
  snprintf(r, sizeof r, "A c=%d cobertura", c);
  I.push_back({r, {{"sin_AL_con_n-1_fuera_de_nu", sinN1}, {"sin_h_en_{n,a,b}", fNab}, {"con_otra_h", rOtra}, {"invertida_con_h_en_{n,a,b}", rInv}, {"invertida_con_otra_h", rInvOtra}, {"sin_cadena_alineada", rNada}, {"invertida_sin_hipotesis", invSinHip}}});
  if (!porNu.empty()) {
    Linea Lnu{"A c=" + to_string(c) + " fallas de AL por nu (ab:cantidad)", {}};
    for (auto& p : porNu) Lnu.c.push_back({"nu" + to_string(p.first / 10) + to_string(p.first % 10), p.second});
    I.push_back(Lnu);
  }
  if (!porH.empty()) {
    Linea Lh{"A c=" + to_string(c) + " con otra h: la menor h que sirve", {}};
    for (auto& p : porH) Lh.c.push_back({"h" + to_string(p.first), p.second});
    I.push_back(Lh);
  }
  return I;
}

// ======================= 9. Parte B: el Lema de alineación, recorrido completo =======================
// Recorre toda M, toda h, toda E0 con la condición y todo Q posible.
// E es E0 con z tras Q. Se comprueba M->E.
static Informe parteB(int c) {
  int n = c - 2, z = c - 1, L1 = (1 << (n + 1)) - 1;
  ll pares = 0, conE0 = 0, cheq = 0, viol = 0;
  for (auto& mu : emparejamientos(L1)) {
    Palabra Wp = palabra(L1, mu);
    vector<Disp> E0s = disposiciones(Wp);
    for (int a = 0; a <= n; a++)
      for (int b = a + 1; b <= n; b++) {
        if (tienePar(mu, a, b)) continue;
        for (auto& M : disposiciones(palabra(L1, {{a, b}})))
          for (int h = 0; h <= n; h++) {
            pares++;
            Disp D2;
            int R;
            partesLema(M, h, D2, R);
            bool alguna = false;
            vector<int> Qs;
            for (auto& E0 : E0s)
              if (cumpleAyB(D2, R, h, E0, &Qs)) {
                alguna = true;
                for (int Q : Qs) {
                  cheq++;
                  if (!tr(M, insertaTras(E0, Q, z), z)) viol++;
                }
              }
            if (alguna) conE0++;
          }
      }
  }
  Informe I;
  I.push_back({"B c=" + to_string(c), {{"pares_M_h", pares}, {"pares_con_alguna_E0", conE0}, {"E_comprobadas", cheq}, {"violaciones", viol}}});
  return I;
}

// ======================= 10. Parte C: a lo sumo una pareja en W_c =======================
// Para toda D (sin pedir la hipótesis): M por el Hecho 8 con letra n.
// Después arma E'' con la misma construcción, desde M sin n.
// Ahí la letra nueva es n y la palabra es W'_c. Se comprueban D->M y (M sin n)->E''.
static Informe parteC(int c) {
  int n = c - 2, L2 = (1 << n) - 1, L1 = (1 << (n + 1)) - 1;
  ll casos = 0, malas = 0, f1 = 0, f2 = 0;
  auto ds = emparejamientos(L2);
  for (auto& mu : emparejamientos(L1)) {
    if (mu.size() > 1) continue;
    Palabra Wp = palabra(L1, mu);
    for (int a = 0; a <= n; a++)
      for (int b = a + 1; b <= n; b++) {
        if (tienePar(mu, a, b)) continue;
        Pares nu = {{a, b}};
        Palabra W1 = palabra(L1, nu);
        for (auto& d : ds) {
          if (!compatibles(n, d, a, b, mu)) continue;
          for (auto& D : disposiciones(palabra(L2, d))) {
            casos++;
            Disp M = hecho8(D, n, nu);
            Disp B = quita(M, n);
            Disp E2 = hecho8(B, n, mu);
            if (!esDe(M, W1) || !esDe(E2, Wp)) malas++;
            if (!tr(D, M, n)) f1++;
            if (!tr(B, E2, n)) f2++;
          }
        }
      }
  }
  Informe I;
  I.push_back({"C c=" + to_string(c), {{"disposiciones_D", casos}, {"armadas_fuera_de_la_palabra", malas}, {"fallas_D->M", f1}, {"fallas_(M_sin_n)->E''", f2}}});
  return I;
}

// ======================= 11. Parte D: el Lema de la jugada =======================
// W_{c-2} sin parejas: D es una lista. b<n. p,q: a y b en el orden de D.
// Tirar: D<- es D con q movida junto a p, en el bloque [p q]; M = D<- seguida de n.
// Empujar: D-> es D con p movida junto a q; M = n seguida de D->.
// (a) q suelta en mu, y D-q con continuación E~.
//     E'' es E~ con q tras un servidor del prefijo de D-q hasta p.
// (b) p suelta en mu, y D-p con continuación E~.
//     E'' es E~ con p tras un servidor del prefijo de D-p antes de q.
// Clases (subcaso b<=n-2, con la hipótesis): 0 p y q con pareja en mu; 1 p suelta; 2 q suelta; 3 las dos sueltas.
static Informe parteD(int c) {
  int n = c - 2, L2 = (1 << n) - 1, L1 = (1 << (n + 1)) - 1;
  ll casos = 0, dmT = 0, dmE = 0, cA = 0, fA = 0, cB = 0, fB = 0;
  ll cls[4] = {0}, fT[4] = {0}, fE[4] = {0}, fAmb[4] = {0}, sinQ = 0, sinP = 0, sinPQ = 0, hip = 0;
  int ex0 = 0, ex12 = 0;
  for (auto& mu : emparejamientos(L1)) {
    Palabra Wp = palabra(L1, mu);
    int enMu = letrasDePares(mu);
    for (int a = 0; a <= n - 1; a++)
      for (int b = a + 1; b <= n - 1; b++) {
        if (tienePar(mu, a, b) || !compatibles(n, {}, a, b, mu)) continue;
        for (auto& D : disposiciones(palabra(L2, {}))) {
          casos++;
          vector<int> Ls = listaDe(D);
          int ip = -1, iq = -1;
          for (int i = 0; i < n; i++)
            if (Ls[i] == a || Ls[i] == b) (ip < 0 ? ip : iq) = i;
          int p = Ls[ip], q = Ls[iq];
          vector<int> bT, bE;
          for (int i = 0; i < n; i++) {
            if (i == iq) continue;
            bT.push_back(i == ip ? (1 << p) | (1 << q) : 1 << Ls[i]);
          }
          for (int i = 0; i < n; i++) {
            if (i == ip) continue;
            bE.push_back(i == iq ? (1 << p) | (1 << q) : 1 << Ls[i]);
          }
          Disp DT = deBloques(bT), DE = deBloques(bE);
          vector<int> bMT = bT, bME = bE;
          bMT.push_back(1 << n);
          bME.insert(bME.begin(), 1 << n);
          if (!tr(D, deBloques(bMT), n)) dmT++;
          if (!tr(D, deBloques(bME), n)) dmE++;
          // (a) y (b): construcción explícita
          if (!(enMu >> q & 1)) {
            Disp Et;
            if (continua(quita(D, q), n, palabra(L1 & ~(1 << q), mu), &Et)) {
              cA++;
              int Si = D.pre[ip + 1];
              int Qp = servidor(Si, Et, n);
              if (Qp < 0 || !tr(DT, insertaTras(Et, Qp, q), n)) fA++;
            }
          }
          if (!(enMu >> p & 1)) {
            Disp Et;
            if (continua(quita(D, p), n, palabra(L1 & ~(1 << p), mu), &Et)) {
              cB++;
              int al = D.pre[iq] & ~(1 << p);
              int Qp = servidor(al, Et, n);
              if (Qp < 0 || !tr(DE, insertaTras(Et, Qp, p), n)) fB++;
            }
          }
          // clases en el subcaso
          if (b > n - 2 || !continua(D, n, Wp)) continue;
          hip++;
          int cl = ((enMu >> p & 1) ? 0 : 1) + ((enMu >> q & 1) ? 0 : 2);
          cls[cl]++;
          bool okT = continua(DT, n, Wp), okE = continua(DE, n, Wp);
          if (!okT) fT[cl]++;
          if (!okE) fE[cl]++;
          if (!okT && !okE) {
            fAmb[cl]++;
            if (cl == 0) ejemplo("tirar y empujar fallan, clase 0: " + instTxt(c, {}, a, b, mu, D), 2, ex0);
            else ejemplo("tirar y empujar fallan, clase " + to_string(cl) + ": " + instTxt(c, {}, a, b, mu, D), 3, ex12);
          }
          if (cl == 3) {
            bool rq = continua(quita(D, q), n, palabra(L1 & ~(1 << q), mu));
            bool rp = continua(quita(D, p), n, palabra(L1 & ~(1 << p), mu));
            if (!rq) sinQ++;
            if (!rp) sinP++;
            if (!rq && !rp) sinPQ++;
          }
        }
      }
  }
  Informe I;
  string r = "D c=" + to_string(c);
  I.push_back({r + " lema", {{"casos_b<n", casos}, {"fallas_D->tirar", dmT}, {"fallas_D->empujar", dmE}, {"casos_(a)", cA}, {"fallas_(a)", fA}, {"casos_(b)", cB}, {"fallas_(b)", fB}}});
  I.push_back({r + " subcaso b<=n-2 con hipotesis", {{"instancias", hip}}});
  const char* nom[4] = {"clase0_p_y_q_con_pareja", "clase1_p_suelta", "clase2_q_suelta", "clase3_p_y_q_sueltas"};
  for (int k = 0; k < 4; k++) I.push_back({r + " " + nom[k], {{"instancias", cls[k]}, {"falla_tirar", fT[k]}, {"falla_empujar", fE[k]}, {"fallan_las_dos", fAmb[k]}}});
  I.push_back({r + " dos sueltas", {{"D-q_sin_continuacion", sinQ}, {"D-p_sin_continuacion", sinP}, {"las_dos_sin_continuacion", sinPQ}}});
  return I;
}

// ======================= 12. Parte E: vecinas y genéricas =======================
// Vecinas: W_{c-2} sin parejas, b<n, a y b vecinas en D, con la hipótesis. M = D con [a b] unidas y n al final.
//   Se comprueba D->M, y (M sin n)->E' y M->E'z para toda E' con D->E'.
// Genéricas (dos parejas o más en W_c): x<=n-1 suelta en d, nu y mu. Si D-x conserva la hipótesis,
//   se busca una cadena D-x -> M~ -> E~.
//   Q0: letras anteriores a x en D. Q1: servidor de Q0 en M~. Q2: servidor de Q1 en E~.
//   Se inserta x tras Q0, Q1 y Q2 (Lema H). Se comprueba D->M->E.
//   En el subcaso, con x<=n-2, se busca una M~ de AL' para D-x. Después se sube igual.
static Informe parteE(int c) {
  int n = c - 2, z = c - 1, L2 = (1 << n) - 1, L1 = (1 << (n + 1)) - 1, L = (1 << (n + 2)) - 1;
  ll vCasos = 0, vE = 0, vFallas = 0, gPares = 0, gSinHip = 0, gSinCad = 0, gFallas = 0, sPares = 0, sSinAL = 0, sFallas = 0;
  auto ds = emparejamientos(L2);
  for (auto& mu : emparejamientos(L1)) {
    Palabra Wp = palabra(L1, mu);
    vector<Disp> E1s = disposiciones(Wp);
    int enMu = letrasDePares(mu);
    for (int a = 0; a <= n; a++)
      for (int b = a + 1; b <= n; b++) {
        if (tienePar(mu, a, b)) continue;
        Pares nu = {{a, b}};
        bool sub = a != n - 1 && b != n - 1;
        for (auto& d : ds) {
          if (!compatibles(n, d, a, b, mu)) continue;
          int enD = letrasDePares(d);
          for (auto& D : disposiciones(palabra(L2, d))) {
            if (!continua(D, n, Wp)) continue;
            // vecinas
            if (d.empty() && b < n) {
              vector<int> Ls = listaDe(D);
              int ia = int(find(Ls.begin(), Ls.end(), a) - Ls.begin()), ib = int(find(Ls.begin(), Ls.end(), b) - Ls.begin());
              if (abs(ia - ib) == 1) {
                vCasos++;
                vector<int> bl;
                for (int i = 0; i < n; i++) {
                  if (i == max(ia, ib)) continue;
                  bl.push_back(i == min(ia, ib) ? (1 << a) | (1 << b) : 1 << Ls[i]);
                }
                Disp B = deBloques(bl);
                bl.push_back(1 << n);
                Disp M = deBloques(bl);
                bool ok = tr(D, M, n);
                for (auto& E1 : E1s)
                  if (tr(D, E1, n)) {
                    vE++;
                    vector<int> be(E1.blk, E1.blk + E1.nb);
                    be.push_back(1 << z);
                    if (!tr(B, E1, n) || !tr(M, deBloques(be), z)) ok = false;
                  }
                if (!ok) vFallas++;
              }
            }
            // genéricas
            if (mu.size() < 2) continue;
            for (int x = 0; x <= n - 1; x++) {
              if ((enD >> x & 1) || (enMu >> x & 1) || x == a || x == b) continue;
              gPares++;
              Disp Dx = quita(D, x);
              Palabra Wpx = palabra(L1 & ~(1 << x), mu), W1x = palabra(L1 & ~(1 << x), nu), Wx = palabra(L & ~(1 << x), mu);
              if (!continua(Dx, n, Wpx)) {
                gSinHip++;
                continue;
              }
              int Q0 = 0;
              for (int i = 0; i < D.nb && !(D.blk[i] >> x & 1); i++) Q0 |= D.blk[i];
              vector<Disp> Mts = disposiciones(W1x);
              bool hall = false;
              for (auto& Mt : Mts) {
                Disp Et;
                if (!tr(Dx, Mt, n) || !continua(Mt, z, Wx, &Et)) continue;
                hall = true;
                int Q1 = servidor(Q0, Mt, n), Q2 = Q1 < 0 ? -1 : servidor(Q1, Et, z);
                if (Q1 < 0 || Q2 < 0) gFallas++;
                else {
                  Disp M = insertaTras(Mt, Q1, x), E = insertaTras(Et, Q2, x);
                  if (!tr(D, M, n) || !tr(M, E, z)) gFallas++;
                }
                break;
              }
              if (!hall) gSinCad++;
              if (!sub || x > n - 2) continue;
              sPares++;
              bool hallS = false;
              for (auto& Mt : Mts) {
                Disp Et;
                if (!tr(Dx, Mt, n) || !continua(quita(Mt, n), n, Wpx, &Et)) continue;
                hallS = true;
                int Q1 = servidor(Q0, Mt, n), Q2 = Q1 < 0 ? -1 : servidor(Q1 & ~(1 << n), Et, n);
                if (Q1 < 0 || Q2 < 0) sFallas++;
                else {
                  Disp M = insertaTras(Mt, Q1, x), E2 = insertaTras(Et, Q2, x);
                  if (!tr(D, M, n) || !tr(quita(M, n), E2, n)) sFallas++;
                }
                break;
              }
              if (!hallS) sSinAL++;
            }
          }
        }
      }
  }
  Informe I;
  string r = "E c=" + to_string(c);
  I.push_back({r + " vecinas", {{"casos", vCasos}, {"pares_D_E'", vE}, {"fallas", vFallas}}});
  I.push_back({r + " genericas, |mu|>=2", {{"pares_D_x", gPares}, {"D-x_sin_hipotesis", gSinHip}, {"D-x_sin_cadena", gSinCad}, {"fallas_de_la_insercion", gFallas}}});
  I.push_back({r + " genericas en el subcaso, x<=n-2", {{"pares_D_x_con_hipotesis", sPares}, {"D-x_sin_M_de_AL'", sSinAL}, {"fallas_de_la_subida", sFallas}}});
  return I;
}

// ======================= 13. Parte F: quitar una letra suelta =======================
// Sin nu. Sea D con la hipótesis, y x<=n-1 suelta en d y en mu.
// Pregunta: ¿D-x tiene continuación en W'_c sin x?
// Se separan x=n-1 y x<=n-2.
// Aparte se cuentan los casos con y>x, y<=n-1, suelta en d y en mu.
static Informe parteF(int c) {
  int n = c - 2, L2 = (1 << n) - 1, L1 = (1 << (n + 1)) - 1;
  ll cas[2] = {0}, fal[2] = {0}, casY = 0, falY = 0;
  int ex = 0, exY = 0;
  auto ds = emparejamientos(L2);
  for (auto& mu : emparejamientos(L1)) {
    Palabra Wp = palabra(L1, mu);
    int enMu = letrasDePares(mu);
    for (auto& d : ds) {
      if (!compatibles(n, d, -1, -1, mu)) continue;
      int enD = letrasDePares(d);
      for (auto& D : disposiciones(palabra(L2, d))) {
        if (!continua(D, n, Wp)) continue;
        for (int x = 0; x <= n - 1; x++) {
          if ((enD >> x & 1) || (enMu >> x & 1)) continue;
          int cl = x == n - 1 ? 1 : 0;
          bool hayY = false;
          for (int y = x + 1; y <= n - 1; y++)
            if (!(enD >> y & 1) && !(enMu >> y & 1)) hayY = true;
          cas[cl]++;
          if (hayY) casY++;
          bool ok = continua(quita(D, x), n, palabra(L1 & ~(1 << x), mu));
          if (ok) continue;
          fal[cl]++;
          char buf[64];
          snprintf(buf, sizeof buf, " x=%d", x);
          if (cl == 0) ejemplo("D-x sin continuacion, x<=n-2: " + instTxt(c, d, -1, -1, mu, D) + buf, 2, ex);
          if (hayY) {
            falY++;
            ejemplo("D-x sin continuacion con y>x suelta: " + instTxt(c, d, -1, -1, mu, D) + buf, 2, exY);
          }
        }
      }
    }
  }
  Informe I;
  string r = "F c=" + to_string(c);
  I.push_back({r, {{"casos_x<=n-2", cas[0]}, {"sin_continuacion_x<=n-2", fal[0]}, {"casos_x=n-1", cas[1]}, {"sin_continuacion_x=n-1", fal[1]}, {"casos_con_y>x_suelta", casY}, {"sin_continuacion_con_y>x_suelta", falY}}});
  return I;
}

// ======================= 14. Parte G: z en una punta =======================
// ¿Hay cadena D->M->E con z primera en E? ¿Con z última?
static Informe parteG(int c) {
  int n = c - 2, z = c - 1, L2 = (1 << n) - 1, L1 = (1 << (n + 1)) - 1, L = (1 << (n + 2)) - 1;
  ll ins[5] = {0}, fP[5] = {0}, fU[5] = {0};
  int exP = 0, exU = 0;
  auto ds = emparejamientos(L2);
  for (auto& mu : emparejamientos(L1)) {
    int k = (int)mu.size();
    Palabra Wp = palabra(L1, mu), W = palabra(L, mu);
    for (int a = 0; a <= n; a++)
      for (int b = a + 1; b <= n; b++) {
        if (tienePar(mu, a, b)) continue;
        vector<Disp> Ms = disposiciones(palabra(L1, {{a, b}}));
        int NM = (int)Ms.size();
        vector<char> zp(NM), zu(NM);
        for (int i = 0; i < NM; i++) {
          zp[i] = continuaPunta(Ms[i], z, W, 0);
          zu[i] = continuaPunta(Ms[i], z, W, 1);
        }
        for (auto& d : ds) {
          if (!compatibles(n, d, a, b, mu)) continue;
          for (auto& D : disposiciones(palabra(L2, d))) {
            if (!continua(D, n, Wp)) continue;
            ins[k]++;
            bool okP = false, okU = false;
            for (int i = 0; i < NM && !(okP && okU); i++)
              if ((zp[i] && !okP) || (zu[i] && !okU))
                if (tr(D, Ms[i], n)) {
                  if (zp[i]) okP = true;
                  if (zu[i]) okU = true;
                }
            if (!okP) {
              fP[k]++;
              ejemplo("sin cadena con z primera: " + instTxt(c, d, a, b, mu, D), 1, exP);
            }
            if (!okU) {
              fU[k]++;
              ejemplo("sin cadena con z ultima: " + instTxt(c, d, a, b, mu, D), 1, exU);
            }
          }
        }
      }
  }
  Informe I;
  for (int k = 0; k < 5; k++)
    if (ins[k]) I.push_back({"G c=" + to_string(c) + " |mu|=" + to_string(k), {{"instancias", ins[k]}, {"sin_cadena_z_primera", fP[k]}, {"sin_cadena_z_ultima", fU[k]}}});
  return I;
}

// ======================= 15. Parte H: la Pregunta de las dos sueltas =======================
// W_{c-2} sin parejas, b<=n-2, a y b sueltas en mu, con la hipótesis. p y q: a y b en el orden de D.
// Cuenta las D con D-q sin continuación, con D-p sin continuación y con las dos.
// Esas últimas D se separan por |mu|. También se separan por la vecindad de p y q en D.
// Con p y q vecinas, se comprueba la construcción del §5.3. Usa una continuación de D.
// Sin vecinas, se buscan una cadena y una M de AL'.
static Informe parteH(int c) {
  int n = c - 2, z = c - 1, L2 = (1 << n) - 1, L1 = (1 << (n + 1)) - 1, L = (1 << (n + 2)) - 1;
  ll inst = 0, sinQ = 0, sinP = 0, dos[5] = {0}, vec = 0, vecFallas = 0, noVec = 0, noVecCad = 0, noVecAL = 0;
  int exV = 0, exN = 0;
  vector<Disp> Ds = disposiciones(palabra(L2, {}));
  for (auto& mu : emparejamientos(L1)) {
    int enMu = letrasDePares(mu), k = (int)mu.size();
    Palabra Wp = palabra(L1, mu), W = palabra(L, mu);
    for (int a = 0; a <= n - 2; a++)
      for (int b = a + 1; b <= n - 2; b++) {
        if ((enMu >> a & 1) || (enMu >> b & 1) || !compatibles(n, {}, a, b, mu)) continue;
        Palabra Wa = palabra(L1 & ~(1 << a), mu), Wb = palabra(L1 & ~(1 << b), mu), W1 = palabra(L1, {{a, b}});
        vector<Disp> Ms;  // disposiciones de W_{c-1}; se arman al primer uso
        for (auto& D : Ds) {
          if (!continua(D, n, Wp)) continue;
          inst++;
          vector<int> Ls = listaDe(D);
          int ia = int(find(Ls.begin(), Ls.end(), a) - Ls.begin()), ib = int(find(Ls.begin(), Ls.end(), b) - Ls.begin());
          bool ra = continua(quita(D, a), n, Wa), rb = continua(quita(D, b), n, Wb);
          bool rp = ia < ib ? ra : rb, rq = ia < ib ? rb : ra;
          if (!rq) sinQ++;
          if (!rp) sinP++;
          if (rp || rq) continue;
          dos[k]++;
          if (abs(ia - ib) == 1) {
            vec++;
            Disp Ep;
            continua(D, n, Wp, &Ep);
            vector<int> bl;
            for (int i = 0; i < n; i++) {
              if (i == max(ia, ib)) continue;
              bl.push_back(i == min(ia, ib) ? (1 << a) | (1 << b) : 1 << Ls[i]);
            }
            Disp B = deBloques(bl);
            bl.push_back(1 << n);
            Disp M = deBloques(bl);
            vector<int> be(Ep.blk, Ep.blk + Ep.nb);
            be.push_back(1 << z);
            if (!tr(D, M, n) || !tr(B, Ep, n) || !tr(M, deBloques(be), z)) vecFallas++;
            ejemplo("dos sueltas sin continuacion, vecinas: " + instTxt(c, {}, a, b, mu, D), 2, exV);
          } else {
            noVec++;
            if (Ms.empty()) Ms = disposiciones(W1);
            bool cad = false, al = false;
            for (auto& M : Ms) {
              if (!tr(D, M, n)) continue;
              if (!cad && continua(M, z, W)) cad = true;
              if (!al && continua(quita(M, n), n, Wp)) al = true;
              if (cad && al) break;
            }
            if (cad) noVecCad++;
            if (al) noVecAL++;
            ejemplo("dos sueltas sin continuacion, no vecinas: " + instTxt(c, {}, a, b, mu, D), 3, exN);
          }
        }
      }
  }
  Informe I;
  string r = "H c=" + to_string(c);
  ll todas = dos[0] + dos[1] + dos[2] + dos[3] + dos[4];
  I.push_back({r + " dos sueltas", {{"instancias", inst}, {"D-q_sin_continuacion", sinQ}, {"D-p_sin_continuacion", sinP}, {"las_dos_sin_continuacion", todas}}});
  I.push_back({r + " las dos sin continuacion, por |mu|", {{"mu0", dos[0]}, {"mu1", dos[1]}, {"mu2", dos[2]}, {"mu3", dos[3]}, {"mu4", dos[4]}}});
  I.push_back({r + " las dos sin continuacion, por vecindad", {{"vecinas", vec}, {"fallas_de_las_vecinas", vecFallas}, {"no_vecinas", noVec}, {"no_vecinas_con_cadena", noVecCad}, {"no_vecinas_con_M_de_AL'", noVecAL}}});
  return I;
}

// ======================= 16. Ejemplos =======================
struct Caso {
  int c, n, z, L2, L1, L;
  Pares d, nu, mu;
  Palabra W2, W1, Wp, W;
};
static Caso caso(int c, const char* d, const char* nu, const char* mu) {
  Caso K;
  K.c = c;
  K.n = c - 2;
  K.z = c - 1;
  K.L2 = (1 << K.n) - 1;
  K.L1 = (1 << (K.n + 1)) - 1;
  K.L = (1 << (K.n + 2)) - 1;
  K.d = leePares(d);
  K.nu = leePares(nu);
  K.mu = leePares(mu);
  K.W2 = palabra(K.L2, K.d);
  K.W1 = palabra(K.L1, K.nu);
  K.Wp = palabra(K.L1, K.mu);
  K.W = palabra(K.L, K.mu);
  return K;
}
static const char* sino(bool b) { return b ? "si" : "no"; }
static vector<Disp> continuaciones(const Disp& A, int g, const Palabra& w) {
  vector<Disp> r;
  for (auto& B : disposiciones(w))
    if (tr(A, B, g)) r.push_back(B);
  return r;
}
static string lista(const vector<Disp>& v) {
  string s;
  for (auto& x : v) s += (s.empty() ? "" : " | ") + txt(x);
  return s.empty() ? "ninguna" : s;
}
static void cabecera(const Caso& K, const Disp& D, const char* titulo) {
  printf("-- %s\n", titulo);
  bool comp = K.nu.size() == 1 ? compatibles(K.n, K.d, K.nu[0].first, K.nu[0].second, K.mu) : compatibles(K.n, K.d, -1, -1, K.mu);
  printf("   c=%d d=%s nu=%s mu=%s D=%s; compatibles=%s; D es de W_{c-2}=%s\n", K.c, txtPares(K.d).c_str(), txtPares(K.nu).c_str(), txtPares(K.mu).c_str(), txt(D).c_str(), sino(comp), sino(esDe(D, K.W2)));
}
// M con D->M y M sin n con continuación en W'_c.
static vector<Disp> mDeAL(const Caso& K, const Disp& D) {
  vector<Disp> r;
  for (auto& M : disposiciones(K.W1))
    if (tr(D, M, K.n) && continua(quita(M, K.n), K.n, K.Wp)) r.push_back(M);
  return r;
}
static bool tieneCadena(const Caso& K, const Disp& D, Disp* Ms = nullptr, Disp* Es = nullptr) {
  for (auto& M : disposiciones(K.W1)) {
    Disp E;
    if (tr(D, M, K.n) && continua(M, K.z, K.W, &E)) {
      if (Ms) *Ms = M;
      if (Es) *Es = E;
      return true;
    }
  }
  return false;
}
static void tirarEmpujar(const Caso& K, const Disp& D, Disp& DT, Disp& DE) {
  int a = K.nu[0].first, b = K.nu[0].second;
  vector<int> Ls = listaDe(D);
  int ip = -1, iq = -1;
  for (int i = 0; i < (int)Ls.size(); i++)
    if (Ls[i] == a || Ls[i] == b) (ip < 0 ? ip : iq) = i;
  int p = Ls[ip], q = Ls[iq];
  vector<int> bT, bE;
  for (int i = 0; i < (int)Ls.size(); i++)
    if (i != iq) bT.push_back(i == ip ? (1 << p) | (1 << q) : 1 << Ls[i]);
  for (int i = 0; i < (int)Ls.size(); i++)
    if (i != ip) bE.push_back(i == iq ? (1 << p) | (1 << q) : 1 << Ls[i]);
  DT = deBloques(bT);
  DE = deBloques(bE);
}
static void parteEjemplos() {
  printf("EJEMPLOS\n");
  {  // §4: alineación con h=4
    Caso K = caso(7, "", "34", "03 14 25");
    Disp D = lee("3 0 1 2 4");
    cabecera(K, D, "Ejemplo del Lema de alineacion");
    printf("   continuaciones de D: %s\n", lista(continuaciones(D, K.n, K.Wp)).c_str());
    int nDM = 0;
    for (auto& M : disposiciones(K.W1))
      if (tr(D, M, K.n)) nDM++;
    printf("   M con D->M: %d; M con D->M y M sin n con continuacion: %d\n", nDM, (int)mDeAL(K, D).size());
    Disp M = lee("[3 4] 0 1 2 5"), E0 = lee("[0 3] [1 4] [2 5]");
    Disp D2;
    int R;
    partesLema(M, 4, D2, R);
    vector<int> Qs;
    bool c1 = cumpleAyB(D2, R, 4, E0, &Qs);
    printf("   M=%s h=4: D''=%s R=%s; E0=%s cumple (a) y (b)=%s; Q posibles:", txt(M).c_str(), txt(D2).c_str(), txtSet(R).c_str(), txt(E0).c_str(), sino(c1));
    for (int Q : Qs) printf(" %s", txtSet(Q).c_str());
    printf("\n");
    Disp E = insertaTras(E0, Qs.empty() ? 0 : Qs[0], K.z);
    printf("   E=%s; D->M=%s; M->E=%s; E es de W_c=%s\n", txt(E).c_str(), sino(tr(D, M, K.n)), sino(tr(M, E, K.z)), sino(esDe(E, K.W)));
  }
  {  // filas 1 y 2 del §8; ejemplo 1 del §7.2; subcaso
    Caso K = caso(7, "", "02", "01 23 45");
    Disp D = lee("0 1 4 2 3");
    cabecera(K, D, "Filas 1 y 2 del §8, ejemplo 1 del §7.2 (subcaso: n-1=4 fuera de nu)");
    vector<Disp> C = continuaciones(D, K.n, K.Wp);
    printf("   continuaciones de D: %s\n", lista(C).c_str());
    int cadenas = 0, cadenasConEp = 0, mConEp = 0;
    for (auto& M : disposiciones(K.W1)) {
      if (!tr(D, M, K.n)) continue;
      for (auto& Ep : C)
        if (tr(quita(M, K.n), Ep, K.n)) mConEp++;
      for (auto& E : disposiciones(K.W))
        if (tr(M, E, K.z)) {
          cadenas++;
          Disp E0 = quita(E, K.z);
          for (auto& Ep : C)
            if (esDe(E0, K.Wp) && txt(E0) == txt(Ep)) cadenasConEp++;
        }
    }
    printf("   cadenas (M,E): %d; con E sin z igual a una continuacion de D: %d\n", cadenas, cadenasConEp);
    printf("   pares (M,E') con D->M y (M sin n)->E', E' continuacion de D: %d\n", mConEp);
    vector<Disp> Bs;
    for (auto& B : disposiciones(palabra(K.L2, K.nu)))
      if (tr(B, C[0], K.n)) Bs.push_back(B);
    printf("   disposiciones B de las letras 0..4 con pareja [0 2] y B->E': %s\n", lista(Bs).c_str());
    Disp M = lee("1 [0 2] 3 4 5"), E = lee("[0 1] [2 3] [4 5] 6");
    printf("   M=%s E=%s: D->M=%s M->E=%s\n", txt(M).c_str(), txt(E).c_str(), sino(tr(D, M, K.n)), sino(tr(M, E, K.z)));
    vector<Disp> A = mDeAL(K, D);
    printf("   M de la Pregunta AL': %d; una: %s\n", (int)A.size(), A.empty() ? "-" : txt(A[0]).c_str());
    Disp DT, DE;
    tirarEmpujar(K, D, DT, DE);
    printf("   tirar %s con continuacion=%s; empujar %s con continuacion=%s\n", txt(DT).c_str(), sino(continua(DT, K.n, K.Wp)), txt(DE).c_str(), sino(continua(DE, K.n, K.Wp)));
  }
  {  // fila 7 del §8; ejemplo 2 del §7.2; subcaso
    Caso K = caso(6, "01", "24", "12 34");
    Disp D = lee("[0 1] 3 2");
    cabecera(K, D, "Fila 7 del §8, ejemplo 2 del §7.2 (subcaso: n-1=3 fuera de nu, b=n)");
    printf("   continuaciones de D: %s\n", lista(continuaciones(D, K.n, K.Wp)).c_str());
    for (const char* s : {"0 1 3 2", "1 0 3 2"}) {
      Disp P = lee(s);
      printf("   D partida %s: continuaciones=%s\n", s, lista(continuaciones(P, K.n, K.Wp)).c_str());
    }
    for (const char* s : {"0 1 3 [2 4]", "1 0 3 [2 4]"}) {
      Disp M = lee(s);
      printf("   D partida con [2 4]: M=%s D->M=%s; M sin n con continuacion=%s\n", s, sino(tr(D, M, K.n)), sino(continua(quita(M, K.n), K.n, K.Wp)));
    }
    Disp M = lee("3 0 1 [2 4]"), Ep = lee("[3 4] 0 [1 2]");
    printf("   M=%s: D->M=%s; (M sin n)->%s=%s\n", txt(M).c_str(), sino(tr(D, M, K.n)), txt(Ep).c_str(), sino(tr(quita(M, K.n), Ep, K.n)));
  }
  {  // la hipótesis se pierde: c=6 (fila 8 del §8) y c=7 (fila 9 del §8); §5.5
    Caso K = caso(6, "", "02", "01 24");
    Disp D = lee("0 2 1 3");
    cabecera(K, D, "Fila 8 del §8 y §5.5: quitar la generica 3 pierde la hipotesis (c=6)");
    printf("   continuaciones de D: %s\n", lista(continuaciones(D, K.n, K.Wp)).c_str());
    printf("   D-3=%s; continuaciones: %s\n", txt(quita(D, 3)).c_str(), lista(continuaciones(quita(D, 3), K.n, palabra(K.L1 & ~(1 << 3), K.mu))).c_str());
    Caso K2 = caso(7, "", "02", "01 24");
    Disp D2 = lee("0 2 4 1 3");
    cabecera(K2, D2, "Fila 9 del §8 y §5.5: quitar la generica 3 pierde la hipotesis (c=7, subcaso)");
    vector<Disp> C2 = continuaciones(D2, K2.n, K2.Wp);
    printf("   continuaciones de D: %d; una: %s\n", (int)C2.size(), C2.empty() ? "-" : txt(C2[0]).c_str());
    printf("   3 [0 1] 5 [2 4] es continuacion=%s\n", sino(tr(D2, lee("3 [0 1] 5 [2 4]"), K2.n)));
    string gen;
    int enMu = letrasDePares(K2.mu);
    for (int x = 0; x <= K2.n - 1; x++)
      if (!(enMu >> x & 1) && x != 0 && x != 2) gen += to_string(x) + " ";
    printf("   genericas <= n-1: %s\n", gen.c_str());
    printf("   D-3=%s con continuacion=%s\n", txt(quita(D2, 3)).c_str(), sino(continua(quita(D2, 3), K2.n, palabra(K2.L1 & ~(1 << 3), K2.mu))));
    Caso K3 = caso(7, "", "", "01 25");
    cabecera(K3, D2, "Fila 10 del §8: falla x=3 aunque 4 tambien es suelta");
    printf("   D con continuacion=%s; D-3 con continuacion=%s; D-4 con continuacion=%s\n", sino(continua(D2, K3.n, K3.Wp)), sino(continua(quita(D2, 3), K3.n, palabra(K3.L1 & ~(1 << 3), K3.mu))), sino(continua(quita(D2, 4), K3.n, palabra(K3.L1 & ~(1 << 4), K3.mu))));
  }
  {  // fila 12 del §8; ejemplo 4 del §7.2
    Caso K = caso(8, "", "34", "01 25 46");
    Disp D = lee("3 0 2 5 1 4");
    cabecera(K, D, "Fila 12 del §8, ejemplo 4 del §7.2: p=3 suelta, q=4 con pareja; tirar y empujar fallan");
    printf("   D con continuacion=%s\n", sino(continua(D, K.n, K.Wp)));
    Disp DT, DE;
    tirarEmpujar(K, D, DT, DE);
    printf("   tirar %s con continuacion=%s; empujar %s con continuacion=%s\n", txt(DT).c_str(), sino(continua(DT, K.n, K.Wp)), txt(DE).c_str(), sino(continua(DE, K.n, K.Wp)));
    printf("   D-3 con continuacion=%s\n", sino(continua(quita(D, 3), K.n, palabra(K.L1 & ~(1 << 3), K.mu))));
    vector<Disp> A = mDeAL(K, D);
    printf("   M de la Pregunta AL': %d; una: %s\n", (int)A.size(), A.empty() ? "-" : txt(A[0]).c_str());
  }
  {  // tres parejas, tirar y empujar fallan; fila 5 del §8 y ejemplo 3 del §7.2
    Caso K = caso(7, "", "01", "04 15 23");
    for (const char* s : {"0 2 4 1 3", "2 0 4 1 3"}) {
      Disp D = lee(s);
      cabecera(K, D, "Fila 5 del §8, ejemplo 3 del §7.2: jugadas con n en cualquier lugar");
      printf("   D con continuacion=%s\n", sino(continua(D, K.n, K.Wp)));
      Disp DT, DE;
      tirarEmpujar(K, D, DT, DE);
      printf("   tirar %s con continuacion=%s; empujar %s con continuacion=%s\n", txt(DT).c_str(), sino(continua(DT, K.n, K.Wp)), txt(DE).c_str(), sino(continua(DE, K.n, K.Wp)));
      int fam = 0, conDM = 0, conCad = 0;
      for (const Disp* B : {&DT, &DE})
        for (int t = 0; t <= B->nb; t++) {
          vector<int> bl(B->blk, B->blk + B->nb);
          bl.insert(bl.begin() + t, 1 << K.n);
          Disp M = deBloques(bl);
          fam++;
          if (!tr(D, M, K.n)) continue;
          conDM++;
          if (continua(M, K.z, K.W)) conCad++;
        }
      Disp Mc, Ec;
      bool hay = tieneCadena(K, D, &Mc, &Ec);
      printf("   familia (tirar o empujar, n en todo lugar): %d M; con D->M: %d; con continuacion en W_c: %d\n", fam, conDM, conCad);
      printf("   D tiene cadena=%s: M=%s E=%s\n", sino(hay), hay ? txt(Mc).c_str() : "-", hay ? txt(Ec).c_str() : "-");
    }
  }
  {  // fila 6 del §8: M fija
    Caso K = caso(5, "", "12", "01 23");
    Disp D = lee("2 1 0");
    cabecera(K, D, "Fila 6 del §8: M creciente con [1 2] y n en cualquier lugar");
    printf("   D con continuacion=%s\n", sino(continua(D, K.n, K.Wp)));
    for (const char* s : {"3 0 [1 2]", "0 3 [1 2]", "0 [1 2] 3"}) {
      Disp M = lee(s);
      printf("   M=%s: D->M=%s; M con continuacion en W_c=%s\n", s, sino(tr(D, M, K.n)), sino(continua(M, K.z, K.W)));
    }
    Disp Mc, Ec;
    bool hay = tieneCadena(K, D, &Mc, &Ec);
    printf("   D tiene cadena=%s: M=%s E=%s\n", sino(hay), hay ? txt(Mc).c_str() : "-", hay ? txt(Ec).c_str() : "-");
  }
  {  // fila 11 del §8: dos parejas en W_{c-1}, el sistema 046 156 017 237 457
    printf("-- Fila 11 del §8: dos parejas en W_{c-1}, sistema 046 156 017 237 457, c=7\n");
    int n = 5, z = 6;
    Palabra W1 = palabra(63, leePares("04 15")), Wp = palabra(63, leePares("01 23 45")), W = palabra(127, leePares("01 23 45"));
    Disp D = lee("0 1 2 3 4");
    printf("   D=%s; continuaciones en W'_7: %s\n", txt(D).c_str(), lista(continuaciones(D, n, Wp)).c_str());
    vector<Disp> Ms = continuaciones(D, n, W1);
    printf("   M con D->M: %s\n", lista(Ms).c_str());
    int conC = 0;
    for (auto& M : Ms)
      if (continua(M, z, W)) conC++;
    printf("   de ellas con continuacion en W_7: %d\n", conC);
    int listas = 0, conCad = 0;
    string una;
    for (auto& Dl : disposiciones(palabra(31, {})))
      for (auto& M : disposiciones(W1)) {
        Disp E;
        if (tr(Dl, M, n) && continua(M, z, W, &E)) {
          conCad++;
          if (una.empty()) una = txt(Dl) + " -> " + txt(M) + " -> " + txt(E);
          break;
        }
      }
    listas = (int)disposiciones(palabra(31, {})).size();
    printf("   listas D de 0..4 con cadena: %d de %d; una: %s\n", conCad, listas, una.c_str());
  }
  {  // §3: LG1 sin la hipótesis; el ejemplo de la revisión, con la definición literal
    bool antes = LITERAL;
    LITERAL = true;
    Caso K = caso(9, "", "67", "01 25 36 47");
    Disp D = lee("0 2 3 4 6 1 5");
    cabecera(K, D, "§3: LG1 sin la hipotesis, ejemplo de la revision (definicion literal)");
    int nE = 0, cE = 0, nM = 0, cM = 0, cad = 0;
    for (auto& E : disposiciones(K.Wp)) {
      nE++;
      if (trLiteral(D, E, K.n)) cE++;
    }
    vector<Disp> Es = disposiciones(K.W);
    for (auto& M : disposiciones(K.W1)) {
      nM++;
      if (!trLiteral(D, M, K.n)) continue;
      cM++;
      for (auto& E : Es)
        if (trLiteral(M, E, K.z)) cad++;
    }
    printf("   disposiciones de W'_9: %d; continuaciones de D: %d\n", nE, cE);
    printf("   disposiciones de W_8: %d; M con D->M: %d; disposiciones de W_9: %d; cadenas (M,E): %d\n", nM, cM, (int)Es.size(), cad);
    LITERAL = antes;
  }
}

// El contraejemplo de la Pregunta de las dos sueltas (§5.4), con la definición literal.
// Recorre todas las disposiciones de cada palabra y usa la transición literal.
static void contraejemploDosSueltas() {
  bool antes = LITERAL;
  LITERAL = true;
  Caso K = caso(9, "", "04", "12 35");
  Disp D = lee("1 3 5 0 4 2 6");
  cabecera(K, D, "Fila 13 del §8 y §5.4: la Pregunta de las dos sueltas falla con c=9 (definicion literal)");
  int enMu = letrasDePares(K.mu);
  vector<int> Ls = listaDe(D);
  int i0 = int(find(Ls.begin(), Ls.end(), 0) - Ls.begin()), i4 = int(find(Ls.begin(), Ls.end(), 4) - Ls.begin());
  printf("   b=4<=n-2=%d: %s; 0 y 4 sueltas en mu: %s; lugares de 0 y 4 en D: %d y %d\n", K.n - 2, sino(4 <= K.n - 2), sino(!(enMu & 1) && !(enMu >> 4 & 1)), i0 + 1, i4 + 1);
  int nE = 0;
  vector<Disp> C;
  for (auto& E : disposiciones(K.Wp)) {
    nE++;
    if (trLiteral(D, E, K.n)) C.push_back(E);
  }
  printf("   (a) disposiciones de W'_9: %d; continuaciones de D: %d\n", nE, (int)C.size());
  Disp Ep = lee("[1 2] 4 6 7 0 [3 5]");
  printf("   E'=%s: es de W'_9=%s; D->E'=%s\n", txt(Ep).c_str(), sino(esDe(Ep, K.Wp)), sino(trLiteral(D, Ep, K.n)));
  for (int x : {4, 0}) {
    Disp Dx = quita(D, x);
    Palabra Wx = palabra(K.L1 & ~(1 << x), K.mu);
    int tot = 0, con = 0;
    for (auto& Y : disposiciones(Wx)) {
      tot++;
      if (trLiteral(Dx, Y, K.n)) con++;
    }
    printf("   (%c) D-%d=%s: disposiciones de W'_9 sin %d: %d; continuaciones: %d\n", x == 4 ? 'b' : 'c', x, txt(Dx).c_str(), x, tot, con);
  }
  Disp M = lee("1 3 5 [0 4] 2 6 7"), B = quita(M, K.n);
  vector<int> be(Ep.blk, Ep.blk + Ep.nb);
  be.push_back(1 << K.z);
  Disp E = deBloques(be);
  printf("   vecinas: M=%s es de W_8=%s; D->M=%s; M sin n=%s; (M sin n)->E'=%s\n", txt(M).c_str(), sino(esDe(M, K.W1)), sino(trLiteral(D, M, K.n)), txt(B).c_str(), sino(trLiteral(B, Ep, K.n)));
  printf("   vecinas: E=%s es de W_9=%s; M->E=%s\n", txt(E).c_str(), sino(esDe(E, K.W)), sino(trLiteral(M, E, K.z)));
  LITERAL = antes;
}

// ======================= 17. Autoprueba =======================
static void autoprueba() {
  printf("AUTOPRUEBA\n");
  // 1. Gale: tabla contra la definición literal, todo par de subconjuntos de {0..9}.
  ll difG = 0, pares = 0;
  for (int X = 0; X < 1024; X++)
    for (int Y = 0; Y < 1024; Y++) {
      int a[16], b[16];
      int na = aLista(X, a), nb = aLista(Y, b);
      pares++;
      if (gale(X, Y) != galeLiteral(a, na, b, nb)) difG++;
    }
  printf("Gale: pares=%lld diferencias=%lld\n", pares, difG);
  // Emparejamientos de k letras, con k = 0..9: números telefónicos.
  // Son 1, 1, 2, 4, 10, 26, 76, 232, 764 y 2620.
  {
    const ll esperado[10] = {1, 1, 2, 4, 10, 26, 76, 232, 764, 2620};
    ll dif = 0;
    for (int k = 0; k <= 9; k++) {
      auto v = emparejamientos((1 << k) - 1);
      bool bien = (ll)v.size() == esperado[k];
      for (auto& p : v) {
        int u = 0;
        for (auto& q : p) {
          if (q.first >= q.second || (u >> q.first & 1) || (u >> q.second & 1)) bien = false;
          u |= (1 << q.first) | (1 << q.second);
        }
      }
      if (!bien) dif++;
    }
    printf("Emparejamientos de 0 a 9 letras: cantidades y forma, diferencias=%lld\n", dif);
  }
  // 2. Disposiciones: generador rápido contra el literal, todo emparejamiento de k<=8 letras.
  ll pal = 0, difD = 0, tot = 0;
  for (int k = 1; k <= 8; k++)
    for (auto& p : emparejamientos((1 << k) - 1)) {
      Palabra w = palabra((1 << k) - 1, p);
      LITERAL = false;
      vector<Disp> A = disposiciones(w);
      LITERAL = true;
      vector<Disp> B = disposiciones(w);
      LITERAL = false;
      auto clave = [](const vector<Disp>& v) {
        vector<vector<int>> r;
        for (auto& d : v) r.push_back(vector<int>(d.blk, d.blk + d.nb));
        sort(r.begin(), r.end());
        return r;
      };
      auto ka = clave(A), kb = clave(B);
      pal++;
      tot += A.size();
      bool distintas = adjacent_find(ka.begin(), ka.end()) == ka.end();
      if (ka != kb || !distintas) difD++;
    }
  printf("Disposiciones: palabras=%lld disposiciones=%lld diferencias=%lld\n", pal, tot, difD);
  // 3. Transición y continuación: rápida contra literal, en los pares que usa el control, c<=6.
  ll parT = 0, difT = 0, parC = 0, difC = 0;
  for (int c = 4; c <= 6; c++) {
    int n = c - 2, z = c - 1, L2 = (1 << n) - 1, L1 = (1 << (n + 1)) - 1, L = (1 << (n + 2)) - 1;
    for (auto& mu : emparejamientos(L1)) {
      Palabra Wp = palabra(L1, mu), W = palabra(L, mu);
      vector<Disp> E1s = disposiciones(Wp), Es = disposiciones(W);
      for (int a = 0; a <= n; a++)
        for (int b = a + 1; b <= n; b++) {
          if (tienePar(mu, a, b)) continue;
          vector<Disp> Ms = disposiciones(palabra(L1, {{a, b}}));
          for (auto& d : emparejamientos(L2)) {
            if (!compatibles(n, d, a, b, mu)) continue;
            for (auto& D : disposiciones(palabra(L2, d))) {
              for (auto& M : Ms) {
                parT++;
                if (trRapida(D, M, n) != trLiteral(D, M, n)) difT++;
              }
              for (auto& E : E1s) {
                parT++;
                if (trRapida(D, E, n) != trLiteral(D, E, n)) difT++;
              }
              parC++;
              LITERAL = true;
              bool l = continua(D, n, Wp);
              LITERAL = false;
              if (l != continua(D, n, Wp)) difC++;
            }
          }
          for (auto& M : Ms) {
            Disp B = quita(M, n);
            for (auto& E : Es) {
              parT++;
              if (trRapida(M, E, z) != trLiteral(M, E, z)) difT++;
            }
            for (auto& E : E1s) {
              parT++;
              if (trRapida(B, E, n) != trLiteral(B, E, n)) difT++;
            }
            for (int lugar = -1; lugar <= 1; lugar++) {
              parC++;
              LITERAL = true;
              bool l = lugar < 0 ? continua(M, z, W) : continuaPunta(M, z, W, lugar);
              LITERAL = false;
              bool r = lugar < 0 ? continua(M, z, W) : continuaPunta(M, z, W, lugar);
              if (l != r) difC++;
            }
            for (int h = 0; h <= n; h++) {
              parC++;
              LITERAL = true;
              bool l = alinea(M, h, Wp, z, nullptr);
              LITERAL = false;
              if (l != alinea(M, h, Wp, z, nullptr)) difC++;
            }
          }
        }
    }
  }
  printf("Transicion rapida contra literal, c<=6: pares=%lld diferencias=%lld\n", parT, difT);
  printf("Busquedas rapidas contra recorrido literal, c<=6: casos=%lld diferencias=%lld\n", parC, difC);
  // 4. Las partes con c<=7, rehechas en modo literal. La parte A incluye LG1 sin la hipótesis.
  for (int c = 4; c <= 7; c++) {
    vector<pair<string, Informe (*)(int)>> partes = {
        {"A", [](int c) { return parteA(c, 0, 4, 1, true); }}, {"B", parteB}, {"C", parteC}, {"D", parteD}, {"E", parteE}, {"F", parteF}, {"G", parteG}, {"H", parteH}};
    for (auto& p : partes) {
      if ((p.first == "D" || p.first == "H") && c < 5) continue;
      LITERAL = false;
      Informe r = p.second(c);
      LITERAL = true;
      Informe l = p.second(c);
      LITERAL = false;
      printf("Parte %s, c=%d, modo literal: %s\n", p.first.c_str(), c, iguales(r, l) ? "coincide" : "DIFIERE");
      if (!iguales(r, l)) {
        imprime(r);
        imprime(l);
      }
    }
  }
}

// ======================= 18. Principal =======================
int main(int argc, char** argv) {
  preparaGale();
  string modo = argc > 1 ? argv[1] : "";
  clock_t t0 = clock();
  if (modo == "autoprueba") {
    autoprueba();
  } else if (modo == "datos") {
    GUARDA_EJEMPLOS = true;
    for (int c = 4; c <= 8; c++) {
      clock_t t = clock();
      Informe I = parteA(c, 0, 4, 1, true);
      imprime(I);
      printf("   (parte A, c=%d: %.1f s)\n", c, double(clock() - t) / CLOCKS_PER_SEC);
    }
    for (int c = 4; c <= 7; c++) imprime(parteB(c));
    for (int c = 4; c <= 8; c++) imprime(parteC(c));
    for (int c = 5; c <= 8; c++) imprime(parteD(c));
    for (int c = 4; c <= 8; c++) imprime(parteE(c));
    for (int c = 4; c <= 8; c++) imprime(parteF(c));
    for (int c = 4; c <= 8; c++) imprime(parteG(c));
    for (int c = 5; c <= 8; c++) imprime(parteH(c));
    printf("EJEMPLOS HALLADOS EN LOS RECORRIDOS\n");
    for (auto& s : EJEMPLOS) printf("   %s\n", s.c_str());
    parteEjemplos();
  } else if (modo == "nueve") {
    GUARDA_EJEMPLOS = true;
    int paso = argc > 2 ? atoi(argv[2]) : 1;
    if (paso > 1) printf("MUESTRA: una de cada %d cimas mu\n", paso);
    imprime(parteA(9, 2, 4, paso, true));
    printf("EJEMPLOS HALLADOS EN EL RECORRIDO\n");
    for (auto& s : EJEMPLOS) printf("   %s\n", s.c_str());
  } else if (modo == "dos") {
    GUARDA_EJEMPLOS = true;
    int c = argc > 2 ? atoi(argv[2]) : 9;
    contraejemploDosSueltas();
    imprime(parteH(c));
    printf("EJEMPLOS HALLADOS EN EL RECORRIDO\n");
    for (auto& s : EJEMPLOS) printf("   %s\n", s.c_str());
  } else if (modo == "parte" && argc > 3) {  // una parte con un c: ./control_lg1 parte A 7 [literal]
    GUARDA_EJEMPLOS = true;
    char p = argv[2][0];
    int c = atoi(argv[3]);
    LITERAL = argc > 4;
    Informe I = p == 'A' ? parteA(c, 0, 4, 1, true) : p == 'B' ? parteB(c) : p == 'C' ? parteC(c) : p == 'D' ? parteD(c) : p == 'E' ? parteE(c) : p == 'F' ? parteF(c) : p == 'G' ? parteG(c) : parteH(c);
    imprime(I);
    for (auto& s : EJEMPLOS) printf("   %s\n", s.c_str());
  } else if (modo == "ejemplos") {
    parteEjemplos();
  } else {
    fprintf(stderr, "uso: %s autoprueba | datos | nueve [k] | dos [c] | parte X c [literal] | ejemplos\n", argv[0]);
    return 1;
  }
  printf("FIN. Procesador: %.1f s\n", double(clock() - t0) / CLOCKS_PER_SEC);
  return 0;
}
