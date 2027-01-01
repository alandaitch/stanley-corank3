// minimas.cpp - Palabras minimas del regimen, a anterior a b, con k letras de mas y hasta 3 parejas.
// Decide cada palabra con pesos concretos y el decisor propio. Uso: minimas kmax salida
#include "palabras.h"
#include <unordered_map>
static Paso P; static std::unordered_map<std::string,bool> memo;
static bool tiene(const Word& w) {
  std::string s = texto(w); auto it = memo.find(s); if (it != memo.end()) return it->second;
  // pesos: por clase, en el orden de la palabra
  int cnt[5]={0}; for (int t : w) { if (t<5) cnt[t]++; if (t>=100) { int x=(t-100)/10,y=(t-100)%10; if (x<5) cnt[x]++; if (y<5) cnt[y]++; } }
  int base[5], esp[4], q=0; for (int j=0;j<5;j++) { base[j]=q; q+=cnt[j]; if (j<4) esp[j]=q++; }
  auto letra=[&](int x){ return x<5 ? base[x]++ : esp[x-5]; };
  int C[17], n=0;
  for (int t : w) { if (t<100) C[n++]=1<<letra(t); else { int x=letra((t-100)/10); int y=letra((t-100)%10); C[n++]=1<<x|1<<y; } }
  Origen O; int li[18], or_[18]; armaOrigen(C,n,q,O,li); or_[0]=q; for (int i=0;i<q;i++) or_[i+1]=li[i];
  Pal D; D.npar=2; D.a[0]=esp[0]; D.b[0]=esp[1]; D.a[1]=esp[2]; D.b[1]=esp[3];
  P.prepara(q,D,or_); P.origen(&O); bool r=P.hay(); return memo[s]=r;
}
static bool minima(const Word& w) {
  if (!tiene(w)) return false;
  for (size_t i=0;i<w.size();i++) { int t=w[i];
    if (t<5) { Word z=w; z.erase(z.begin()+i); if (tiene(z)) return false; }
    if (t>=100) { int x=(t-100)/10,y=(t-100)%10; Word z=w; z[i]=x; z.insert(z.begin()+i+1,y); if (tiene(z)) return false; z[i]=y; z[i+1]=x; if (tiene(z)) return false; } }
  return true;
}
static long tot, con, mi[5]; static FILE* F; static int K;
static void rec(Word& w, int k, int esp, int np) {   // esp: mascara de a,b,e,f puestas
  if (k==K && esp==15) { tot++; if (tiene(w)) { con++; if (minima(w)) { mi[np]++; fprintf(F,"%d %s\n",K,texto(w).c_str()); } } }
  auto vale=[&](int x){ int j=x-5; if (esp>>j&1) return false; if (j==0) return true; if (!(esp&1)) return false; if (j==1) return (esp&12)==12; return !(esp&2); };
  for (int x=0;x<9;x++) { if (x<5 ? k==K : !vale(x)) continue; w.push_back(x); rec(w,k+(x<5),x<5?esp:esp|1<<(x-5),np); w.pop_back(); }
  if (np<3) for (int x=0;x<5;x++) for (int y=x;y<9;y++) { int nk=k+1+(y<5); if (nk>K || (y>=5 && !vale(y))) continue; w.push_back(100+10*x+y); rec(w,nk,y<5?esp:esp|1<<(y-5),np+1); w.pop_back(); }
}
int main(int ac, char** av) { inicia(); F=fopen(av[2],"w"); for (K=0;K<=atoi(av[1]);K++) { tot=con=0; memset(mi,0,sizeof mi); Word w; rec(w,0,0,0);
  printf("k=%d: palabras %ld, con continuacion %ld, minimas con 0,1,2,3 parejas: %ld %ld %ld %ld\n",K,tot,con,mi[0],mi[1],mi[2],mi[3]); } fclose(F); }
