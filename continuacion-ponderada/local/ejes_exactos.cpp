// Recorre las 3^14 asignaciones en el ejemplo de ocho puntos.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using Bits=array<unsigned long long,4>;
struct Point {int x,y,z;};
const vector<Point> apex={{3,2,0},{2,3,0},{1,4,0},{0,5,0},{3,1,1},{2,2,1},{1,3,1},
    {0,4,1},{2,1,2},{1,2,2},{0,3,2},{2,0,3},{1,1,3},{0,2,3}};
vector<array<Bits,3>> options;
array<Bits,10> mask{};
array<int,10> goal{};
long long visited=0,matches=0;
int count(Bits x){int c=0;for(auto w:x)c+=__builtin_popcountll(w);return c;}
void enumerate(int j,Bits state){
    if(j==int(apex.size())){
        ++visited;
        for(int d=9;d>=0;--d){
            Bits part{};for(int k=0;k<4;k++)part[k]=mask[d][k]&state[k];
            if(count(part)!=goal[d])return;
        }
        ++matches;return;
    }
    for(const auto& o:options[j]){
        Bits next;for(int t=0;t<4;t++)next[t]=o[t]|state[t];
        enumerate(j+1,next);
    }
}
int C(int a,int b){int v=1;for(int k=1;k<=b;k++)v=v*(a+1-k)/k;return v;}
int main(){
    vector<Point> all;
    for(int x=0;x<=9;x++)for(int y=0;x+y<=9;y++)for(int z=0;x+y+z<=9;z++)all.push_back({x,y,z});
    for(int j=0;j<int(all.size());j++)mask[all[j].x+all[j].y+all[j].z][j/64]|=1ULL<<(j%64);
    for(auto p:apex){
        array<Bits,3> variants{};
        for(int i=0;i<3;i++)for(int j=0;j<int(all.size());j++){
            auto q=all[j];
            if(q.x<=p.x+4*(i==0)&&q.y<=p.y+4*(i==1)&&q.z<=p.z+4*(i==2))
                variants[i][j/64]|=1ULL<<(j%64);
        }options.push_back(variants);
    }
    const vector<vector<int>> large={{3,5,6,7},{2,4,6},{0,1,4,5}};
    array<int,10> f{};
    // Doce elementos etiquetados: 5,8,9,10,11 representan el mismo punto 5.
    for(int deleted=0;deleted<(1<<12);deleted++){
        vector<int> support;
        for(int j=0;j<12;j++)if(!(deleted&(1<<j)))support.push_back(j>=8?5:j);
        sort(support.begin(),support.end());support.erase(unique(support.begin(),support.end()),support.end());
        if(support.size()<3)continue;
        bool contained=false;
        for(const auto& l:large)if(includes(l.begin(),l.end(),support.begin(),support.end()))contained=true;
        if(!contained)f[__builtin_popcount(unsigned(deleted))]++;
    }
    for(int d=0;d<=9;d++)for(int i=0;i<=d;i++)goal[d]+=f[i]*C(9-i,d-i)*((d-i)%2?-1:1);
    for(size_t i=0;i<goal.size();++i)cout<<(i?" ":"")<<goal[i];
    cout<<"\n";
    enumerate(0,{});
    cout<<"asignaciones "<<visited<<" coincidencias "<<matches<<"\n";
    assert(visited==4782969 && matches==0);
}
