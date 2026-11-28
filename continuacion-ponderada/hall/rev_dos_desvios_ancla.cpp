// Prueba por caminos de subconjuntos. Cada salto entre cortes debe respetar cada ventana.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <set>
#include <vector>
using namespace std;
using V=vector<int>;
using A=array<int,3>;
bool belongs(const V&g,const vector<pair<int,int>>& targets,const V&anchors){
 int n=g.size(),size=1<<n;V sums(size);V reachable(size);reachable[0]=1;
 for(int m=1;m<size;m++){
   int bit=__builtin_ctz(m);sums[m]=sums[m^(1<<bit)]+g[bit];
   for(int j=0;j<n;j++)if((m>>j&1)&&reachable[m^(1<<j)]){
      int l=sums[m]-g[j],r=sums[m];bool breach=false;
      for(auto [a,b]:targets)if(l<a&&b<r){breach=true;break;}
      if(!breach){int from=reachable[m^(1<<j)];if(find(anchors.begin(),anchors.end(),r)!=anchors.end())from=2;reachable[m]|=from;}
   }
 }
 return anchors.empty()?reachable.back():reachable.back()&2;
}
int main(){
 int total=0,words=0,chambers=0;
 for(int t=1;t<=5;t++)for(int alpha:{1,5}){
   set<int> zeros{alpha};for(int k=-t;k<=t;k++)for(int s:{-1,0,1})if(k*8+s*alpha>alpha)zeros.insert(k*8+s*alpha);
   V cuts(zeros.begin(),zeros.end());cuts.push_back(cuts.back()+17);
   for(int ix=1;ix<(int)cuts.size();ix++){
     int a=2*alpha,b=16,c=cuts[ix-1]+cuts[ix];int W=a+t*b+c;chambers++;
     vector<array<int,4>> desc;vector<V> groups;
     for(int mask:{0,1,2,3,4}){
       int A=mask&1,C=mask>>1&1,z=mask==4;
       for(int d=0;A+C+2*d<=t;d++){
         V group(t-A-C-2*d,b);group.insert(group.end(),d,2*b);
         if(z)group.push_back(a+c);else{group.push_back(a+A*b);group.push_back(c+C*b);}
         desc.push_back({z,A,C,d});groups.push_back(group);
       }
     }
     set<A> pending;
     for(int i=0;i<(int)desc.size();i++)for(int j=i;j<(int)desc.size();j++)for(int k=j;k<(int)desc.size();k++){
       A ids{i,j,k};int h[4]={};for(int u:ids)for(int f=0;f<4;f++)h[f]+=desc[u][f];
       if(h[0]<=1&&(t>=4||(h[1]<=t&&h[2]<=t&&h[3]<=t*(t-1)/2)))pending.insert(ids);
     }
     total+=pending.size();
     for(int ia=0;ia<t+2&&!pending.empty();ia++)for(int ic=0;ic<t+2&&!pending.empty();ic++)if(ia!=ic){
       V w(t+2,b);w[ia]=a;w[ic]=c;if(t>=4&&(w.front()!=b||w.back()<b))continue;
       V p=w;partial_sum(w.begin(),w.end(),p.begin());vector<pair<int,int>> targets[3];
       for(int i=0;i<t;i++)for(int j=i+1;j<=t;j++){
          A dims{p[i],p[j]-p[i],W-p[j]};
          targets[0].push_back({dims[0],W-dims[2]});targets[1].push_back({dims[0],W-dims[1]});targets[2].push_back({dims[2],W-dims[1]});
       }
       V masks;for(auto&g:groups){int mask=0;for(int d=0;d<3;d++)if(belongs(g,targets[d],d==0?V(p.begin(),p.end()-1):V()))mask|=1<<d;masks.push_back(mask);}
       for(auto it=pending.begin();it!=pending.end();){
         A perm=*it;bool hit=false;do{if((masks[perm[0]]&1)&&(masks[perm[1]]&2)&&(masks[perm[2]]&4)){hit=true;break;}}while(next_permutation(perm.begin(),perm.end()));
         if(hit)it=pending.erase(it);else it++;
       }
       words++;
     }
     assert(pending.empty());
   }
 }
 cout<<"camaras "<<chambers<<" firmas "<<total<<" ordenes sometidos a DP "<<words<<" pendientes 0\n";
}
