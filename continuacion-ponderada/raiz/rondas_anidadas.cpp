// Relajación para tres dobles: cobra el descuento por salidas de la primera ronda.
#include <algorithm>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <vector>
using namespace std;
using I=long long;
I C(I n){return n*(n-1)/2;}
int groups(int mass,int minimum,int cap){
 if(mass<0||minimum>mass||cap<1)return -1;
 return max(minimum,(mass+cap-1)/cap);
}
I hinge(int mass,int minimum,int cap,int threshold){
 // Máximo de la suma (t-threshold)^+ sobre una partición acotada.
 int count=groups(mass,minimum,cap);
 if(count<0)return -100000000;
 if(!threshold)return mass;
 if(cap==1)return 0;
 int left=mass-count;
 return I(left/(cap-1))*max(0,cap-threshold)+max(0,1+left%(cap-1)-threshold);
}
int many(int mass,int minimum,int cap,int j){
 if(groups(mass,minimum,cap)<0)return -1000000;
 if(j>cap)return 0;
 if(j==1)return mass;
 return min(mass/j,(mass-minimum)/(j-1));
}
bool uncertain(int J,int k,int K,int e,int H){
 if(H<2)return true;
 int V=k+K-6;
 int cap=min(H,J+2),lo=H+2*(e-1),hi=H+cap*(e-1);
 if(I(lo)*(lo-V)>I(V)*e*(e-1))return false;
 while(lo<hi){int m=(lo+hi+1)/2;if(I(m)*(m-V)<=I(V)*e*(e-1))lo=m;else hi=m-1;}
 int left=lo-H-2*(e-1),blocks=cap==2?0:left/(cap-2),rem=cap==2?0:left%(cap-2);
 for(int a=0;a<=3;a++){
  int major=K-2*a;
  if(major<0||major>V||(!a&&H!=K)||(a&&H>J+2))continue;
  int s=a?V-major:0,m=a?max(0,H-int(major>0)):0;
  if((a&&groups(s,m,J)<0)||(a<3&&groups(V,H,J)<0))continue;
  int U=k-6+2*a;
  if(k-3+a<=4||U<=0)continue;
  int deg=max(0,K-3-a),delta=3-max(0,a-1);
  if(e<I(!a)+max({I(deg),(I(U)*deg+J)/(J+1),
      I(major)*max(0,(U-(3-a)*(J-1)+J)/(J+1))}))continue;
  vector<int>D(J+1),cum(J+1);int qmax=0;

  I extpairs=I(a!=0)*C(H)+(e-1)+I(blocks)*(C(cap)-1)+C(2+rem)-1;
  I pencilsMin=max<I>(0,C(V)-C(major)-extpairs);
  I units=3*V-a*major;
  if(units*(J-1)<2*pencilsMin)continue;
  for(int j=1;j<=J;j++){
   I ext=I(a!=0)*max(0,H-j-1)+I(blocks)*max(0,cap-j-1)+max(0,2+rem-j-1);
   I dh=I(a!=0)*(H>=j+2)+(j+2<=cap?min(e-1,left/j):0);
   I pencil=a*hinge(s,m,J,j-1)+(3-a)*hinge(V,H,J,j-1);
   I dhp=a*many(s,m,J,j)+(3-a)*many(V,H,J,j);
   if(ext+pencil+2*delta>=k)qmax=j;
   dhp=min(dhp,(units*(j+J-1)-2*pencilsMin)/(j*J));
   I shortExterior=I(a!=0)*min(j,H-2)+min<I>(left,(e-1)*min(j,cap-2));
   I pencilPrefix=(units*(j+J-1)-2*pencilsMin)/J;
   cum[j]=shortExterior+pencilPrefix+2*delta;
   D[j]=min({dh+dhp+delta,(I(K)*k+C(k)+3*(V+1))/C(j+2),
         min<I>(e,C(V)/C(j+2))+3+3*V/j});
  }
  if(!qmax)continue;
  int T=k/2;
  for(int n=3;n<=min(12,J+2);n++){
    int sum=k;
    for(int j=1;j<=n-2;j++){
      int v=0;while(v+1+(j+1)*C(v+1)<=D[j])v++;
      sum+=(n-j-1)*(1+v);
    }T=min(T,sum/n);
  }
  int debt=0,sumD=0;
  for(int j=1;j<=J;j++){
   sumD+=D[j];
   int bound=min(sumD,cum[j]);if(bound<0){T=-1;break;}
   int v=0;while((v+1)*(v+1)<=bound)v++;
   debt+=1+v;
   T=min(T,(k+debt)/(j+2));
  }
  // En una falla, el número real de rondas es al menos este valor.
  int need=max<I>(0,e-C(J)+C(J-qmax));
  if(T<need)continue;
  // Se acotan prefijos acumulados usando cada intervalo de niveles.
  // El tamaño real de todo prefijo futuro es como mínimo el inferido de sus cotas.
  vector<int> upperCount(J+1);bool possible=true;
  for(int j=1;j<=J;j++){
   int hi=T;
   for(int x=0;x<=T;x++){
    int after=max(0,x-1),big=max(0,need-x);
    bool valid=true;
    for(int m=1;m<=j;m++){
     int small=upperCount[m-1];
     if(after<=small)continue;
     int maxneed=accumulate(D.begin()+m,D.begin()+j+1,0);
     if(m==1)maxneed=min(maxneed,cum[j]);
     int cost=0;
     for(int t=small+1;t<=after;t++){
      int remaining=2*t;
      for(int s=1;s<j;s++)remaining+=max(0,t-upperCount[s]);
      cost+=max(1,remaining-m);
     }
     if(cost+(j-m+1)*big>maxneed){valid=false;break;}
    }
    if(valid)upperCount[j]=x;
   }
   int total=accumulate(upperCount.begin()+1,upperCount.begin()+j+1,0);
   if((j+2)*need>k+total){possible=false;break;}
  }
  if(possible&&upperCount[J]>=need)return true;
 }
 return false;
}
int main(int argc,char**argv){
 assert(argc>1);ifstream in(argv[1]);assert(in);map<int,vector<int>>count;string row;
 while(getline(in,row)){istringstream ss(row);int J,k,K,e,H;ss>>J>>k>>K>>e;auto&stat=count[J];stat.resize(3);
  bool found=false;while(ss>>H)if(uncertain(J,k,K,e,H)){found=true;stat[1]++;if(argc>2)cout<<"r "<<J<<" "<<k<<" "<<K<<" "<<e<<" "<<H<<"\n";}
  if(found){stat[0]++;stat[2]=max(stat[2],k+K-6);}
 }for(auto [j,s]:count)cout<<"J "<<j<<" registros "<<s[0]<<" alturas "<<s[1]<<" unidades "<<s[2]<<"\n";
}
