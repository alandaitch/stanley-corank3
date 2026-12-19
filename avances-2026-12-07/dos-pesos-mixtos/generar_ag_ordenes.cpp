// Codex (OpenAI), IA. Ningún humano revisó este texto.
// Búsqueda positiva para AG(2,3) sin el punto 4.
#include <algorithm>
#include <iostream>
#include <sstream>
#include <fstream>
#include <vector>
#include <string>
using namespace std;

constexpr int F=4, ALL=511^(1<<F);
int third[9][9], leq[512][512];
using Word=vector<int>; // cortes propios como máscaras del prefijo
vector<Word> words[512][9];

string show(int mask) {
    string w;
    for (int i=0;i<9;i++) if(mask>>i&1) w+=char(48+i);
    return w.empty()?"-":w;
}
void geometry(){
    istringstream data("012 036 048 057 138 147 156 237 246 258 345 678");
    string word;
    while(data>>word)
        for(char i:word) for(char j:word) for(char k:word)
            if(i!=j && j!=k && i!=k) third[i-48][j-48]=k-48;
    for(int p=0;p<=8;p++) for(int m=0;m<512;m++){
        if(m>>F&1 || m>>p&1) continue;
        Word b;
        for(int i=0;i<9;i++) if(m>>i & 1){
            int v=third[i][p];
            if(m>>v&1){ if(i<v) b.push_back((1<<i)|(1<<v)); }
            else b.push_back(1<<i);
        }
        sort(b.begin(),b.end());
        do{
            Word prefix;
            int u=0;
            for(int step:b){u|=step;if(u!=m)prefix.push_back(u);}
            words[m][p].push_back(prefix);
        }while(next_permutation(b.begin(),b.end()));
    }
}
void order(const string &rank){
    for(int a=ALL;;a=(a-1)&ALL){
        for(int b=ALL;;b=(b-1)&ALL){
            int d=0;
            leq[a][b]=1;
            for(char c:rank){
                d+=((b>>(c-48))&1)-((a>>(c-48))&1);
                if(d<0){leq[a][b]=0;break;}
            }
            if(!b)break;
        }
        if(!a)break;
    }
}
bool pass(const Word &A,const Word &B,int p){
    for(int a:A){
        bool found=false;
        for(int b:B) if(leq[a][b] && leq[b][a|(1<<p)]){found=true;break;}
        if(!found)return false;
    }
    return true;
}
struct Position {int m,p,j;};
Position trace[9];
int bad[512][9][24],iteration;
int sy[5];
bool finish(int m,int p,int j){
    if(bad[m][p][j]==iteration)return false;
    bad[m][p][j]=iteration;
    if(p!=F) trace[__builtin_popcount(m)+1]={m,p,j};
    if(!m)return true;
    const auto &w=words[m][p][j];
    for(int p0=0;p0<9;p0++) if(m>>p0&1){
        int h=m^(1<<p0);
        for(int i=0;i<int(words[h][p0].size());i++)
            if(pass(words[h][p0][i],w,p0)&&finish(h,p0,i))return true;
    }
    return false;
}
bool axial_yz(){
    ++iteration;
    for(int j=0;j<int(words[ALL][F].size());j++)
        if(finish(ALL,F,j)){
            return true;
        }
    return false;
}

// Ventanas de Q y condición axial xy. El conjunto m precede al centro p.
bool extend(int m,int p,int j){
    if(bad[m][p][j]==iteration)return false;
    bad[m][p][j]=iteration;
    const Word &w=words[m][p][j];
    int d=__builtin_popcount(m)+1;
    trace[d]={m,p,j};
    if(!w.empty()){
        bool fits=false;
        for(int i=1;i<=3;i++)if(leq[w.back()][sy[i]]&&leq[sy[i]][m])fits=true;
        if(!fits)return false;
    }
    int A=m|(1<<p);
    if(A==ALL)return true;
    for(int b=0;b<9;b++) if((ALL^A)>>b&1)
        for(int i=0;i<int(words[A][b].size());i++)
            if(pass(w,words[A][b][i],p)&&extend(A,b,i))return true;
    return false;
}
bool axial_xy(const Word &w,bool first0){
    ++iteration;
    for(int i=1;i<=4;i++)sy[i]=(i==4?ALL:w[i-1]);
    for(int p=0;p<9;p++)if(p!=F&&(!first0||p==0)&&extend(0,p,0))return true;
    return false;
}
void output(ostream &out,const string& rank,const string& method){
    out<<rank<<" "<<method<<" ";
    for(int d=1;d<=8;d++)out<<trace[d].p;
    for(int d=1;d<=8;d++){
        out<<" ";
        auto [m,p,j]=trace[d];
        int previous=0;
        for(int k:words[m][p][j]){out<<show(previous^k)<<".";previous=k;}
        out<<show(previous^m);
    }
    for(int i=1;i<=4;i++)out<<" "<<show(sy[i]^sy[i-1])<<":"<<show(ALL^sy[i])<<":-";
    out<<"\n";
}
void header(ostream &out){
    out<<"# Codex (OpenAI), IA. Ningún humano revisó este texto.\n";
    out<<"# pesos_decrecientes tipo insercion filas_1_a_8 (rayo:x:z)_1_a_4\n";
}
int main(int argc,char **argv){
    if(argc!=3)return 1;
    ofstream mainout(argv[1]),extra(argv[2]);
    if(!mainout||!extra)return 1;
    geometry();
    header(mainout);header(extra);
    int total=0,yz=0;
    string rank="01235678";
    do{
        if(rank[0]!='0'||rank[rank[1]=='8'?2:1]!='1')continue;
        ++total;
        order(rank);
        bool allow=axial_yz();
        yz+=allow;
        const auto &first=words[ALL][F][0];
        if(!axial_xy(first,false))return 1;
        output(mainout,rank,allow?"ambas":"xy");
        Word other=first;
        other[0]=first[1]^first[0];
        if(!axial_xy(other,false))return 1;
        output(extra,rank,"intercambio");
        bool yes=false;
        for(const auto &w:words[ALL][F])if(axial_xy(w,true)){yes=true;break;}
        if(!yes)return 1;
        output(extra,rank,"mayor");
    }while(next_permutation(rank.begin(),rank.end()));
    cout<<"Clases "<<total<<", admiten yz "<<yz<<"\n";
}
