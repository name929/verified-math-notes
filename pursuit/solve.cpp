// Optimal win/loss play for user21820's Police and Thieves.
// https://puzzling.stackexchange.com/questions/112394/police-and-thieves
// Build with g++ -O3 -std=c++17 solve.cpp -o solve
#include <cstdlib>
#include <sstream>
#include <stdexcept>
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
using U=uint32_t;
using Row=std::array<U,32>;
int count(U a){return __builtin_popcount(a);}
int bit(U a){return __builtin_ctz(a);}
U flag(int i){return U(1)<<i;}
struct Game {
  Row adj{},up{};
  std::vector<U> police;
  // won[rank(P)][i] has bit j iff police win when thieves i,j move next.
  // Invalid or occupied pairs are always zero.
  std::vector<Row> won;
  std::array<int,65536> sub{},offset{};
  Game(){
    for(int i=0;i<32;i++)for(int j=0;j<32;j++){
      if(abs(i/4-j/4)==1 && abs(column(i)-column(j))==1){
        adj[i]|=flag(j);
        if(j>i)up[i]|=flag(j);
      }
    }
    // Compute the rank of any seven-bit mask. For fixed high half, the
    // low half has a prescribed popcount, so two 16-bit lookups suffice.
    int low[17]={};
    for(int i=0;i<65536;i++){
      sub[i]=low[count(i)]++;
    }
    int total=0;
    for(int hi=0;hi<65536;hi++){
      if(count(hi)>7)continue;
      offset[hi]=total;
      total+=low[7-count(hi)];
    }
    uint64_t p=127;
    while(p<(uint64_t(1)<<32)){
      if(rank(p)!=(int)police.size())std::abort();
      police.push_back(p);
      uint64_t a=p&-p,b=p+a;
      p=b|(((p^b)>>2)/a);
    }
    won.resize(total);
  }
  int column(int i)const{return (i%4)*2+((i/4)%2);}
  std::string label(int i)const{return std::string(1,'a'+column(i))+std::to_string(i/4+1);}
  int rank(U p)const{return offset[p>>16]+sub[p&65535];}
  Row afterP(U p)const{
    // The disjunction over all police moves. If a destination is
    // occupied by a thief, that child row/column is zero by construction.
    Row a{};
    for(U b=p;b;b&=b-1){
      int i=bit(b);
      for(U q=up[i]&~p;q;q&=q-1){
        int j=bit(q);
        const Row &r=won[rank(p^flag(i)^flag(j))];
        for(int k=0;k<32;k++)a[k]|=r[k];
      }
    }
    for(int i=0;i<32;i++) a[i]=(flag(i)&p)?0:(a[i]&~p);
    return a;
  }
  void solve(){
    uint64_t c1=0,c2=0;
    // Every legal upward move increases the mask, so all children are ready.
    for(int n=static_cast<int>(police.size())-1;n>=0;n--){
      U p=police[n];
      Row a=afterP(p),m{};
      Row &o=won[n];
      // m[i] records j for which every legal move of thief i loses.
      // Exclude jumps onto the other thief by adding its bit back.
      for(U b=~p;b;b&=b-1){
        int i=bit(b);
        c1+=count(a[i]);
        U poss=~p&~flag(i);
        for(U k=adj[i]&~p;k&&poss;k&=k-1)poss&=a[bit(k)]|(k&-k);
        m[i]=poss;
      }
      for(U b=~p;b;b&=b-1){
        int i=bit(b);
        // Both thieves must lack a winning move. Empty sets of legal
        // moves satisfy this requirement as well.
        for(U b2=m[i]&b;b2;b2&=b2-1){
          int j=bit(b2);
          if(m[j]&flag(i)){
            o[i]|=flag(j);
            o[j]|=flag(i);
            ++c2;
          }
        }
      }
    }
    if(c1!=2ull*101508449 || c2!=53991138)std::abort();
    std::cout<<"police placements "<<police.size()<<" winning states P to play "<<c1/2<<" T to play "<<c2<<"\n";
  }

  void starts()const{
    Row police_can_win{};
    int expected[]={277,277,233,255,276,251,255,255};
    for(int hole=0;hole<8;hole++){
      U p=255^flag(hole);
      Row a=afterP(p);
      int c=0;
      for(U b=~p;b;b&=b-1){
        int i=bit(b);
        c+=count(a[i]);police_can_win[i]|=a[i];
      }
      std::cout<<"Empty "<<label(hole)<<": police win "<<c/2<<" of 300; thieves win "<<300-c/2<<"\n";
      if(c!=expected[hole]*2)std::abort();
    }
    int c=0;
    std::cout<<"Universal thief wins (must be legal for every police setup):\n";
    for(int i=8;i<32;i++)for(int j=i+1;j<32;j++){
      bool win=!(police_can_win[i]&flag(j));
      if(win!= (i==10||j==10))std::abort();
      if(win){std::cout<<label(i)<<","<<label(j)<<" ";c++;}
    }
    std::cout<<"\nTotal "<<c<<"\n";
  }

  U parse(std::string cells,int n)const{
    U mask=0;
    std::istringstream stream(cells);
    std::string name;
    while(std::getline(stream,name,',')){
      int i=0;
      while(i<32 && label(i)!=name)i++;
      if(i==32 || (mask&flag(i)))throw std::invalid_argument("Invalid or repeated dark square: "+name);
      mask|=flag(i);
    }
    if(count(mask)!=n)throw std::invalid_argument("Incorrect number of pieces");
    return mask;
  }

  bool police_win(U p,U t,bool police_turn)const{
    int i=bit(t),j=bit(t&(t-1));
    if(police_turn)return bool(afterP(p)[i]&flag(j));
    return bool(won[rank(p)][i]&flag(j));
  }

  void next(U p,U t,bool police_turn)const{
    std::cout<<"Winner with best play: "<<(police_win(p,t,police_turn)?"police":"thieves")<<"\n";
    int moves=0, good=0;
    for(U mask=police_turn?p:t;mask;mask&=mask-1){
      int i=bit(mask);
      for(U d=(police_turn?up[i]:adj[i])&~(p|t); d; d&=d-1){
        int j=bit(d);
        U f=flag(i)|flag(j);
        bool outcome=police_turn?police_win(p^f,t,false):police_win(p,t^f,true);
        std::cout<<label(i)<<"-"<<label(j)<<" "<<(outcome==police_turn?"WIN":"LOSS")<<"\n";
        ++moves;good+=int(outcome==police_turn);
      }
    }
    if(!moves)std::cout<<"No move. The side to play loses.\n";
    if((good>0)!=(police_win(p,t,police_turn)==police_turn))std::abort();
  }
};

int main(int argc,char **argv){
  try{
    if(argc!=1 && (argc!=4 || (std::string(argv[1])!="P" && std::string(argv[1])!="T"))){
      std::cerr<<"Usage: ./solve [P|T <7 comma-separated police squares> <2 thief squares>]\n";
      return 2;
    }
    Game g;
    if(argc==1){g.solve();g.starts();}
    else{
      U p=g.parse(argv[2],7),t=g.parse(argv[3],2);
      if(p&t)throw std::invalid_argument("Pieces overlap");
      g.solve();g.next(p,t,std::string(argv[1])=="P");
    }
  }catch(const std::exception &e){std::cerr<<e.what()<<"\n";return 2;}
}
