// Conserva un testigo puro y exige que sus cuatro lápices cubran las parejas unitarias.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
using namespace std;
using I=long long;
I C(I n){return n<2?0:n*(n-1)/2;}
I divup(I n,I d){return n<=0?0:(n+d-1)/d;}
I pencil(int n,int minimum,int cap){
    if(!n)return minimum?-1000000000:0;
    if(cap<1||minimum>n)return -1000000000;
    int groups=max<I>(minimum,divup(n,cap));
    if(cap==1)return 0;
    int free=n-groups;return free/(cap-1)*C(cap)+C(1+free%(cap-1));
}
bool compatible(int J,int k,int K,int e,int H){
    int V=k+K-8;if(!e)return !H;
    int h=min(H,J+2),upper=H+(e-1)*h,low=H+2*(e-1);
    while(upper>=low&&(I)upper*(upper-V)>(I)V*e*(e-1))upper--;
    if(upper<max(low,H+e-1+max(0,H-4)*(V-H)))return false;
    int extra=upper-low;
    I pure=C(H)+e-1;
    if(h>2)pure+=(extra/(h-2))*(C(h)-1)+C(2+extra%(h-2))-1;
    for(int a=0;a<=4;a++){
        int G=K-2*a;if(G<0||V<G||k-4+a<=4)continue;
        if((a && H>J+2)||(!a&&H!=K))continue;
        int U=V-G,pureoff=e-int(!a);
        if(pureoff*(I)(J+1)<U*(I)(K-4-a))continue;
        int cap=J;
        // Une pura máxima a una secundaria de un doble por parejas entre unitarios exclusivos.
        while(cap>=2 && (H-1)*(I)(cap-1)-3*min(H-1,cap-1)+1>e)cap--;
        I bound=pure+(a?C(G):0);
        bound+=a*pencil(U,max(0,H-int(G>0)),cap)+(4-a)*pencil(V,H,cap);
        if(bound<C(V))continue;
        for(int b=0;b<=4;b++){
            if(!b && H<J+2)continue;
            for(int shared=0;shared<=min({a,b,1});shared++)for(int unit=0;unit<=1-shared;unit++){
                if(a+b-shared>4)continue;
                int g=G-unit,z=J+2-2*b-unit,d=4-a-b+shared;
                if(min(g,z)<0||g+z+unit>V)continue;
                if(g*(I)z-d*min(g,z)+(a==0)+(b==0)>e)continue;
                // Grado puro de cada punto de ambas rectas, con los límites de sus lápices libres.
                int m1=max<int>(0,K-a-4),m2=max<int>(0,J+2-b-4);
                auto deg=[&](bool on1,bool on2){
                    int remaining=V-1,used=0,seen=0;
                    if(on1){remaining-=G-1;used+=a;seen+=!a;}
                    if(on2){remaining-=J+2-2*b-1;used+=b;seen+=!b;}
                    remaining-=(4-used)*(J-1);
                    int l=seen+divup(remaining,max(1,H-1));
                    return max({l,on1?0:m1,on2?0:m2});
                };
                int outside=V-g-z-unit;long long incid=0,moment=0;
                for(auto pair:{array<int,2>{g,deg(1,0)},{z,deg(0,1)},{unit,deg(1,1)},{outside,deg(0,0)}}){
                    incid+=(I)pair[0]*pair[1];moment+=(I)pair[0]*C(pair[1]);
                }
                if(incid<=upper && moment<=C(e))return true;
            }
        }
    }return false;
}
int main(int argc,char**argv){
    assert(argc>=2);ifstream file(argv[1]);assert(file);string l;array<array<int,3>,64> tally{};
    while(getline(file,l)){
        istringstream s(l);string tag;int J,k,K,e;if(!(s>>tag>>J>>k>>K>>e)||tag!="s")continue;
        bool any=false;int V=K+k-8;
        for(int H=e?2:0;H<=(e?min(V,K):0);H++){
            if(compatible(J,k,K,e,H)){any=true;tally[J][1]++;if(argc>2)cout<<"r "<<J<<" "<<k<<" "<<K<<" "<<e<<" "<<H<<"\n";}
        }
        if(any){tally[J][0]++;tally[J][2]=max(V,tally[J][2]);}
    }
    for(int j=1;j<64;j++)cout<<"J "<<j<<" cuadruplas "<<tally[j][0]<<" alturas "<<tally[j][1]<<" mayorV "<<tally[j][2]<<"\n";
}
