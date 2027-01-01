// Revision independiente. Decision de "tiene continuacion" por clases.
// Recorre los prefijos V de Y (cuentas por clase, parejas, letra nueva).
#pragma once
#include <vector>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <set>
#include <map>
#include <string>
#include <array>
#include <functional>
#include <random>
typedef uint64_t u64;
struct W{ int n; signed char s[16]; unsigned par; // par: bit i = pareja en lugares i,i+1 (desde 0)
  bool operator<(const W&o)const{ if(n!=o.n)return n<o.n; if(par!=o.par)return par<o.par;
    for(int i=0;i<n;i++) if(s[i]!=o.s[i]) return s[i]<o.s[i]; return false;}
  bool operator==(const W&o)const{return !(*this<o)&&!(o<*this);} };
static const u64 GH=[]{u64 h=0;for(int i=0;i<9;i++)h|=1ULL<<(7*i+6);return h;}();
static inline u64 uni(int r){u64 u=0;for(int t=r+1;t<=9;t++)u|=1ULL<<(7*(t-1));return u;} // cuenta en t si r<t
static u64 UN[10]; static bool _i=[]{for(int r=0;r<10;r++)UN[r]=uni(r);return true;}();
static inline bool ge(u64 a,u64 b){return (((a|GH)-b)&GH)==GH;}
static inline bool esp(int r){return r==1||r==3||r==5||r==7;}
static inline void norma(W&w){for(int i=0;i+1<w.n;i++)if(w.par>>i&1)if(w.s[i]>w.s[i+1])std::swap(w.s[i],w.s[i+1]);}
static bool cont(const W&w){
  int N=w.n; int e[5]={0,0,0,0,0}; u64 LS[17]; bool dS[17]; LS[0]=0;
  for(int i=0;i<N;i++){int r=w.s[i]; if(!esp(r))e[r/2]++; LS[i+1]=LS[i]+UN[r];}
  for(int m=0;m<=N;m++)dS[m]=true; for(int i=0;i<N;i++)if(w.par>>i&1)dS[i+1]=false;
  dS[0]=false; dS[N]=false; // los extremos no piden
  int st[6]; st[0]=1; for(int i=0;i<5;i++)st[i+1]=st[i]*(e[i]+1);
  int M=st[5]; static thread_local std::vector<char> R; static thread_local std::vector<u64> L;
  R.assign(M*8,0); L.resize(M*8); R[0]=1;
  u64 P[2]={UN[1]+UN[3],UN[5]+UN[7]};
  for(int x=0;x<M;x++){ int c[5],q=x,sz0=0;u64 l0=0; for(int i=0;i<5;i++){c[i]=q%(e[i]+1);q/=(e[i]+1);sz0+=c[i];l0+=c[i]*UN[2*i];}
    for(int b=0;b<8;b++) L[x*8+b]=l0+((b&1)?P[0]:0)+((b&2)?P[1]:0); }
  for(int x=0;x<M;x++){ int c[5],q=x,sz0=0; for(int i=0;i<5;i++){c[i]=q%(e[i]+1);q/=(e[i]+1);sz0+=c[i];}
    for(int b=0;b<8;b++){ int id=x*8+b; if(!R[id])continue; int v=sz0+2*(b&1)+(b&2)+(b>>2); u64 l=L[id];
      if(v==N+1) return true;
      bool okI = !dS[v] || ge(LS[v],l);
      auto suelta=[&](int id2){ if(!R[id2] && (okI||ge(L[id2],LS[v]))) R[id2]=1; };
      for(int i=0;i<5;i++) if(c[i]<e[i]) suelta(id+8*st[i]);
      if(!(b&4)) suelta(id+4);
      if(okI && v+2<=N+1) for(int p=0;p<2;p++) if(!(b>>p&1)){ int id2=id+(1<<p); if(!dS[v+1]||ge(L[id2],LS[v+1])) R[id2]=1; }
    } }
  return false; }
static std::vector<W> reducciones(const W&w){ std::vector<W> o;
  for(int i=0;i+1<w.n;i++) if(w.par>>i&1){ W a=w; a.par&=~(1u<<i); o.push_back(a); if(a.s[i]!=a.s[i+1]){std::swap(a.s[i],a.s[i+1]);o.push_back(a);} }
  for(int i=0;i<w.n;i++){ if(esp(w.s[i]))continue; if((w.par>>i&1)||(i&&(w.par>>(i-1)&1)))continue;
    if(i&&w.s[i-1]==w.s[i]&&!(i>=2&&(w.par>>(i-2)&1)))continue;
    W a; a.n=w.n-1; for(int k=0,z=0;k<w.n;k++)if(k!=i)a.s[z++]=w.s[k]; a.par=(w.par&((1u<<i)-1))|((w.par>>(i+1))<<i); o.push_back(a);} return o; }
static bool minimo(const W&w){ if(!cont(w))return false; for(auto&r:reducciones(w)) if(cont(r)) return false; return true; }
static W inversa(const W&w){W a;a.n=w.n;a.par=0;for(int i=0;i<w.n;i++)a.s[i]=w.s[w.n-1-i];for(int i=0;i+1<w.n;i++)if(w.par>>i&1)a.par|=1u<<(w.n-2-i);norma(a);return a;}
static std::string txt(const W&w){ static const char*nm[]={"0","a","1","b","2","e","3","f","4","g"}; std::string s; for(int i=0;i<w.n;i++){ if(w.par>>i&1)s+="["; s+=nm[(int)w.s[i]]; if(i&&(w.par>>(i-1)&1))s+="]"; } return s; }
static int regimen(const W&w){ // 1: a antes que b; 2: b antes que a; 0: fuera
  int bl[10]={0},b=0; for(int i=0;i<w.n;i++){ if(!(i&&(w.par>>(i-1)&1)))b++; if(esp(w.s[i]))bl[(int)w.s[i]]=b; }
  int a=bl[1],c=bl[3],lo=std::min(a,c),hi=std::max(a,c); for(int r:{5,7}) if(!(lo<bl[r]&&bl[r]<hi))return 0; return a<c?1:2; }
// recorre toda palabra con k letras de mas y exactamente una pareja permitida
template<class F> static void palabras(int k,F f){ int N=4+k; W w; w.n=N; std::vector<int> c(10,0); for(int r:{1,3,5,7})c[r]=1; int ex=k;
  std::function<void(int)> rec=[&](int i){ if(i==N){ for(int j=0;j+1<N;j++){ int x=w.s[j],y=w.s[j+1]; if(x>y)continue; if((x==1&&y==3)||(x==5&&y==7))continue; w.par=1u<<j; f(w);} return; }
    for(int r=0;r<9;r++){ if(esp(r)){ if(!c[r])continue; c[r]=0; w.s[i]=r; rec(i+1); c[r]=1; } else if(ex){ ex--; w.s[i]=r; rec(i+1); ex++; } } };
  rec(0); }
static W azar(int k,std::mt19937&g){ for(;;){ W w; w.n=4+k; int z=0; for(int r:{1,3,5,7})w.s[z++]=r; while(z<w.n)w.s[z++]=2*(g()%5); std::shuffle(w.s,w.s+w.n,g); int j=g()%(w.n-1); w.par=1u<<j; norma(w); int x=w.s[j],y=w.s[j+1]; if((x==1&&y==3)||(x==5&&y==7))continue; return w; } }
