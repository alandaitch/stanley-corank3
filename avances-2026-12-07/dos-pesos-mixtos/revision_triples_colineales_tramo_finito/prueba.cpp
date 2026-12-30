// Control independiente de los perfiles. C++17.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
using V=vector<int>;
using Dato=pair<int,int>;
using i64=long long;
int s,a,b,g,X,n,S,W,G,W0,U;
int tau,P,Q,C,e,costo,capacidad;
V T,B,L;
array<i64,10> total{};
int ceilq(int num,int den){return num/den+(num%den>0);}
int floorq(int num,int den){return -ceilq(-num,den);}
int pos(int x){return x>0?x:0;}
int triangular(int x){return x*(x+1)/2;}
int f1(){return X*(b+g)+g;}
int f3(int ext=0){return ceilq(X*(s-1+2*(b+g))-P-tau-Q-4*C-ext+2*a,3);}
int yt(){return pos(b*X-n*(n-1));}
bool sirve(int f,int y){
    return f>=U-2&&((y<=0&&f-3*y>=2*U-7)||(f-y>=2*(U+(G>=3?3:5))));
}
bool seleccion(int c,int q0,int q1,bool deB,int p,int &f,int &Y){
    int fm=100000000,ym=-100000000;
    for(int q=q0;q<=q1;++q){
        if((q==1&&!g)||(q==2&&!b))continue;
        for(int z=0;z<=a;z++){
            int u=c+4-q-2*z;
            if(u<0||u>X)continue;
            int ia=u+(q==1),ib=z+(q==2);
            int da=X+g-ia,db=a+b-ib;
            int h=ia+ib+(q==3);
            int w=da+db+(q!=3);
            if(w+p-1-deB<6)continue;
            fm=min(fm,u*w-triangular(w-1)+da*(h-1));
            ym=max(ym,C-db*pos(ia+1-w)-da*pos(ib+1-w));
        }
    }
    if(fm==100000000)return false;
    f=max(f,fm);
    Y=min(Y,ym);
    return true;
}
V tablero(int inicio){
    V h(W0+1);
    for(int x=0;x<W0;x++)h[x]=W-x;
    int j=(B.size()+1)/2;
    int fin=s;
    for(int r=0;r<j;r++){
        fin-=B[r]+4;
        assert(fin>=0);
        for(int x=fin;x<fin+B[r];x++)h[x]=W-fin-B[r];
    }
    int t=0,bj=j,l=0;
    while(t<T.size()||bj<B.size()||l<L.size()){
        int ct=(t<T.size()?T[t]:0),cb=(bj<B.size()?B[bj]:0),cl=(l<L.size()?L[l]:0);
        int tomar=max({ct,cb,cl});
        if(tomar==ct)t++;
        else if(tomar==cb)bj++;
        else l++;
        int final=inicio+tomar;
        assert(final<=min(fin,W0));
        while(inicio<final)h[inicio++]=W-final;
    }
    return h;
}
int plazas(const V &h,int inicio,int fin){
    int cuenta=0;
    for(int x=1;x<W0;x+=2){
        bool ocupado=(x>=inicio && x-1<fin);
        cuenta+=pos(h[x]-3*ocupado)/2;
    }
    return cuenta;
}
bool interpola(const V &h,int D,int y);
void perfil(){
    total[0]++;
    int Y=C-yt(),f=max({f1(),f3(),X*(a+b+g)-a*S});
    if(sirve(f,Y)){total[1]++;return;}
    int p=2+(X-e-costo-accumulate(L.begin(),L.end(),0))/a;
    bool ok=T[0]<4||seleccion(T[0],3,3,false,p,f,Y);
    if(ok&&C>0){
        int x=B.empty()?0:B[0],z=L.empty()?0:L[0];
        ok=seleccion(max(x,z),0,x>=z?0:2,x>=z,p,f,Y);
    }
    if(!ok){total[2]++;return;}
    if(sirve(f,Y)){total[1]++;return;}
    total[3]++;
    int H=s*G+triangular(s)-(P+Q+tau+C)/2;
    int R=max(1,ceilq(b*s-C,2));
    int Fmasy=X*g+C;
    int cap=floorq(s*(s-1+5*b+2*g)+5*C-tau-P-Q+2*a*(n-1+b+g),12);
    int ini=C+B.size()+L.size();
    int fin=min({cap,floorq(2*H+3*Y-f,8),floorq(2*H+4*Y-Fmasy,8)});
    if(ini>fin)return;
    auto h=tablero(0);
    assert(accumulate(h.begin(),h.end(),0)==H);
    int Nc=plazas(h,0,0),sigma=0;
    for(int x=0;x<W0;x+=2)if(h[x]!=h[x+1])sigma+=2*((h[x]&1)+(h[x+1]&1));
    int casos=0;
    V techos(pos(Y)+1,-1);
    for(int D=ini;D<=fin;D++){
        int hi=min(Y,D-R);
        int lo=max(ceilq(8*D-2*H+f,3),ceilq(8*D-2*H+Fmasy,4));
        for(int y=lo;y<=hi;++y){
            total[9]++;
            if(y<=0){
                int F=2*H-8*D+3*y;
                if(D<=Nc&&(F>=U-2||F+y>=sigma))continue;
            }else{
                if(techos[y]<0){
                    assert(y+2<=s-4&&h[y+1]>=3);
                    techos[y]=y+1+plazas(h,0,y+2);
                    if(G>=3)techos[y]=max(techos[y],y+plazas(h,W0-y,W0));
                }
                if(D<=techos[y])continue;
            }
            total[5]++;
            casos++;
            if(interpola(h,D,y))continue;
            total[6]++;
            bool listo=false;
            if(B.empty())for(int mover=1;mover<=W0-tau-C;mover++){
                if(interpola(tablero(mover),D,y)){listo=true;break;}
            }
            if(!listo){
                if(++total[7]<=4){
                    cout<<"Sin marca "<<s<<' '<<a<<' '<<b<<' '<<g<<" D y "<<D<<' '<<y<<" T B L ";
                    for(auto A:{T,B,L}){
                        for(auto i:A)cout<<i<<' ';
                        cout<<"| ";
                    }
                    cout<<endl;
                }
            }
        }
    }
    if(casos)total[4]++;
}
void ampliarL(int m,int t){
    if(sirve(max(f1(),f3((min(t,m)+4)*m)),C+m-yt()))return;
    perfil();
    for(int i=1;i<=min(t,m);i++){
        L.push_back(i);
        C+=i;Q+=i*i;
        ampliarL(m-i,i);
        C-=i;Q-=i*i;
        L.pop_back();
    }
}
void ampliarB(int t){
    int m=min(S-e-costo,s-max(4,3*int(B.size()))-tau-C);
    if(m>=0)ampliarL(m,m);
    for(int j=1;j<=t;j++){
        int extra=j+3-min(a,(j+4)/2);
        if(costo+extra+e>S)break;
        B.push_back(j);
        costo+=extra;C+=j;Q+=j*j;
        ampliarB(j);
        costo-=extra;C-=j;Q-=j*j;
        B.pop_back();
    }
}
void ampliarT(int t){
    if(capacidad>=a&&tau>=a&&!(s==8&&!b&&!g&&T[0]==1)){
        e=tau-a;
        ampliarB(T[0]-3);
    }
    int sig=min({X-tau,t,s-tau-1-int(T.size())});
    for(int i=1;i<=sig;i++){
        T.push_back(i);
        tau+=i;P+=i*i;capacidad+=(i+1)/2;
        ampliarT(i);
        tau-=i;P-=i*i;capacidad-=(i+1)/2;
        T.pop_back();
    }
}
int main(){
  for(s=8;s<=42;s++){
    for(a=2;a<=s/3;a++){
        X=s-2*a;n=X+a;S=X-a;
        if(n<6)continue;
        for(int bg=0;bg<=41;bg++)for(g=0;g<=bg;g++){
            b=bg-g;
            G=2*b+g-1;W=s+G;W0=min(W,s);U=W+W0;
            if(bg==41){
                if(X<=6)assert(sirve(f1(),n-4-yt()));
                continue;
            }
            int f=max(f1(),ceilq(X*(s-1+2*bg)-(X+a)*S,3));
            if(!sirve(f,n-4-yt()))ampliarT(s);
        }
    }
    cout<<s;
    for(auto z:total)cout<<' '<<z;
    cout<<endl;
  }
}

bool interpola(const V &h,int D,int y){
    const int pitch=W+3;
    V cells;
    int size=(W0+3)*pitch;
    vector<char> valid(size);
    for(int i=0;i<W0;i++)for(int j=0;j<h[i];j++){
        int id=(i+1)*pitch+j+1;
        valid[id]=1;
        cells.push_back(id);
    }
    int H=cells.size(),target=H-3*D+y;
    int tope=min(W0,h[0])/3;
    for(int t=0;t<=22+tope;t++){
        total[8]++;
        vector<char> age(size,5),isV(size),agrupado(size),kept(size);
        V gaps;
        int marcas=0;
        for(auto it=cells.rbegin();it!=cells.rend();it++){
            int id=*it,x=id/pitch-1,z=id%pitch-1;
            bool marca=false;
            if(t<3)marca=(x+z)%3==t;
            else if(t<12){
                int u=(x+(t-3)%3)%3,v=(z+(t-3)/3)%3;
                marca=u&&u==v;
            }else if(t<15)marca=x%3==t-12;
            else if(t<18)marca=z%3==t-15;
            else if(t<22)marca=(x+z)%4==t-18||(x+z+1)%4==t-18;
            else{
                int i=x/3,j=z/3;
                if(i+j<t-22&&3*i+2<W0&&h[3*i+2]>=3*j+3)
                    marca=(x%3!=0&&x%3==z%3);
                else marca=(x%2||!valid[id+pitch])&&(z%2||!valid[id+1]);
            }
            int d=1+min(age[id+1],age[id+pitch]);
            if(marca||d>2){
                age[id]=0;
                marcas++;
            }else{
                age[id]=d;
                if(d==2)gaps.push_back(id);
            }
        }
        int faltan=gaps.size();
        if(faltan<D||marcas>target)continue;
        int topeH=H;
        for(int i=0;i<D;i++){
            int id=gaps[i];
            kept[id]=1;
            for(int j:{id,id+1,id+pitch})if(valid[j]&&!isV[j]){
                isV[j]=1;
                topeH--;
            }
        }
        if(target>topeH)continue;
        int minimo=marcas+faltan-D;
        vector<char> pagado(size);
        V centrosSeleccionados;
        for(int id:cells){
            int nr=0,libres=0,noRet=0;
            for(int q:{id,id-1,id-pitch}){
                if(age[q]!=2)continue;
                nr++;
                libres+=!agrupado[q];
                noRet+=!kept[q];
            }
            if(nr<2||nr!=libres)continue;
            for(int q:{id,id-1,id-pitch})if(age[q]==2)agrupado[q]=1;
            if(noRet==nr){
                assert(!isV[id]&&age[id]>0);
                for(int q:{id,id-1,id-pitch})if(age[q]==2)pagado[q]=1;
                centrosSeleccionados.push_back(id);
                minimo-=nr-1;
            }
        }
        if(minimo>target)continue;
        for(int id:centrosSeleccionados)age[id]=0;
        for(int id:gaps)if(!kept[id]&&!pagado[id]){
            assert(!isV[id]);
            age[id]=0;
        }
        int faltantes=target-minimo;
        for(int id:cells)if(faltantes&&!isV[id]&&age[id]!=0){
            age[id]=0;
            --faltantes;
        }
        assert(!faltantes);
        int ceros=0,dos=0;
        for(auto it=cells.rbegin();it!=cells.rend();it++){
            int id=*it;
            if(age[id]!=0)age[id]=1+min(age[id+pitch],age[id+1]);
            ceros+=age[id]==0;
            dos+=age[id]==2;
            assert(age[id]<=2);
        }
        assert(ceros==target&&dos==D);
        return true;
    }
    return false;
}
