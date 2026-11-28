// Para cada cono de pesos totalmente ordenados, busca una pila por borrados.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <vector>
using namespace std;
constexpr int ALL=1023;
using Vec=vector<int>;
struct Row{int p;Vec c;};
struct Pile{int seed;vector<Row> rows;};
unsigned char le[1024][1024];int lines[10][10],calls,limit;
Pile current;
int convert(int mask,const array<int,10>&mapping){
 int n=0;while(mask){int i=__builtin_ctz(mask);n|=1<<mapping[i];mask&=mask-1;}return n;
}
Vec wall;
bool lives(int low,int high){for(int a:wall)if(le[low][a]&&le[a][high])return true;return false;}
bool search(int used,const Vec &parent){
 if(++calls>limit)return false;
 int a=__builtin_ctz(used),b=__builtin_ctz(used&(used-1));
 if((used&lines[a][b])==used){current.seed=used;return true;}
 Vec avail;
 for(int i=0;i<10;i++)if(used>>i&1)avail.push_back(i);
 if(parent.empty())reverse(avail.begin(),avail.end()); // Primer borrado liviano; después pesados.
 for(int x:avail){int bit=1<<x,active=used^bit;
   Vec parts;for(int k=active;k;){int y=__builtin_ctz(k),g=lines[x][y]&active;parts.push_back(g);k&=~g;}
   if(parts.size()<2)continue;
   sort(parts.begin(),parts.end()); Vec cuts;
   auto permute=[&](auto&& self,int missing,int last)->bool{
    if(!missing){
     if(!lives(cuts.back(),active))return false;
     if(search(active,cuts)){current.rows.push_back({x,cuts});return true;}
     return false;
    }
    if(calls>limit)return false;
    for(int b=missing;b;b&=b-1){int id=__builtin_ctz(b),k=1<<id,m=last|parts[id];
      if(k==missing)return self(self,0,m);
      if(!parent.empty()){
       bool ok=false;for(int v:parent)if(le[m][v]&&le[v][m|bit]){ok=true;break;}
       if(!ok)continue;
      }
      cuts.push_back(m);if(self(self,missing^k,m))return true;cuts.pop_back();
    }return false;
   };
   if(permute(permute,(1<<parts.size())-1,0))return true;
 }
 return false;
}
void printpile(ostream&f,int index,const Pile&r){
 f<<index<<' '<<r.seed;for(auto&s:r.rows){f<<" / "<<s.p;for(int c:s.c)f<<" "<<c;}f<<'\n';
}
bool usable(const Pile&p,const int conv[1024]){
 for(int i=1;i<int(p.rows.size());i++){
  auto &old=p.rows[i-1],&next=p.rows[i];for(int c:old.c){
   bool ok=false;for(int n:next.c)if(le[conv[c]][conv[n]]&&le[conv[n]][conv[c|(1<<old.p)]]){ok=true;break;}
   if(!ok)return false;
  }
 }return true;
}
int main(int argc,char**argv){
 ifstream input(argv[1]),geoms(argv[2]);ofstream out(argv[3]);limit=stoi(argv[4]);
 for(int a=0;a<=ALL;a++)for(int b=0;b<=ALL;b++){bool ok=true;for(int m=1;m<=ALL;m=2*m+1)if(__builtin_popcount(a&m)>__builtin_popcount(b&m))ok=false;le[a][b]=ok;}
 vector<Vec> gs;string s;while(getline(geoms,s)){istringstream f(s);Vec v;int n;while(f>>n)v.push_back(n);gs.push_back(v);}
 int nc=0,won=0;
 while(getline(input,s)){
  istringstream f(s);int id;array<int,10> ord,inv;f>>id;for(int &v:ord)f>>v;for(int i=0;i<10;i++)inv[ord[i]]=i;
  for(int i=0;i<10;i++)for(int j=0;j<10;j++)lines[i][j]=(1<<i)|(1<<j);
  for(int lib:gs[id]){int mask=convert(lib,ord);for(int i=0;i<10;i++)if(mask>>i&1)for(int j=0;j<10;j++)if(mask>>j&1)lines[i][j]=mask;}
  Vec groups{1,2,4,8,16,992};bool success=false;int searched=0;
  do{
   wall.clear();int so=0;for(int x:groups){so|=convert(x,ord);if(so!=ALL)wall.push_back(so);}
   calls=0;current.rows.clear();++searched;
   if(!search(ALL,{}))continue;
   current.seed=convert(current.seed,inv);for(auto &t:current.rows){t.p=inv[t.p];for(int &c:t.c)c=convert(c,inv);}
   out<<s<<" |";for(int c:wall)out<<" "<<convert(c,inv);out<<" | ";printpile(out,id,current);out.flush();success=true;break;
  }while(next_permutation(groups.begin(),groups.end()));
  nc++;won+=success;cout<<s<<" : "<<success<<" layouts "<<searched<<endl;
 }
 cout<<"Conos "<<nc<<" certificados "<<won<<endl;
}
