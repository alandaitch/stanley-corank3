// Cuatro puntos dobles. Cotas enteras por intersección con las dos rectas principales.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using I=long long;
I C(I n){return n*(n-1)/2;}
I pos(I x,I q){return x<1?0:(x+q-1)/q;}
int rounds(int J,int K,int k,int e){
    int V=K+k-8,best=k/2;
    for(int m=3;m<=min(J+2,12);m++){
        int cost=k;
        for(int j=1;j<=m-2;j++){
            I d=min<I>(e,C(V)/C(j+2))+6+4*V/j;
            d=min(d,(K*(I)k+C(k)+4*(V+2))/C(j+2));
            int h=0;while(h+1+(j+1)*C(h+1)<=d)h++;
            cost+=(m-j-1)*(1+h);
        }best=min(best,cost/m);
    }return best;
}
struct Pair{int a,b,h,s,y,free;};
int main(int argc,char**argv){
    for(int J=1;J<64;J++){
        vector<Pair> opts;
        for(int a=0;a<=4;a++)for(int b=0;b<=4;b++)for(int h=0;h<=min({1,a,b});h++)
        for(int s=0;s<=1-h;s++)if(a+b-h<=4 && J+2-2*b>=s)
            opts.push_back({a,b,h,s,J+2-2*b-s,4-a-b+h});
        int maxV=-1;I cases=0;
        for(int k=J+1;k<40*(J+2)*(J+2);k++){
            int top=k/2+C(J)+2,umin=max(0,k-8);
            if(umin*(I)(umin-1-4*(J-1))>top*(I)(J+1)*(J+2))continue;
            int last=0;
            for(auto p:opts){
                if(k-4+p.a<=4)continue;
                int bound=p.y?2*p.a+p.s+p.free+top/p.y:top+8;
                last=max(last,bound);
            }
            for(int K=J+2;K<=min(last,top+8);K++){
                int V=K+k-8,lower=top+1;
                for(auto p:opts){
                    int x=K-2*p.a-p.s,U=k-8+2*p.a,y=p.y,a=p.a,b=p.b;
                    if(k-4+a<=4||x<0||x+y+p.s>V||U<=0)continue;
                    I minE=max<I>({0,x*(I)y-p.free*min(x,y)+(a==0)+(b==0),
                             pos(U*(I)(K-4-a),J+1)+(a==0),K-4-a+(a==0),
                             (K-2*a)*pos(U-(4-a)*(J-1),J+1)+(a==0),
                             pos(U*(I)(U-1-4*(J-1)),(J+1)*(J+2))});
                    lower=min<I>(lower,minE);
                }
                if(lower>top)continue;
                int high=rounds(J,K,k,top)+C(J)+2;
                for(int e=lower;e<=high;e++)if(e<=rounds(J,K,k,e)+C(J)+2){
                    cases++;maxV=max(maxV,V);if(argc>1)cout<<"s "<<J<<" "<<k<<" "<<K<<" "<<e<<"\n";
                }
            }
        }
        cout<<"J "<<J<<" cuadruplas "<<cases<<" mayorV "<<maxV<<endl;
    }
}
