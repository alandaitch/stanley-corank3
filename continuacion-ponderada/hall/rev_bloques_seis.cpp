// Comprueba las cuatro coberturas sobre los rayos de todas las cámaras.
#include <array>
#include <vector>
#include <algorithm>
#include <cassert>
#include <iostream>
#include <cstring>
#include <numeric>
using namespace std;using A=array<int,6>;using M=array<int,3>;vector<M> matchings,triples;vector<A>R;int cacheLE[448][448];vector<int>C;int val[40][448];
bool le(int a,int p,int b,int q){int x=a+64*(p+1),y=b+64*(q+1);int&v=cacheLE[x][y];if(v>=0)return v;for(int r:C)if(val[r][x]>val[r][y])return v=0;return v=1;}
struct Orders{A pi,tau;int flags,split;int P[7]{},T[7]{};};
int main(){
 int nr,nc;cin>>nr>>nc;assert(nr==40&&nc==286);R.resize(nr);for(int i=0;i<nr;i++)for(int&v:R[i])cin>>v;
 for(int r=0;r<40;r++)for(int v=0;v<448;v++){int n=v%64;int p=v/64-1;int a=p>=0?R[r][p]:0;for(int j=0;j<6;j++)if(n>>j&1)a+=R[r][j];val[r][v]=a;}
 for(int a=1;a<64;a++)for(int b=a+1;b<64;b++){int c=63^a^b;if(a&b||c<=b||__builtin_popcount(a)!=2||__builtin_popcount(b)!=2||__builtin_popcount(c)!=2)continue;matchings.push_back({a,b,c});}
 for(int x=0;x<15;x++)for(int y=x+1;y<15;y++)for(int z=y+1;z<15;z++){int cnt[64]{};bool ok=true;for(int i:{x,y,z})for(int g:matchings[i])if(cnt[g]++)ok=false;if(ok)triples.push_back({x,y,z});}assert(triples.size()==80);
 A pi{0,1,2,3,4,5},perm=pi;
 vector<A> rel;do{bool ok=true;for(int i=0;i<6;i++){int k=0;for(int j=0;j<i;j++)k+=perm[j]>perm[i];if(k>1)ok=false;}if(ok)rel.push_back(perm);}while(next_permutation(perm.begin(),perm.end()));
 vector<Orders> orders;
 do{if(pi[0]<4)continue;for(A relp:rel){Orders o{};o.pi=pi;for(int i=0;i<6;i++)o.tau[i]=pi[relp[i]];
 int m=o.tau[5],n=pi[0];o.flags=(n==5&&m==2&&pi[5]<=2?1:0)|(n==5&&m==3&&pi[5]<=3?2:0)|((m+n==9&&m>=4)?4:0);if(!o.flags)continue;
 for(int i=0;i<6;i++){o.P[i+1]=o.P[i]|(1<<pi[i]);o.T[i+1]=o.T[i]|(1<<o.tau[i]);}
 if(o.flags&4){for(int k:{2,4})if(o.P[k]==o.T[k]){o.split=k;orders.push_back(o);}}else orders.push_back(o);
 }}while(next_permutation(pi.begin(),pi.end()));
 int missing[4]{},overlap=0;
 for(int ch=0;ch<nc;ch++){int k;cin>>k;C.resize(k);for(int&x:C)cin>>x;memset(cacheLE,-1,sizeof(cacheLE));
 array<int,80>seen{};
 for(const auto&o:orders){
   int N=o.pi[0],Mmax=o.tau[5];int mask[4][3]{}; // modos: separación2,3, inserción2,3
   for(int i=0;i<15;i++){auto seq=matchings[i];do{int ds[2]={seq[0],seq[0]|seq[1]};bool a=true,b=true,c=true,bext[2]={1,1},cext[2]={1,1};
     for(int t=0;t<2;t++){int j=2+2*t,u=o.pi[j-1],v=o.tau[j],P=o.P[j],T=o.T[j],d=ds[t];
       a&=le(P,-1,d,-1)&&le(d,-1,T,-1);
       b&=le(P,-1,d,-1)&&le(d,u,P,Mmax);
       c&=le(d,-1,T,-1)&&le(T,v,d,N);
       if(o.split==j)for(int z=0;z<2;z++){bext[z]&=le(d,z+2,P,Mmax);cext[z]&=le(T,z+2,d,N);}
     }
     int flag=1<<i;
     for(int g=0;g<4;g++)if(o.flags&(1<<min(g,2))){if(a)mask[g][0]|=flag;if(b&&(g<2||bext[g-2]))mask[g][1]|=flag;if(c&&(g<2||cext[g-2]))mask[g][2]|=flag;}
   }while(next_permutation(seq.begin(),seq.end()));}
   int j=0;for(auto tr:triples){if(seen[j]!=15){do{for(int g=0;g<4;g++)if((mask[g][0]>>tr[0]&1)&&(mask[g][1]>>tr[1]&1)&&(mask[g][2]>>tr[2]&1))seen[j]|=1<<g;}while(next_permutation(tr.begin(),tr.end()));}j++;}
 }
 for(int s:seen){for(int i=0;i<4;i++)missing[i]+=!(s>>i&1);overlap+=((s&9)==0);}
 }
 assert(!missing[1]&&!missing[2]&&!overlap);cout<<"camaras "<<nc<<" ternas "<<triples.size()<<" faltantes sep2/sep3/ins2/ins3 ";for(int f:missing)cout<<f<<" ";cout<<"interseccion "<<overlap<<"\n";
}
