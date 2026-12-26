// candidatos.cpp - Generador propio de candidatas, desde RECORRIDO_REDUCIDO_W.md, sec. 3.
// Uso: candidatos finales palabras g modo mod res [paso]
//   modo c: cuenta. modo d: decide cada candidata. modo x: insercion completa, con contencion literal.
//   paso: con modo d decide una candidata de cada `paso` (por indice global); con modo x toma una F de cada `paso`.
#include "ventanas.h"
#include "palabras.h"
#include <unordered_set>
#include <ctime>
struct F_ { Ven w; int C[17], nb; };
static std::vector<F_> leeF(const char* n) {
  std::vector<F_> r; FILE* f=fopen(n,"r"); char s[400];
  while (fgets(s,400,f)) { F_ x; Ven& w=x.w; int k=0; char* q=s+8; auto num=[&]{ return (int)strtol(q,&q,10); };
    w.c=num();w.u=num();w.v=num();w.x=num();w.y=num();w.p=num();w.h=num();w.r=num();w.s=num();w.npar=num(); w.L=w.c-2;
    for (int j=0;j<w.npar;j++) { w.a[j]=num(); w.b[j]=num(); } while (*q!=':') q++; q++;
    x.nb=0; for (int i=0;i<w.L;) { int z=num(); int m=1<<z; for (int j=0;j<w.npar;j++) if (z==w.a[j]||z==w.b[j]) m=1<<w.a[j]|1<<w.b[j];
      i++; if (m!=1<<z) { num(); i++; } x.C[x.nb++]=m; }
    // solo p anterior a h
    int pp=0,ph=0; for (int i=0;i<x.nb;i++) { if (x.C[i]>>w.p&1) pp=i; if (x.C[i]>>w.h&1) ph=i; } (void)k; if (pp<ph) r.push_back(x); }
  fclose(f); return r; }
struct Tok { int t; bool gen; };
struct Caja { int n; int lo[3], hi[3], cl[3]; bool operator<(const Caja& o) const { return std::memcmp(this,&o,sizeof(Caja))<0; } bool operator==(const Caja& o) const { return !std::memcmp(this,&o,sizeof(Caja)); } };
struct Gen {
  const F_* f; int papel[17], g; std::vector<Caja> cajas; std::vector<uint32_t> cl;
  int gmin[5], gmax[5];
  void pon(const F_* x) { f=x; const Ven& w=f->w; int e[4]={w.p,w.h,w.r,w.s};
    for (int z=0;z<w.L;z++) { papel[z]=0; for (int j=0;j<4;j++) if (z>e[j]) papel[z]=j+1; } for (int j=0;j<4;j++) papel[e[j]]=5+j;
    for (int c=0;c<5;c++) { gmin[c]=c?e[c-1]+1:0; gmax[c]=c<4?e[c]:w.L; } }
  // busca los bloques de la palabra en F
  void busca(const std::vector<Tok>& T, size_t i, int ult, int mitad, Caja& K, int ab) {
    // ult: ultimo bloque usado. mitad: letra que queda libre de una pareja partida recien usada, o -1.
    // ab: primera generica de la racha abierta.
    if (i==T.size()) { for (int j=ab;j<K.n;j++) K.hi[j]=f->nb; cajas.push_back(K); return; }
    int t=T[i].t;
    if (T[i].gen) { K.lo[K.n]=ult+1; K.cl[K.n]=t; K.n++; busca(T,i+1,ult,-1,K,ab); K.n--; return; }
    if (t<100 && mitad>=0 && papel[mitad]==t) busca(T,i+1,ult,-1,K,ab);
    for (int b=ult+1;b<f->nb;b++) { int q=f->C[b], x=__builtin_ctz(q), y=31-__builtin_clz(q);
      auto sigue=[&](int m){ int s[3]; for (int j=ab;j<K.n;j++) { s[j]=K.hi[j]; K.hi[j]=b; } busca(T,i+1,b,m,K,K.n); for (int j=ab;j<K.n;j++) K.hi[j]=s[j]; };
      if (t>=100) { if (x!=y) { int r=papel[x], s=papel[y]; if (r>s) std::swap(r,s); if (100+10*r+s==t) sigue(-1); } continue; }
      if (papel[x]==t) sigue(x==y?-1:y);
      if (x!=y && papel[y]==t) sigue(x); }
  }
  void genera(const std::vector<Word>& W, int g_) {
    g=g_; cajas.clear(); cl.clear();
    for (const Word& w : W) { int ex[17], ne=0, k=0; for (size_t i=0;i<w.size();i++) { if (w[i]<5) ex[ne++]=i; if (w[i]<5) k++; if (w[i]>=100) k+=1+((w[i]-100)%10<5); }
      if (k<g) continue;
      for (int m=0;m<1<<ne;m++) if (__builtin_popcount(m)==g) { std::vector<Tok> T; for (int t : w) T.push_back({t,false}); for (int j=0;j<ne;j++) if (m>>j&1) T[ex[j]].gen=true;
        Caja K; memset(&K,0,sizeof K); busca(T,0,-1,-1,K,0); K.n=g; } }
    for (Caja& K : cajas) K.n=g;
    std::sort(cajas.begin(),cajas.end()); cajas.erase(std::unique(cajas.begin(),cajas.end()),cajas.end());
    for (const Caja& K : cajas) llena(K,0,0,0);
    std::sort(cl.begin(),cl.end()); cl.erase(std::unique(cl.begin(),cl.end()),cl.end());
  }
  int hue[3];
  void llena(const Caja& K, int i, int s0, uint32_t clave) {
    if (i==g) { // empates de hueco de peso: todos los ordenes
      int r[3]={0,0,0}; int p[3]={0,1,2};
      do { // p: orden de peso global; vale si es compatible con los huecos
        bool ok=true; for (int j=0;j+1<g;j++) if (hue[p[j]]>hue[p[j+1]]) ok=false;
        if (!ok) continue; for (int j=0;j<g;j++) r[p[j]]=j;
        uint32_t c=clave; for (int j=0;j<g;j++) c|=(uint32_t)r[j]<<(10*j+8); cl.push_back(c);
      } while (std::next_permutation(p,p+g)); return; }
    for (int s=std::max(s0,K.lo[i]);s<=K.hi[i];s++) for (int q=gmin[K.cl[i]];q<=gmax[K.cl[i]];q++) { hue[i]=q; llena(K,i+1,s,clave|(uint32_t)(s|q<<4)<<(10*i)); }
  }
};
// Arma C' desde F y la clave. gm: mascara de las genericas.
static void arma(const F_& f, uint32_t k, int g, Ven& w, int* C, int& nb, int& gm) {
  int s[3], q[3], r[3]; for (int j=0;j<g;j++) { s[j]=k>>(10*j)&15; q[j]=k>>(10*j+4)&15; r[j]=k>>(10*j+8)&3; }
  int nu[17]; for (int z=0;z<f.w.L;z++) { nu[z]=z; for (int j=0;j<g;j++) if (q[j]<=z) nu[z]++; }
  int pe[3]; gm=0; for (int j=0;j<g;j++) { pe[j]=q[j]+r[j]; gm|=1<<pe[j]; }   // r es el orden global de peso entre genericas
  w=f.w; w.L+=g; w.c+=g; int* c[8]={&w.u,&w.v,&w.x,&w.y,&w.p,&w.h,&w.r,&w.s}; for (int* x : c) *x=nu[*x];
  for (int j=0;j<w.npar;j++) { w.a[j]=nu[w.a[j]]; w.b[j]=nu[w.b[j]]; }
  nb=0; int i=0; for (int b=0;b<=f.nb;b++) { while (i<g && s[i]==b) C[nb++]=1<<pe[i++]; if (b<f.nb) { int m=0; for (int z=0;z<f.w.L;z++) if (f.C[b]>>z&1) m|=1<<nu[z]; C[nb++]=m; } }
}
// Contencion literal: baja por todas las reducciones (partir, quitar) hasta las palabras.
struct Cont { std::unordered_set<std::string> S; const Ven* w; int pap[17], gm; const int* C; int nb; bool todas, alguna; Word z;
  void rec(int i, int fal) { // fal: genericas quitadas
    if (todas) return;
    if (i==nb) { if (alguna && fal) return; if (S.count(texto(z))) { alguna=true; if (!fal) todas=true; } return; }
    int q=C[i], x=__builtin_ctz(q), y=31-__builtin_clz(q);
    if (x==y) { z.push_back(pap[x]); rec(i+1,fal); z.pop_back(); if (pap[x]<5) rec(i+1,fal+(gm>>x&1)); return; }
    int r=std::min(pap[x],pap[y]), s=std::max(pap[x],pap[y]);
    z.push_back(100+10*r+s); rec(i+1,fal); z.pop_back();
    z.push_back(pap[x]); z.push_back(pap[y]); rec(i+1,fal); std::swap(z[z.size()-1],z[z.size()-2]); rec(i+1,fal); z.pop_back(); z.pop_back();
    if (pap[y]<5) { z.push_back(pap[x]); rec(i+1,fal); z.pop_back(); }
    if (pap[x]<5) { z.push_back(pap[y]); rec(i+1,fal); z.pop_back(); }
    if (pap[x]<5 && pap[y]<5) rec(i+1,fal);
  }
  void mira(const Ven& v, const int* c, int n, int g) { C=c; nb=n; gm=g; todas=alguna=false; z.clear(); int e[4]={v.p,v.h,v.r,v.s};
    for (int t=0;t<v.L;t++) { pap[t]=0; for (int j=0;j<4;j++) if (t>e[j]) pap[t]=j+1; } for (int j=0;j<4;j++) pap[e[j]]=5+j; rec(0,0); }
};
int main(int ac, char** av) {
  inicia(); std::vector<F_> Fs=leeF(av[1]); std::vector<Word> W; { FILE* f=fopen(av[2],"r"); char s[200]; while (fgets(s,200,f)) { s[strcspn(s,"\n")]=0; W.push_back(lee(s+2)); } fclose(f); }
  int g=atoi(av[3]); char modo=av[4][0]; int mod=atoi(av[5]), res=atoi(av[6]); long paso=ac>7?atol(av[7]):1;
  Gen G; Cadena K; long nF=0, sepF=0, can=0, sep=0, dec=0, con=0, cad=0, fal=0, falsep=0, cer=0, idx=res;
  long ins=0, dif=0, xg=0; Cont Q; for (const Word& w : W) Q.S.insert(texto(w));
  for (size_t i=0;i<Fs.size();i++) { if ((long)(i%mod)!=res) continue; if (modo=='x' && (long)((i/mod)%paso)) continue;
    const F_& f=Fs[i]; nF++; int b1=f.w.b[0],a1=f.w.a[0],b2=f.w.b[1],a2=f.w.a[1]; bool se = b1<a2 || b2<a1; sepF+=se;
    G.pon(&f);
    if (modo=='x') { G.g=g; G.cl.clear(); Caja T; memset(&T,0,sizeof T); T.n=g; // todo lugar y todo peso
      int cl[3]; long nc=1; for (int j=0;j<g;j++) nc*=5; for (long m=0;m<nc;m++) { long t=m; for (int j=0;j<g;j++) { T.lo[j]=0; T.hi[j]=f.nb; T.cl[j]=t%5; t/=5; } G.llena(T,0,0,0); } (void)cl;
      std::sort(G.cl.begin(),G.cl.end()); G.cl.erase(std::unique(G.cl.begin(),G.cl.end()),G.cl.end()); std::vector<uint32_t> todo=G.cl; G.genera(W,g); can+=G.cl.size(); if (se) sep+=G.cl.size(); ins+=todo.size();
      for (uint32_t k : todo) { Ven w; int C[17],nb,gm; arma(f,k,g,w,C,nb,gm); Origen O; int li[18]; armaOrigen(C,nb,w.L,O,li); K.ventana(w.L,palB(w),palE(w)); K.prepara(O,li);
        bool h=K.continuacion(); con+=h; bool c=K.cadena(40); if (c) { cad++; if (!certificado(C,nb,K)) { puts("CERTIFICADO MALO"); return 1; } } if (h&&!c) fal++;
        Q.mira(w,C,nb,gm); xg+=Q.todas; if (Q.alguna!=h) dif++; if (Q.todas!=std::binary_search(G.cl.begin(),G.cl.end(),k)) dif++; }
      continue; }
    G.genera(W,g); can+=G.cl.size(); if (se) sep+=G.cl.size(); if (modo=='c') continue;
    for (uint32_t k : G.cl) { if (idx++%paso) continue; dec++; Ven w; int C[17],nb,gm; arma(f,k,g,w,C,nb,gm); Origen O; int li[18]; armaOrigen(C,nb,w.L,O,li); K.ventana(w.L,palB(w),palE(w)); K.prepara(O,li);
      if (K.cadena(40)) { cad++; con++; if (!certificado(C,nb,K)) { puts("CERTIFICADO MALO"); return 1; } }
      else { cer++; if (K.continuacion()) { con++; fal++; falsep+=se; printf("FALLA "); escribe(stdout,w,C,nb); } } }
  }
  printf("%s g=%d modo %c parte %d/%d paso %ld: finales %ld (separadas %ld), candidatas %ld, separadas %ld",av[1],g,modo,res,mod,paso,nF,sepF,can,sep);
  if (modo=='d') printf(", decididas %ld, con cadena y certificado %ld, sin cadena %ld, fallas %ld, metodo B %ld",dec,cad,cer,fal,K.usoR);
  if (modo=='x') printf(", inserciones %ld, con continuacion %ld, con cadena %ld, fallas %ld, usan toda generica %ld, diferencias %ld",ins,con,cad,fal,xg,dif);
  printf(", seg %.1f\n",clock()/(double)CLOCKS_PER_SEC);
}
