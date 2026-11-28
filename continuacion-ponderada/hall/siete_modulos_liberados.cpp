// Sólo queda en el núcleo una unidad por contaminación, más un ajuste de paridad.
// Los módulos 2 de las filas posteriores se suponen refinables al usarlos arriba.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <sstream>
#include <vector>
using namespace std;using V=vector<int>;
int tab[512][512];
int pc(int m){return __builtin_popcount((unsigned)m);}
bool le(int a,int b){return tab[a>>4][b>>4]>=((a&15)-(b&15));}
bool gap(int a,int b,int u,int c){return le(c,a)||le(b,c+u)||le(b-a,u+1);}
struct Node{int c,par;bool oldcut,ok;};
V gs(const V&l,int p,int S){V v;int a=S;for(int m:l)if((m>>p&1)&&(m&S)){v.push_back((m&S)*16);a^=m&S;}
 while(a){int x=a&-a;v.push_back(x*16);a^=x;}sort(v.begin(),v.end());return v;}
V prep(const V&g){int h=1<<g.size();V s(h);for(int a=1;a<h;a++)s[a]=s[a&(a-1)]+g[__builtin_ctz((unsigned)a)];return s;}
V path(const V&seen,const V&g){V v;for(int s=seen.size()-1;s;s^=1<<seen[s])v.push_back(g[seen[s]]);reverse(v.begin(),v.end());return v;}
V first(const V&g,const V&s,const V&center,int u){
 int n=g.size(),h=1<<n;V see(h,-1);see[0]=n;
 for(int a=1;a<h;a++){
  int par=-1;for(int b=a;b;b&=b-1){int j=__builtin_ctz((unsigned)b);if(see[a^(1<<j)]>=0){par=j;break;}}
  if(par<0)continue;bool ok=true;if(a+1<h){int p=0;for(int d:center){if(!gap(p,p+d,u,s[a])){ok=false;break;}p+=d;}}
  if(ok)see[a]=par;
 }if(see.back()<0)return {};return path(see,g);
}
V last(const V&g,const V&s,const V&center,int u){
 int n=g.size(),h=1<<n;V see(h,-1);see[0]=n;V cuts;int pos=0;
 for(int v:center){if(v==2)cuts.push_back(pos+1);pos+=v;cuts.push_back(pos);}cuts.pop_back();
 for(int a=1;a<h;a++)for(int b=a;b;b&=b-1){
  int j=__builtin_ctz((unsigned)b),prev=a^(1<<j);if(see[prev]<0)continue;bool ok=true;
  for(int c:cuts)if(!gap(s[prev],s[a],u,c)){ok=false;break;}
  if(ok){see[a]=j;break;}
 }if(see.back()<0)return {};return path(see,g);
}
void out(const V&v){cout<<" /";for(int m:v)cout<<' '<<m;}
int main(int argc,char**argv){int limit=argc>1?atoi(argv[1]):0;
 for(int a=0;a<512;a++)for(int b=0;b<512;b++){
 bool ok=true;for(int i=0;i<9;i++)if(pc(a>>i)>pc(b>>i))ok=false;tab[a][b]=ok?2*(pc(b)-pc(a)):-100;
 }
 string line;long long count=0,nok=0,seen=0;while(getline(cin,line)){
  istringstream st(line);string s;int n;st>>s>>n;V ls(7);for(int &x:ls)st>>x;
  int d=0;for(int l:ls)d+=(l>>6)&1;if(d!=1||find(ls.begin(),ls.end(),448)==ls.end())continue;
  seen++;
  for(int m=0;m<64;m++)for(int pa=0;pa<2;pa++){
   count++;int f=pc(m)+pa;auto q=gs(ls,6,63);for(int&z:q)z+=pc((z>>4)&m);if(pa)q.push_back(1);
   auto su=prep(q);bool ok=false;
   for(int hi=7;hi<=8&&!ok;hi++){
    int low=15-hi;auto middle=gs(ls,hi,127),lo=gs(ls,low,127|(1<<hi));
    for(int j=0;j<f/2;j++){middle.push_back(2);lo.push_back(2);}
    if(f%2){middle.push_back(1);lo.push_back(1);}sort(middle.begin(),middle.end());auto sb=prep(lo);
    do{
     V x=first(q,su,middle,64*16);if(x.empty())continue;V z=last(lo,sb,middle,(1<<hi)*16);if(z.empty())continue;
     cout<<"cert";for(int l:ls)cout<<' '<<l;cout<<" : "<<m<<' '<<pa<<' '<<hi;out(x);out(middle);out(z);cout<<'\n';
     ok=true;break;
    }while(next_permutation(middle.begin(),middle.end()));
   }
   if(ok)nok++;else if(count-nok<=15){cerr<<"NO";for(int l:ls)cerr<<' '<<l;cerr<<" : "<<m<<' '<<pa<<'\n';}
  }
  if(limit&&seen>=limit)break;
 }
 cerr<<"Sistemas "<<seen<<" pruebas "<<count<<" pasaron "<<nok<<" no "<<count-nok<<'\n';
}
