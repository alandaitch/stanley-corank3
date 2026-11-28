// Decide intercalaciones arbitrarias de dos o más bloques, con centros en orden de peso.
#include <algorithm>
#include <cstdint>
#include <unordered_set>
#include <vector>
#include <array>
using namespace std;
extern "C" int word_certificate(int n,int p,const int* ed,int* output){
    using B=uint64_t;
    int m=*max_element(ed,ed+p)+1;if(m>63)return -1;
    vector<vector<pair<int,int>>> blocks(m);int j=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)blocks[ed[j++]].push_back({a,b});
    vector<int> rank(m);for(int b=0;b<m;b++)rank[b]=b;
    sort(rank.begin(),rank.end(),[&](int a,int b){return blocks[a].size()>blocks[b].size();});
    int sh[16][16]={};
    unordered_set<B> bad;B full=(1ULL<<m)-1;
    auto dfs=[&](auto&& rec, B mask)->bool{
        if(mask==full)return true;
        if(bad.count(mask))return false;
        for(int b:rank)if(!(mask>>b&1)){
            int diff[16][16]={}; // Cambios en el conteo de dos filas consecutivas.
            for(auto [i,j]:blocks[b]){
                for(int k=j;k<n;k++){diff[i][k]++;if(i)diff[i-1][k]--;}
            }
            bool ok=true;
            for(int i=0;i<n-1 && ok;i++)for(int k=i+1;k<n;k++){
                int v=sh[i][k]+diff[i][k];if(v<0||v>1){ok=false;break;}
            }
            if(!ok)continue;
            for(int i=0;i<n-1;i++)for(int k=i+1;k<n;k++)sh[i][k]+=diff[i][k];
            if(rec(rec,mask|(1ULL<<b))){if(output)output[__builtin_popcountll(mask)]=b;return true;}
            for(int i=0;i<n-1;i++)for(int k=i+1;k<n;k++)sh[i][k]-=diff[i][k];
        }
        bad.insert(mask);return false;
    };
    return dfs(dfs,0);
}

extern "C" int word(int n,int p,const int* ed){return word_certificate(n,p,ed,nullptr);}
