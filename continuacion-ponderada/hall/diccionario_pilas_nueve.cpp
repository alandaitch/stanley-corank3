// Un único diccionario de las pilas antes de reetiquetar los puntos.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
using namespace std;using Z=__uint128_t;using V=vector<int>;using P=array<int,9>;
const int fac[]={1,1,2,6,24,120,720,5040,40320,362880};
Z numero(string s){Z v=0;for(char c:s)v=10*v+(c-'0');return v;}
string digitos(Z x){string s;do{s.push_back('0'+x%10);x/=10;}while(x);reverse(s.begin(),s.end());return s;}
int rango(V p,V base){int v=0;sort(base.begin(),base.end());for(int x:p){auto it=find(base.begin(),base.end(),x);assert(it!=base.end());v=v*base.size()+(it-base.begin());base.erase(it);}return v;}
V unrank(int z,V base){V p;sort(base.begin(),base.end());while(base.size()){int s=fac[base.size()-1],k=z/s;z%=s;p.push_back(base[k]);base.erase(base.begin()+k);}return p;}
V clases(){return {0,1,2,3,4,5,6,7,8};}
V grupos(V const&ls,int S,int q){V g;int rest=S;for(int l:ls)if((l>>q&1)&&(l&S)){g.push_back(l&S);rest^=l&S;}while(rest){g.push_back(rest&-rest);rest^=g.back();}return g;}
int img(int m,const P&phi){int t=0;while(m){int j=__builtin_ctz((unsigned)m);m&=m-1;t|=1<<phi[j];}return t;}
Z traducir(Z z,V const&actual,V const&nueva,const P&phi){
 auto palabra=unrank(z%fac[9],clases());z/=fac[9];V pp;for(int q:palabra)pp.push_back(phi[q]);Z out=rango(pp,clases()),mult=fac[9];
 int S=0,T=0;for(int q:palabra){V g=grupos(actual,S,q);int m=fac[g.size()];V w=unrank(z%m,g);z/=m;for(int &l:w)l=img(l,phi);
 out+=mult*rango(w,grupos(nueva,T,phi[q]));mult*=m;S|=1<<q;T|=1<<phi[q];}assert(!z);return out;
}
V imagen(V xs,P const&p){for(int &v:xs)v=img(v,p);sort(xs.begin(),xs.end());return xs;}
int main(int argc,char**argv){
 bool decode=argc>1&&string(argv[1])=="d";V base;string line;ios::sync_with_stdio(false);cin.tie(nullptr);
 map<V,int> orb;map<Z,int> dic;vector<Z> lista;vector<P> perms;int rows=0;long long paths=0;
 if(decode){getline(cin,line);istringstream s(line);int g;while(s>>g)base.push_back(g);}
 else{assert(argc>2);ifstream f(argv[1]);int row=stoi(argv[2]);for(int i=0;i<=row;i++)assert(getline(f,line));istringstream s(line);int x;while(s>>x)base.push_back(x);sort(base.begin(),base.end());for(int x:base)cout<<x<<' ';cout<<'\n';}
 P p={0,1,2,3,4,5,6,7,8};
 do{if(!decode)orb.emplace(imagen(base,p),perms.size());perms.push_back(p);}while(next_permutation(p.begin(),p.end()));
 while(getline(cin,line)){
  istringstream s(line);V locals;int k;
  if(decode){s>>k;locals=imagen(base,perms[k]);for(int x:locals)cout<<x<<' ';cout<<':';}
  else{string sep;locals.resize(base.size());for(int &x:locals)s>>x;s>>sep;assert(sep==":");k=orb.at(locals);cout<<k;}
  P f=perms[k],inv;for(int i=0;i<9;i++)inv[f[i]]=i;string tok;
  while(s>>tok){paths++;if(decode){Z plain;if(tok[0]=='+'){plain=numero(tok.substr(1));lista.push_back(plain);}else plain=lista.at(stoi(tok));
     cout<<' '<<digitos(traducir(plain,base,locals,f));}
   else{Z plain=traducir(numero(tok),locals,base,inv);auto [it,nuevo]=dic.emplace(plain,dic.size());
    cout<<' ';if(nuevo)cout<<'+'<<digitos(plain);else cout<<it->second;}}
  cout<<'\n';rows++;
 }
 cerr<<"Etiquetados "<<rows<<" pilas "<<paths<<" distintas "<<(decode?lista.size():dic.size())<<'\n';
}
