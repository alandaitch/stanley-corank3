#include <algorithm>
#include <iostream>


using namespace std;
int C(int n){return n*(n-1)/2;}
// Mayor suma de pares intracelda para grupos restantes con tamaño hasta cuatro.
int cap(int n,int least){
    int d=max(least,(n+3)/4);
    if (d>n) return -1;
    return ((n-d)/3)*6+C(1+(n-d)%3);
}
int main(int argc,char** argv){
    int cases=0, y=0;
    for(int W=1;W<=146;W++){

        for(int r=5;7*r<3*W;r++) for(int B=5;B<=r;B++)
        for(int n=3;;n++){
            int left=W-r-B-5*(n-2);
            if(left<0)break;
            int minH=8,maxH=min(n+left,(3*W-1)/4);
            for(int H=minH;H<=maxH;H++){
                int cp=cap(left,max(0,H-n));
                if(cp<0)continue;
                bool pri=H>=r;
                int k=W-max(r,H);
                int z=min(n-3,(k-B-1)/5);
                if(k<B+1)continue;
                int top=B+5*z-(r+B+n-10)+(pri?0:r-4);
                if(top<0)continue;
                if(!pri && H-4>top)continue;
                int P=C(W)-C(r)-C(B)-10*(n-2)-cp;
                int Lcap=min(H,top+4),S0=P-(pri?C(H):0);
                // Cada término se multiplica por 3 para usar enteros.
                int w=2*W-r-B;
                int base=3*w;
                if(pri && H>=W-H+2*(Lcap-2))continue;
                // Los cocientes de costo son convexos entre siete y Lcap.
                int worst=Lcap>=5?28*top:0;
                if(Lcap>=7)worst=max(worst,top*(C(Lcap)+6*Lcap+7)/(Lcap-4));
                if(S0>=base+worst)continue;
                int waste=Lcap>=5?top*(Lcap+3)/2:0;
                int e=(S0-waste+5)/6+pri;
                int sumg=C(B)+10*(n-2);
                int v=W-r;
                if(e+sumg-v*(B-1)>=v/2+C(H-2)+H-3)continue;
                cases++;
                y=max(y,W);if(argc>1)cout<<W<<" "<<r<<" "<<B<<" "<<n<<" "<<H<<"\n";
            }
        }

    }
    cerr<<"macrotuplas "<<cases<<" máximo W "<<y<<endl;
}
