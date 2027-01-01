// TRES_CORTES_ENTRE_TRIPLES.md. Requiere C++17 y aserciones activas.
// Codex (OpenAI) para Alan Daitch, 29 de diciembre de 2026.
#include <algorithm>
#include <cassert>
#include <cstdio>
using namespace std;
#include <array>
#include <map>
#include <vector>
#include <tuple>

constexpr int lo=-185,hi=32;
struct Rango{
    int izq=99999,der=-1;
    bool activo()const{return izq<=der;}
    void agrega(int i,int d){
       if(d+1<izq)return;
       if(der+1<i){izq=i;der=d;return;}
       izq=min(i,izq);der=max(d,der);
    }
};
using Tabla=array<Rango,hi-lo+1>;
map<array<int,5>,Tabla> cache;
vector<array<int,3>> dims[9][61][3];
// Tabla de rectángulos de otra instancia de Codex para este proyecto,
// ampliada aquí a alturas desde dos y diferencias desde -28.
namespace DP{
struct I{short lo,hi;};
constexpr I VAC={2000,-1};
inline void une(I&x,I y){
 if(y.hi<0)return;
 if(x.hi<0){x=y;return;}
 if(x.hi+1<y.lo)return;
 if(y.hi+1<x.lo){x=y;return;}
 x.lo=min(x.lo,y.lo);x.hi=max(x.hi,y.hi);
}
constexpr int N=6561,K=245;
struct St{int d;I a[K];};
St u[2][N];
void amplifica(St &a,const St&b,int d,int j){
 int n=b.d+d;assert(n<K);
 while(a.d<n)a.a[++a.d]=VAC;
 for(int k=0;k<=b.d;k++)if(b.a[k].hi>=0){
  I z={(short)(b.a[k].lo+j),(short)(b.a[k].hi+j)};
  une(a.a[k+d],z);
 }
}
void run(int h,int modo){
 int lim[9]={1};for(int i=0;i<h;i++)lim[i+1]=3*lim[i];
 int n=lim[h],cur=0;
 for(int i=0;i<n;i++)u[cur][i].d=-1;
 u[cur][n-1].d=0;u[cur][n-1].a[0]={0,0};
 for(int w=1;w<=60;w++){
  for(int s=h-1;s>=0;s--){
   auto &in=u[cur],&out=u[1-cur];cur=1-cur;
   for(int i=0;i<n;i++)out[i].d=-1;
   for(int i=0;i<n;i++){
    auto &b=in[i];if(b.d<0)continue;
    int y=i/lim[s]%3,z=s==h-1?2:i/lim[s+1]%3,base=i-y*lim[s];
    amplifica(out[base],b,0,0);
    int x=1+min(y,z);
    if(x>2||(x==2&&((s==h-1&&modo<2)||(w==1&&modo==0))))continue;
    amplifica(out[base+x*lim[s]],b,x==2,x==1);
   }
  }
  if(w<3)continue;
  I fin[K];fill(fin,fin+K,VAC);
  int st=0;
  for(int i=0;i<n;i++){
   auto &a=u[cur][i];for(int j=0;j<=a.d;j++){une(fin[j],a.a[j]);st=max(st,j-int(fin[j].lo));}
  }
  for(int q=-28;q<=st;q++){
   int p=-1;
   for(int d=0;d<=K;d++){
    if(d<K&&fin[d].lo<=d-q&&fin[d].hi>=d-q){if(p<0)p=d;}
    else if(p>=0){dims[h][w][modo].push_back({q,p,d-1});p=-1;}
   }
  }
 }
}
}

void init(){
 for(int h=2;h<=8;h++)for(int m=0;m<=2;m++)DP::run(h,m);
}
// Para cada prefijo de filas y diferencia sigma, un intervalo certificado de D.
const Tabla& filas(int k,int B,int x,int c,int z=0){
    array<int,5> key{k,B,x,c,z};
    if(cache.count(key))return cache.at(key);
    vector<int> widths(B,k);
    widths.insert(widths.end(),x,k-x);
    widths.insert(widths.end(),z,k-x-z);
    for(int q=k-x-z-c;q>0;q--)widths.push_back(q);
    int r=widths.size();
    vector<Tabla> dp(r+1);
    dp[0][-lo]={0,0};
    for(int j=1;j<=r;j++){
        int w=widths[j-1];
        for(int i=0;i<j;i++){
            int h=j-i;
            bool edge=(j<=B)||(i>=B&&j<=B+x)||(i>=B+x&&j<=B+x+z);
            auto add=[&](int delta,int L,int R){
                if(R<L)return;
                for(int s=max(0,-delta);s<=hi-lo-max(0,delta);s++){
                    auto t=dp[i][s];
                    if(!t.activo())continue;
                    auto &g=dp[j][s+delta];
                    int l=t.izq+L,r=t.der+R;
                    if(!g.activo()){g={l,r};continue;}
                    g.agrega(l,r);
                }
            };
            if(h==1||h==2)for(int n=0;n<=w/2;n++)add(-n,n*(h-1),n*(h-1));
            if(h==3){
                add(-1,1,w-1);
                if(edge)add(0,1,w);
            }
            if(h>=5&&w>=3)add(-1,2,(w/3)*h-1);
            if(h%3==0&&w>=5)add(-1,2,(h/3)*w-1);
            if(h>=2&&h<=8&&w>=3){
                int q=edge?1:0;
                for(auto v:dims[h][min(60,w)][q])add(v[0],v[1],v[2]);
                if(edge&&j==B+x&&z>=3)for(auto v:dims[h][min({z,w,60})][2])add(v[0],v[1],v[2]);
                if(edge&&j==B&&x>=3)for(auto v:dims[h][min({x,w,60})][2])add(v[0],v[1],v[2]);
            }
        }
    }
    return cache.emplace(key,dp[r]).first->second;
}


int pos(int x){return max(0,x);}
int P(int x){return x*(x-1)/2;}
int ceildiv(int a,int b){assert(b>0);return a/b+(a%b>0);}
struct Raya{
 int c,i,l,p;
 int tam()const{return i+l+p;}
 int s()const{return p>1?i:p?i+l-1:c;}
};
int u,b,t,m,tau,W,n,S,B,K,bmin,upperU;
long long perfiles[8],fallo;
// Cotas de §§2 y 3. Al actualizar con la segunda etiqueta se preservan
// f, L, Y y los extremos de sigma, y se recalculan los saldos de parejas.
struct Datos{
 int f=0,L=-9999,Y=99999,D0=0,lower=-99999,upper=99999;
 int P1,P2,P3,r0,m30,F3,H,muS,coef,s,cap,iMax,lMax,pMax,T;
 bool actualizar(const vector<Raya>& tags){
   P1=P(u);P2=u*b;P3=P(b);
   int dd=t*b, pt=P(t);
   T=tau+t-1;s=S;r0=0;muS=0;m30=0;F3=t*(n-2);H=P(W+1);
   iMax=upperU;lMax=b;pMax=m;
   int espacio=W,totalIC=0,previa=B;
   bool maximo=false;
   for(auto A:tags){
     int i=A.i,l=A.l,p=A.p,c=A.c,na=A.tam(),z=n-na;
     if(z<6||i<0||i>upperU||l>b||p>m)return false;
     if(p==m&&l<bmin)return false;
     if(p<m&&bmin>b-l+1)return false;
     maximo|=(p==m);
     T-=pos(p-1);pt-=P(p);dd-=p*l;
     P1-=P(i);P2-=i*l;P3-=P(l);
     s-=A.s();muS+=A.s()+(p?0:2-l);r0+=(!p);
     espacio-=c;totalIC+=i*c;
     H-=P(c+1);F3-=p*(na-2);
     f=max(f,i*z-P(z)+(u-i)*(na-1));
     m30=max(m30,(b-l)*pos(i-z+1)+(u-i)*pos(l-z+1));
     iMax=min(iMax,u-i+1);lMax=min(lMax,b-l+1);pMax=min(pMax,t-p+1);
     previa=c;
   }
   if(tags.size()==2){
     auto a=tags[0],e=tags[1];
     if(pos(a.i+e.i-u)+pos(a.l+e.l-b)+pos(a.p+e.p-t)>1)return false;
     iMax=min(iMax,u-a.i-e.i+3);lMax=min(lMax,b-a.l-e.l+3);pMax=min(pMax,t-a.p-e.p+3);
   }
   if(min({T,pt-T,P1,P2,P3,dd,s,espacio})<0||pMax*T<2*pt)return false;
   cap=min({previa,espacio-2*pos(T-pos(pMax-1)),s+pos(3*pMax+2*lMax-4)});
   if(cap<2||(!maximo&&cap<3*m+2*bmin-4))return false;
   iMax=min({iMax,s+4,cap+4});lMax=min(lMax,(cap+4)/2);
   coef=max(iMax+3,min(cap,iMax+2*lMax-1));
   H-=max(3*T,9*pt-6*T+dd);
   int ahorro=(pt>T?ceildiv(2*pMax*(pt-T),pMax-1):0);
   F3-=max(ahorro,maximo?0:m*(m-2+bmin));
   f=max(f,ceildiv(u*W-totalIC-min(iMax*espacio,(cap+4)*s),3));
   m30=max(m30,P2-lMax*s-2*P1);
   Y=min(Y,F3-m30);
   upper=min(upper,tau-r0-pos(ceildiv(P2-lMax*s,2)));
   lower=max({lower,tau-r0-P1/3-P2-P3,ceildiv(f+5-2*H,8)});
   int A=2*(P1+P2);
   L=max({L,ceildiv(f-Y,2),ceildiv(3*f-H-4*upper,5),
          muS+ceildiv(A-pos(coef-6)*s,6)-n+2,
          muS-S+s+ceildiv(A-coef*s,6)+b-2*tau-b*t});
   D0=max((m-1)*K,(t-m)*u+m*(2*tau-t+2)-t-tau);
   int M=W/3;
   if(L>=max(W+2*M,2*K+W+2-M))lower=max(lower,1-M);
   return true;
 }
 // Una disposición (B1,X,Z) de hasta tres cortes. c acota los siguientes.
 bool sirve(int B1,int X,int Z,int c)const{
    int lim=H;
    if(Z)lim=min(lim,P(W+1)-P(B1+1)-P(X+1)-P(Z+1));
    int Lp=min(W+K,W+((W%2)?W/2-tau-t+2:S/2));
    int h=W/6,first=pos((B>=8?K:W-7-B)-4)/6;
    for(int sig=lower;sig<=upper;sig++){
      int R=tau-r0-sig;
      int m3=max(m30,ceildiv(12*R-2*P1-5*P2-12*P3,7));
      int lambda=max({L,muS+ceildiv(2*(P1+P2)+4*m3-pos(coef-6)*s,6)-n+2,
                    muS+P1+P2-4*R-(coef-2)*s/2-n+2,ceildiv(3*f-lim-4*sig,5)});
      int y=min({Y,F3-m3,(2*lim-f+8*sig)/5,(lim-lambda+4*sig)/3});
      if(y<1||y<D0+sig)continue;
      int p=pos(ceildiv(Lp+9-lambda,4)); // d en (12).
      if((p==0||f>=2*Lp+25)&&p<=first&&lambda-4*sig>=Lp+4*K+12*h+12*p+9&&7*p+3*h<=-sig)continue;
      int l=max(D0,1-sig),r=y-sig;
      Rango q;
      if(sig>=lo&&sig<=hi)q=filas(W-B1,B1,X,c,Z)[sig-lo];
      if(!q.activo()||q.izq>l||q.der<r)return false;
    }
    return true;
 }
};
bool evaluar(Datos A,Raya a){
 if(A.f<W+K-2||(A.f<2*(W+K)-7&&A.L<W+K-3)){
    return false; // Se requiere (9) en todos los perfiles.
 }
 if(A.lower>A.upper||A.Y<1){perfiles[1]++;return true;}
 if(A.sirve(B,0,0,A.cap)){perfiles[2]++;return true;}
 perfiles[3]++;
 for(int x=2;x<=A.cap;x++){
   int ztop=min(x,K-x-2*pos(A.T-min(t-1,2*A.pMax-2)));
   if(ztop<2)continue;
   if(A.sirve(B,x,0,ztop)||A.sirve(x,B,0,ztop))continue;
   for(int p=0;p<=A.pMax;p++)for(int l=0;l<=A.lMax;l++){
      Raya e{x,x+4-2*l-3*p,l,p};
      Datos R=A;
      if(!R.actualizar({a,e}))continue;
      perfiles[4]++;
      if(R.sirve(B,x,0,R.cap)||R.sirve(x,B,0,R.cap))continue;
      perfiles[5]++;
      for(int z=2;z<=R.cap;z++){
         if(a.p<m&&e.p<m&&z<3*m+2*bmin-4)continue;
         int c=min(z,K-x-z-2*pos(R.T-min(t-1,2*R.pMax-2)));
         if(c<0)continue;
         perfiles[6]++;
         if(!R.sirve(B,x,z,c)&&!R.sirve(x,B,z,c)&&!R.sirve(z,B,x,c)&&!R.sirve(B,z,x,c))return false;
      }
   }
 }
 return true;
}
int main(){
init();
puts("u acumulado | perfiles descartes uno dos etiquetas tres longitudes | tablas fallos");

for(u=1;u<=34;u++){
 for(t=3;2*t<=u+7;t++)for(m=2;m<t;m++)for(b=0;b<=u-2*t+7;b++){
   W=u+2*b+3*t-4;n=u+b+t;if(W<44)continue;
   upperU=u-pos(2*t+b-9);
   for(tau=max((m-1)*(t-m),ceildiv((t-1)*(t-m),m));tau<=P(t-1)-P(m-1);tau++){
     S=u+t-m-b-2*tau;if(S<0)break;
     bmin=m<3?0:pos(b-S/(m-2));
     for(B=3*m+2*bmin-4;B<=W-max(8,2*(tau+t-m));B++){
       K=W-B;if(K<pos(2*t+b-9)+3*(t-m))continue;
       for(int p=0;p<=m;p++)for(int l=0;l<=b;l++){
         Raya a{B,B+4-2*l-3*p,l,p};
         Datos A;
         if(!A.actualizar({a}))continue;
         perfiles[0]++;
         if(!evaluar(A,a))fallo++;
       }
     }
   }
 }
 if(u>=14)printf("hasta %d ",u);
 if(u<14)continue;
 for(int i=0;i<7;i++)printf("%lld ",perfiles[i]);
 printf("tablas %zu fallos %lld\n",cache.size(),fallo);fflush(stdout);
}
 assert(fallo==0);
}
