// Dos composiciones exteriores cualesquiera, el grupo ponderado común crece.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using V=vector<int>;
void partitions(V &v,int n,int limit,vector<V>&out) {
 if(!n){out.push_back(v);return;}
 for(int i=min(limit,n);i>=1;--i){v.push_back(i);partitions(v,n-i,i,out);v.pop_back();}
}
V cuts(V p,int g) {
 if(g)p.push_back(g);
 sort(p.begin(),p.end(),greater<int>());
 if(!p.empty()){p.push_back(p.front());p.erase(p.begin());}
 int s=0;V c;
 for(unsigned i=0;i+1<p.size();i++){s+=p[i];c.push_back(s);}
 return c;
}
int main(){
 long long count=0,transition=0,windows=0;
 for(int f=1;f<=19;++f){
   vector<V> opts;V empty;partitions(empty,f,4,opts);
   for(const auto &o:opts)for(const auto &n:opts){
     if(std::count(o.begin(),o.end(),4)<std::count(n.begin(),n.end(),4))continue;
     for(int w=2;w<=5;++w){if(*max_element(o.begin(),o.end())+w>6)continue;
       for(int g=0;g<=12;g++){
         auto a=cuts(o,g),b=cuts(n,g+w);count++;transition+=(g<=3 && g+w>=4 && w==2);
         for(int x:a){auto it=lower_bound(b.begin(),b.end(),x);assert(it!=b.end() && *it<=x+w);windows++;}
       }
     }
   }
 }
 cout<<count<<" pares, "<<transition<<" cruces de espesor dos, "<<windows<<" ventanas.\n";
}
