// Tablero comprimido y enumeración independiente de perfiles por incidencias.
#include <algorithm>
#include <bit>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <random>
#include <set>
#include <vector>
using namespace std;
using I=long long;
mt19937 rng(57290876);
I B2(int n){return (I)n*(n-1)/2;}
struct Check {int mode=0,rounds=0,slack=1000000,at=0;};
Check run(vector<int> rays,const vector<int>& counts){
 sort(rays.rbegin(),rays.rend());int r=rays[0],k=accumulate(rays.begin()+1,rays.end(),0);
 int g=rays.size();assert(g>=2&&r>0);int L=counts.size()-1;
 while(L>2&&!counts[L])--L;
 vector<int> multiplicity(k+1,1);multiplicity[0]=0;multiplicity[k]=r;
 for(int u=1;u<rays[1];u++){
  int z=0;for(int q=1;q<g;q++)z+=max(0,rays[q]-u);
  assert(multiplicity[z]==1);multiplicity[z]=0;
 }
 multiset<int> free;for(int f=1;f<=k;f++)for(int j=0;j<multiplicity[f];j++)free.insert(f);
 vector<I> E(L-2,0);
 for(int n=3;n<=L;n++)for(int t=0;t<n-2;t++)E[t]+=(n-t-2LL)*counts[n];
 Check c;
 while(!E.empty()){
  while(!E.empty()&&!E.back())E.pop_back();
  if(E.empty())break;
  ++c.rounds;int h=E.size();int excess=(int)free.size()-h-1;
  if(excess<c.slack)c.slack=excess,c.at=c.rounds;
  if(excess<0){c.mode=1;break;}
  auto it=free.rbegin();advance(it,h);int base=*it;
  int q=0;
  while(q<h&&E[q]>=min(k,base+h-1-q))q++;
  vector<I> chain;for(int i=0;i<q;i++)chain.push_back(min(k,base+h-1-i));
  for(int i=q;i<h;i++)if(E[i])chain.push_back(E[i]);
  for(int i=1;i<(int)chain.size();i++)if(!(chain[i-1]>chain[i]||(chain[i]==k&&chain[i-1]==k))){c.mode=3;return c;}
  vector<I> next(q);
  for(int i=0;i<q;i++)next[i]=E[i]-min(k,base+h-1-i);
  if(q)for(int j=0;j<=q;j++)free.erase(prev(free.end()));
  for(int j=q;j<h;j++)if(E[j]){
   for(int rep=0;rep<1+(j==0);rep++){
    auto pos=free.lower_bound(E[j]);if(pos==free.end()){c.mode=2;return c;}free.erase(pos);
   }
  }
  E=move(next);
 }
 return c;
}
struct Stats{
 I n=0,errors=0,critical=0;int deep=0;
 void add(Check z,const vector<int>&rs,const vector<int>&f,bool print){
  n++;if(z.slack==0){critical++;deep=max(deep,z.at);}
  if(z.mode){errors++;if(print&&errors<=6){cout<<"FALLA "<<z.mode<<" ronda "<<z.rounds<<" rayos";for(int x:rs)cout<<" "<<x;cout<<" long";for(int l=2;l<(int)f.size();l++)if(f[l])cout<<" "<<l<<"x"<<f[l];cout<<endl;}}
 }
 void show(const char*n){cout<<n<<" casos "<<this->n<<" fallas "<<errors<<" ajustados "<<critical<<" ronda ajustada máxima "<<deep<<endl;}
};
void geometric(int total){
 Stats s[3];
 for(int rep=0;rep<total;rep++){
  int mode=rep%3;
  int g=2+rng()%14;vector<int> qs={2,3,5,7,11,13,17,19};
  int prime=qs[rng()%qs.size()];if(mode==0)g=2+rng()%(prime-1);
  vector<vector<int>> groups(g);vector<int> groupOf;
  for(int i=0;i<g;i++){
   int n=1+rng()%7;
   if(mode==0)n=1+rng()%prime;
   if(mode==1)n=(rng()%3?1:2+rng()%9);
   if(mode==2)n=(i<2?6+rng()%13:1+rng()%4);
   for(int j=0;j<n;j++)groups[i].push_back(groupOf.size()),groupOf.push_back(i);
  }
  int m=groupOf.size();vector<int> f(g+1);vector<int> rs;
  vector<vector<bool>> blocked(m,vector<bool>(m));I pairs=0;
  for(auto&v:groups){rs.push_back(v.size());pairs+=v.size()*(m-v.size());}
  f[2]=pairs/2;
  auto put=[&](const vector<int>&L){
   if(L.size()<3)return false;
   for(int u:L)for(int v:L)if(u!=v&&(groupOf[u]==groupOf[v]||blocked[u][v]))return false;
   for(int u:L)for(int v:L)blocked[u][v]=1;
   f[L.size()]++;f[2]-=B2(L.size());return true;
  };
  if(mode==0){
   vector<vector<int>> pos(g,vector<int>(prime,-1));vector<int> avail(prime);iota(avail.begin(),avail.end(),0);
   for(int i=0;i<g;i++){
    shuffle(avail.begin(),avail.end(),rng);
    for(int j=0;j<(int)groups[i].size();j++)pos[i][avail[j]]=groups[i][j];
   }
   int omit=rng()%6;
   for(int slope=0;slope<prime;slope++)for(int intercept=0;intercept<prime;intercept++){
    if(omit&&rng()%21<(unsigned)omit)continue;
    vector<int> L;for(int i=0;i<g;i++){int v=pos[i][(slope*i+intercept)%prime];if(v>=0)L.push_back(v);}
    put(L);
   }
  }else{
   // Uno o varios transversales grandes, seguidos por un empaquetado sesgado.
   for(int i=0;i<(mode==1?1:8);i++){
    vector<int>L;for(auto &v:groups)L.push_back(v[rng()%v.size()]);put(L);
   }
   vector<int> order(m);iota(order.begin(),order.end(),0);
   for(int trial=0;trial<2*m;trial++){
    shuffle(order.begin(),order.end(),rng);int want=3+rng()%max(1,g-2);
    vector<int>L;for(int u:order){bool ok=true;for(int v:L)if(blocked[u][v]||groupOf[u]==groupOf[v])ok=false;
     if(ok)L.push_back(u);
     if((int)L.size()==want)break;
    }
    put(L);
   }
  }
  s[mode].add(run(rs,f),rs,f,true);
 }
 s[0].show("Diseños transversales restringidos");s[1].show("Recta exterior casi completa");s[2].show("Rayos fuertemente desiguales");
}
void virtuals(int total){
 Stats raw,restr,raycut,allcut;
 for(int t=0;t<total;t++){
  int g=3+rng()%15;vector<int> rs(g);
  for(int &p:rs)p=(rng()%3?1:1+rng()%10);
  sort(rs.rbegin(),rs.rend());int W=accumulate(rs.begin(),rs.end(),0);
  int B=B2(W);for(int p:rs)B-=B2(p);
  vector<int> f(g+1);int left=B,K=3+rng()%(g-2);
  for(int l=K;l>=3;l--){int cap=left/B2(l);int n=rng()%(cap+1);if(l==K)n=max(n,1);f[l]=n;left-=n*B2(l);}
  f[2]=left;Check z=run(rs,f);raw.add(z,rs,f,true);
  I num=accumulate(f.begin(),f.end(),0);I out=0;for(int j=3;j<=K;j++)out+=B2(j-1)*f[j];
  if(num<W-K+1||out-B2(K-1)>B2(W-K))continue;
  bool ok=true;for(int j=3;j<=K;j++)if(f[j]-(j==K)>0&&j>W-K+1)ok=false;
  if(!ok)continue;
  restr.add(z,rs,f,true);
  if(num<rs[0]*rs[1])continue;
  bool rayok=true,moreok=true;
  for(int q=0;q<g;q++){
   vector<int> a(rs.begin()+q,rs.end()),b=a;
   I n=accumulate(a.begin(),a.end(),0),p=B2(n);
   for(int x:a)p-=B2(x);
   I need=0;for(int len=q+2;len<=K;len++)need+=B2(len-q)*f[len];
   if(need>p){rayok=false;break;}
   int S=max(0,K-q);for(int i=0;i<S;i++)--b[i];
   I nop=B2(n-S);for(int x:b)nop-=B2(x);
   I ns=0;for(int len=q+3;len<=K;len++)ns+=B2(len-q-1)*(f[len]-(len==K));
   if(ns>nop)moreok=false;
  }
  if(rayok){raycut.add(z,rs,f,true);if(moreok)allcut.add(z,rs,f,true);}
 }
 raw.show("Multiconjuntos sólo con pares");restr.show("Tras corte por la recta máxima");raycut.show("Más dos rayos y sombras de rayos");allcut.show("Más sección de la recta máxima");
}
void designs(){
 Stats g;vector<int> powers={2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,47,49,53,59,61,64,67,71,73,79,81,83,89,97,101,121,125,128,149,169,191,211,223,243,251,256};
 for(int q:powers){
  for(int f=0;f<5;f++){
   int m=q*q+(f==0||f==1?q+1:0);vector<int>rs,cs(q+2);
   if(f==0){rs.assign(m,1);cs[q+1]=m;}
   if(f==1){rs.assign(q+1,q);cs[q+1]=q*q;}
   if(f==2){rs.assign(m,1);cs[q]=q*(q+1);}
   if(f==3){rs.assign(q+1,q-1);cs[q]=q*q-1;}
   if(f==4){rs.assign(q,q);cs[q]=q*q;}
   auto z=run(rs,cs);g.add(z,rs,cs,true);
   if(q>=97)cout<<"Diseño "<<f<<" q "<<q<<" mínimo sobrante "<<z.slack<<" en ronda "<<z.at<<endl;
  }
 }
 g.show("Planos proyectivos, afines y transversales, centro interno o genérico");}
bool permitted(const vector<int>&rs,const vector<int>&f){
 int g=rs.size(),W=accumulate(rs.begin(),rs.end(),0),K=g;while(K>2&&!f[K])--K;
 if(K<=2)return true;
 int e=accumulate(f.begin(),f.end(),0);if(e<max(W-K+1,rs[0]*rs[1]))return false;
 for(int q=0;q<g;q++){
  vector<int> a(rs.begin()+q,rs.end());I mass=accumulate(a.begin(),a.end(),0);
  I supply=B2(mass),removed=0;for(int v:a)supply-=B2(v);
  I sub=0;for(int j=q+2;j<=K;j++)sub+=B2(j-q)*f[j];if(sub>supply)return false;
  for(int j=0;j<min((int)a.size(),max(K-q,0));j++)--a[j],removed++;
  supply=B2(mass-removed);for(int v:a)supply-=B2(v);
  sub=0;for(int j=q+3;j<=K;j++)sub+=B2(j-q-1)*(f[j]-(j==K));if(sub>supply)return false;
 }
 return true;
}
void profiles(vector<int>&rs,vector<int>&f,int j,int rem,Stats &s){
 if(j<3){f[2]=rem;if(permitted(rs,f))s.add(run(rs,f),rs,f,true);return;}
 int cap=rem/B2(j);for(int c=0;c<=cap;c++){
  f[j]=c;profiles(rs,f,j-1,rem-c*B2(j),s);
 }
 f[j]=0;
}
void partitions(int rem,int bound,vector<int>&r,Stats &s){
 if(rem==0){
  if(r.size()<2)return;
  int g=r.size(),W=accumulate(r.begin(),r.end(),0),B=B2(W);for(int v:r)B-=B2(v);
  vector<int> f(g+1);profiles(r,f,g,B,s);return;
 }
 for(int i=min(bound,rem);i>=1;i--){r.push_back(i);partitions(rem-i,i,r,s);r.pop_back();}
}
void exhaustive(int mx,int start=3){
 for(int W=start;W<=mx;W++){Stats s;vector<int> r;partitions(W,W,r,s);cout<<"W="<<W<<" ";s.show("perfiles filtrados");}
}
void extreme(int N){
 Stats s;int small=1000000;I zeroLarge=0;
 for(int z=0;z<N;z++){
  int g=4+rng()%29;vector<int>rs(g,1);
  int regime=rng()%5;
  for(int i=0;i<g;i++){
   if(regime==1)rs[i]+=rng()%4;
   if(regime==2)rs[i]+=rng()%3?rng()%9:0;
   if(regime==3)rs[i]+=i<2?rng()%20:0;
   if(regime==4)rs[i]+=i<g/3?rng()%14:0;
  }
  sort(rs.rbegin(),rs.rend());int W=accumulate(rs.begin(),rs.end(),0);I B=B2(W);for(int r:rs)B-=B2(r);
  vector<int> f(g+1);f[2]=B;int K=3+rng()%(g-2);f[2]-=B2(K);f[K]=1;
  if(!permitted(rs,f))continue;
  vector<int> ls;for(int l=3;l<=K;l++)ls.push_back(l);shuffle(ls.begin(),ls.end(),rng);
  for(int l:ls){
   int lo=0,hi=f[2]/B2(l);while(lo<hi){int m=(lo+hi+1)/2;f[2]-=m*B2(l);f[l]+=m;
    bool ok=permitted(rs,f);f[2]+=m*B2(l);f[l]-=m;if(ok)lo=m;else hi=m-1;}
   int take=(rng()%2?lo:(int)(rng()%(lo+1)));f[2]-=take*B2(l);f[l]+=take;
  }
  auto c=run(rs,f);s.add(c,rs,f,true);
  if(c.mode&&s.errors==1){cout<<"Primer perfil grande. W "<<W<<" K "<<K<<endl;}
  if(c.slack==0&&W>=40)zeroLarge++;
 }
 s.show("Perfiles extremos admisibles");cout<<"Ajustados con W>=40 "<<zeroLarge<<endl;
}
struct Fixed{I boards=0,candidates=0,checked=0,analytic=0;Stats stat;};
void limited_lines(const vector<int>&rs,vector<int>&f,int maxl,int left,int W,int C,int d,int K,I pairs,Fixed &out){
 if(!left){
  int r=rs[0],r2=rs[1],U=W-K,c=C-W,k=W-r;
  if(c<0||c>B2(d)||pairs<0)return;
  out.candidates++;
  if(r+c-2*d+1<=max(K-U-1,min(U-r2,k))){out.analytic++;return;}
  f[2]=pairs;
  if(permitted(rs,f)){out.checked++;out.stat.add(run(rs,f),rs,f,true);}
  return;
 }
 if(C+maxl*left<W||C+3*left>W+B2(d))return;
 for(int x=3;x<=maxl&&B2(x)<=pairs;x++){
  if(K&&x>W-K+1)continue;
  f[x]++;limited_lines(rs,f,x,left-1,W,C+x,d,K?K:x,pairs-B2(x),out);f[x]--;
 }
}
void limited_parts(int rem,int limit,vector<int>&r,int d,Fixed&out){
 if(!rem){
  int g=r.size();if(g<3)return;
  out.boards++;int W=accumulate(r.begin(),r.end(),0);I pairs=B2(W);for(int z:r)pairs-=B2(z);
  vector<int> f(g+1);limited_lines(r,f,g,d,W,0,d,0,pairs,out);return;
 }
 for(int i=min(rem,limit);i>=1;i--){r.push_back(i);limited_parts(rem-i,i,r,d,out);r.pop_back();}
}
void finite_delta(int d){
 int M=2*B2(d)+B2(d-1);Fixed out;vector<int> r;
 for(int W=3;W<=M;W++){
  limited_parts(W,d,r,d,out);
  if(W%10==0||W==M)cout<<"delta "<<d<<" W<="<<W<<" tableros "<<out.boards
    <<" candidatos "<<out.candidates<<" por dos rondas "<<out.analytic<<" restantes geométricos "<<out.checked<<endl;
 }
 out.stat.show("núcleos filtrados restantes");
}
void mild(int N){
 Stats summary;I third=0,border=0;int longest=0;
 for(int z=0;z<N;z++){
  int r=3+rng()%11,n=2*(r-1);vector<vector<int>>ray(2),points;
  vector<set<int>> usedLabels(2);vector<int> deg(n);
  set<pair<int,int>> used;
  auto edge=[&](int a,int b,int k){
   if(a>b)swap(a,b);if(!used.emplace(a,b).second)return;
   auto id=points.size();points.push_back({a,b});ray[k].push_back(id);usedLabels[k].insert(a);usedLabels[k].insert(b);
   deg[a]++;deg[b]++;
  };
  for(int i=0;i<n;i+=2){edge(i,i+1,0);edge(i+1,(i+2)%n,1);}
  int density=rng()%101;
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(!used.contains({i,j})&&int(rng()%100)<density){
   int place=-1;
   for(int s=2;s<(int)ray.size();s++)if(!usedLabels[s].contains(i)&&!usedLabels[s].contains(j)&&(int)ray[s].size()<r-1&&rng()%3){place=s;break;}
   if(place<0){place=ray.size();ray.emplace_back();usedLabels.emplace_back();}
   edge(i,j,place);
  }
  int K=n+2+rng()%8,u=points.size();vector<int> lengths(n);
  for(int i=0;i<n;i++)lengths[i]=1+deg[i];
  for(int i=0;i<K;i++){
   int labels=i<n?i:-1;int target=-1;
   if(i>=n&&i<n+2)target=i-n;
   else{
    for(int q=2;q<(int)ray.size();q++)if(!usedLabels[q].contains(-2)&&
          (labels<0||!usedLabels[q].contains(labels))&&(int)ray[q].size()<r&&rng()%3){target=q;break;}
   }
   if(target<0){target=ray.size();ray.emplace_back();usedLabels.emplace_back();}
   usedLabels[target].insert(-2);ray[target].push_back(u+i);
  }
  vector<int> rr;for(auto&v:ray)rr.push_back(v.size());sort(rr.rbegin(),rr.rend());
  assert(rr[0]==r&&rr[1]==r);int g=rr.size(),W=u+K;
  vector<int> f(g+1);f[2]=B2(W);
  for(int a:rr)f[2]-=B2(a);
  for(int a:lengths){assert(a<=g);f[a]++;f[2]-=B2(a);}
  assert(K<=g);f[K]++;f[2]-=B2(K);assert(f[2]>=0);
  auto c=run(rr,f);longest=max(longest,c.rounds);third+=c.rounds==3;summary.add(c,rr,f,true);
 }
 summary.show("Geometrías con concurrencias dobles y dos emparejamientos perfectos");cout<<"Rondas máximas "<<longest<<" en tercera "<<third<<endl;
}
int main(int argc,char**argv){if(argc==3&&atoi(argv[1])==-5)mild(atoi(argv[2]));else if(argc==3&&atoi(argv[1])==-4)finite_delta(atoi(argv[2]));else if(argc==4&&atoi(argv[1])==-2)exhaustive(atoi(argv[2]),atoi(argv[3]));else if(argc==3&&atoi(argv[1])==-3)extreme(atoi(argv[2]));else if(argc==3&&atoi(argv[1])==-2)exhaustive(atoi(argv[2]));else if(argc==2&&atoi(argv[1])==-1)designs();else if(argc==3&&atoi(argv[1])==0)virtuals(atoi(argv[2]));else geometric(argc>1?atoi(argv[1]):20000);}
