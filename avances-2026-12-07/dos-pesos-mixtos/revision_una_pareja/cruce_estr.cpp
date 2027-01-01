// "S tiene dato del esquema e" (busqueda sin separar rangos) contra "alguna particion de S es >= una estructura minima".
#include "datos.h"
#include <cstring>
typedef std::array<signed char,9> M;
struct Es{ std::vector<M> b; };
int main(int c,char**v){ int Kx=atoi(v[1]),Mu=atoi(v[2]); std::mt19937 g(23); for(int a=3;a+1<c;a+=2){ int e=atoi(v[a]); Esq E=esquema(e); std::map<std::string,std::vector<Es>> T; FILE*f=fopen(v[a+1],"r"); char l[256];
   while(fgets(l,256,f)){ std::string s=l; while(!s.empty()&&s.back()=='\n')s.pop_back(); size_t p=s.find('|'); std::string k=s.substr(0,p); Es x; M m; m.fill(0); for(size_t i=p+1;i<=s.size();i++){ if(i==s.size()||s[i]=='|'){x.b.push_back(m);m.fill(0);} else m[s[i]-'0']++; } T[k].push_back(x);}
   for(int k=0;k<=5;k++){ long n=0,si=0,dif=0; auto ver=[&](const W&w){ n++; bool d=dato(w,e); int j=0;for(int i=0;i<w.n;i++)if(w.par>>i&1)j=i; bool q=false; std::string cu; std::vector<M> B;
       std::function<void(int,int)> rec=[&](int s,int pos){ if(q)return; if(s==E.K-1){ if(pos>j+1){} else return; M m; m.fill(0); for(int i=pos;i<w.n;i++)m[w.s[i]]++; B.push_back(m); auto it=T.find(cu); if(it!=T.end())for(auto&x:it->second){ bool o=true; for(int a=0;a<E.K&&o;a++)for(int r=0;r<9;r++)if(x.b[a][r]>B[a][r]){o=false;break;} if(o){q=true;break;} } B.pop_back(); return; }
         M m; m.fill(0); for(int p=pos;p<w.n;p++){ bool en=p==j; if(E.cs[s]==2){ if(en){cu+=char('0'+w.s[p]);cu+=char('0'+w.s[p+1]);B.push_back(m);rec(s+1,p+2);B.pop_back();cu.resize(cu.size()-2);} }
             else if(p!=j&&p!=j+1){cu+=char('0'+w.s[p]);B.push_back(m);rec(s+1,p+1);B.pop_back();cu.pop_back();}
             if(en)return; m[w.s[p]]++; } };
       rec(0,0); si+=d; if(q!=d){ if(!dif++)printf("DIF %s dato=%d estr=%d\n",txt(w).c_str(),d,q);} };
     if(k<=Kx)palabras(k,ver); else for(int i=0;i<Mu;i++)ver(azar(k,g)); printf("esquema %d k=%d %s palabras=%ld con_dato=%ld diferencias=%ld\n",e,k,k<=Kx?"exhaustivo":"azar",n,si,dif); fflush(stdout);} } }
