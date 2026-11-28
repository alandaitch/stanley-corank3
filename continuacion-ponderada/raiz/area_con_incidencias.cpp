// Enumera por área, con intervalos necesarios para la masa total del primer nivel.
#define main main_histogramas
#include "histogramas_por_area.cpp"
#undef main
#include <cmath>
#include <climits>
#include <map>
int minR,maxR;
void bounded(int m,int area,int prev){
    if(area<0||prev+area/2<minR||prev+(2*area+m)/(m+1)>maxR)return;
    if(m==3){search(3,area);return;}
    int cost=choose2(m)-1;
    for(int q=(m==J+2);q<=area/cost;q++){countMass[m]=q;bounded(m-1,area-q*cost,prev+q*(m-2));}
}
pair<int,int> bounds(int H,int a){
    int V=k+K-6,G=K-2*a,ns=col?1-(a==3):3-choose2(a),t=col?3:2;
    if(G<0||G>V||(a==2&&col)||(a==3&&!col)||(!a&&H!=K)||(a&&H>J+2)||k-3+a<=4)return {INT_MAX,INT_MIN};
    if(ns&&J+2<2*t)return {INT_MAX,INT_MIN};
    if(!H)return {INT_MAX,INT_MIN}; // e<=1 tiene prueba estructural.
    int lowI=H+2*(e-1),highI=min(H+(e-1)*min(H,J+2),V*e);
    while(highI>=lowI && 1LL*highI*(highI-V)>1LL*V*e*(e-1))highI--;
    int base=3*V-a*G-(a==0?G:0)-2*(e-(a==0));
    return {base+lowI+ns*(t-1)*(2-(J+2-2*t)),base+highI+ns*(t-1)*2};
}
int main(int argc,char **argv){
    assert(argc>=4);ifstream in(argv[1]);assert(in);J=atoi(argv[2]);fiscal=atoi(argv[3]);
    int minV=(argc>4?atoi(argv[4]):0),maxV=(argc>5?atoi(argv[5]):100000),switchK=argc>6?atoi(argv[6]):0;
    string line;map<array<int,3>,set<int>> scenarios;
    while(getline(in,line)){
        istringstream s(line);string tag;int j,H;s>>tag>>j>>k>>K>>e>>H;
        if(tag!="r"||j!=J||k+K-6<minV||k+K-6>maxV||e<=1||(switchK&&K!=switchK))continue;
        scenarios[{k,K,e}].insert(H);
    }
    for(auto &[data,heights]:scenarios){
        k=data[0];K=data[1];e=data[2];
        for(col=0;col<=1;col++){
            minR=INT_MAX;maxR=INT_MIN;
            for(int H:heights)for(int a=0;a<4;a++){
                auto [lo,hi]=bounds(H,a);if(hi<lo)continue;
                minR=min(minR,lo);maxR=max(maxR,hi);
            }
            if(minR>maxR)continue;
            states++;bounded(J+2,K*k+choose2(k)-e+1-col,0);
        }
    }
    cerr<<"J "<<J<<" estados "<<states<<" histogramas "<<hists<<" sin cadenas D "<<bad<<"\n";
}
