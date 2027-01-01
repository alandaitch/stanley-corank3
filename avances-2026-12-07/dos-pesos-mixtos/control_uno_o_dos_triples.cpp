// Uno o dos triples. C++17, sin definir NDEBUG.
#include <array>
#include <algorithm>
#include <cassert>
#include <cstdio>
using namespace std;
int u,t,d,W;
long long total,segundas,ramas,extremos;
int tope(int v,int z,int p){
 int e=t-p,k=v+2*z+3*e;
 return e?(k-t*z-t*(t-1)+p*(p-1))/e:k+v*(v-1)/2+3;
}
struct Margen {int F,G,g;};
Margen calc(int a,int b,int p,int c,int B=0){
 int v=u-a,z=d-b,e=t-p,s=v+z+e,k=v+2*z+3*e,K=min(k,W);
 int f=max({v*(b+p-1)+u*(z+e)-max(2,c)*K/2,
  a*s-s*(s-1)/2+v*(a+b+p-1), a*(z+e)-K+v*(a+b+p-1),
  (a?((a-1)*k+2)/3:-k/3)+v*(a+b+p-1),(u*W-a*(W-K)-c*K+2)/3});
 if(B){
  int m=K;
  for(int i=3;i<=min(c,B+2);i++){
   int j=(B+4-i)/2;
   if(j>=2)m=max(m,i*(j-1)*K/(2*j+i-4));
  }
  f=max(f,v*(b+p-1)+u*(z+e)-m);
 }
 int G=p*s+e*(u+t+d-2);
 // Descuento obligatorio por parejas con triples.
 int res=K-e*b-t*z-t*(t-1)+p*(p-1);
 if(e<2) f=max(f,v*(b+p-1)+u*(z+e)-max(max(2,c)*res/2,(res+1)*(res+1)/4));
 else {
  int ahorro=0;
  for(int i=0;i<=min(c,res);i++){
   if(B&&i+2>B)continue;
   int r=res-i,j=min(d,z+1);
   if(B)j=min(j,(B-i-2)/2);
   ahorro=max(ahorro,i*(j+1)+max(max(2,c)*r/2,(r+1)*(r+1)/4));
  }
  f=max(f,v*(b+p-1)+u*(z+e)-ahorro);
 }
 int g=max(0,f+v-res-v*(2*a+v-1)-(u*t-a*p))-G;
 return {f,G,g};
}
// Márgenes con el ancho acotado o con el valor exacto.
bool listo(Margen x,int k,int B){
 int F=x.F,G=x.G,g=x.g;
 if(F<W+k-2)return false;
 if(F+3*g>=2*W+k-7&&g>=0)return true;
 int coste=(B>0&&2*k*(B/6)>=-g?18:22);
 if(F+g>=2*W+k+coste||(!(W%2)&&F-G>=2*W+coste))return true;
 if(!B)return false;
 int y=max(0,-g),p=max((y+7)/8,(2*W+k-F+3*y+16)/24);
 if(p<=0)return true;
 int H=W*(W+1)/2-W/B*(B*(B+1)/2)-W%B*(W%B+1)/2;
 if(2*H-2*W-k-22<8*18*p)return false;
 int slots=0;
 for(int j=6;j<=k-2;j+=6)slots+=max(0,(max(B,k-j-1)-2)/6);
 return slots>=p;
}
// Una recta con el máximo de unitarios y otra de masa máxima.
void cuenta(int v,int z,int p,int b){
 int a=u-v,e=t-p,k=v+2*z+3*e,K=min(k,W);
 total++;
 auto ficha=calc(a,b,p,min(a,v+1));
 if(listo(ficha,K,0))return;
 segundas++;
 for(int h=0;h<=a;h++)
  for(int r=0;r<=t;r++)
   for(int j=0;j<=d;j++){
    int B=h+2*j+3*r-4,T=W-B;
    if(B<max(t,W-K)||T<7||v+z+e<6||u+d+t-h-j-r<6||h+j+r<2)continue;
    if(u-h+t-r==0||d-j+t-r==0)continue;
    if((t-r)*j+t*(d-j)+t*(t-1)-r*(r-1)>T)continue;
    if(!(a==h&&b==j&&p==r)&&(B>k||max(0,h-v)+max(0,j-z)+max(0,r-e)>1))continue;
    auto otra=calc(h,j,r,min(a,u-h+1),B);
    int f=max(ficha.F,otra.F),G=min(ficha.G,otra.G),g=max(ficha.g,otra.g);
    ramas++;
    assert(listo({f,G,g},T,B));
   }
}

int grande(int v,int p,int z,int extremo){
 int a=u-v,e=t-p,k=v+2*z+3*e,s=v+z+e,b=extremo*tope(v,z,p);
 int f=a*(z+e)-k+v*(a+b+p-1);
 int G=p*s+e*(u+t+b+z-2);
 return f-G-3*(u+2*(z+b)+3*t-4)-22;
}

array<int,3> muchos(int v,int p,int z,int extremo){
 int a=u-v,e=t-p,k=v+2*z+3*e,s=v+z+e,b=extremo*tope(v,z,p);
 int w=u+2*(z+b)+3*t-4;
 int G=p*s+e*(u+t+b+z-2);
 int f2=2*v*(b+p-1)+2*u*(z+e)-max(2,min(a,v+1))*k;
 int g2=f2+2*(v-k+t*z-v*(2*a+v-1)-(u*t-a*p)-G);
 return {f2-2*(w+k-2)+(u==9&&v==4?80:0),g2,f2+3*g2-2*(2*w+k-7)};
}

int main(){
 for(t=1;t<=2;t++){
  total=segundas=ramas=extremos=0;
  for(u=9;u<=90;u++)for(int v=0;v<=min(u-2,16);v++)for(int p=0;p<=t;p++){
   int e=t-p;
   if(!v&&!e)continue;
   int z0=max(int(e==0),6-v-e);
   for(int h:{0,1}){
    extremos++;
    if(u==90){
     int x=grande(v,p,z0,h);
     assert(x>=0&&grande(v,p,z0+1,h)>=x);
    }else{
     auto x=muchos(v,p,128,h),y=muchos(v,p,129,h);
     for(int i=0;i<3;i++)assert(x[i]>=0&&y[i]>=x[i]);
    }
   }
   if(u==90)continue;
   for(int z=z0;z<128;z++){
    int k=v+2*z+3*e;
    for(int b=0;b<=tope(v,z,p);b++){
      d=b+z;W=u+2*d+3*t-4;
      if(!e&&W>=46&&b>=k+v*(v-1)/2)continue;
      if(W<44||t+d<3)continue;
      cuenta(v,z,p,b);
    }
   }
  }
  printf("Triples %d, extremos %lld, tuplas %lld, segunda recta %lld, opciones %lld\n",
          t,extremos,total,segundas,ramas);
 }
}
