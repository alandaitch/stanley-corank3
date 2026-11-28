// Divide perfiles residuales usando conos aditivos comprobables por construcción.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
using Row = array<int,9>;
bool usable(int width,const Row& a) {
    if(width==2 || width==1)return true;
    if(width==3)return a[1]>=a[2];
    if(width==4)return a[1]>=a[3];
    if(width==5)return a[1]>=a[4] && a[2]>=a[3] && 2*(a[1]-a[4])>=a[2]-a[3];
    if(width==6)return a[4]>=a[5] && a[1]>=a[5] && a[2]>=a[4] && a[1]-a[5]>=a[2]-a[4];
    if(width==7){
        int u=a[1]-a[6],v=a[2]-a[5],z=a[3]-a[4];
        return a[4]>=a[5] && a[5]>=a[6] && min({u,v,z})>=0 && 3*u+2*z>=v && 4*u+v>=2*z;
    }
    if(width==8)return a[5]>=a[6] && a[6]>=a[7] && a[1]>=a[7] && a[2]>=a[6] &&
                       a[3]>=a[5] && a[1]-a[7]>=a[3]-a[5];
    abort();
}
struct Search {
    int d,m;Row counts{},left{},right{},floorx{};
    long long total=0,bad=0;int maxradius=0;
    Search(int width):d(width),m(d/2){}
    bool fill(int j,int goal,int radius) {
        if(j==1){
            if(goal<0 || goal>counts[1])return false;
            left[1]=goal;right[1]=counts[1]-goal;
            return usable(m,left) && usable(d-m,right);
        }
        int lo=max(0,floorx[j]-radius),hi=min(counts[j],floorx[j]+radius+1);
        for(int x=lo;x<=hi && x*j<=goal;x++){
            left[j]=x;right[j]=counts[j]-x;
            if(fill(j-1,goal-j*x,radius))return true;
        }
        return false;
    }
    void input(int j,int area){
        if(j==0){
            if(area%d)return;
            total++;
            int goal=m*(area/d);
            for(int z=1;z<=m;z++)floorx[z]=counts[z]*m/d;
            for(int r=0;r<=counts[1];r++)if(fill(m,goal,r)){maxradius=max(maxradius,r);return;}
            bad++;
            if(bad<=20){
                cout<<"Fallo";for(int z=1;z<=m;z++)cout<<" "<<counts[z];
                cout<<" ampliaciones_fallidas";for(int t=1;t<=m;t++){for(int j=1;j<=t;j++)counts[j]+=d;
                    for(int j=1;j<=m;j++)floorx[j]=counts[j]*m/d;bool ok=false;
                    for(int r=0;r<=counts[1] && !ok;r++)ok=fill(m,goal+m*t*(t+1)/2,r);
                    if(!ok)cout<<" "<<t;for(int j=1;j<=t;j++)counts[j]-=d;}
                cout<<"\n";
            }
            return;
        }
        for(int n=0;n<d;n++){counts[j]=counts[j+1]+n;input(j-1,area+j*counts[j]);}
    }
};
int main(int argc,char**argv){
    int d=argc>1?atoi(argv[1]):11;assert(d==9||d==11||d==13||d==15);
    Search s(d);s.input(s.m,0);
    cout<<"ancho "<<d<<", residuos "<<s.total<<", fallos "<<s.bad<<", radio maximo "<<s.maxradius<<"\n";
}
