// Proposicion N1 literal: por cada S y cada (orden, h1, h2), recorre toda Y con esos huecos.
// Tambien: Lema de inversion modo a modo, lema de la pareja interior, y Lema del criterio (b) por forma.
#include "datos.h"
struct Par{ int N; u64 S[17],Y[18]; bool dS[17],dY[18]; bool I(int m)const{return ge(S[m],Y[m]);} bool II(int m)const{return ge(Y[m+1],S[m]);}
  bool cont()const{ for(int m=1;m<N;m++)if(dS[m]&&!((dY[m]&&I(m))||(dY[m+1]&&II(m))))return false; return true; } };
static void pon(Par&p,const W&w){ p.N=w.n;p.S[0]=0;for(int i=0;i<w.n;i++)p.S[i+1]=p.S[i]+UN[(int)w.s[i]];for(int m=0;m<=w.n;m++)p.dS[m]=!(m&&m<w.n&&(w.par>>(m-1)&1)); }
static void ponY(Par&p,const int*y,int h1,int h2){ p.Y[0]=0;for(int i=0;i<=p.N;i++)p.Y[i+1]=p.Y[i]+UN[y[i]];for(int m=0;m<=p.N+1;m++)p.dY[m]=m!=h1&&m!=h2; }
static bool rI(const Par&p,int a,int b){for(int m=a;m<=b;m++)if(!p.I(m))return false;return true;}
static bool rII(const Par&p,int a,int b){for(int m=a;m<=b;m++)if(!p.II(m))return false;return true;}
static int formas(const Par&P,int j,int h1,int h2){ int N=P.N,f=0,u=j-1;
  if(j==h1&&rI(P,0,h1-1)&&rI(P,h1+1,h2-1)&&rII(P,h2,N))f|=2;
  if(j==h2-1&&rI(P,0,h1-1)&&rII(P,h1,h2-2)&&rII(P,h2,N))f|=4;
  if(j==h2)for(int p=h1+1;p<h2;p++)if(rI(P,0,h1-1)&&rI(P,p,h2-1)&&rI(P,h2+1,N)&&rII(P,h1,p-1))f|=8;
  if(j==h1-1)for(int p=h1+1;p<h2;p++)if(rII(P,0,h1-2)&&rII(P,h1,p-1)&&rII(P,h2,N)&&rI(P,p,h2-1))f|=16;
  if(h1==u+1||h1==u+2)for(int p=u+3;p<h2;p++)if(rI(P,0,u)&&rI(P,p,h2-1)&&rII(P,u+2,p-1)&&rII(P,h2,N))f|=32;
  if(h2==u+1||h2==u+2)for(int p=h1+1;p<=u;p++)if(rI(P,0,h1-1)&&rI(P,p,u)&&rII(P,h1,p-1)&&rII(P,u+2,N))f|=64;
  if(h1<j&&j<h2-1&&rI(P,0,h1-1)&&rI(P,j+1,h2-1)&&rII(P,h1,j-1)&&rII(P,h2,N))f|=128;
  return f; }
struct Cu{ long s=0,g=0,gc=0,g0=0,mal=0,fsinc=0,crit=0,inter=0,malint=0,ny=0,ff[8]={0}; } Q;
static void ver(const W&w){ Q.s++; Par P; pon(P,w); int N=w.n,j=0; for(int i=0;i<N;i++)if(w.par>>i&1)j=i+1;
  int t=0,a=0; for(auto&r:reducciones(w))if(!r.par){t++;a+=cont(r);} bool f0=a==t;
  std::vector<int> l; for(int i=0;i<N;i++)if(!esp(w.s[i]))l.push_back(w.s[i]); l.push_back(9); std::sort(l.begin(),l.end());
  for(int o=0;o<2;o++)for(int h1=1;h1<=N-2;h1++)for(int h2=h1+2;h2<=N;h2++){ Q.g++; bool hc=false; int f=0; std::vector<int> z=l; int y[18];
    do{ int q=0; for(int m=1;m<=N+1;m++){ if(m==h1){y[m-1]=o?5:1;y[m]=o?7:3;m++;} else if(m==h2){y[m-1]=o?1:5;y[m]=o?3:7;m++;} else y[m-1]=z[q++]; }
      ponY(P,y,h1,h2); Q.ny++; bool c=P.cont(); hc|=c; int fy=formas(P,j,h1,h2); if(fy&&!c)Q.fsinc++; if(c)f|=fy;
      if(c){ auto su=[&](int m){return m>=1&&m<=N+1&&m!=h1&&m!=h1+1&&m!=h2&&m!=h2+1;};
        bool A=P.I(j-1)&&P.I(j+1)&&su(j)&&su(j+1),C=P.II(j-1)&&P.II(j+1)&&su(j+1)&&su(j+2); if(A||C){Q.inter++; if(!f0)Q.malint++;} }
    }while(std::next_permutation(z.begin(),z.end()));
    if(hc){ Q.gc++; if(f0)Q.g0++; if(!f0&&!f){ if(!Q.mal++)printf("FALLA N1 %s h=%d,%d\n",txt(w).c_str(),h1,h2);} for(int e=1;e<8;e++)if(f>>e&1)Q.ff[e]++; }
    W r=inversa(w); for(int e:{1,3,5,7}){ bool x=f>>e&1; Busca b(w,e); b.ord=o; b.H1=h1; b.H2=h2; bool d=b.seg(0,0,0,0,0); if(x!=d)Q.crit++;
      if(e<7){ bool x2=f>>(e+1)&1; Busca b2(r,e); b2.ord=!o; b2.H1=N+1-h2; b2.H2=N+1-h1; if(x2!=b2.seg(0,0,0,0,0))Q.crit++; } }
  } }
static void pr(const char*s){ printf("%s: S=%ld Y=%ld grupos(orden,h1,h2)=%ld con_cont=%ld de_ellos_forma0=%ld fallasN1=%ld forma_sin_cont=%ld forma_contra_dato_diferencias=%ld interior=%ld fallas_interior=%ld formas 1..7:",s,Q.s,Q.ny,Q.g,Q.gc,Q.g0,Q.mal,Q.fsinc,Q.crit,Q.inter,Q.malint); for(int e=1;e<8;e++)printf(" %ld",Q.ff[e]); puts(""); fflush(stdout); Q=Cu(); }
int main(int c,char**v){ int K=atoi(v[1]),M=atoi(v[2]); for(int k=0;k<=K;k++){palabras(k,ver); pr(("k="+std::to_string(k)+" exhaustivo").c_str());}
  std::mt19937 g(17); for(int k=K+1;k<=4;k++){for(int i=0;i<M;i++)ver(azar(k,g)); pr(("k="+std::to_string(k)+" azar").c_str());}
  long n=0,d=0,cc=0; for(int i=0;i<2000000;i++){ int k=g()%6; W w; w.n=4+k; int z=0; for(int r:{1,3,5,7})w.s[z++]=r; while(z<w.n)w.s[z++]=2*(g()%5); std::shuffle(w.s,w.s+w.n,g); w.par=0; for(int q=0;q+1<w.n;q++)if(g()%3==0){w.par|=1u<<q;q++;}
    int N=w.n; std::vector<int> l; for(int q=0;q<N;q++)if(!esp(w.s[q]))l.push_back(w.s[q]); l.push_back(9); std::shuffle(l.begin(),l.end(),g); int h1=1+g()%(N-2),h2=h1+2+g()%(N-h1-1),o=g()%2,y[18],yr[18],q=0;
    for(int m=1;m<=N+1;m++){ if(m==h1){y[m-1]=o?5:1;y[m]=o?7:3;m++;} else if(m==h2){y[m-1]=o?1:5;y[m]=o?3:7;m++;} else y[m-1]=l[q++]; }
    for(int m=0;m<=N;m++)yr[m]=y[N-m]; W r;r.n=N;r.par=0;for(int m=0;m<N;m++)r.s[m]=w.s[N-1-m];for(int m=0;m+1<N;m++)if(w.par>>m&1)r.par|=1u<<(N-2-m);
    Par A,D; pon(A,w);ponY(A,y,h1,h2);pon(D,r);ponY(D,yr,N+1-h2,N+1-h1); n++; bool b=A.cont()!=D.cont(); cc+=A.cont(); for(int m=0;m<=N;m++)b|=A.I(N-m)!=D.II(m)||A.II(N-m)!=D.I(m)||A.dS[N-m]!=D.dS[m]; d+=b; }
  printf("inversion: pares=%ld continuaciones=%ld diferencias=%ld\n",n,cc,d); }
