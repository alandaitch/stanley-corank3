// Estructuras minimas de C_e, por programacion dinamica rango por rango con poda de Pareto.
// Estado: vectores Phi en el umbral t, letra suelta ya elegida o no. En cada estado se guardan
// solo las listas de cuentas de B minimas. Topes: C (letras de un rango de mas por segmento) y FM (valor de Phi).
// Uso: minimas E C FM SALIDA [resto modulo]
#include "datos.h"
#include <unordered_map>
typedef unsigned __int128 V; // 4 bits por (segmento, rango 0..8)
static int C,FM;
static V GUA=[]{V g=0;for(int i=0;i<32;i++)g|=(V)8<<(4*i);return g;}();
// Los especiales no hacen falta para comparar tamanos, pero deben coincidir: se guardan aparte.
struct Pre{ V x; unsigned e; bool operator<(const Pre&o)const{return e!=o.e?e<o.e:x<o.x;} bool operator==(const Pre&o)const{return e==o.e&&x==o.x;} };
static inline bool le(const Pre&a,const Pre&b){return a.e==b.e&&(((b.x|GUA)-a.x)&GUA)==GUA;}
static int suma(V x){int s=0;while(x){s+=(int)(x&15);x>>=4;}return s;}
static void filtra(std::vector<Pre>&v){ if(v.size()<2)return; std::vector<std::pair<std::pair<unsigned,int>,Pre>> z; for(auto&p:v)z.push_back({{p.e,suma(p.x)},p}); std::sort(z.begin(),z.end());
  std::vector<Pre> o; size_t ini=0; unsigned e=~0u; for(auto&q:z){ if(q.first.first!=e){e=q.first.first;ini=o.size();} bool d=false; for(size_t i=ini;i<o.size()&&!d;i++)d=le(o[i],q.second); if(!d)o.push_back(q.second);} v.swap(o); }
int main(int c,char**v){ int e=atoi(v[1]);C=atoi(v[2]);FM=atoi(v[3]);FILE*f=fopen(v[4],"w");int re=c>5?atoi(v[5]):0,mo=c>6?atoi(v[6]):1; Esq E=esquema(e);int K=E.K; int nl=0; bool hayx=false;
  for(int k=0;k<K;k++){nl+=E.cs[k];hayx|=E.cy[k]=='x'||E.cy[k]=='X';}
  long tot=0,ins=0; std::map<int,long> cu; int maxB=0; std::map<int,long> maxseg;
  int cor[5]; std::function<void(int)> go; auto proc=[&](){ if((ins++)%mo!=re)return;
    // cortes por junta
    int cc[4][10]={{0}}; int z=0; bool q=true; int us[10]={0}; for(int k=0;k<K;k++){ for(int i=0;i<E.cs[k];i++){cc[k][cor[z]]++;us[cor[z]]++;z++;} if(E.cs[k]==2){int a=cor[z-2],b=cor[z-1]; if(a>b||(a==1&&b==3)||(a==5&&b==7))q=false;} }
    for(int r:{1,3,5,7})if(us[r]>1)q=false; if(!q)return;
    std::vector<Pre> fin;
    for(int ord=0;ord<2;ord++){
      // estado: Phi_1..Phi_{K-1} (cada uno con desplazamiento 2, 5 bits), x elegida
      std::map<int,std::vector<Pre>> cur; int s0=0; for(int k=0;k<K-1;k++)s0|=2<<(5*k); cur[s0]={{0,0}};
      int cS[4]={0},cY[4]={0}; // cuentas acumuladas de los cortes, sin x
      int kx=-1; for(int k=0,np=0;k<K;k++){if(E.cy[k]=='x'||E.cy[k]=='X')kx=k;}
      for(int r=0;r<=9;r++){ std::map<int,std::vector<Pre>> nue; int nS[4],nY[4]; for(int k=0,np=0;k<K;k++){ nS[k]=cS[k]+cc[k][r]; nY[k]=cY[k]; if(E.cy[k]=='P'||E.cy[k]=='X'){int a=np^ord; if((a==0&&(r==1||r==3))||(a==1&&(r==5||r==7)))nY[k]++; np++;} }
        for(auto&kv:cur){ int st=kv.first; int ph[4]; for(int k=0;k<K-1;k++)ph[k]=((st>>(5*k))&31)-2; int xe=st>>20&1;
          for(int nx=xe;nx<=1;nx++){ if(!hayx&&nx)break; if(nx>xe&&esp(r))break;
            // D viejo por segmento
            auto yx=[&](int k,int ne){return k==kx?ne:0;}; int D[4]; { int ps=0; for(int k=0;k<K;k++){ int p=k<K-1?ph[k]:0; if(k<K-1){D[k]=p-ps; ps=p+cS[k]-cY[k]-yx(k,xe);} else { /* Psi_K=0 */ p=-(cS[k]-cY[k]-yx(k,xe)); D[k]=p-ps; } } }
            int np[4],d[4]; std::function<void(int,int)> rec=[&](int k,int ps){
              if(k==K){ // en r=9 el lado de Y tiene un solo 9: se cuenta aparte
                unsigned ee=0; V xx=0; int nes=0; for(int i=0;i<K;i++)if(d[i]>0){ if(esp(r)){ee|=(unsigned)(i+1)<<(3*(r/2));nes++;} else xx|=(V)d[i]<<(4*(5*i+r/2)); }
                if(r==9){ int nn=(nx-xe); for(int i=0;i<K;i++)nn-=d[i]; if(nn!=1)return; }
                int s2=nx<<20; for(int i=0;i<K-1;i++)s2|=(np[i]+2)<<(5*i); auto&w=nue[s2]; for(auto&p:kv.second)w.push_back({p.x|xx,p.e|ee}); return; }
              int lo,hi; if(r==9){ // ultimo: |T_k|=|B_k|
                int nD=0; np[k]=ps+nD; d[k]=nD-D[k]; if(d[k]!=0&&d[k]!=-1)return; int psi=np[k]+(E.cs[k])-(E.cy[k]=='-'?0:E.cy[k]=='P'?2:E.cy[k]=='x'?1:3); if(k==K-1){ /* total: N-(N+1) */ if(psi!=-1)return; } rec(k+1,psi); return; }
              if(k==K-1){ lo=hi=-(nS[k]-nY[k]-yx(k,nx)); } else { lo=E.fi[k]>0?0:-2; hi=E.fi[k]>0?FM:0; }
              for(int p=lo;p<=hi;p++){ int dd=(p-ps)-D[k]; if(esp(r)?(dd!=0&&dd!=1):(dd>C||dd<-7*8))continue; int psi=p+nS[k]-nY[k]-yx(k,nx); if(E.ps[k]>0&&psi<0)continue; if(E.ps[k]<0&&psi>0)continue; np[k]=p;d[k]=dd; rec(k+1,psi); } };
            if(r==9){ // en t=10 los Phi valen la suma de tamanos de cortes; no hay condicion
              rec(0,0); } else rec(0,0);
          } }
        for(auto&kv:nue)filtra(kv.second); cur.swap(nue); for(int k=0;k<K;k++){cS[k]=nS[k];cY[k]=nY[k];} }
      for(auto&kv:cur)for(auto&p:kv.second)fin.push_back(p); }
    filtra(fin); int kc=0; for(int i=0;i<nl;i++)kc+=!esp(cor[i]);
    for(auto&p:fin){ int k=kc+suma(p.x); cu[k]++; tot++; for(int i=0;i<nl;i++)fprintf(f,"%d",cor[i]); for(int s=0;s<K;s++){ fprintf(f,"|"); for(int r=0;r<9;r++){ int m=esp(r)?((p.e>>(3*(r/2))&7)==(unsigned)s+1):(int)(p.x>>(4*(5*s+r/2))&15); while(m--)fprintf(f,"%d",r); } } fprintf(f,"\n"); }
  };
  go=[&](int i){ if(i==nl){proc();return;} for(int r=0;r<9;r++){cor[i]=r;go(i+1);} }; go(0);
  printf("esquema %d tope %d FM %d parte %d/%d: minimas=%ld por k:",e,C,FM,re,mo,tot); for(auto&p:cu)printf(" %d:%ld",p.first,p.second); puts(""); }
