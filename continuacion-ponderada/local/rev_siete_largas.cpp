// Revisión por longitud máxima fijada y longitud total acotada en cada nodo.
#define main verificar_otros_perfiles
#include "rev_tablero_rayos.cpp"
#undef main
struct Limits {
 vector<int>g,counts;int W,K,minimum,maximum;
 long long pairs,hits=0,profiles=0,third=0;
};
void addlines(Limits& z,int len,int rem,int sum,int available){
 if(sum+rem*len<z.minimum||sum+3*rem>z.maximum||available<3*rem)return;
 if(rem){
  int first=max(3,(z.minimum-sum+rem-1)/rem);
  int last=min(len,z.maximum-sum-3*(rem-1));
  for(int a=first;a<=last;a++){
   z.counts[a]++;addlines(z,a,rem-1,sum+a,available-B2(a));z.counts[a]--;
  }
  return;
 }
 z.hits++;z.counts[2]=available;if(!permitted(z.g,z.counts))return;
 z.profiles++;Check r=run(z.g,z.counts);assert(!r.mode);z.third+=r.rounds>=3;
}
void rayset(vector<int>&r,int n,int hi,int W,long long&hits,long long&tested,long long&third){
 if(n){
  for(int x=min(n,hi);x>=1;x--){r.push_back(x);rayset(r,n-x,x,W,hits,tested,third);r.pop_back();}return;
 }
 if(r.size()<3)return;
 int k=W-r[0],B=B2(W);for(int a:r)B-=B2(a);
 Limits z{r,vector<int>(r.size()+1),W,0,0,W+21,B};
 for(int K=3;K<=(int)r.size();K++){
  int U=W-K;if(U>21)continue;
  int maxnu=max({0,min(k,U-r[1]),K-U-1});
  // El tablero entero no tiene huecos por encima de K niveles de la primera ronda.
  int firstoffer=k-max(0,2-r[0]);
  z.minimum=max(W,maxnu+1+14+firstoffer); // R1=sum−14, nu1=R1−oferta.
  if(z.minimum>z.maximum)continue;
  z.K=K;z.counts[K]++;
  addlines(z,min(K,U+1),6,K,B-B2(K));z.counts[K]--;
 }
 hits+=z.hits;tested+=z.profiles;third+=z.third;
}
int main(){
 long long hits=0,tested=0,third=0;vector<int>r;
 for(int W=3;W<=57;W++)rayset(r,W,7,W,hits,tested,third);
 cout<<"Siete largas; tras cotas elementales "<<hits<<" tableros con todas las sombras "<<tested
     <<" de tres o más rondas "<<third<<" fallas 0"<<endl;
}
