// Certificado finito para las diagonales previas a la recta excepcional.
#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using i64=long long;
struct Control {
    i64 profiles=0, regular=0, modified=0, fails=0;
    void visit(int k,int K,const vector<int>& parts){
        if ((int)parts.size()>K+k-accumulate(parts.begin(),parts.end(),0)) return;
        vector<int> f(k);
        for(int j=0;j<k;j++){
            f[j]=K+k-1-j;
            for(int h:parts) f[j]-=max(0,h-j);
        }
        int B=accumulate(f.begin(),f.end(),0);
        int P=k*(k-1)/2;
        for(int h:parts) P-=h*(h-1)/2;
        int maxq=min(B/6,P/3);
        int T1=min(B/3,P);
        int a=0,b=0;
        for(int i=1;i<k;i++) if(i%3==1)a+=f[i];else if(i%3==2)b+=f[i];
        profiles++;
        if (a>=T1 && b>=maxq) {
            regular++;
        } else if (k>=4 && k%3==1 && a+f[k-1]>=T1 && b-f[k-2]>=maxq) {
            modified++;
        } else {
            fails++;
            cout<<"Fallo k="<<k<<" K="<<K<<" h";
            for(int h:parts)cout<<" "<<h;
            cout<<endl;
        }
    }
    void parts(int k,int K,int free,int last,vector<int>& p){
        visit(k,K,p);
        for(int h=last;h<=free;h++){
            p.push_back(h);
            parts(k,K,free-h,h,p);
            p.pop_back();
        }
    }
};
int main(){
    Control c;
    for(int k=3;k<24;k++){
        int P=k*(k-1)/2;
        for(int K=5;(k/3)*(K-1)<P;K++){
            vector<int> p;
            c.parts(k,K,k,1,p);
        }
    }
    cout<<"perfiles="<<c.profiles<<" periodica="<<c.regular
        <<" modificada="<<c.modified<<" fallos="<<c.fails<<endl;
    return c.fails>0;
}
