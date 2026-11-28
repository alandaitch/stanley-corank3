#define main oldmain
#include "cadenas_anticipadas.cpp"
#undef main
int main(int argc,char**argv){
    assert(argc==2);ifstream in(argv[1]);assert(in);string line;int total=0,wins=0;
    while(getline(in,line)){
        string tag;int e,c;istringstream s(line);s>>tag>>J>>k>>K>>e>>c;
        if(tag!="f")continue;
        Row nums(J),R(J),board;for(int &a:nums)s>>a;
        for(int i=0;i<J;i++)for(int j=i;j<J;j++)R[i]+=(j-i+1)*nums[j];
        for(int i=1;i<k;i++)board.push_back(i);board.insert(board.end(),K,k);
        total++;Chains out;
        if(branch(board,R,out,2)){verify(R,out);wins++;}
        else cout<<line<<"\n";
    }
    cerr<<"perfiles "<<total<<" con cadenas "<<wins<<" pendientes "<<total-wins<<"\n";
}
