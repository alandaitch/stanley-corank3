// Audita un ciclo central de cuatro masas, más una componente libre representativa.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
using W=array<int,6>;
W add(W v,int x){for(int k=0;k<=x;k++)v[k]++;return v;}
W plus(W a,W b){for(int k=0;k<6;k++)a[k]+=b[k];return a;}
bool le(W a,W b){for(int k=0;k<6;k++)if(a[k]>b[k])return false;return true;}
string canonical(string s){
 string best=s;for(int t=0;t<2;t++){reverse(s.begin(),s.end());for(unsigned k=0;k<s.size();k++){
      rotate(s.begin(),s.begin()+1,s.end());best=min(best,s);}}return best;
}
vector<string> words(int maxv,int limit){
  set<string> seen;string word;
  auto build=[&](auto&& self)->void{
     if(word.size()>=2&&word.size()%2==0)seen.insert(canonical(word));
     if(word.size()==limit)return;
     for(int a=0;a<=maxv;a++){bool ok=true;for(unsigned j=0;j<word.size();j++){
        if(word[j]=='0'+a&&(j%2==word.size()%2||!a))ok=false;}
        if(ok){word.push_back('0'+a);self(self);word.pop_back();}}
  };build(build);return vector<string>(seen.begin(),seen.end());
}
struct Side{vector<W> total;vector<pair<int,int>> edges;};
bool test(string main,string extra,string sample,int rev,int flip){
  vector<int> items;array<Side,2> side;
  for(auto [ring,phase]:{make_pair(main,0),make_pair(extra,rev),make_pair(sample,flip)}){
     for(char a:ring)items.push_back(a-'0');
     for(int c=0;c<2;c++)for(unsigned j=(c^phase);j<ring.size();j+=2)
        side[c].edges.emplace_back(ring[j]-'0',ring[(j+1)%ring.size()]-'0');
  }
  sort(items.begin(),items.end(),greater<int>());int n=items.size(),m=n/2;
  int M=items[0],N=items[1],F=items[2],L=sample.empty()?0:*max_element(sample.begin(),sample.end())-'0';
  for(auto& wall:side){wall.total.resize(1<<m);for(int k=1;k<(1<<m);k++){
       auto [a,b]=wall.edges[__builtin_ctz(k)];
       wall.total[k]=add(add(wall.total[k&(k-1)],a),b);
  }}
  array<int,6> start{};for(int j=2;j<n;j++)start[items[j]]++;
  for(auto caps:{array<int,2>{M,N},array<int,2>{N,M}}){
    auto dfs=[&](auto&& self,array<int,6> left,W prefix,int oldb,int oldc,bool hook)->bool{
      int step=__builtin_popcount(oldb);
      if(step==m-1)return hook||sample.empty();
      for(int hi=5;hi>=0;hi--)if(left[hi]&&(step||hi==F)){
        left[hi]--;W odd=add(prefix,hi);
        for(int lo=hi;lo>=0;lo--)if(left[lo]){
          W even=add(odd,lo);left[lo]--;
          for(int b=0;b<m;b++)if(!(oldb>>b&1)){
            int nb=oldb|(1<<b);W cutb=side[0].total[nb];
            if(!le(even,cutb)||!le(cutb,add(odd,caps[0])))continue;
            bool freeb=le(add(cutb,L),add(even,caps[0]));
            for(int c=0;c<m;c++)if(!(oldc>>c&1)){
              int nc=oldc|(1<<c);W cutc=side[1].total[nc];
              if(!le(even,cutc)||!le(cutc,add(odd,caps[1])))continue;
              bool both=freeb&&le(add(cutc,L),add(even,caps[1]));
              if(self(self,left,even,nb,nc,hook||both))return true;
            }
          }
          left[lo]++;
        }
        left[hi]++;
      }return false;
    };
    if(dfs(dfs,start,W{},0,0,false))return true;
  }
  return false;
}
int main(int argc,char**argv){
 bool tally=argc>1, only=argc>2;
 auto cores=words(5,10), small=words(3,6), lower=words(2,4);
 small.push_back("");lower.push_back("");
 long long tests=0,bad=0,countA=0,countB=0;int maxsize=0;
 for(const auto& core:cores){
    int h=count(core.begin(),core.end(),'5'),s=count(core.begin(),core.end(),'4'),t=count(core.begin(),core.end(),'3');
    bool same=(h==2&&(s==1||s==2))||(h==1&&s==1&&(t==1||t==2));
    bool diff=h==1&&s==0&&(t==1||t==2);
    if(!same&&!diff)continue;
    vector<string> same_side{""};vector<string> other;
    if(same){
      unsigned m=core.find('5'),n=h==2?core.find('5',m+1):core.find('4');
      if((m%2)==(n%2))continue;
    }
    if(diff){
      for(auto c:cores)if(count(c.begin(),c.end(),'4')==1&&c.find('3')==string::npos&&c.find('5')==string::npos)other.push_back(c);
    }
    for(auto e:(same?same_side:other))
      for(int rev=0;rev<(e.empty()?1:2);rev++)
        for(const auto& f:(h==2?small:lower))for(int flip=0;flip<(f.empty()?1:2);flip++){
         if(count(core.begin(),core.end(),'0')+count(e.begin(),e.end(),'0')+count(f.begin(),f.end(),'0')>1)continue;
         maxsize=max(maxsize,(int)(core.size()+e.size()+f.size()));
         tests++;if(same)countA++;else countB++;
         if(!tally&&!test(core,e,f,rev,flip)){
            bad++;if(bad<=40)cout<<core<<" "<<e<<" "<<f<<" "<<rev<<" "<<flip<<endl;
         }
       }
 }
 cout<<"Configuraciones "<<tests<<" A "<<countA<<" B "<<countB<<" tamaño "<<maxsize;
 if(tally)cout<<" (sólo conteo, sin verificar)";else cout<<" fallas "<<bad;cout<<endl;
}
