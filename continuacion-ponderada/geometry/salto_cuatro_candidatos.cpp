#include <algorithm>
#include <iostream>
using namespace std;
int C(int n){return n*(n-1)/2;}
int packed(int n,int parts,int low,int high){
    if(parts==0)return 0;
    int bonus=n-parts*low,step=high-low;
    if(step==0)return parts*C(low);
    return parts*C(low)+(bonus/step)*(C(high)-C(low))+C(low+bonus%step)-C(low);
}
int main(int argc,char**argv){
    int survivors=0,maxW=0,maxt=0,done_five=0,done_round=0; long long tested=0;
    for(int W=1;W<=165;W++)for(int t=5;5*t-6<=W;t++)
    for(int r=t;7*r<3*W;r++)for(int B=t;B<=r;B++)for(int n=3;;n++){
        int extra=W-r-B-t*(n-2);
        if(extra<0)break;
        for(int H=max(8,2*t-3);H<=min(n+extra,(3*W-1)/4);H++){
            tested++;
            int U=W-H,V=W-r,k=min(U,V);
            if(k<B+1)continue;
            int gsmall=max({0,H-n,W-r-B-(n-2)*B});
            int gcount=max(H-n,(gsmall+t-2)/(t-1));
            int capped=packed(W-r-B-gsmall,n-2,t,B)+packed(gsmall,gcount,1,t-1);
            bool pri=H>=r;
            int A=r+B+n-2*t;
            int top=min((t-1)*n-(pri?r+t:2*t-1),k-1-A+(pri?0:r-t+1));
            int start=2*t-3;
            // Si no hay secundarias de esa longitud, la máxima es la única exterior >4.
            if(top<start-t+1 || (!pri&&top<H-t+1))continue;
            int stop=min(H,top+t-1);
            if(pri && H>=U+2*(stop-2))continue;
            int area=C(W)-C(r)-C(B)-capped-pri*C(H);
            int cost=0,waste=0;
            for(int l:{start,stop}){
                cost=max(cost,top*(C(l)+6*l-3)/(l-t+1));
                waste=max(waste,top*(C(l)-6)/(l-t+1));
            }
            if(area>=3*(2*W-r-B)+cost)continue;
            int e=(area-waste+5)/6+pri;
            if(e+C(B)+(n-2)*C(t)-V*(B-1)>=V/2+C(H-2)+H-3)continue;
            survivors++;maxW=max(maxW,W);maxt=max(maxt,t);
            if(B<=5)done_five++;
            else if(area>=3*(2*W-r-B)+cost-3)done_round++;
            else return 2;
            if(argc>1)cout<<W<<" "<<t<<" "<<r<<" "<<B<<" "<<n<<" "<<H<<"\n";
        }
    }
    cerr<<"Ensayos "<<tested<<" residuos "<<survivors<<" W máximo "<<maxW<<" t máximo "<<maxt
        <<" tercer rayo hasta cinco "<<done_five<<" redondeo "<<done_round<<"\n";
}
