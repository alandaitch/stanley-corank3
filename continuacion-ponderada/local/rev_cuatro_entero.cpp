// Enumeración alternativa por cardinalidades crecientes. No importa módulos de la demostración.
#include <algorithm>
#include <cassert>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
int tri(int a){return a*(a-1)/2;}
int pos(int v){return max(v,0);}
int J,e,k,K,g,H,A,B,W,scalar,incMin,wallMax,resMin,needLevel,highestOther;
long long totalShapes=0,tested=0;set<vector<int>> patterns;
vector<int> groups,ext;
bool withSix=false;set<array<int,13>> impossible;
void run(){
 vector<int> lengths=ext;for(int t:groups)lengths.push_back(t+4);
 sort(lengths.rbegin(),lengths.rend());if(lengths[0]!=K||lengths[1]!=J+2)return;
 vector<int> left(J);
 for(int i=1;i<=J;i++){
  int z=-(groups.size()-1)*pos(3-i);
  for(int j=1;j<(int)lengths.size();j++)z+=pos(lengths[j]-i-1);
  assert(z>=0);left[i-1]=z;
 }
 if(left[needLevel-1]<k)return;
 multiset<int> rows;for(int f=1;f<k;f++)rows.insert(f);for(int n=0;n<K;n++)rows.insert(k);
 while(!left.empty()){
  while(!left.empty()&&!left.back())left.pop_back();
  if(left.empty())break;int h=left.size();assert(rows.size()>(unsigned)h);
  auto at=rows.rbegin();advance(at,h);int floor=*at;
  int q=0;vector<int> l0;
  for(int j=0;j<h;j++){
   int offered=min(k,floor+h-j-1);
   if(q==j&&left[j]>=offered){q++;l0.push_back(offered);}else l0.push_back(left[j]);
  }
  for(int i=1;i<h;i++)assert(l0[i-1]>l0[i]||(l0[i-1]==k&&l0[i]==k));
  if(q)for(int i=0;i<=q;i++)rows.erase(prev(rows.end()));
  for(int j=q;j<h;j++)for(int rep=0;rep<1+(j==0);rep++){
   auto f=rows.lower_bound(left[j]);assert(f!=rows.end());rows.erase(f);
  }
  for(int j=0;j<q;j++)left[j]-=l0[j];left.resize(q);
 }
 tested++;vector<int> id(2,std::numeric_limits<int>::min());id.insert(id.end(),groups.begin(),groups.end());id.push_back(-1);id.insert(id.end(),ext.begin(),ext.end());patterns.insert(id);
}
void enumerateHistogram(int smallest,int nr,int budget,int inc,int wall,int need){
 if(nr==0){if(!budget&&inc>=incMin&&wall<=wallMax&&need>=resMin)run();return;}
 int cap=highestOther;
 if(smallest>cap||budget<nr*tri(smallest)||budget>nr*tri(cap)||wall>wallMax||inc+nr*cap<incMin||need+nr*pos(cap-needLevel-1)<resMin)return;
 // Jensen entera para la incidencia total requerida en las partes faltantes.
 int I=max(nr*smallest,incMin-inc),avg=I/nr;
 if(nr*tri(avg)+(I%nr)*avg>budget)return;
 if(wall+max(0,I-nr*(g-1))>wallMax)return;
 if(2*budget>2*nr*tri(g-1)+(cap+g-2)*(wallMax-wall))return;
 int q=smallest;
 if(q==cap){
  if(budget==nr*tri(q)&&inc+nr*q>=incMin&&wall+nr*pos(q-g+1)<=wallMax&&need+nr*pos(q-needLevel-1)>=resMin){
   for(int j=0;j<nr;j++)ext.push_back(q);run();ext.resize(ext.size()-nr);
  }
  return;
 }
 for(int f=0;f<=nr;f++){
  enumerateHistogram(q+1,nr-f,budget-f*tri(q),inc+f*q,wall+f*pos(q-g+1),need+f*pos(q-needLevel-1));
  ext.push_back(q);
 }
 ext.resize(ext.size()-nr-1);
}
void shape(){
 if(groups.size()<3)return;A=groups[0];B=groups[1];g=groups[2];
 if(g<3||A*B>e||B+4>J+2)return;
 if(A*B+A*(W-A)-W*g>=(e-W-1)*(g-1))return;
 int pairs=tri(W);for(int t:groups)pairs-=tri(t);
 incMin=A*B+A*(W-A);
 int Cmin=incMin/e;
 if(e*tri(Cmin)+(incMin%e)*Cmin>pairs)return;
 for(H=(withSix?3:7);H<=min(K,(int)groups.size());H++){
  if(max(H,A+4)!=K||e<(A-1)*(H-1)+1||min(A+4,H)>J+2)continue;
  if(K==J+2&&H<J+2&&B+4<J+2)continue;
  if(K>J+2&&A+4==K&&max(B+4,H)<J+2)continue;
  int maxq=max(A,H);
  wallMax=W-maxq-1+pos(maxq-g+1);
  resMin=k+pos(K-needLevel-1)+(groups.size()-1)*pos(3-needLevel);
  for(int a:groups){wallMax-=pos(a-g+1);resMin-=pos(a+3-needLevel);}
  highestOther=(H==K&&K>J+2?J+2:H);
  ext={H};totalShapes++;
  array<int,13> key={J,e,K,H,highestOther,pairs,incMin,wallMax,resMin,g,needLevel,A,B};
  if(impossible.contains(key))continue;
  auto before=tested;
  enumerateHistogram(2,e-1,pairs-tri(H),H,pos(H-g+1),pos(H-needLevel-1));
  if(before==tested)impossible.insert(key);
 }
}
void part(int n,int hi){
 if(!n){shape();return;}
 for(int z=min(n,hi);z>=1;z--){
  if(groups.size()<3&&z<3)break;
  if(groups.size()==1&&(groups[0]*z>e||z+4>J+2))continue;
  if(groups.size()==2){
   int a=groups[0],b=groups[1];
   if(a*b+a*(W-a)-W*z>=(e-W-1)*(z-1))continue;
   int minI=a*b+a*(W-a),v=minI/e;
   if(e*tri(v)+(minI%e)*v>tri(W)-tri(a)-tri(b)-tri(z))continue;
  }
  groups.push_back(z);part(n-z,z);groups.pop_back();
 }
}
int main(int argc,char**argv){
 withSix=argc>1;
 for(J=1;J<=11;J++)for(e=J+1;e<2*tri(J);e++){
  if(J>=3&&e<(J-2)*(J-2))continue;
  for(k=J+1;k<=e-J;k++){
   int def=min(k/2,(k+1+(int)sqrt(e))/3)+tri(J)-e;if(def<=0)continue;
   int Z=0;for(int j=1;j<=J;j++)if(tri(j)<def)Z=j;
   needLevel=J-Z;assert(needLevel>=1);
   for(K=J+2;K<=e-k+2;K++){
    W=k+K-4;part(W,K-4);
   }
  }
 }
 cout<<"Configuraciones rayos/máxima tras Jensen "<<totalShapes<<" histogramas comprobados "<<tested<<" distintos "<<patterns.size()<<endl;
}
