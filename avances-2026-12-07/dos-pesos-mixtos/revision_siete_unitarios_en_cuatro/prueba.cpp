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
void incidence(){
    int tests=0,rows=0;
    int data[3][11]={{6,5,5,2,0,-2,0,10,0,0,6},{7,2,0,2,0,0,5,0,0,0,1},{7,1,0,1,0,0,0,0,0,0,3}};
    for(auto &[t,d,a,b,c,e,f,g,h,m,n]:data){
        int u=7,k=0;rows++;
        int z=7-t;
        assert(u==7&&d>0&&min({f,h,m,n})>=0);
        for(int s=0;s<=2;s++)for(int i=0;i<=z&&i+(s==1)<=t;i++){
            int prev=0;
            for(int j=max(0,2-i-(s>0));j<=9;j++){
                int y=i+(s==1),w=i+2*j+s,r=max(w-6,0);
                int G=y/2+2*(w==3||w==5)+(r%2)*(r-1);
                int margin=G*d-((s==1)*(a*i+b*j)+c*choose(i)+e*i*j-f*r
                                +(s==2)*(g*i+h*(y%2))+m*j*(y%2)-n*(r%2));
                assert(margin>=0&&(j<=7||margin>=prev)); prev=margin; tests++;
            }
        }
        int U=a*t*z+c*choose(z)-f*z-n*(k-(t>=7&&t%2)),L=b*t+e*z-2*f+m-2*d;
        assert(L>=0&&g*z+h*(z%2)>=2*d*(z%2));
        int E=U+L*((9-z)/2)-d*(z%2 ? z/2 : z+z/2);
        if(t==6)assert(E==6*d&&n==6);
        else assert(E==(d==2?1:23)&&n==(d==2?1:3));
    }
    cout<<rows<<" filas y "<<tests<<" márgenes\n";
}
V extra[]={{},{7,7,3,3},{13,11,9,7,3},{13,13,13,11,5,3,3}};
V last[]={{9,9,7,5,1},{7,5,1}};
void pieces(){
    ifstream in("marcas_siete_unitarios_en_cuatro.txt");
    int s,a,idx=0,total=0;
    string marks;
    while(in>>s>>a>>marks){
        V h=idx<9?last[idx<3]:extra[idx-8];
        assert(s==(idx==9?4:2));
        assert(a==(idx<3?idx:idx<9?idx-3:idx==9?3:idx==10?7:10));
        int len=2*accumulate(h.begin(),h.end(),0);
        assert(len==marks.size());
        total+=len;
        int g=(len-s)/4-3*a;
        V target={2*a+g+s,4*a+2*g,3*a+g,2*a,a};
        vector<pair<int,int>> sources;
        int i=0;
        for(int x=0;x<2*h.size();x++)for(int y=0;y<h[x/2];y++){
            if(marks.at(i++)=='1')sources.push_back({x,y});
        }
        for(int x=0;x<2*h.size();x++)for(int y=0;y<h[x/2];y++){
            int q=10000;
            for(auto [X,Y]:sources)if(X>=x&&Y>=y)q=min(q,X+Y-x-y);
            assert(q<=4);target[q]--;
            if(!x)assert(q>=1+((idx==2||idx>=8)&&y%4==(h[0]+1)%4));
            if(y+1==h[x/2]||x+1==2*h.size()||y>=h[(x+1)/2])assert(q<=1);
        }
        assert(target==V(5));idx++;
    }
    assert(idx==12);
    cout<<idx<<" piezas y "<<total<<" celdas\n";
}
long trials,orders;
void small(int W,const V& cuts,int spare){
    int p=cuts.size(),s=W-cuts.front(),k=0;
    if(p<2||s<8||cuts[1]>s-4||(p>=3&&cuts[0]+cuts[1]+cuts[2]>W-6))return;
    int lam=spare/2,A=choose(W+1)+lam;
    vector<V> blocks;
    for(int c:cuts){
        A-=choose(c+1);k+=c%2;
        V path; for(int j=c;j>c%2;j--)path.push_back(j);
        if(path.size())blocks.push_back(path);
    }
    for(int i=0;i<lam;i++)blocks.push_back({0,-1});
    if(k){
        if(spare%2)blocks.push_back({1,0});
        for(int i=spare%2;i<k/2;i++)blocks.push_back({1,1});
    }
    int h=k?k/2-spare%2:1;
    for(int alpha=max(lam+1,p-1-lam-spare%2);
        12*alpha+h<=A&&4*alpha<=choose(s);alpha++){
        trials++;
        int beta=min((A-h-12*alpha)/8,(choose(s)-4*alpha)/2);
        bool ok=false;
        sort(blocks.begin(),blocks.end());
        do{
            V H;
            for(auto &B:blocks)for(int x:B)H.push_back(W-(int)H.size()-x);
            H.push_back(k==0); H.push_back(0);
            if(!is_sorted(H.rbegin(),H.rend()))continue;
            orders++;
            int N=H.size()/2,m[16]={},need=alpha;
            for(int y=0;y+4<=H.front()&&need;y+=4)
             for(int i=0;i+1<N&&need;i++)
              if(H[2*i+1]>=y+4&&(H[2*i+3]>=y+2||H[2*i+2]<=y)){
                need--; m[i]=y+4;
                if(H[2*i+2]>y)m[i+1]=y+2;
              }
            int Z=0,X=0,O=0;
            for(int i=0;i+1<N;i++){
                int b=H[2*i+1],n=b-m[i],t=n/3;
                O+=b%2;
                if(n%3==0&&H[2*i+2]>H[2*i+3])
                  for(int j=m[i];j<b;j+=3)if(j==H[2*i+3])t--;
                Z+=t;X+=(t+b%2)/2;
            }
            if(!need&&Z>=beta&&X>=min(beta/2,O/2)){ok=true;break;}
        }while(next_permutation(blocks.begin(),blocks.end()));
        assert(ok);
    }
}
void nonpositive(int W,V &cuts,int rest,int bound){
    if(cuts.size())small(W,cuts,rest);
    for(int c=min(rest,bound);c>0;c--){
        cuts.push_back(c);nonpositive(W,cuts,rest-c,c);cuts.pop_back();
    }
}
int v(int k){return k?k-1+k%2:1;}
int h(int k){return k?k/2-1+k%2:1;}
int B0(int k,int c){return max({0,k<=8&&c?c+6:0,c>=10?3*c+2-2*k:0});}
bool poss(int a,int c,int U,int k,int m){
    if(c==0)return true;
    int z=7-a,C=a/2+max(a*((z+1)/2),a*z-choose(z))-3,d=(c+6-a)/2;
    return d<=k+m&&z*d<=k+m+min(z*(z-1),2*(U-C));
}
bool ok(int w,int k,int c,int j,int b){
    int dt=1-k%2,D=w-1-j-2*b;
    for(int U=0;U<=18;U+=2){
        int M=(j-U)/2+(k==0),m=M+b-dt;
        if(U==2||M<0)continue;
        bool p0=poss(0,c,U,k,m),p2=poss(2,c,U,k,m);
        if(U>=4&&2*(m+k)>=18-U&&(p0||(U!=4&&p2)))return true;
        if(U>=8&&(p0||p2||poss(4,c,U,k,m)))return true;
        if(U==6&&5*D<=6*k-30&&(p0||p2||poss(6,c,U,k,m)))return true;
        if(!U&&k>=9&&2*D<=k-1&&D<=2*b&&j+4*b>=7*(w-1)-6*(k-1)+18*dt&&p0)return true;
    }
    return false;
}
int reach(int w,int k,int c){
    int L0=clamp(2*w-3*c+24,0,2*w+2);
    return h(k)+15*w-6*c+2*L0+306;
}
void broad(){
    int checks=0,inc=0;
    for(int a=0;a<=4;a+=2){
      int z=7-a,C=a/2+max(a*((z+1)/2),a*z-choose(z))-3;
      assert(10*z+C+z*(6-a)-3*choose(z)>=32);
      for(int c=2;c<=8;c+=2)for(int k=0;k<=8;k++)
       for(int U=4;U<=18;U+=2)for(int m=0;m<8;m++)
        if(z*(c+6-a)/2<=k+m+min(z*(z-1),2*(U-C))){
          assert(U+2*m+2*(k>0&&!(k%2))>=c+6);inc++;
        }
    }
    cout<<inc<<" incidencias\n";
    for(int w=73;w<=699;w+=2)for(int k=0;k<=w+1;k++)
      for(int c=0;c<=w-v(k);c+=2){
        int left=max((w*w-c*(w-v(k))-v(k))/2,c*(w-c)+choose(v(k)))-reach(w,k,c);
        if(w<=119&&B0(k,c)<=w-3){
            assert(left>=max(w,9*(w+3-B0(k,c))));
            checks++;
        }
        if(k>=7&&w-c>33){assert(left>=max(w,11*k));checks++;}
      }
    cout<<checks<<" cotas grandes\n";
}
long profiles,sets,holds,checks2,altCount[4];
void examine(int w,int k,const V& parts,int lam){
    if(k<2&&parts.empty())return;
    profiles++;
    int c=parts.empty()?0:parts.front(),Dlt=1-k%2;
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
    if(slack>=max({w,9*(w+3-B0(k,c)),k>=7?11*k:0}))return;
    int probe=k?w-1+2*Dlt:0;
    for(int Y=0;Y<=(k?w-1:0);Y+=4)
      for(int b=max(Dlt,int(Y==0));2*b<=w-3;b++){
        int dl=Y?Y+2*b:2,du=Y+2*b;
        int B=5*dl<=6*k-30-20*Dlt?0:B0(k,c);
        int jl=max({0,w-1-du-2*b,B-2*b}),ju=w-1-dl-2*b;
        if(dl>du||jl>ju||slack>=(Y?9*Y-12:0)+2*b)continue;
        sets++;
        while(jl<=ju&&!ok(w,k,c,jl,b))jl+=2;
        if(jl>ju)continue;
        V E;
        if(Y){
          E=V(4*((Y-1)/8),9);
          auto &p=last[Y%8/4];E.insert(E.end(),p.begin(),p.end());
        }
        int need=0;
        for(int alt=0;alt<=1;alt++){
            if(alt){
                assert(Y==4||Y==8||Y==12);
                E=extra[Y/4];altCount[Y/4]++;
            }
            int q=E.size(),F=2*q-Y,C=2*accumulate(E.begin(),E.end(),0)-F;
            assert(F>=0&&F<=4&&C%12==0&&q<m);
            if(alt)assert(C/12<=need&&F==(Y==4?4:2));
            if(Y&&!alt)assert(C==9*Y-12&&F==2);
            E.resize(m);
            V d(m);
            int pending=b,eta=0;
            for(int i=0;i<m;i++){
                d[i]=H[2*i+1]; assert(E[i]<=d[i]);
                if(i>=q&&pending&&d[i]>=3){
                    d[i]-=3;pending--;
                }
            }
            eta=pending;
            if(eta){
                assert(!alt&&!Y&&k<=2&&4*eta<=2*b-min(du,w-1-jl-2*b));
                for(int i=0;i<eta;i++){assert(d[i]>=3);d[i]-=3;}
            }

            checks2++;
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

            if(12*T+C+11>=A+L-des-jl-8*b-4*lam)break;
            assert(!alt);need=C/12+T+1;
        }
    }
}
void partition(int w,int k,V &parts,int rest,int cap){
    if(w<=71||!parts.empty())examine(w,k,parts,rest/2);
    for(int t=min(rest,cap);t>=2;t-=2){
        if(w>71&&parts.empty()&&w-t>33)break;
        parts.push_back(t);partition(w,k,parts,rest-t,t);parts.pop_back();
    }
}
int main(){
    incidence();pieces();
    V V0;for(int w=9;w<=23;w+=2)nonpositive(w,V0,w,w-8);
    cout<<trials<<" índices de área, "<<orders<<" órdenes\n";
    broad();
    for(int w=7;w<=699;w+=2)
      for(int k=w>71?7:0;k<=(w>71?34:w+1);k++)
        partition(w,k,V0,w-v(k),w-v(k));
    cout<<profiles<<" perfiles, "<<sets<<" ternas, "<<checks2<<" capacidades con alternativas\n";
    for(int i=1;i<=3;i++)cout<<i*4<<" -> "<<altCount[i]<<"\n";
}
