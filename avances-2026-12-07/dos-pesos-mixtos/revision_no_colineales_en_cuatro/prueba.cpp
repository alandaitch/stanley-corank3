#include<bitset>
#include<algorithm>
#include<cassert>
#include<iostream>
#include<vector>
#include<string>
#include<fstream>
#include<numeric>
using namespace std;
using V=vector<int>;
int choose(int i){return i*(i-1)/2;}
V extra[]={{9,7,3},{9,9,7},{11,7,7},{7,7,5},{7,5,5,1,1},{9,7,3,3,3},{11,11,9,3,1,1,1},{11,11,11,11,7,3,3,3,1},{9,9,9,1,1,1,1},{9,9,9,9,9,7,3,3,3},{9,9,9,9,9,5,5},{11,9,7,5,3}};
int ytab[]={4,4,4,4,8,8,12,16,20,24,28,4};
int pretab[]={0,0,0,0,0,0,0,0,1,1,2,0};
int cop[]={3,4,4,3,3,4,6,10,5,10,9,5};
V last[]={{9,9,7,5,1},{7,5,1}};
V spec[]={{9,7,5,3,1},{9,9,9,7,5,3,1}};
void pieces(){
    ifstream in("marcas_no_colineales_en_cuatro.txt");
    int s,a,b,idx=0,total=0;
    string marks;
    while(in>>s>>b>>a>>marks){
        V h=idx<13?spec[idx>=5]:extra[idx-13];
        assert(s==(idx<5?8:idx<13?12:ytab[idx-13]));
        assert(a==(idx<5?idx:idx<13?idx-5:cop[idx-13]));
        assert(b==(idx==24));
        int len=2*accumulate(h.begin(),h.end(),0);
        assert(len==marks.size());total+=len;
        int g=(len-2)/4-3*a-2*b;
        assert(len%4==2&&g>=0&&(idx<13||g==0));
        V target={2*a+g+2+2*b,4*a+2*g+3*b,3*a+g+2*b,2*a+b,a};
        vector<pair<int,int>> sources;
        int i=0;
        for(int x=0;x<2*h.size();x++)for(int y=0;y<h[x/2];y++){
            if(marks.at(i++)=='1')sources.push_back({x,y});
        }
        for(int x=0;x<2*h.size();x++)for(int y=0;y<h[x/2];y++){
            int q=10000;
            for(auto [X,Y]:sources)if(X>=x&&Y>=y)q=min(q,X+Y-x-y);
            assert(q<=4);target[q]--;
            if(!x)assert(q>=1+((idx==4||idx>=12)&&y%4==(h[0]+1)%4));
            if(y+1==h[x/2]||x+1==2*h.size()||y>=h[(x+1)/2])assert(q<=1);
        }
        assert(target==V(5));idx++;
    }
    assert(idx==25);
    cout<<idx<<" piezas y "<<total<<" celdas\n";
}
int v(int k){return k?k-1+k%2:1;}
int h(int k){return k?k/2-1+k%2:1;}
int B0(int k,int c){return c?max(0,c+6-(k<=2?0:2*k)):0;}
bool ok(int w,int k,int c,int c2,int j,int b){
    int dt=1-k%2,D=w-1-j-2*b;
    for(int U=2;U<=8;U+=2){
        int M=(j-U)/2+(k==0),m=M+b-dt,u=U==2?3:5;
        int d0=(w+6-u+2*(k>0)*dt)/2;
        int X=M+2*(b-dt)+3*k-d0,R=k+m;
        if(M<0||X<0||(U==6&&!R))continue;
        if(U==2){
            int r=R/3;
            if(X%2||2*d0-X>3*(c+4)||(!k&&d0<6)||X/2>r*((R-r)/2))continue;
        }
        if(k==3&&c2>=6){
           int y=(c2+4)/2;
           if(R+6<3*(y+(U==2))&&(U>2||R<(c+4)/2+y))continue;
        }
        if(!c)return true;
        for(int a=0;a<u;a+=2){
            if(a==4&&U!=4)continue;
            int z=u-a,d=(c+6-a)/2,C=a/2+max(a*((z+1)/2),a*z-choose(z))-u/2;
            int T=min(z*(z-1),2*(U-C)),p=d-m;
            if(d>R||z*d>R+T||X<(z-1)*d-T)continue;
            if(z==1&&p>0&&k-p<2*a+(a==2&&p>=3))continue;
            return true;
        }
    }
    return false;
}
int reach(int w,int k,int c){
    int L0=clamp(2*w-3*c+24,0,2*w+2);
    return h(k)+15*w-6*c+2*L0+306;
}
void broad(){
 int q=0;
 for(int U=2;U<=8;U+=2)for(int a=0;a<=(U==2?0:2);a+=2){
     int u=U==2?3:5,z=u-a,C=a/2+max(a*((z+1)/2),a*z-choose(z))-u/2;
     for(int c=2;c<=8;c+=2)for(int m=0;m<8;m++)for(int k=0;k<=8;k++){
         if(z*(c+6-a)/2>k+m+min(z*(z-1),2*(U-C)))continue;
         q++;
         int bh=U+2*m+2*(k>0&&!(k%2));
         assert(bh>=c+6-2*k&&(k>2||bh>=c+6));
         assert(bh>=c+2||(U==2&&c==2&&k==7&&m==0&&bh==c));
     }
 }
 cout<<q<<" incidencias\n";
}
long profiles,sets,holds,checks2,altCount[12];
void examine(int w,int k,const V& parts,int lam){
    if(k<2&&parts.empty())return;

    int c=parts.empty()?0:parts.front(),Dlt=1-k%2;
    int c2=parts.size()>=2?parts[1]:0;
    if(c2&&k<=1&&c+c2>w-(k?7:4))return;
    profiles++;
    V H;
    auto push=[&](int x){H.push_back(w-(int)H.size()-x);};
    for(int t:parts)for(int i=t;i;i--)push(i);
    if(!c&&!Dlt){push(1);push(1);}
    for(int i=0;i<lam;i++){push(0);push(-1);}
    while(H.size()<w)push(k>0);
    H.push_back(0);
    int m=H.size()/2,des=0;
    for(int i=0;i<m;i++){
        int a=H[2*i],b=H[2*i+1];
        assert(a>=b&&a-b<=1&&(i+1==m?b==0:b%2==1));
        des+=a-b;
    }
    assert(des==h(k)&&is_sorted(H.rbegin(),H.rend()));
    int A=accumulate(H.begin(),H.end(),0),slack=A-reach(w,k,c);
    if(slack>=max(w,9*(w-1-B0(k,c))))return;
    int probe=k?w-1+2*Dlt:0;
    for(int Y=0;Y<=(k>=3?w-1:0);Y+=4)
      for(int b=max(Dlt,int(Y==0));2*b<=w-3;b++){
        int dl=Y?Y+2*b:2,du=Y+2*b;
        int B=B0(k,c);
        int jl=max({0,w-1-du-2*b,B-2*b}),ju=w-1-dl-2*b;
        if(dl>du||jl>ju||slack>=(Y?9*Y-12:0)+2*b)continue;
        sets++;
        while(jl<=ju&&!ok(w,k,c,c2,jl,b))jl+=2;
        if(jl>ju)continue;
        bool full=Y&&jl==2&&!b,good=false;
        int need=0;
        for(int alt=0;alt<=12;alt++){
            V E;int bb=b-(alt==12);
            if(alt){
               int t=alt-1;
               if(Y!=ytab[t]||bb<0||6*pretab[t]+cop[t]>need)continue;
               E=V(4*pretab[t],9);
               E.insert(E.end(),extra[t].begin(),extra[t].end());
            }else if(Y){
                assert(!full||Y>=8);
                auto &p=full?spec[Y%8/4]:last[Y%8/4];
                E=V(Y/2+1-p.size(),9);
                E.insert(E.end(),p.begin(),p.end());
            }
            checks2++;
            int q=E.size(),C=2*accumulate(E.begin(),E.end(),0)-2*(Y>0)-8*(b-bb);
            assert(C%12==0&&q==Y/2+(Y>0)+2*(b-bb));
            if(Y&&!alt)assert(C==9*Y-(full?24:12));
            if(q>=m){assert(alt);continue;}
            if(q&&(E[0]+1)%4==2&&w<11){assert(alt);continue;}
            bool fit=true;
            E.resize(m);
            V d(m);
            int pending=bb,eta=0;
            for(int i=0;i<m;i++){
                d[i]=H[2*i+1]; if(E[i]>d[i])fit=false;
                if(i>=q&&pending&&d[i]>=3){
                    d[i]-=3;pending--;
                }
            }
            if(!fit||(alt&&pending)){assert(alt);continue;}
            eta=pending;
            if(eta){
                assert(!alt&&!Y&&k<=2&&4*eta<=2*b-min(du,w-1-jl-2*b));
                for(int i=0;i<eta;i++){assert(d[i]>=3);d[i]-=3;}
            }


            if(!alt&&Y)assert(A+2*Dlt*probe-des-ju-8*b>=C);
            int T=0,L=2*probe;
            using Mask=bitset<704>;
            Mask next=0;
            for(int i=m-1;i>=-1;i--){
                int bottom=i<0?(E[0]?(E[0]+1)%4:0):E[i];
                int top=i<0?probe:d[i];
                Mask mine=0;
                for(int y=bottom;y+4<=top;y+=4){
                    int r=i+1;
                    bool allow=r==m||y>=H[2*r]||
                     (y>=E[r]&&(y-E[r])%4==0&&y+2<=d[r])||
                     (i<0&&y<E[0])||
                     (y>0&&next[y-1])||(y>1&&next[y-2]);
                    if(allow){
                        mine[y]=1;
                        if(i<0)L-=12;else T++;
                    }
                }
                next=mine;
            }
            L=max(L,0);

            if(12*T+C+11>=A+L-des-jl-8*b-4*lam){
                if(alt)altCount[alt-1]++;
                good=true;
                break;
            }
            if(!alt)need=C/12+T+1;
        }
        if(!good)cerr<<w<<" "<<k<<" "<<c<<" "<<c2<<" "<<Y<<" "<<b<<" "<<jl<<endl;
        assert(good);
    }
}
void partition(int w,int k,V &parts,int rest,int cap){
    examine(w,k,parts,rest/2);
    for(int t=min(rest,cap);t>=2;t-=2){

        parts.push_back(t);partition(w,k,parts,rest-t,t);parts.pop_back();
    }
}
int main(){
    pieces();broad();
    for(int w=7;w<=699;w+=2)
      for(int k=0;k<=w+1;k++)for(int c=0;c<=w-v(k);c+=2){
        if((!c&&k<2)||B0(k,c)>w-3)continue;
        int guard=max((w*w-c*(w-v(k))-v(k))/2,c*(w-c)+choose(v(k)));
        if(guard>=reach(w,k,c)+max(w,9*(w-1-B0(k,c))))continue;
        V ps;if(c)ps.push_back(c);
        partition(w,k,ps,w-v(k)-c,c);
      }
    cout<<profiles<<" perfiles, "<<sets<<" ternas, "<<checks2<<" capacidades con alternativas\n";
    for(int i=0;i<12;i++)cout<<i+1<<" -> "<<altCount[i]<<"\n";
}
