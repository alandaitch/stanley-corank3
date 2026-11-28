// Busca una pila simbólica para cinco clases exteriores y cuatro colineales.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <vector>
using namespace std;
using Row=vector<int>;
int A=480, na=4, n=9;
bool between[5][32][32];
int incident[15][15],anchor[10],bound;
array<Row,5> cuts;
int stages[5];
bool solve(int depth,int used,int previous);
bool order(int depth,int used,int x,int previous,const Row &parts,int employed,int mask,int pending,int apos,Row &cs){
 if(employed==(1<<parts.size())-1){
  if(pending)return false;
  cuts[depth]=cs;stages[depth]=x;return solve(depth+1,used|(1<<x),x);
 }
 for(int k=0;k<int(parts.size());k++)if(!(employed>>k&1)){
  int part=parts[k],m=mask|part,remaining=pending;
  if((part&A)&&((part&A)!=(1<<(5+anchor[apos]))))continue;
  if(m!=used){
   if(depth)for(int i=0;i<int(cuts[depth-1].size());i++)if(remaining>>i&1){
    int lo=cuts[depth-1][i];
    // Todo corte posterior contiene las anclas ya atravesadas.
    if((m&A)&~lo){remaining=-1;break;}
    if((m&A)==(lo&A)&&between[previous][lo&31][m&31])remaining^=1<<i;
   }
   if(remaining<0)continue;
   cs.push_back(m);
  }
  if(order(depth,used,x,previous,parts,employed|(1<<k),m,remaining,apos+bool(part&A),cs))return true;
  if(m!=used)cs.pop_back();
 }return false;
}
bool solve(int depth,int used,int prev){
 if(depth==5)return true;
 for(int x=0;x<5;x++)if(!(used>>x&1)){
  int seen=0;Row groups,cs;
  for(int y=0;y<n;y++)if(used>>y&1&&!(seen>>y&1)){
   int m=incident[x][y]&used;groups.push_back(m);seen|=m;
  }
  if(order(depth,used,x,prev,groups,0,0,depth?(1<<cuts[depth-1].size())-1:0,0,cs))return true;
 }return false;
}
int main(int argc,char**argv){
 na=stoi(argv[4]);n=5+na;A=((1<<na)-1)<<5;
 for(int q=0;q<5;q++)for(int a=0;a<32;a++)for(int b=0;b<32;b++){
  bool ok=true;for(int j=0;j<5;j++){int pref=(2<<j)-1,d=__builtin_popcount(b&pref)-__builtin_popcount(a&pref);
   if(d<0||d>(q<=j))ok=false;}between[q][a][b]=ok;
 }
 ifstream input(argv[1]);ofstream cert(argv[2]),res(argv[3]);string s;
 int count=0,success=0;
 while(getline(input,s)){
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)incident[i][j]=(1<<i)|(1<<j);
  istringstream row(s);int m;
  while(row>>m)for(int i=0;i<n;i++)if(m>>i&1)for(int j=0;j<n;j++)if(m>>j&1)incident[i][j]=m;
  iota(anchor,anchor+na,0);bool solved=false;
  do{if(anchor[0]<anchor[na-1]&&solve(0,A,0)){solved=true;break;}}while(next_permutation(anchor,anchor+na));
  if(solved){
   success++;cert<<count<<" "<<A;for(int i=0;i<5;i++){cert<<" / "<<stages[i];for(int c:cuts[i])cert<<" "<<c;}cert<<"\n";
  }else res<<count<<" "<<s<<"\n";
  count++;if(!(count%500))cerr<<count<<" "<<success<<"\n";
 }
 cout<<"casos "<<count<<" resueltos "<<success<<" pendientes "<<count-success<<"\n";
}
