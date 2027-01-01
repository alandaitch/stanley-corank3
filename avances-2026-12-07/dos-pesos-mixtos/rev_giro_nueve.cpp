// Codex (OpenAI), IA. Ningún humano revisó este texto.
// Control independiente de GIRO_NUEVE desde los tres listados de fallas.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using namespace std;
using Vec=vector<int>;
int mate[9][9]; // un bit, cero si falta el tercero
bool le[256][256];
bool fixed_order,rotated;
int n;
Vec wall;
struct Row{int p; Vec blocks;};
vector<Row> proof;
long long calls;

void require(bool b){if(!b){cerr<<"Fallo del control.\n";exit(1);}}
void weights(){
    for(int a=0;a<256;a++)for(int b=0;b<256;b++){
        le[a][b]=true;
        for(int i=0;i<8;i++)
            if(__builtin_popcount(a>>i)>__builtin_popcount(b>>i))le[a][b]=false;
    }
}
Vec parts(int p,int m){
    Vec blocks;
    while(m){
        int i=__builtin_ctz(m);
        int b=(1<<i)|(mate[p][i]&m);
        blocks.push_back(b);
        m^=b;
    }
    return blocks;
}
Vec cuts(const Vec &blocks){
    Vec v;int m=0;
    for(int b:blocks){m|=b;v.push_back(m);}
    if(!v.empty())v.pop_back();
    return v;
}
bool good(int x,int p,const Vec& over){
    for(int y:over)if(le[x][y]&&le[y][x|(1<<p)])return true;
    return false;
}
bool fits(int c,int all){
    for(int u:wall)if(le[c][u]&&le[u][all])return true;
    return false;
}
// La fila superior se conoce. Eliminamos el último centro p de m y
// construimos sus bloques de izquierda a derecha, podando cada corte fallido.
bool lower(int m,const Vec &over,bool first);
bool append(int p,int all,int rest,Vec &word,const Vec &over,bool first){
    if(!rest){
        proof.push_back({p,word});
        if(lower(all,cuts(word),false))return true;
        proof.pop_back();
        return false;
    }
    for(int b:parts(p,rest)){
        int next=rest^b;
        if(next){
            int x=all^next;
            if(!first&&!good(x,p,over))continue;
            if(rotated&&!fits(x,all))continue;
        }
        word.push_back(b);
        if(append(p,all,next,word,over,first))return true;
        word.pop_back();
    }
    return false;
}
bool lower(int m,const Vec &over,bool first){
    calls++;
    if(m==0)return true;
    for(int p=7;p>=0;p--)if(m>>p&1){
        Vec w;
        int all=m^(1<<p);
        if(append(p,all,all,w,over,first))return true;
        if(fixed_order)break;
    }
    return false;
}
bool solve(int t,bool fixed,bool rotate){
    fixed_order=fixed;
    rotated=rotate;
    proof.clear();
    const int m=(1<<(t-1))-1;
    Vec f=parts(t-1,m);
    sort(f.begin(),f.end());
    do{
        wall=cuts(f);
        if(lower(m,wall,rotate)){proof.push_back({t-1,f});return true;}
    }while(next_permutation(f.begin(),f.end()));
    return false;
}
// Nueva lectura hacia adelante de la prueba hallada.
void inspect(){
    require(int(proof.size())==n);
    Row f=proof.back();proof.pop_back();
    require(f.p==n-1);
    reverse(proof.begin(),proof.end());
    int prev=0;
    Vec old;
    int width=0;
    for(const auto& row:proof){
        int p=row.p;
        require(!(prev>>p&1));
        auto copy=row.blocks,real=parts(p,prev);
        sort(copy.begin(),copy.end());sort(real.begin(),real.end());
        require(copy==real);
        Vec grid=cuts(row.blocks);
        for(int x:old)require(good(x,width,grid));
        if(rotated)for(int x:grid)require(fits(x,prev));
        old=grid;
        prev|=1<<p;
        width=p;
    }
    if(!rotated)for(int x:old)require(good(x,width,wall));
    require(prev==(1<<(n-1))-1);
    proof.push_back(f);
}
string symbols(int b){
    string text;
    for(int j=0;j<8;j++)if(b>>j&1)text+=char(48+j);
    return text;
}
void log_witness(){
    for(auto &row:proof)cout<<row.p;
    for(auto &row:proof){
        cout<<" ";
        if(row.blocks.empty())cout<<"-";
        for(auto b:row.blocks){if(b!=row.blocks[0])cout<<".";cout<<symbols(b);}
    }
}

int tiny(int start){
    require(solve(n,true,false));
    int count=1;
    for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++){
        int name=100*i+10*j+k;
        if(name<start||mate[i][j]||mate[i][k]||mate[j][k])continue;
        mate[i][j]=mate[j][i]=1<<k;
        mate[i][k]=mate[k][i]=1<<j;
        mate[j][k]=mate[k][j]=1<<i;
        count+=tiny(name+1);
        mate[i][j]=mate[j][i]=mate[i][k]=mate[k][i]=mate[j][k]=mate[k][j]=0;
    }
    return count;
}
vector<set<string>> fails;
void shape(){
    for(const auto &tri: fails){
        if(tri.size()==11){
            int completions=0;
            for(auto &s:fails)if(s.size()==12 && includes(s.begin(),s.end(),tri.begin(),tri.end()))completions++;
            require(completions==1);
        }
        if(tri.size()!=10)continue;
        map<int,set<int>> graph;
        for(int a=0;a<9;a++)for(int b=0;b<a;b++){
            bool used=0;
            for(auto line:tri) if(line.find(char(48+a))!=string::npos&&line.find(char(48+b))!=string::npos)used=true;
            if(!used){graph[a].insert(b);graph[b].insert(a);}
        }
        require(graph.size()==6);
        set<int> reached={graph.begin()->first};
        for(auto &[a,h]:graph)require(h.size()==2);
        for(int i=0;i<6;i++)for(auto &[a,h]:graph)if(reached.count(a))reached.insert(h.begin(),h.end());
        require(reached.size()==6);
    }
    cout<<"Las de once se completan a una de las de doce. Las de diez dejan un ciclo de seis pares.\n";
}

int main(int argc,char **argv){
    require(argc==4);
    weights();
    cout<<"Codex (OpenAI), IA. Ningún humano revisó este texto.\n";
    for(n=3;n<=6;n++)cout<<"Puntos "<<n<<", en orden creciente "<<tiny(0)<<"\n";
    for(n=7;n<=9;n++){
        ifstream data(argv[n-6]);require(bool(data));
        set<set<string>> seen;
        int rows=0,direct=0,mixed=0;
        map<int,int> turn,prefix;
        string line;
        while(getline(data,line)){
            rows++;
            for(auto &r:mate)for(int &x:r)x=0;
            istringstream in(line);
            int j;in>>j;require(j>=7&&j<=n);
            prefix[j]++;
            string block;set<string> triangles;
            while(in>>block){
                require(block.size()==3);
                sort(block.begin(),block.end());
                require(block[0]>='0'&&block[2]<'0'+n&&block[0]<block[1]&&block[1]<block[2]);
                require(triangles.insert(block).second);
                for(char a:block)for(char b:block)for(char c:block)if(a!=b&&b!=c&&a!=c){
                    int &x=mate[a-48][b-48];require(!x);x=1<<(c-48);
                }
            }
            require(seen.insert(triangles).second);
            require(solve(j-1,true,false));
            require(!solve(j,true,false));
            if(solve(n,false,false)){
                inspect();direct++;
            }else{
                require(solve(n,false,true));
                inspect();fails.push_back(triangles);mixed++;turn[int(triangles.size())]++;
                cout<<"Giro "<<n<<" "<<rows<<" "<<triangles.size()<<" ";
                log_witness();cout<<"\n";
            }
        }
        cout<<"Puntos "<<n<<", sistemas "<<rows<<", con último fijo "<<direct<<", giro "<<mixed<<"\n";
        for(auto [k,v]:prefix)cout<<"Primer fallo en "<<k<<" puntos, cantidad "<<v<<"\n";
        for(auto [k,v]:turn)cout<<"Giro con "<<k<<" ternas, cantidad "<<v<<"\n";
    }
    shape();
    cout<<"Control completado. Estados visitados "<<calls<<"\n";
}
