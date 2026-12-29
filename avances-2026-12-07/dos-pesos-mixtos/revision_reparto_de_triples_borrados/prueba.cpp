// C++17. Comprobación independiente de (6) y los dos rangos del §6.
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
using namespace std;
int X,a,g,b,k,z,q;
using A=array<int,4>;
int pos(int a){return max(0,a);}
int divup(int a,int d){return a/d+int(a%d>0);}
int fuera(){
    return k+a+b+g+1-z-int(q>0);
}
int maxp(int X){
    int costo=pos(X-k+2*z+q-4)-z*(q==3);
    return 2+(X-costo)/a-(X<costo);
}
A margen(int X,int p,bool solo){
    int s=X+2*a, K=X-k;
    int u=K+(q==1),d=z+(q==2),t=(q==3);
    int uo=X+g-u, du=a+b-d,w=uo+du+1-t;
    assert(w==fuera());
    int f=K*w-w*(w-1)/2+uo*(u+d+t-1);
    int y=X+a-4-t*(K+z-1)-du*pos(u-w+1)-uo*pos(d-w+1);
    if(!solo){
        f=max(f,X*(b+g));
        int sobra=X-(p-2)*a;
        assert(sobra>=0);
        f=max(f,divup(X*(s-1+2*(b+g))-(K+a)*sobra,3));
    }else{
        assert(u-w+1>=0 && w<=35);
    }
    int G=2*b+g-1,H=s+G+min(s,s+G),r=G>=3?3:5;
    return {f-H+2,-y,f-3*y-2*H+7,f-y-2*(H+r)};
}
void ensayo(bool solo){
    long long n=0,primera=0,segunda=0;
    int base=100000,mejor=100000;
    int lim=solo?7:19;
    for(int total=0;total<=lim;total++)
      for(g=0;g<=total;g++){
        b=total-g;
        for(q=0;q<=3;q++){
            if((q==1&&!g)||(q==2&&!b))continue;
            for(X=solo?50:15;X<=(solo?50:49);X++){
                for(a=max(2,divup(43-X,2));a<=(solo?11:X);a++){
                    for(z=0;z<=a;z++){
                        for(k=0;k<=(solo?16:X-2);k++){
                            int up=min(maxp(X),2+X/a);
                            if(solo){
                                assert(up<=2+(k+4)/a && up==min(maxp(X+1),2+(X+1)/a));
                            }
                            for(int p=max(3,7-fuera());p<=up;p++){
                                A m=margen(X,p,solo);
                                bool uno=min(m[1],m[2])>=0;
                                bool dos=m[3]>=0;
                                if(solo){
                                    A h=margen(X+1,p,true);
                                    assert(m[0]<=h[0]);
                                    uno=uno&&min(h[1]-m[1],h[2]-m[2])>=0;
                                    dos=dos&&h[3]>=m[3];
                                }
                                assert(m[0]>=0&&(uno||dos));
                                n++;
                                primera+=uno;
                                segunda+=dos;
                                base=min(base,m[0]);
                                mejor=min(mejor,max(min(m[1],m[2]),m[3]));
                            }
                        }
                    }
                }
            }
        }
      }
    cout<<(solo?"Afin":"Finito")<<" perfiles "<<n<<" opcion 1 "<<primera<<" opcion 2 "<<segunda
        <<" margenes minimos "<<base<<" y "<<mejor<<endl;
    assert(n==(solo?114876:156525008));
}
int main(){
    ensayo(false);
    ensayo(true);
}
