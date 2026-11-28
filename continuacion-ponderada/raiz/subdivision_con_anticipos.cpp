// Acepta también certificados alternativos cuando el rectángulo contiene un solo vector.
#define main subdivision_normal
#include "subdividir_demandas.cpp"
#undef main
namespace alt{
#define main anticipadas_normal
#include "cadenas_anticipadas.cpp"
#undef main
}
bool certify_extra(const A& R,A& room){
    alt::J=J;alt::k=k;alt::K=K;
    alt::Row target(R.begin(),R.begin()+J),board;
    for(int i=1;i<k;++i)board.push_back(i);
    board.insert(board.end(),K,k);
    alt::Chains cert;
    if(!alt::branch(board,target,cert,1) && !alt::branch(board,target,cert,2))return false;
    alt::verify(target,cert);
    cout<<"w "<<J<<" "<<k<<" "<<K;
    for(auto value:target)cout<<" "<<value;
    for(auto& chain:cert){cout<<" /";for(auto value:chain)cout<<" "<<value;}
    cout<<"\n";
    room={};return true;
}
int main(int argc,char**argv){extra=certify_extra;return subdivision_normal(argc,argv);}
