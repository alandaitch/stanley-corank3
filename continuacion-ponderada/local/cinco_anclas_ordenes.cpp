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
int anchor_mask;
bool search(int used,const Vec &parent,bool exterior_only=false){
 if(++calls>limit)return false;
 int a=__builtin_ctz(used),b=__builtin_ctz(used&(used-1));
 if((used&lines[a][b])==used){current.seed=used;return true;}
 Vec avail;
 for(int i=0;i<10;i++)if(used>>i&1)avail.push_back(i);
 if(parent.empty())reverse(avail.begin(),avail.end()); // Primer borrado liviano; después pesados.
 for(int x:avail){int bit=1<<x,active=used^bit;
   if(exterior_only&&(bit&anchor_mask))continue;
   bool next_only=exterior_only||(parent.empty()&&!(bit&anchor_mask));
   Vec parts;for(int k=active;k;){int y=__builtin_ctz(k),g=lines[x][y]&active;parts.push_back(g);k&=~g;}
   if(parts.size()<2)continue;
   sort(parts.begin(),parts.end()); Vec cuts;
   auto permute=[&](auto&& self,int missing,int last)->bool{
    if(!missing){
     if(search(active,cuts,next_only)){current.rows.push_back({x,cuts});return true;}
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
 ifstream in(argv[1]);ofstream out(argv[2]),res(argv[3]);limit=stoi(argv[4]);int cases=0,alls=0,fails=0;
 for(int a=0;a<1024;a++)for(int b=0;b<1024;b++){
  le[a][b]=1;for(int j=0;j<10;j++){int m=(2<<j)-1;if(__builtin_popcount(a&m)>__builtin_popcount(b&m)){le[a][b]=0;break;}}
 }
 vector<array<int,10>> orders;array<int,10> rank;
 iota(rank.begin(),rank.end(),0);
 do{if(is_sorted(rank.begin(),rank.begin()+5))orders.push_back(rank);}while(next_permutation(rank.begin(),rank.end()));
 string s;while(getline(in,s)){
  istringstream is(s);int idx,r;is>>idx;Vec geom;while(is>>r)geom.push_back(r);
  vector<Pile> library;int reject=0,calls_total=0;
  for(auto &ord:orders){
   int conv[1024];conv[0]=0;for(int i=1;i<1024;i++)conv[i]=conv[i&(i-1)]|(1<<ord[__builtin_ctz(i)]);
   bool ok=false;for(auto &p:library)if(usable(p,conv)){ok=true;break;}
   if(ok)continue;
   for(int i=0;i<10;i++)for(int j=0;j<10;j++)lines[i][j]=(1<<i)|(1<<j);
   for(int m:geom){int n=conv[m];for(int i=0;i<10;i++)if(n>>i&1)for(int j=0;j<10;j++)if(n>>j&1)lines[i][j]=n;}
   current.rows.clear();calls=0;anchor_mask=conv[992];
   if(!search(ALL,{})){res<<idx;for(int v:ord)res<<' '<<v;res<<'\n';reject++;continue;}
   calls_total+=calls;
   array<int,10> inv;for(int i=0;i<10;i++)inv[ord[i]]=i;
   current.seed=convert(current.seed,inv);for(auto &st:current.rows){st.p=inv[st.p];for(auto &v:st.c)v=convert(v,inv);}
   assert(current.seed==992||current.rows.back().p>=5);assert(usable(current,conv));library.push_back(current);printpile(out,idx,current);
  }
  cout<<"caso "<<idx<<" pilas "<<library.size()<<" abiertos "<<reject<<" nodos "<<calls_total<<endl;out.flush();res.flush();
  cases++;alls+=!reject;fails+=reject;
 }
 cout<<"geometrias "<<cases<<" completas "<<alls<<" ordenes residuales "<<fails<<endl;
}
