// Regímenes de presupuesto para dos pesos dos. No exige realizabilidad del histograma.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <iostream>
#include <vector>
using namespace std;using I=long long;
int tri(int n){return n<2?0:n*(n-1)/2;}
int ceilp(int a,int b){return a<0?0:(a+b-1)/b;}
int gain(int k,const vector<int>&D,int J){
 int T=k/2;for(int m=3;m<=min(12,J+2);m++){
  int n=k;for(int i=1;i<=m-2;i++){int h=0;while(h+1+(i+1)*tri(h+1)<=D[i])++h;n+=(m-i-1)*(1+h);}
  T=min(T,n/m);
 }return T;
}
int main(int argc,char** argv){
 long long tot=0;
 for(int J=1;J<=16;J++){
  int cases=0,umin=999,umax=0,kmax=0,Kmax=0,elo=999,ehi=0;I boxes=0;
  for(int k=J+1;k<=J*J+12*J+30;k++){
   int top=k/2+tri(J)-1;
   int v0=max(0,k-4);
   if(v0*(v0-2*J+1)>top*(J+2)*(J+1))continue;
   for(int K=J+2;K<=top+4;K++){
    int U=K+k-4;
    int lo=1000000,hi=0;
    for(int i=0;i<4;i++)for(int j=0;j<4;j++){
     int d=__builtin_popcount(i),f=__builtin_popcount(j),z=__builtin_popcount(i&j);
     if(z>1||k-2+d<=4)continue;
     int V=k-4+2*d,inside=K-2*d;
     for(int eps=0;eps<=1-z;eps++){
      int u=inside-eps,v=J+2-2*f-eps;
      if(u<0||v<0||inside+J+2-2*f-eps>U)continue;
      int e=max({0,(i==0)+(j==0)+u*v-(2-d-f+z)*min(u,v),
           K-d-2+(i==0),ceilp(V*(K-d-2),J+1)+(i==0),
           inside*ceilp(V-(2-d)*(J-1),J+1)+(i==0),
           ceilp(V*(V-2*J+1),(J+2)*(J+1))});
      // Todos salvo la principal tienen entre dos y J+2 copias totales.
      vector<int>D(J+2,0);for(int n=1;n<=J;n++)D[n]=top+1+2*U/n;
      int t=gain(k,D,J)+tri(J)-1;
      if(e<=t){lo=min(lo,e);hi=max(hi,t);}
     }
    }
    if(lo<=hi){
     int gotlo=999, gothi=0;
     for(int e=lo;e<=hi;e++){
      bool ok=false;
      for(int f=0;f<=min(K-4,U-6);f++){
       int N=U-f;
       for(int H=2;H<=K;H++){
        if(max(H,f+4)>K||min(H,f+4)>J+2)continue;
        int maxPen= (max(H,f+4)==K&&K>J+2?J:K-2);
        // Ganancia máxima en la suma de binomiales por rayos de cada familia.
        int maxFA=H-(int)(f>0);
        if(maxFA<2)maxFA=2;
        auto maxPairs=[&](int cap){
         int count=max(maxFA,ceilp(N,cap));if(N<count||cap<3||N<6+count-2)return -100000;
         int rem=N-count;int l=rem/(cap-1),partial=rem%(cap-1);
         return l*tri(cap)+tri(1+partial);
        };
        int g1=maxPairs(maxPen),g2=maxPairs(J);
        if(g1<0||g2<0)continue;
        int need=tri(U)-tri(f)-g1-g2;
        int H2=(H==K&&K>J+2?J+2:H);
        if(need>tri(H)+(e-1)*tri(H2))continue;
        if((e-1)*(H2-1)<(H-2)*(U-H))continue;
        // Al borrar H: toda otra externa deja al menos ell-1 puntos.
        int ri=(H-2)*(U-H)+H+e-1; // I>=ri, mejor que el conteo de e.
        if(ri>H+(e-1)*H2)continue;
        if(argc>1)cout<<"s "<<J<<" "<<k<<" "<<K<<" "<<e<<" "<<f<<" "<<H<<" "<<maxPen<<endl;
        ok=true;
       }
      }
      if(ok){gotlo=min(gotlo,e);gothi=max(gothi,e);boxes++;}
     }
     if(gotlo<=gothi){cases++;umin=min(umin,U);umax=max(umax,U);kmax=max(kmax,k);Kmax=max(Kmax,K);elo=min(elo,gotlo);ehi=max(ehi,gothi);}
    }
   }
  }
  cout<<"J "<<J<<" pares k,K "<<cases<<" tuplas e "<<boxes<<" rango U "<<umin<<" "<<umax<<" e "<<elo<<" "<<ehi<<" max k,K "<<kmax<<","<<Kmax<<endl;tot+=boxes;
 }
 cout<<"totales "<<tot<<endl;
}
