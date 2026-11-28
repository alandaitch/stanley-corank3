// Auditoría de coeficientes (fórmulas cerradas) y de preservación de histogramas.
#define main root_main
#include "../raiz/subdividir_demandas.cpp"
#undef main
#include <random>
#include <map>
long long price(int j){return 1LL*j*(j+3)/2;}
int main(){
    mt19937 rng(143532);long long eq=0,inc=0,kept=0;
    for(int trial=0;trial<85000;trial++){
        J=1+rng()%12;k=2+rng()%80;K=2+rng()%20;col=rng()%2;
        A count{},R{};
        for(int i=0;i<J;i++){count[i]=rng()%10;if(i+1==J)count[i]++;}
        for(int i=0;i<J;i++)for(int j=i;j<J;j++)R[i]+=(j-i+1)*count[j];
        int actual=R[0];for(int i=0;i<J;i++)actual+=R[i];
        e=k*K+k*(k-1)/2+1-col-actual;
        if(e<0){trial--;continue;}
        auto value=[&](int i){return i<1||i>J?0:R[i-1];};
        for(int j=1;j<=J;j++){
            int smallR=0;for(int i=1;i<=j;i++)smallR+=value(i);
            int u=value(j+1),v=value(j+2);
            long long closed[6]={value(j)-2*u+v,value(1)-value(2)-u+v,
                value(1)-(j+1)*u+j*v,value(1)+smallR+(1-price(j+1))*u+price(j)*v,
                value(j)-u,value(j)};
            for(int p=0;p<6;p++){
                long long lit=0;
                for(int t=1;t<=J;t++){
                    int coeff=p==0?(t==j):p==1?(t<=j):p==2?(t<=j)*t:p==3?(t<=j)*price(t):p==4?(t>=j):max(0,t-j+1);
                    lit+=coeff*count[t-1];
                }
                assert(lit==closed[p]);eq++;
                range_[j-1][2*p]=max(0,static_cast<int>(lit)-static_cast<int>(rng()%10));
                range_[j-1][2*p+1]=lit+rng()%10;
            }
        }
        prepare();A lo{},hi{};
        for(int j=0;j<J;j++){lo[j]=range_[j][10];hi[j]=range_[j][11];}
        for(auto &row:rows){
            long long l=0;for(int i=0;i<J;i++)l+=row.a[i]*R[i];
            assert(row.l<=l && l<=row.h);inc++;
        }
        assert(contract(lo,hi));
        for(int j=0;j<J;j++)assert(lo[j]<=R[j]&&R[j]<=hi[j]);
        kept++;
    }
    cout<<"coeficientes "<<eq<<" desigualdades "<<inc<<" histogramas preservados "<<kept<<"\n";
}
