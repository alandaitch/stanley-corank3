// Comprobación de los márgenes sin exigir realizabilidad de los perfiles. C++17.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
using namespace std;

int techo(int n,int d){return n/d+int(n%d>0);}
int pares(int n){return n*(n-1)/2;}
int pos(int n){return max(n,0);}

struct Perfil {
    int a,k,b,g,p,z,q;
    int fuera() const {return k+a-z+b+g+1-int(q>0);}
    bool posible(int X) const {
        int K=X-k;
        return K>=2 && int(q==1)<=g && int(q==2)<=b && fuera()+p-1>=6
            && pos(K+2*z+q-4)-z*int(q==3)<=X-(p-2)*a;
    }
    array<int,4> margenes(int X,bool afin) const {
        int K=X-k,s=X+2*a,S=X-(p-2)*a,G=2*b+g-1,w=fuera();
        int W=s+G,A=W+min(s,W);
        int f=K*w-pares(w)+(k+g-int(q==1))*(K+z+int(q>0)-1);
        if(!afin) f=max({f,X*(b+g),techo(X*(s-1+2*b+2*g)-(K+a)*S,3)});
        int Y=X+a-4-int(q==3)*(K+z-1)
             -(a-z+b-int(q==2))*pos(K+int(q==1)-w+1)
             -(k+g-int(q==1))*pos(z+int(q==2)-w+1);
        return {f-A+2,-Y,f-3*Y-2*A+7,f-Y-2*(A+(G>=3?3:5))};
    }
    bool probar(int X,bool afin) const {
        auto M=margenes(X,afin);
        auto N=margenes(X+int(afin),afin);
        auto sirve=[&](int i){return N[i]>=M[i]&&M[i]>=0;};
        return sirve(0)&&((sirve(1)&&sirve(2))||sirve(3));
    }
};
int main(){
    long long finitos=0,afines=0;
    for(int X=15;X<50;X++)
    for(int a=2;a<=X;a++)if(X+2*a>=43)
    for(int p=3;(p-2)*a<=X;p++)
    for(int b=0;b<20;b++)for(int g=0;b+g<20;g++)
    for(int k=0;k<=X-2;k++)
    for(int z=0;z<=a;z++)for(int q=0;q<=3;q++){
        Perfil P{a,k,b,g,p,z,q};
        if(!P.posible(X))continue;
        ++finitos;
        assert(P.probar(X,false));
    }
    for(int a=2;a<=11;a++)for(int k=0;k<=16;k++)
    for(int p=3;(p-2)*a<=k+4;p++)
    for(int b=0;b<=7;b++)for(int g=0;b+g<=7;g++)
    for(int z=0;z<=a;z++)for(int q=0;q<=3;q++){
        Perfil P{a,k,b,g,p,z,q};
        if(!P.posible(50))continue;
        ++afines;
        assert(P.fuera()<=35&&P.probar(50,true));
    }
    cout<<"Perfiles finitos "<<finitos<<"\nPerfiles afines "<<afines<<endl;
}
