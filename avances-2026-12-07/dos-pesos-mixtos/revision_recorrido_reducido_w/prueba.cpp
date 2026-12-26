// prueba.cpp - Cruza el decisor con la definicion literal, en ventanas abstractas al azar.
// Uso: prueba L cantidad semilla [f]    f: solo ventanas de tipo F, donde hay fallas
#include "decide.h"
#include <random>
static void bloques(int N, const Pal& P, std::vector<int>& b) {
  b.clear(); int h = 0;
  for (int j = 0; j < P.npar; j++) { b.push_back(1<<P.a[j] | 1<<P.b[j]); h |= b.back(); }
  for (int z = 0; z < N; z++) if (!(h>>z&1)) b.push_back(1<<z);
  std::sort(b.begin(), b.end());
}
int main(int ac, char** av) {
  inicia(); int L = atoi(av[1]); long n = atol(av[2]); std::mt19937 g(atoi(av[3])); bool F = ac > 4;
  auto azar = [&](int N, int k) { std::vector<int> p(N); for (int i=0;i<N;i++) p[i]=i; std::shuffle(p.begin(),p.end(),g);
    Pal P; P.npar=k; for (int j=0;j<k;j++){P.a[j]=std::min(p[2*j],p[2*j+1]);P.b[j]=std::max(p[2*j],p[2*j+1]);} return P; };
  Cadena K; long cont=0, cad=0, fal=0, dif=0;
  for (long i = 0; i < n; i++) {
    Pal pc = azar(L, F ? 0 : g()%3), pb = azar(L+1, F ? 2 : g()%3), pe = azar(L+2, F ? 2 : g()%3);
    if (F) { pb.a[0]=0; pb.b[0]=L-1; pb.a[1]=1; pb.b[1]=L; if (g()%2) { pb.b[0]=L; pb.b[1]=L-1; }
      pe.a[0]=0; pe.b[0]=1; int x=2+g()%(L-3), y=2+g()%(L-3); if (x==y) { i--; continue; } pe.a[1]=std::min(x,y); pe.b[1]=std::max(x,y); }
    std::vector<int> c, b, e; bloques(L,pc,c); std::shuffle(c.begin(),c.end(),g); bloques(L+1,pb,b);
    if (F) { // la forma (F) del Teorema del esqueleto: {u,v} antes que {x,y}, y t al final
      std::vector<int> lug(L); for (int j=0;j<(int)c.size();j++) for (int z=0;z<L;z++) if (c[j]>>z&1) lug[z]=j;
      int X=pe.a[1], Y=pe.b[1];
      if (!(std::max(lug[0],lug[1])<std::min(lug[X],lug[Y]) && std::max(lug[X],lug[Y])<lug[L-1])) { i--; continue; } }
    bool lc=false, lk=false;
    do { if (!transL(c.data(),c.size(),b.data(),b.size(),L)) continue; lc = true;
      bloques(L+2,pe,e);
      do if (transL(b.data(),b.size(),e.data(),e.size(),L+1)) { lk = true; break; } while (std::next_permutation(e.begin(),e.end()));
    } while (!lk && std::next_permutation(b.begin(),b.end()));
    Origen O; int lista[18]; armaOrigen(c.data(),c.size(),L,O,lista);
    K.ventana(L,pb,pe); K.prepara(O,lista);
    bool kc = K.continuacion(); bool A = K.metodoA(-1)==1; bool ca = !A || certificado(c.data(),c.size(),K);
    K.prepara(O,lista); bool Bm = K.metodoB(); bool cb = !Bm || certificado(c.data(),c.size(),K);
    if (kc!=lc || A!=lk || Bm!=lk || !ca || !cb) dif++;
    cont+=lc; cad+=lk; fal+=lc&&!lk;
  }
  printf("L=%d c=%d %s: casos %ld, con continuacion %ld, con cadena %ld, fallas %ld, diferencias %ld\n",L,L+2,F?"tipo F":"al azar",n,cont,cad,fal,dif);
}
