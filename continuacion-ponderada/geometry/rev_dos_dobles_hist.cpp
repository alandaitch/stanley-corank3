// Control de histogramas sin solver, por cardinal máximo de parte y momentos.
#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using T=long long;using Hist=array<int,64>;
int choose(int n){return n*(n-1)/2;}
int up(int a,int b){return a<=0?0:(a+b-1)/b;}
int parte_positiva(int a){return max(0,a);}
int pen_pairs(int n,int count,int a){
    if(a<=1)return 0;
    count=max(count,up(n,a));
    if(n<count)return -1;
    int excess=n-count;
    return excess/(a-1)*choose(a)+choose(1+excess%(a-1));
}
int least_pairs(int n,int mass){
    if(mass<=0)return 0;
    if(n==0)return 100000000;
    int m=mass/n, r=mass%n;
    return (n-r)*choose(m)+r*choose(m+1);
}
struct Survey{
    int J,k,K,e,f,H,mp,b;
    Hist Q{},E{};
    int W,n,P,minparts,a,lb,maximumPens;
    T contexts=0,leaves=0,boards=0,closed=0;int most=0;
    bool d_prime(Hist total){
        if(!total[K])return true;
        --total[K];int top=63;while(top&&total[top]==0)--top;
        if(top!=J+2)return true;
        vector<int> need;
        for(int j=1;j<=J;++j){
            int R=0;for(int m=j+2;m<=top;++m)R+=(m-j-1)*total[m];
            need.push_back(R);
        }
        if(need[b-1]<k)return true;
        boards++;
        vector<int> free(K,k);
        for(int m=k-1;m>=1;--m)free.push_back(m);
        int rounds=0;
        while(!need.empty()){
            if(need.back()==0){need.pop_back();continue;}
            int p=need.size();
            vector<int> old=need;
            if(free.size()<=size_t(p))return false;
            for(int i=0;i<p;++i){
                int cap=min(k,free[p]+p-1-i);
                if(old[i]<cap){
                    need.resize(i);
                    break;
                }
                need[i]-=cap;
            }
            int regular=need.size();
            // Comprobar cada etiqueta y las capacidades sobre las filas originales.
            int prev=k+1;
            for(int i=0;i<p;++i){
                int paid=old[i]-(i<regular?need[i]:0);
                if(paid<1||paid>free[i+1]||(paid>=prev&&prev!=k))return false;
                prev=paid;
            }
            if(regular)free.erase(free.begin(),free.begin()+regular+1);
            for(int i=regular;i<p;++i)for(int c=0;c<1+(i==0);++c){
                auto it=upper_bound(free.begin(),free.end(),old[i],greater<int>());
                if(it==free.begin())return false;
                free.erase(prev_iterator(it));
            }
            ++rounds;
        }
        most=max(most,rounds);return true;
    }
    static vector<int>::iterator prev_iterator(vector<int>::iterator it){return --it;}
    // Selección descendente de lápices. Masa y parejas determinan los doses y unos.
    void pencils(int size,int mass,int pairs,int target,int count,int large,int I){
        if(mass<0||pairs<0||2*pairs>mass*(size-1)||mass+count<2*minparts)return;
        if(size<=2&&large<4)return;
        if((size==1&&pairs)||target>mass*parte_positiva(size+1-b)/size)return;
        if(target>0&&b>=2){
            int num=0,den=1;
            for(int t=2;t<=size;t++)if(parte_positiva(t+1-b)*den>num*choose(t)){
                num=parte_positiva(t+1-b);den=choose(t);
            }
            if(target*den>pairs*num)return;
        }
        if(size<=2){
            int ones=mass-2*pairs;
            if(ones<0)return;
            Q[2]=pairs;Q[1]=ones;
            int s=ones+pairs+count;if(s+e<W||s<2*minparts||I<lb+s+2*(f>0)-2*H)return;
            if(target>ones*parte_positiva(2-b)+pairs*parte_positiva(3-b))return;
            for(int t=1;t<=a;t++){
                int miss=2*n-2*H*t;
                for(int h=t+1;h<=a;h++)miss-=(h-t)*Q[h];
                if(I<lb+miss)return;
            }
            leaves++;
            Hist total=E;
            ++total[f+4];for(int t=1;t<=a;t++)total[t+2]+=Q[t];
            if(!d_prime(total)){
                cerr<<"Fallo J="<<J<<" k="<<k<<" K="<<K<<" H="<<H<<" e="<<e<<endl;
                exit(1);
            }
            return;
        }
        int at_least=(size==a);
        int maxnum=min(mass/size,pairs/choose(size));
        for(int z=at_least;z<=maxnum;++z){
            Q[size]=z;
            pencils(size-1,mass-z*size,pairs-z*choose(size),target-z*parte_positiva(size+1-b),count+z,large+z,I);
        }
        Q[size]=0;
    }
    void external(int size,int count,int pairs,int inc,int need,int incmin){
        if(count<0||pairs<0||inc+count*size<incmin)return;
        if(pairs<count||pairs>maximumPens+count*choose(size))return;
        if(pairs<least_pairs(count,max(2*count,incmin-inc)))return;
        int limit_hinge=2*n*parte_positiva(a+1-b)/a;
        if(need>limit_hinge+count*parte_positiva(size-b-1))return;
        if(size==2){
            E[2]=count;
            pencils(a,2*n,pairs-count,need,0,0,inc+2*count);
            return;
        }
        int minval=max(0,incmin-inc-count*(size-1));
        int maxval=min(count,(pairs-count)/(choose(size)-1));
        for(int z=minval;z<=maxval;z++){
            E[size]=z;
            external(size-1,count-z,pairs-z*choose(size),inc+z*size,need-z*parte_positiva(size-b-1),incmin);
        }
        E[size]=0;
    }
    void run(){
        W=k+K-4;n=W-f;P=choose(W)-choose(f);minparts=max(2,H-int(f>0));
        lb=H+e-1+(H-2)*(W-H);
        for(a=3;a<=mp;a++){
            // Cada parte de tamaño a encuentra a partes distintas del lápiz opuesto.
            if(e<f*a)continue;
            int incmin=max({lb,e+f*a+(n-a)*(a-1),lb+2*n-2*H*a});
            int ah=min(H,J+2);
            if(H+(e-1)*ah<incmin)continue;
            maximumPens=pen_pairs(n,minparts,a)+pen_pairs(n,max(a,minparts),min(a,J));
            if(maximumPens+choose(H)+(e-1)*choose(ah)<P)continue;
            E.fill(0);Q.fill(0);contexts++;
            int demand=k+parte_positiva(K-b-1)-parte_positiva(f+3-b)-parte_positiva(H-b-1);
            // Apartar la máxima exterior. Su cardinal frecuentemente aparece de nuevo.
            E[H]=1;
            // Reservar aquí sólo si H excede el resto: en caso contrario se reintegra en el test.
            if(ah==H){
                external_repeat(H,e,P,0,k+parte_positiva(K-b-1)-parte_positiva(f+3-b),incmin);
            }else external(ah,e-1,P-choose(H),H,demand,incmin);
        }
    }
    void external_repeat(int sz,int count,int pp,int ii,int req,int imin){
        if(sz==2){external(2,count,pp,ii,req,imin);return;}
        for(int z=1;z<=count&&z*choose(sz)<=pp;z++){
            E[sz]=z;
            external(sz-1,count-z,pp-z*choose(sz),ii+z*sz,req-z*parte_positiva(sz-b-1),imin);
        }
    }
};
int main(int argc,char **argv){
    ifstream fs(argv[1]);assert(fs);Survey s;int lo=argc>2?atoi(argv[2]):1,hi=argc>3?atoi(argv[3]):16;
    long long inputs=0;int last=0;
    while(fs>>s.J>>s.k>>s.K>>s.e>>s.f>>s.H>>s.mp>>s.b){
        if(s.J<lo||s.J>hi)continue;
        if(s.J!=last&&last)cout<<"Hasta J="<<last<<" estados="<<inputs<<" ventanas="<<s.contexts<<" histogramas="<<s.leaves<<" cadenas="<<s.boards<<endl;
        last=s.J;++inputs;s.run();
    }
    cout<<"Final J="<<last<<" estados="<<inputs<<" ventanas="<<s.contexts<<" histogramas="<<s.leaves<<" cadenas="<<s.boards<<" máxima_rondas="<<s.most<<endl;
}
