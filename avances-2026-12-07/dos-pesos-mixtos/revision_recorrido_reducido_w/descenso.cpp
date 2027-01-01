// descenso.cpp - Ensaya los pasos 2 a 9 de la Proposicion RW sobre disposiciones concretas.
// Uso: descenso fallas c gen            toda falla con una pareja y gen genericas (p anterior a h)
//      descenso azar L parejas n semilla  disposiciones al azar del regimen, con continuacion
#include "ventanas.h"
#include <random>
static std::mt19937 rg(1);
struct D_ { Ven w; int C[17], nb; };
static Cadena K;
static void prep(const D_& d) { static Origen O; int li[18]; armaOrigen(d.C,d.nb,d.w.L,O,li); K.ventana(d.w.L,palB(d.w),palE(d.w)); K.prepara(O,li); }
// Restringe a las letras de M. Una pareja con una sola letra en M queda suelta.
static D_ restringe(const D_& d, int M) {
  D_ r; r.w=d.w; int nu[17], k=0; for (int z=0;z<d.w.L;z++) { nu[z]=k; if (M>>z&1) k++; } r.w.L=k; r.w.c=k+2;
  int* c[8]={&r.w.u,&r.w.v,&r.w.x,&r.w.y,&r.w.p,&r.w.h,&r.w.r,&r.w.s}; for (int* x:c) *x=nu[*x];
  r.nb=0; for (int i=0;i<d.nb;i++) { int m=0; for (int z=0;z<d.w.L;z++) if ((d.C[i]&M)>>z&1) m|=1<<nu[z]; if (m) r.C[r.nb++]=m; } return r; }
static long nn,malC,malK,malG,malE,malT,malR,maxg,maxk,maxc,par0[4],hist[5];
static void ensaya(const D_& d, bool falla) {
  // Paso 2: descenso al azar por reducciones. Las letras conservan su rotulo. S: bloques; M: letras que quedan.
  std::vector<int> S(d.C,d.C+d.nb); int esp=1<<d.w.p|1<<d.w.h|1<<d.w.r|1<<d.w.s, T=(1<<d.w.L)-1;
  auto tiene=[&](const std::vector<int>& s){ int M=0; D_ e=d; e.nb=0; for (int b:s) { M|=b; e.C[e.nb++]=b; }
    // u, v, x, y pueden faltar: solo importa el paso C -> B
    D_ r=restringe(e,M); static Origen O; int li[18]; armaOrigen(r.C,r.nb,r.w.L,O,li); int o[18]; o[0]=r.w.L; for (int i=0;i<r.w.L;i++) o[i+1]=li[i];
    static Paso P; P.prepara(r.w.L,palB(r.w),o); P.origen(&O); return P.hay(); };
  for (;;) { std::vector<std::vector<int>> R; for (size_t i=0;i<S.size();i++) { int q=S[i];
      if (__builtin_popcount(q)==1) { if (!(q&esp)) { auto z=S; z.erase(z.begin()+i); R.push_back(z); } }
      else { int x=q&-q,y=q^x; auto z=S; z[i]=x; z.insert(z.begin()+i+1,y); R.push_back(z); std::swap(z[i],z[i+1]); R.push_back(z); } }
    std::shuffle(R.begin(),R.end(),rg); bool b=false; for (auto& z:R) if (tiene(z)) { S=z; b=true; break; } if (!b) break; }
  nn++; int M0=0,np=0; for (int b:S) { M0|=b; np+=__builtin_popcount(b)==2; } int k=__builtin_popcount(M0&~esp);
  int par=0; for (int i=0;i<d.nb;i++) if (__builtin_popcount(d.C[i])==2) par|=d.C[i];
  int M=d.w.esp|par|M0; D_ e=restringe(d,M); int g=__builtin_popcount(M&~d.w.esp&~par);
  for (int j=0;j<e.w.npar;j++) { int c=0; for (int z=0;z<d.w.L;z++) if (z<d.w.a[j]&&M>>z&1) c++; e.w.a[j]=c; c=0; for (int z=0;z<d.w.b[j];z++) if (M>>z&1) c++; e.w.b[j]=c; }
  prep(e); if (!K.continuacion()) malC++; if (falla && K.metodoB()) malE++;            // pasos 5 y 4
  if (k>4 || (np==0&&k>3)) malK++; if (g>3) malG++;                                    // U, U0 y paso 7
  if (np>1) malT++; int gen=M&~d.w.esp&~par; if (gen&~M0) malR++;                       // D1 y paso 6
  maxg=std::max(maxg,(long)g); maxk=std::max(maxk,(long)k); maxc=std::max(maxc,(long)e.w.c); par0[np]++; hist[std::min(g,4)]++;
}
static void informe(const char* t) { printf("%s: ensayos %ld; C' sin continuacion %ld; C' con cadena %ld; k fuera de cota %ld; g>3 %ld; dos parejas o mas en C0 %ld; generica fuera de C0 %ld; max g %ld, max k %ld, max c' %ld; C0 con 0/1 parejas %ld/%ld; g=0..3: %ld %ld %ld %ld\n",t,nn,malC,malE,malK,malG,malT,malR,maxg,maxk,maxc,par0[0],par0[1],hist[0],hist[1],hist[2],hist[3]); }
int main(int ac, char** av) { inicia();
  if (av[1][0]=='f') { int c=atoi(av[2]), ge=atoi(av[3]); std::vector<D_> L;
    auto fn=[&](const Ven& w,const int* C,int nb){ D_ d; d.w=w; d.nb=nb; memcpy(d.C,C,sizeof(int)*nb); prep(d); if (!K.cadena(40) && K.continuacion()) L.push_back(d); };
    ventanas(c,1,ge,[&](const Ven& w){ disposiciones(w,1,fn); }); for (auto& d:L) for (int r=0;r<20;r++) ensaya(d,true); printf("fallas %zu. ",L.size()); informe("c con una pareja"); return 0; }
  int L=atoi(av[2]), np=atoi(av[3]); long n=atol(av[4]); rg.seed(atoi(av[5])); long sin=0;
  while (nn<n) { D_ d; Ven& w=d.w; w.L=L; w.c=L+2; w.npar=np; std::vector<int> q(L); for (int i=0;i<L;i++) q[i]=i; std::shuffle(q.begin(),q.end(),rg); std::sort(q.begin(),q.begin()+7);
    w.u=q[0];w.v=q[1];w.x=q[2];w.y=q[3];w.h=q[4];w.r=q[5];w.s=q[6]; w.p=rg()%w.h; w.esp=0; for (int z:{w.u,w.v,w.x,w.y,w.p,w.h,w.r,w.s}) w.esp|=1<<z;
    std::shuffle(q.begin(),q.end(),rg); int hecho=0; bool ok=true; std::vector<int> B; for (int j=0;j<np;j++) { w.a[j]=std::min(q[2*j],q[2*j+1]); w.b[j]=std::max(q[2*j],q[2*j+1]); int m=1<<w.a[j]|1<<w.b[j]; B.push_back(m); hecho|=m; if (__builtin_popcount(m&(1<<w.p|1<<w.h|1<<w.r|1<<w.s))>1) ok=false; }
    if (!ok) continue; for (int z=0;z<L;z++) if (!(hecho>>z&1)) B.push_back(1<<z); std::shuffle(B.begin(),B.end(),rg);
    // acomoda los cuatro bloques especiales en el regimen
    std::vector<int> lug, es; for (size_t i=0;i<B.size();i++) if (B[i]&(1<<w.p|1<<w.h|1<<w.r|1<<w.s)) { lug.push_back(i); es.push_back(B[i]); }
    std::sort(es.begin(),es.end(),[&](int a,int b){ auto o=[&](int m){ return m>>w.p&1?0:m>>w.h&1?2:1; }; return o(a)<o(b); }); for (size_t i=0;i<lug.size();i++) B[lug[i]]=es[i];
    d.nb=B.size(); for (int i=0;i<d.nb;i++) d.C[i]=B[i]; prep(d); if (!K.continuacion()) { sin++; continue; } ensaya(d,false); }
  char t[80]; snprintf(t,80,"azar L=%d c=%d parejas=%d (sin continuacion %ld)",L,L+2,np,sin); informe(t); }
