#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
struct Matching{
    vector<int> edges,joined;
};
vector<Matching> matchings;
void enumerate(int unused,vector<int> e){
    if(!unused){
        Matching m{e,vector<int>(1<<e.size())};
        for(int s=1;s<(int)m.joined.size();s++)m.joined[s]=m.joined[s&(s-1)]|e[__builtin_ctz(s)];
        matchings.push_back(m);return;
    }
    int i=__builtin_ctz(unused);unused^=1<<i;
    for(int b=unused;b;b&=b-1){int v=b&-b;e.push_back(v|(1<<i));enumerate(unused^v,e);e.pop_back();}
}
using Triple=array<int,3>;
int main(int argc,char**argv){
    int n=argc>1?stoi(argv[1]):8;
    assert(n>=4&&n<=10&&n%2==0);
    int full=(1<<n)-1;
    enumerate(full,{});
    int count=matchings.size(),last=1<<(n-1),second=last>>1,start=second>>1;
    // En cada cono ordenado, las masas son sumas positivas de saltos consecutivos.
    vector<vector<unsigned char>> le(full+1,vector<unsigned char>(full+1,1));
    for(int u=0;u<=full;u++)for(int v=0;v<=full;v++)
        for(int t=0;t<n;t++)if(__builtin_popcount(u>>t)>__builtin_popcount(v>>t)){le[u][v]=0;break;}
    vector<char> goodA(count);
    for(int m=0;m<count;m++)
        goodA[m]=find(matchings[m].edges.begin(),matchings[m].edges.end(),second|last)==matchings[m].edges.end();
    vector<Triple> left;
    bool fixed=argc>2&&string(argv[2])=="fijos";
    bool distinct=argc>2&&string(argv[2])=="disjuntos";
    for(int i=0;!fixed&&i<count;i++)for(int j=i;j<count;j++)for(int k=j;k<count;k++){
        if(!(goodA[i]||goodA[j]||goodA[k]))continue;
        if(distinct){
            vector<int> seen;bool clash=false;
            for(int idx:{i,j,k})for(int e:matchings[idx].edges){
                clash|=find(seen.begin(),seen.end(),e)!=seen.end();seen.push_back(e);}
            if(clash)continue;
        }
        left.push_back({i,j,k});
    }
    if(fixed){
        left.clear();
        for(int j=0;j<count;j++)for(int k=0;k<count;k++)left.push_back({0,j,k});
    }
    size_t total=left.size();
    vector<int> mid(n-3);iota(mid.begin(),mid.end(),0);int seen=0;
    do{
        vector<int> req{start};
        for(int v:mid)req.push_back(req.back()|1<<v);
        array<vector<char>,2> yes;
        for(int u=0;u<2;u++){
            int limit=u?last:second;auto& good=yes[u];good.resize(count);
            for(int i=0;i<count;i++){
                const auto& m=matchings[i];auto& sets=m.joined;
                vector<int> reach(sets.size(),-1);
                reach[0]=0;
                for(int s=1;s+1<(int)sets.size();s++){
                    int k=-1;for(int x=s;x;x&=x-1)k=max(k,reach[s^(x&-x)]);
                    int cut=sets[s];
                    while(k>=0&&k<(int)req.size()&&le[req[k]][cut]&&le[cut][req[k]|limit])k++;
                    reach[s]=k;
                }
                for(int t=1;t<(int)sets.size();t<<=1)
                    if(reach[sets.size()-1-t]==(int)req.size())good[i]=1;
            }
        }
        left.erase(remove_if(left.begin(),left.end(),[&](auto tri){
            if(fixed)return bool(yes[0][tri[1]]&&yes[1][tri[2]]);
            for(int u=0;u<3;u++) if(goodA[tri[u]]){
                int b=tri[(u+1)%3],c=tri[(u+2)%3];
                if((yes[0][b]&&yes[1][c])||(yes[1][b]&&yes[0][c]))return true;
            }
            return false;
        }),left.end());
        seen++;
        if(left.empty())break;
    }while(next_permutation(mid.begin(),mid.end()));
    cout<<"n="<<n<<" ternas="<<total<<" ordenes="<<seen<<" abiertas="<<left.size()<<endl;
    if(fixed){
        vector<vector<char>> bad(count,vector<char>(count));
        for(auto t:left)bad[t[1]][t[2]]=1;
        long long holes=0,real=0,impossible=0,mutual=0;
        for(int u=0;u<count;u++)for(int v=u;v<count;v++)mutual+=bad[u][v]&&bad[v][u];
        for(int a=0;a<count;a++)for(int b=a;b<count;b++)for(int c=b;c<count;c++){
            if(!goodA[a]&&!goodA[b]&&!goodA[c]){impossible++;continue;}
            if((!goodA[a]||(bad[b][c]&&bad[c][b]))&&
               (!goodA[b]||(bad[a][c]&&bad[c][a]))&&
               (!goodA[c]||(bad[a][b]&&bad[b][a]))){
                holes++;
                bool shared=false;
                for(auto x:matchings[a].edges)for(int v:{b,c})
                    shared|=find(matchings[v].edges.begin(),matchings[v].edges.end(),x)!=matchings[v].edges.end();
                for(auto x:matchings[b].edges)
                    shared|=find(matchings[c].edges.begin(),matchings[c].edges.end(),x)!=matchings[c].edges.end();
                real+=!shared;
                if(holes<=2){for(int v:{a,b,c}){cout<<" /";for(int x:matchings[v].edges)cout<<" "<<x;}cout<<endl;}
            }
        }
        cout<<"pares mutuos="<<mutual<<" ternas sin par mayor comun abiertas="<<holes
            <<" disjuntas abiertas="<<real<<" ternas con pareja mayor comun="<<impossible<<endl;
    }
    if(left.size()&&!fixed)for(int h=0;h<min(8,(int)left.size());h++){
        for(auto col:left[h]){cout<<" /";for(int a:matchings[col].edges)cout<<" "<<a;}cout<<endl;
    }
}
