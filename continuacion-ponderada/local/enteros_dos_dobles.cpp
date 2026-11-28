// Cubre histogramas enteros combinados de dos lápices, con verificación explícita D″.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
#include <sstream>
#include <string>
using namespace std;
int J,k,K,e,f,H,mp,b,U,n,Imin;
ofstream dump;
long long lineHists,penHists,allocs,failed,states;array<int,20> L,G,tot;
int C(int x){return x<2?0:x*(x-1)/2;}
int pos(int x){return max(0,x);}
int lowerdiv(int x,int y){return x<=0?0:(x+y-1)/y;}
bool run(){
 array<int,340> row{};int nr=K+k-1;assert(nr<(int)row.size());for(int j=0;j<k-1;j++)row[j]=j+1;for(int j=k-1;j<nr;j++)row[j]=k;
 array<int,20> need{};for(int j=1;j<=J;j++)for(int m=j+2;m<=J+2;m++)need[j-1]+=(m-j-1)*tot[m];
 int N=J;array<int,20> pay{};
 while(N){if(!need[N-1]){N--;continue;}if(nr<=N)return false;int base=row[nr-1-N],q=0;
  for(;q<N;q++){int offer=min(k,base+N-q-1);if(offer>need[q])break;pay[q]=offer;need[q]-=offer;}
  for(int j=q;j<N;j++)pay[j]=need[j];
  for(int j=0;j<N;j++){
   if(pay[j]<=0||pay[j]>row[nr-2-j])return false;
   if(j&&pay[j-1]<=pay[j]&&!(pay[j]==k&&pay[j-1]==k))return false;
  }
  if(q)nr-=q+1;for(int j=q;j<N;j++)for(int m=0;m<1+(j==0);m++){auto it=lower_bound(row.begin(),row.begin()+nr,need[j]);if(it==row.begin()+nr)return false;move(it+1,row.begin()+nr,it);nr--;}
  N=q;
 }return true;
}
void test(int inc){
 penHists++;
 int sumG=0,heavy=0;for(int j=1;j<=mp;j++){sumG+=G[j];if(j>=3)heavy+=G[j];}
 if(heavy<4||sumG<2*(H-(f>0))||sumG+e<U)return;
 if(inc<Imin+max(0,sumG+2*(f>0)-2*H))return;
 // Hay s_i<=H rayos de uno de los dos lápices que tocan la máxima exterior.
 for(int z=1;z<=mp;z++){
  int miss=2*n-2*H*z;for(int j=z+1;j<=mp;j++)miss-=(j-z)*G[j];
  if(inc<Imin+miss)return;
 }
 int big=mp;while(big&&!G[big])big--;
 if(inc<e+f*big+(n-big)*(big-1))return;
 if(e<f*big)return;
 int rmax=0;for(int m=2;m<=K;m++){tot[m]=L[m]+G[m-2]+(m==f+4);if(tot[m])rmax=m;}
 for(int m=J+3;m<K;m++)if(tot[m])return;
 if(rmax!=K||((K>J+2)?tot[K]!=1||!tot[J+2]:tot[K]<2))return;
 tot[K]--;int delta=0;for(int m=b+2;m<=J+2;m++)delta+=(m-b-1)*tot[m];
 if(delta<k)return;
 allocs++;
 if(dump.is_open()){
  dump<<J<<' '<<k<<' '<<K<<' '<<e;
  for(int i=2;i<=J+2;i++)dump<<' '<<tot[i];
  dump<<'\n';
 }
 if(!run()){
  if(failed<20){
   cout<<"FAIL "<<J<<' '<<k<<' '<<K<<' '<<e<<' '<<f<<' '<<H<<" rayos";
   for(int j=1;j<=mp;j++)cout<<' '<<G[j];cout<<" ext";for(int j=2;j<=H;j++)cout<<' '<<L[j];cout<<endl;
  }failed++;
 }
}
void pencil(int j,int mass,int pairs,int req,int inc){
 if(mass<0||pairs<0||pairs>mass*(j-1)/2||req>0&&j+1<=b)return;
 if(j==2){int singles=mass-2*pairs;if(singles<0)return;G[1]=singles;G[2]=pairs;test(inc);return;}

 // Maximizar bisagra por unidad usando partes todas máximas.
 if(req>mass*pos(j+1-b)/j)return;
 int range=min(mass/j,pairs/C(j));for(int c=0;c<=range;c++){
  G[j]=c;pencil(j-1,mass-j*c,pairs-C(j)*c,req-c*pos(j+1-b),inc);
 }
 G[j]=0;
}
void lines(int j,int cnt,int deficit,int pairs,int inc,int demand){
 if(deficit<0||cnt<0||pairs>C(U)-C(f))return;
 if(j==H){
  if(cnt<1)return;L[H]=cnt;pairs+=cnt*C(H);inc+=cnt*H;demand+=cnt*pos(H-b-1);
  if(inc<Imin)return;
  int target=C(U)-C(f)-pairs;
  if(target<0||target>n*(mp-1))return;
  int req=k+pos(K-b-1)-pos(f+3-b)-demand;
  lineHists++;pencil(mp,2*n,target,req,inc);return;
 }
 int hi=min(cnt-1,deficit/(H-j));
 for(int c=0;c<=hi;c++){L[j]=c;lines(j+1,cnt-c,deficit-c*(H-j),pairs+c*C(j),inc+c*j,demand+c*pos(j-b-1));}
 L[j]=0;
}
int firstNeeded(){
 int T=k/2;
 for(int cost=3;cost<=min(12,J+2);cost++){
  int balance=k;
  for(int j=1;j<=cost-2;j++){
   int bound=e+1+2*n/j, h=0;
   while(h+1+(j+1)*C(h+1)<=bound)++h;
   balance+=(cost-j-1)*(1+h);
  }
  T=min(T,balance/cost);
 }
 for(int level=1;level<=J;level++)
  if(C(J-level)<T+C(J)-e)return level;
 return 0;
}
int main(int argc,char**argv){
 int a=argc>1?atoi(argv[1]):3,z=argc>2?atoi(argv[2]):9;
 bool raw=argc>3&&string(argv[3])=="entero";
 ifstream in(raw?"barrido_dos_dobles_estados.log":"dos_dobles_racionales.dat");
 assert(in.is_open());
 if(argc>4){dump.open(argv[4]);assert(dump.is_open());}
 int last=0;string line;
 while(getline(in,line)){
  istringstream pars(line);
  if(raw){string tag;pars>>tag;if(tag!="s")continue;}
  pars>>J>>k>>K>>e>>f>>H>>mp;
  if(J<a||J>z)continue;
  if(last&&last!=J)cout<<"J completado "<<last<<" estados "<<states<<" ext "<<lineHists<<" lápices "<<penHists<<" D "<<allocs<<" fallas "<<failed<<endl;
  last=J;U=k+K-4;n=U-f;
  if(raw)b=firstNeeded();
  else {pars>>b;assert(b==firstNeeded());}
  if(!b)continue;
  states++;L.fill(0);G.fill(0);Imin=H+e-1+(H-2)*(U-H);
  lines(2,e,e*H-Imin,0,0,0);
 }
 cout<<"Final "<<last<<" estados "<<states<<" ext "<<lineHists<<" lápices "<<penHists<<" D "<<allocs<<" fallas "<<failed<<endl;
 return failed?1:0;
}
