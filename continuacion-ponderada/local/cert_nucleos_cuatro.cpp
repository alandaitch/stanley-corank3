// Emite testigos de pilas para los núcleos excepcionales con cuatro exteriores.
#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;

using Mask = unsigned int;
struct Level { int center; vector<Mask> groups; };
struct Geometry {
    int n;
    Mask line, all;
    vector<Mask> flats;
    vector<vector<Mask>> through;
    vector<bool> collinear;
    vector<int> weight_order;
    vector<Level> witness;

    Geometry(int n, Mask line, vector<Mask> long_lines)
        : n(n), line(line), all((1u<<n)-1), flats(long_lines),
          through(n), collinear(1u<<n), weight_order(n) {
        for(int i=0;i<n;i++) for(int j=0;j<i;j++){
            Mask pair=(1u<<i)|(1u<<j);
            if(none_of(flats.begin(),flats.end(),[&](Mask f){return (pair&f)==pair;}))
                flats.push_back(pair);
        }
        for(Mask flat:flats){
            for(int i=0;i<n;i++) if(flat>>i&1)through[i].push_back(flat);
            for(Mask m=flat;m;m=(m-1)&flat)collinear[m]=true;
        }
        iota(weight_order.begin(),weight_order.end(),0);
    }
    bool compatible(int x, Mask old_cut, Mask new_cut)const {
        int delta=0,limit=0;
        for(int v:weight_order){
            delta+=int(old_cut>>v&1)-int(new_cut>>v&1);
            if(v==x)limit=1;
            if(delta<0 || delta>limit)return false;
        }
        return true;
    }
    bool solve(Mask live,const vector<Mask>& old,bool first){
        for(int x:weight_order){
            if(!(live>>x&1)||(first && !(line>>x&1)))continue;
            Mask rest=live^(1u<<x);
            vector<Mask> groups;
            for(Mask f:through[x])if(f&rest)groups.push_back(f&rest);
            sort(groups.begin(),groups.end());
            do{
                vector<Mask> cuts;
                Mask prefix=0;
                bool ok=true;
                for(size_t j=0;j+1<groups.size();j++){
                    prefix|=groups[j];cuts.push_back(prefix);
                    if(!first && none_of(old.begin(),old.end(),
                        [&](Mask c){return compatible(x,c,prefix);})){
                        ok=false;break;
                    }
                }
                if(ok && (collinear[rest] || solve(rest,cuts,false))){
                    witness.push_back({x,groups});return true;
                }
            }while(next_permutation(groups.begin(),groups.end()));
        }
        return false;
    }
    void enumerate(int id,bool fourth_largest){
        long long total=0;
        do{
            if(fourth_largest){
                auto it=find_if(weight_order.begin(),weight_order.end(),[](int p){return p<4;});
                if(*it!=3)continue;
            }
            witness.clear();
            if(!solve(all,{},true)){cerr<<"Orden sin testigo";exit(1);}
            total++;
            cout<<id;
            for(int v:weight_order)cout<<" "<<v;
            cout<<" -1";
            for(auto r=witness.rbegin();r!=witness.rend();r++){
                cout<<" "<<r->center;
                for(auto g:r->groups)cout<<" "<<g;
                cout<<" -1";
            }
            cout<<"\n";
        }while(next_permutation(weight_order.begin(),weight_order.end()));
        cerr<<"nucleo "<<id<<" ordenes completadas "<<total<<"\n";
    }
};
int main(){
    Geometry(7,112,{112,19,28,37,42,73,70}).enumerate(8,false);
    for(int t=0;t<2;t++)for(int k=0;k<4;k++){
        int next=4;
        vector<Mask> L{7u};
        if(t)L[0]|=1u<<next++;
        for(int j=0;j<k;j++)L.push_back(8u|(1u<<j)|(1u<<next++));
        int n=max(6,next);Mask line=(1u<<n)-16;
        L.push_back(line);
        Geometry(n,line,L).enumerate(4*t+k,true);
    }
}
